// Independent exact arithmetic for the compatible mixed-wall construction.
// No FFLAS/FFPACK, factorization, rank calculation, or random projection.
// Physical row/column order is preserved; no pivot permutation is accepted.
// Sparse inputs: raw little-endian <uint32 row,uint32 column,uint16 residue>.
// Dense inputs: row-major little-endian finite integral binary32, abs<=2^53,
// normalized by exact signed-int64 conversion and reduction modulo 251.
// Dense outputs: balanced binary32 by default; project supports canonical output.
// --wall-pivot p --wall-free f means B is p x (p+f), D is (p+f)^2,
// and the full physical wall A=[[0,B],[-B^T,D]] has size n=2p+f.
// --k27-input is a legacy name for a generic n x --k27-cols right-wall kernel.
// --g-kernel-axis row: G is a_rows x n and U=G^T*K101 (default).
// --g-kernel-axis column: G is n x a_rows and U=G*K101.
#include <Accelerate/Accelerate.h>
#include <CommonCrypto/CommonDigest.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>

#include <algorithm>
#include <cerrno>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

#if defined(__FAST_MATH__)
#error "Exact integer binary64 arithmetic requires compilation without fast-math"
#endif

namespace {
using Clock = std::chrono::steady_clock;
constexpr uint16_t prime = 251;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(1) << 30;
constexpr uint64_t exact_double_limit = uint64_t(1) << 53;
constexpr size_t io_block = size_t(1) << 20;
static_assert(sizeof(float) == 4 && sizeof(double) == 8, "IEEE storage widths required");
static_assert(std::numeric_limits<float>::is_iec559
              && std::numeric_limits<double>::is_iec559, "IEEE754 required");

uint64_t add(uint64_t a, uint64_t b) {
    if (b > UINT64_MAX - a) throw std::runtime_error("byte-count addition overflow");
    return a + b;
}
uint64_t bytes_for(uint64_t rows, uint64_t cols, uint64_t width) {
    if (!width || (rows && cols > UINT64_MAX / rows / width))
        throw std::runtime_error("array byte-count overflow");
    const uint64_t bytes = rows * cols * width;
    if (bytes > array_limit || bytes > SIZE_MAX)
        throw std::runtime_error("one array or mapping exceeds 3 GiB");
    return bytes;
}
uint64_t checked_peak() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF, &usage)) throw std::runtime_error("getrusage failed");
    const uint64_t bytes = static_cast<uint64_t>(usage.ru_maxrss); // macOS: bytes.
    if (bytes >= resident_limit)
        throw std::runtime_error("actual peak resident memory reaches 8 GiB");
    return bytes;
}
uint64_t number(const std::string& value) {
    if (value.empty() || value.find_first_not_of("0123456789") != std::string::npos)
        throw std::runtime_error("expected an unsigned decimal integer");
    size_t end = 0;
    const uint64_t result = std::stoull(value, &end);
    if (end != value.size()) throw std::runtime_error("invalid unsigned integer");
    return result;
}
std::string expected_hash(std::string value) {
    if (value.size() != 64) throw std::runtime_error("SHA256 must have 64 hex characters");
    for (char& c : value) {
        if (c >= 'A' && c <= 'F') c += 'a' - 'A';
        if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f')))
            throw std::runtime_error("invalid SHA256 character");
    }
    return value;
}
std::string quote(const std::string& value) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : value) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c < 32)
            out << "\\u" << std::hex << std::setw(4) << std::setfill('0')
                << unsigned(c) << std::dec;
        else out << c;
    }
    return out.str() + '"';
}
std::string absolute_path(const std::string& path) {
    return std::filesystem::weakly_canonical(std::filesystem::absolute(path)).string();
}
uint32_t u32(const unsigned char* b) {
    return uint32_t(b[0]) | (uint32_t(b[1]) << 8)
        | (uint32_t(b[2]) << 16) | (uint32_t(b[3]) << 24);
}
uint16_t u16(const unsigned char* b) {
    return uint16_t(b[0]) | (uint16_t(b[1]) << 8);
}
void put32(unsigned char* b, uint32_t v) {
    for (unsigned i = 0; i < 4; ++i) b[i] = static_cast<unsigned char>(v >> (8 * i));
}
uint16_t residue(int64_t value) {
    const int64_t v = value % prime;
    return static_cast<uint16_t>(v < 0 ? v + prime : v);
}
uint16_t lift(float value) {
    // Every mapped input is range/integrality checked before this conversion.
    return residue(static_cast<int64_t>(value));
}
float balanced(uint16_t value) {
    return static_cast<float>(value > prime / 2 ? int(value) - prime : int(value));
}
uint64_t magnitude(int64_t value) {
    // The preflight accumulation bound is strictly below INT64_MAX.
    return static_cast<uint64_t>(value < 0 ? -value : value);
}

struct Digest {
    CC_SHA256_CTX state;
    Digest() { CC_SHA256_Init(&state); }
    void update(const void* data, size_t bytes) {
        const auto* p = static_cast<const unsigned char*>(data);
        while (bytes) {
            const size_t part = std::min(bytes, size_t(UINT32_MAX));
            CC_SHA256_Update(&state, p, static_cast<CC_LONG>(part));
            p += part;
            bytes -= part;
        }
    }
    std::string finish() {
        unsigned char result[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(result, &state);
        std::ostringstream out;
        for (unsigned char v : result)
            out << std::hex << std::setw(2) << std::setfill('0') << unsigned(v);
        return out.str();
    }
};

struct Input { std::string path, hash; };
struct Argument {
    std::string stage, output, u_output, t_output, residual_output, h2_output;
    std::string g_kernel_axis = "row";
    std::string output_representation = "balanced";
    size_t a_rows = 0, wall_pivot = 0, wall_free = 0, width = 0, k27_cols = 1;
    bool have_prime = false, have_free = false;
    Input g, k101, k27, b, d, u, v;
};

Argument parse(int argc, char** argv) {
    Argument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--stage project|verify --prime 251 --a-rows M --wall-pivot P\n"
                << "--wall-free F --width W --output NEW.json\n"
                << "Physical wall n=2P+F; B=P x (P+F), D=(P+F)^2.\n"
                << "project: --g-input G --g-sha256 HASH --k101-input K --k101-sha256 HASH\n"
                << " --k27-input RIGHTK --k27-sha256 HASH [--k27-cols J (default 1)]\n"
                << " [--g-kernel-axis row|column (default row)]\n"
                << " [--output-representation balanced|canonical (default balanced)]\n"
                << " --u-output NEW.f32 --t-output NEW.f32\n"
                << "verify: --b-input B --b-sha256 HASH --d-input D --d-sha256 HASH\n"
                << " --u-input U --u-sha256 HASH --v-input V --v-sha256 HASH\n"
                << " --residual-output NEW.bin --h2-output NEW.f32\n"
                << "Dense inputs: finite integral float32-le-row-major, abs<=2^53, mod251.\n"
                << "Dense outputs: balanced [-125,125], or project canonical [0,250].\n"
                << "Sparse/residual: raw little-endian <IIH>, zero-based physical coordinates.\n"
                << "Exit 0: complete arithmetic (consult passed); exit 1: operational failure.\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--stage") a.stage = value;
        else if (key == "--a-rows") a.a_rows = number(value);
        else if (key == "--wall-pivot") a.wall_pivot = number(value);
        else if (key == "--wall-free") { a.wall_free = number(value); a.have_free = true; }
        else if (key == "--width") a.width = number(value);
        else if (key == "--k27-cols") a.k27_cols = number(value);
        else if (key == "--g-kernel-axis") a.g_kernel_axis = value;
        else if (key == "--output-representation") a.output_representation = value;
        else if (key == "--prime") {
            if (number(value) != prime) throw std::runtime_error("prime must be 251");
            a.have_prime = true;
        } else if (key == "--g-input") a.g.path = value;
        else if (key == "--g-sha256") a.g.hash = expected_hash(value);
        else if (key == "--k101-input") a.k101.path = value;
        else if (key == "--k101-sha256") a.k101.hash = expected_hash(value);
        else if (key == "--k27-input") a.k27.path = value;
        else if (key == "--k27-sha256") a.k27.hash = expected_hash(value);
        else if (key == "--b-input") a.b.path = value;
        else if (key == "--b-sha256") a.b.hash = expected_hash(value);
        else if (key == "--d-input") a.d.path = value;
        else if (key == "--d-sha256") a.d.hash = expected_hash(value);
        else if (key == "--u-input") a.u.path = value;
        else if (key == "--u-sha256") a.u.hash = expected_hash(value);
        else if (key == "--v-input") a.v.path = value;
        else if (key == "--v-sha256") a.v.hash = expected_hash(value);
        else if (key == "--u-output") a.u_output = value;
        else if (key == "--t-output") a.t_output = value;
        else if (key == "--residual-output") a.residual_output = value;
        else if (key == "--h2-output") a.h2_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if ((a.stage != "project" && a.stage != "verify") || !a.have_prime || !a.have_free
        || !a.a_rows || !a.wall_pivot || !a.width || !a.k27_cols
        || a.a_rows > INT32_MAX || a.wall_pivot > INT32_MAX
        || a.wall_free > INT32_MAX || a.width > INT32_MAX || a.k27_cols > INT32_MAX
        || 2 * uint64_t(a.wall_pivot) + a.wall_free > INT32_MAX)
        throw std::runtime_error("invalid stage, prime, or dimensions");
    const bool project = a.stage == "project";
    std::vector<Input*> inputs = project ? std::vector<Input*>{&a.g, &a.k101, &a.k27}
                                         : std::vector<Input*>{&a.b, &a.d, &a.u, &a.v};
    const std::vector<Input*> unused = project ? std::vector<Input*>{&a.b, &a.d, &a.u, &a.v}
                                              : std::vector<Input*>{&a.g, &a.k101, &a.k27};
    for (const Input* in : unused)
        if (!in->path.empty() || !in->hash.empty())
            throw std::runtime_error("input supplied for the wrong stage");
    if (a.g_kernel_axis != "row" && a.g_kernel_axis != "column")
        throw std::runtime_error("--g-kernel-axis must be row or column");
    if (a.output_representation != "balanced" && a.output_representation != "canonical")
        throw std::runtime_error("--output-representation must be balanced or canonical");
    if ((project && (!a.residual_output.empty() || !a.h2_output.empty()))
        || (!project && (!a.u_output.empty() || !a.t_output.empty()
                         || seen.count("--k27-cols") || seen.count("--g-kernel-axis")
                         || seen.count("--output-representation"))))
        throw std::runtime_error("output or option supplied for the wrong stage");
    std::set<std::string> occupied;
    for (Input* in : inputs) {
        if (in->path.empty() || in->hash.empty())
            throw std::runtime_error("each input requires its path and expected SHA256");
        in->path = absolute_path(in->path);
        if (!occupied.insert(in->path).second)
            throw std::runtime_error("input paths must be distinct");
    }
    std::vector<std::string*> outputs = project
        ? std::vector<std::string*>{&a.u_output, &a.t_output, &a.output}
        : std::vector<std::string*>{&a.residual_output, &a.h2_output, &a.output};
    for (std::string* path : outputs) {
        if (path->empty() || std::filesystem::exists(*path) || std::filesystem::is_symlink(*path))
            throw std::runtime_error("output paths must be fresh and nonempty");
        *path = absolute_path(*path);
        if (!occupied.insert(*path).second)
            throw std::runtime_error("output paths must differ from every input and output");
    }
    return a;
}

std::string file_hash(const std::string& path, uint64_t expected_bytes) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open file: " + path);
    Digest digest;
    std::vector<unsigned char> buffer(io_block);
    uint64_t count = 0;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        if (count > expected_bytes || bytes > expected_bytes - count)
            throw std::runtime_error("file length increased: " + path);
        count += bytes;
        digest.update(buffer.data(), bytes);
        checked_peak();
    }
    if (!in.eof() || in.bad() || count != expected_bytes)
        throw std::runtime_error("file read or byte length mismatch: " + path);
    return digest.finish();
}
void recheck(const Input& input, uint64_t bytes) {
    if (file_hash(input.path, bytes) != input.hash)
        throw std::runtime_error("named input SHA256 changed: " + input.path);
}

class Mapping {
    int descriptor = -1;
    void* data = MAP_FAILED;
public:
    size_t bytes;
    explicit Mapping(const Input& input, size_t length) : bytes(length) {
        descriptor = ::open(input.path.c_str(), O_RDONLY);
        if (descriptor < 0) throw std::runtime_error("cannot open dense input: " + input.path);
        struct stat st{};
        if (fstat(descriptor, &st) || !S_ISREG(st.st_mode) || st.st_size < 0
            || uint64_t(st.st_size) != length) {
            ::close(descriptor);
            throw std::runtime_error("dense input is not a regular file of the expected length");
        }
        data = mmap(nullptr, length, PROT_READ, MAP_PRIVATE, descriptor, 0);
        if (data == MAP_FAILED) {
            ::close(descriptor);
            throw std::runtime_error("read-only dense mapping failed");
        }
    }
    Mapping(const Mapping&) = delete;
    Mapping& operator=(const Mapping&) = delete;
    ~Mapping() {
        if (data != MAP_FAILED) munmap(data, bytes);
        if (descriptor >= 0) ::close(descriptor);
    }
    float at(size_t index) const { return static_cast<const float*>(data)[index]; }
    void verify_hash(const std::string& expected) const {
        Digest digest;
        const auto* cursor = static_cast<const unsigned char*>(data);
        for (size_t begin = 0; begin < bytes;) {
            const size_t count = std::min(io_block, bytes - begin);
            digest.update(cursor + begin, count);
            begin += count;
            checked_peak();
        }
        if (digest.finish() != expected) throw std::runtime_error("mapped input SHA256 mismatch");
    }
    void validate(const std::string& name) const {
        for (size_t i = 0; i < bytes / sizeof(float); ++i) {
            const float x = at(i);
            if (!std::isfinite(x) || x != std::trunc(x)
                || std::abs(static_cast<double>(x)) > static_cast<double>(exact_double_limit))
                throw std::runtime_error(name + " must be finite integral binary32 with abs<=2^53"
                                         " at entry " + std::to_string(i));
            if ((i + 1) % 1048576 == 0) checked_peak();
        }
    }
};

class FreshOutput {
    std::string destination, temporary;
    int descriptor = -1;
    bool published = false, sealed = false;
    Digest digest;
public:
    uint64_t bytes = 0;
    std::string hash;
    explicit FreshOutput(const std::string& path)
        : destination(path), temporary(path + ".partial." + std::to_string(getpid())) {
        descriptor = ::open(temporary.c_str(), O_WRONLY | O_CREAT | O_EXCL, 0600);
        if (descriptor < 0) throw std::runtime_error("cannot create exclusive output: " + temporary);
    }
    FreshOutput(const FreshOutput&) = delete;
    FreshOutput& operator=(const FreshOutput&) = delete;
    ~FreshOutput() {
        if (descriptor >= 0) ::close(descriptor);
        if (!published) ::unlink(temporary.c_str());
    }
    void write(const void* data, size_t length) {
        if (sealed) throw std::runtime_error("cannot write to sealed output");
        digest.update(data, length);
        bytes = add(bytes, length);
        const auto* p = static_cast<const unsigned char*>(data);
        while (length) {
            const ssize_t count = ::write(descriptor, p, std::min(length, io_block));
            if (count < 0 && errno == EINTR) continue;
            if (count <= 0) throw std::runtime_error("output write failed");
            p += count;
            length -= static_cast<size_t>(count);
        }
    }
    void seal() {
        if (sealed) return;
        hash = digest.finish();
        if (::fsync(descriptor)) throw std::runtime_error("output fsync failed");
        const int status = ::close(descriptor);
        descriptor = -1;
        if (status) throw std::runtime_error("output close failed");
        if (file_hash(temporary, bytes) != hash)
            throw std::runtime_error("written output SHA256 mismatch");
        sealed = true;
    }
    void publish() {
        seal();
        if (::link(temporary.c_str(), destination.c_str()))
            throw std::runtime_error("cannot publish without overwriting: " + destination);
        published = true;
        ::unlink(temporary.c_str());
        if (file_hash(destination, bytes) != hash)
            throw std::runtime_error("published output SHA256 mismatch");
    }
};

struct Entry { uint32_t row, col; uint16_t value; };
static_assert(sizeof(Entry) == 12, "sparse memory plan assumes 12-byte entries");
bool entry_less(const Entry& a, const Entry& b) {
    return a.row < b.row || (a.row == b.row && a.col < b.col);
}
struct Sparse {
    std::vector<Entry> entry;
    std::vector<uint64_t> row_degree, col_degree;
    uint64_t records = 0, nonzero = 0, max_row_degree = 0, max_col_degree = 0;
};
uint64_t sparse_bytes(const Input& input) {
    if (!std::filesystem::is_regular_file(input.path))
        throw std::runtime_error("sparse input must be a regular file");
    const uint64_t bytes = std::filesystem::file_size(input.path);
    if (bytes % 10) throw std::runtime_error("sparse byte length is not a multiple of 10");
    bytes_for(bytes / 10, 1, sizeof(Entry));
    return bytes;
}
Sparse read_sparse(const Input& input, size_t rows, size_t cols, uint64_t bytes) {
    Sparse s;
    const uint64_t count = bytes / 10;
    s.entry.reserve(static_cast<size_t>(count));
    std::ifstream in(input.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse input");
    std::vector<unsigned char> buffer(10 * 65536);
    Digest digest;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t size = static_cast<size_t>(in.gcount());
        if (size % 10) throw std::runtime_error("partial sparse record");
        digest.update(buffer.data(), size);
        for (size_t i = 0; i < size; i += 10) {
            const uint32_t row = u32(buffer.data() + i), col = u32(buffer.data() + i + 4);
            const uint16_t value = u16(buffer.data() + i + 8);
            if (row >= rows || col >= cols || value >= prime || s.records >= count)
                throw std::runtime_error("sparse index, residue, or length is invalid");
            ++s.records;
            if (value) s.entry.push_back({row, col, value});
        }
        checked_peak();
    }
    if (!in.eof() || in.bad() || s.records != count || digest.finish() != input.hash)
        throw std::runtime_error("sparse input read, byte length, or SHA256 mismatch");
    std::sort(s.entry.begin(), s.entry.end(), entry_less);
    size_t used = 0;
    for (size_t i = 0; i < s.entry.size();) {
        size_t j = i + 1;
        unsigned value = s.entry[i].value;
        while (j < s.entry.size() && s.entry[j].row == s.entry[i].row
               && s.entry[j].col == s.entry[i].col) {
            value = (value + s.entry[j].value) % prime;
            ++j;
        }
        if (value) s.entry[used++] = {s.entry[i].row, s.entry[i].col,
                                     static_cast<uint16_t>(value)};
        i = j;
    }
    s.entry.resize(used); // Original reserved capacity is included in the memory plan.
    s.nonzero = used;
    s.row_degree.assign(rows, 0);
    s.col_degree.assign(cols, 0);
    for (const Entry& e : s.entry) {
        ++s.row_degree[e.row];
        ++s.col_degree[e.col];
    }
    for (uint64_t d : s.row_degree) s.max_row_degree = std::max(s.max_row_degree, d);
    for (uint64_t d : s.col_degree) s.max_col_degree = std::max(s.max_col_degree, d);
    checked_peak();
    return s;
}
uint64_t sparse_bound(uint64_t degree, uint64_t extra = 0) {
    if (extra >= uint64_t(INT64_MAX)
        || degree > (uint64_t(INT64_MAX) - extra - 1) / (250 * 250))
        throw std::runtime_error("signed-int64 sparse accumulation bound overflow");
    return degree * 250 * 250 + extra;
}
uint64_t dot_bound(size_t inner) {
    if (uint64_t(inner) >= exact_double_limit / (250 * 250))
        throw std::runtime_error("binary64 dot-product bound must be below 2^53");
    return uint64_t(inner) * 250 * 250;
}
uint16_t exact_dot_residue(double value, uint64_t bound, uint64_t& maximum) {
    if (!std::isfinite(value) || value != std::trunc(value) || value < 0
        || value > static_cast<double>(bound))
        throw std::runtime_error("DGEMM violated the exact nonnegative integer bound");
    const uint64_t integer = static_cast<uint64_t>(value);
    maximum = std::max(maximum, integer);
    return static_cast<uint16_t>(integer % prime);
}

struct MemoryPlan {
    uint64_t arrays = 0;
    std::vector<std::pair<std::string, uint64_t>> item;
    void account(const std::string& name, uint64_t rows, uint64_t cols, uint64_t width) {
        const uint64_t bytes = bytes_for(rows, cols, width);
        arrays = add(arrays, bytes);
        item.push_back({name, bytes});
    }
    uint64_t planned_peak() const { return add(add(arrays, workspace_reserve), uint64_t(16) << 20); }
    void check() const {
        if (planned_peak() >= resident_limit)
            throw std::runtime_error("planned memory including 1 GiB workspace reaches 8 GiB");
        checked_peak();
    }
    std::string json() const {
        std::ostringstream out;
        out << "{\"array_limit_bytes\":" << array_limit
            << ",\"resident_limit_bytes\":" << resident_limit
            << ",\"workspace_reserve_bytes\":" << workspace_reserve
            << ",\"io_and_metadata_allowance_bytes\":" << (uint64_t(16) << 20)
            << ",\"planned_peak_bytes\":" << planned_peak() << ",\"array_bytes\":{";
        for (size_t i = 0; i < item.size(); ++i) {
            if (i) out << ',';
            out << quote(item[i].first) << ':' << item[i].second;
        }
        out << "}}";
        return out.str();
    }
};
std::string input_json(const Input& input, uint64_t bytes, size_t rows, size_t cols,
                       bool sparse) {
    std::ostringstream out;
    out << "{\"path\":" << quote(input.path) << ",\"sha256\":" << quote(input.hash)
        << ",\"bytes\":" << bytes << ",\"rows\":" << rows << ",\"cols\":" << cols
        << ",\"format\":" << quote(sparse ? "uint32-uint32-uint16-le-triplet"
                                        : "float32-le-row-major-integral-mod-251")
        << ",\"normalization\":" << quote(sparse ? "canonical_residue"
            : "finite_integral_abs_le_2pow53_then_int64_mod_251")
        << ",\"hash_verified_before\":true,\"hash_verified_after\":true"
        << ",\"encoding_validated\":true}";
    return out.str();
}
std::string output_json(const std::string& path, const FreshOutput& file,
                        size_t rows, size_t cols, bool sparse = false,
                        bool canonical = false) {
    std::ostringstream out;
    out << "{\"path\":" << quote(path) << ",\"sha256\":" << quote(file.hash)
        << ",\"bytes\":" << file.bytes << ",\"rows\":" << rows << ",\"cols\":" << cols
        << ",\"format\":" << quote(sparse ? "uint32-uint32-uint16-le-triplet"
                                        : (canonical ? "float32-le-row-major-canonical"
                                                     : "float32-le-row-major-balanced"))
        << ",\"output_hash_verified\":true}";
    return out.str();
}
std::string sparse_json(const Sparse& s) {
    std::ostringstream out;
    out << "{\"raw_records\":" << s.records << ",\"aggregated_nonzeros\":" << s.nonzero
        << ",\"duplicate_policy\":\"sum_mod_251_then_drop_zero\""
        << ",\"max_row_degree\":" << s.max_row_degree
        << ",\"max_col_degree\":" << s.max_col_degree << '}';
    return out.str();
}
void publish_certificate(const Argument& a, const std::string& json) {
    FreshOutput out(a.output);
    out.write(json.data(), json.size());
    out.publish();
    std::cout << "{\"certificate\":" << quote(a.output)
              << ",\"certificate_sha256\":" << quote(out.hash) << "}\n";
}
std::string common_json(const Argument& a, bool passed, const MemoryPlan& plan,
                        Clock::time_point start) {
    std::ostringstream out;
    out << std::setprecision(17);
    out << "{\"schema\":\"nonic-mixed-compatible-integer-v1\",\"stage\":" << quote(a.stage)
        << ",\"status\":" << quote(passed ? "complete_pass" : "complete_fail")
        << ",\"completed\":true,\"passed\":" << (passed ? "true" : "false")
        << ",\"prime\":" << prime << ",\"a_rows\":" << a.a_rows
        << ",\"wall_pivot\":" << a.wall_pivot << ",\"wall_free\":" << a.wall_free
        << ",\"wall_rows\":" << 2 * a.wall_pivot + a.wall_free << ",\"width\":" << a.width
        << ",\"coordinate_order\":\"zero_based_original_physical_source_order\""
        << ",\"rank_computed\":false,\"factorization_used\":false,\"fflas_ffpack_used\":false"
        << ",\"memory_plan\":" << plan.json() << ",\"peak_rss_bytes\":" << checked_peak()
        << ",\"elapsed_seconds\":" << std::chrono::duration<double>(Clock::now() - start).count();
    return out.str();
}

void project(const Argument& a, Clock::time_point start) {
    const size_t m = a.a_rows, n = 2 * a.wall_pivot + a.wall_free;
    const size_t width = a.width, right_cols = a.k27_cols;
    const bool kernel_on_rows = a.g_kernel_axis == "row";
    const bool canonical_output = a.output_representation == "canonical";
    const size_t g_rows = kernel_on_rows ? m : n, g_cols = kernel_on_rows ? n : m;
    const uint64_t g_bytes = sparse_bytes(a.g);
    const uint64_t k_bytes = bytes_for(m, width, sizeof(float));
    const uint64_t r_bytes = bytes_for(n, right_cols, sizeof(float));
    const uint64_t u_bytes = bytes_for(n, width, sizeof(float));
    const uint64_t t_bytes = bytes_for(width, right_cols, sizeof(float));
    const uint64_t bound = dot_bound(n);
    MemoryPlan plan;
    plan.account("K101_mapping", m, width, 4);
    plan.account("right_kernel_mapping", n, right_cols, 4);
    plan.account("G_entry_capacity", g_bytes / 10, 1, sizeof(Entry));
    plan.account("G_row_degree", g_rows, 1, 8);
    plan.account("G_col_degree", g_cols, 1, 8);
    plan.account("K101_canonical", m, width, 2);
    plan.account("U_integer_accumulator", n, width, 8);
    plan.account("U_output_float32", n, width, 4);
    plan.account("U_canonical_double", n, width, 8);
    plan.account("right_kernel_canonical_double", n, right_cols, 8);
    plan.account("T_integer_double", width, right_cols, 8);
    plan.account("T_output_float32", width, right_cols, 4);
    plan.check();
    Mapping K(a.k101, static_cast<size_t>(k_bytes)), R(a.k27, static_cast<size_t>(r_bytes));
    K.verify_hash(a.k101.hash);
    R.verify_hash(a.k27.hash);
    K.validate("K101");
    R.validate("right-wall kernel");
    const Sparse G = read_sparse(a.g, g_rows, g_cols, g_bytes);
    const uint64_t accumulation_bound = sparse_bound(kernel_on_rows
        ? G.max_col_degree : G.max_row_degree);
    std::vector<uint16_t> canonical_k(m * width);
    for (size_t i = 0; i < canonical_k.size(); ++i) canonical_k[i] = lift(K.at(i));
    std::vector<int64_t> accumulated(n * width, 0);
    uint64_t processed = 0;
    for (const Entry& e : G.entry) {
        const size_t source_index = kernel_on_rows ? e.row : e.col;
        const size_t target_index = kernel_on_rows ? e.col : e.row;
        int64_t* target = accumulated.data() + target_index * width;
        const uint16_t* source = canonical_k.data() + source_index * width;
        const int64_t coefficient = e.value;
        for (size_t j = 0; j < width; ++j) target[j] += coefficient * source[j];
        if (++processed % 65536 == 0) checked_peak();
    }
    uint64_t maximum_sparse = 0, u_nonzero = 0;
    std::vector<float> U(n * width);
    std::vector<double> UD(n * width), RD(n * right_cols), T(width * right_cols);
    for (size_t i = 0; i < U.size(); ++i) {
        const uint64_t absolute = magnitude(accumulated[i]);
        if (absolute > accumulation_bound)
            throw std::runtime_error("G projection violated signed-int64 bound");
        maximum_sparse = std::max(maximum_sparse, absolute);
        const uint16_t value = residue(accumulated[i]);
        U[i] = canonical_output ? static_cast<float>(value) : balanced(value);
        UD[i] = value;
        u_nonzero += value != 0;
    }
    for (size_t i = 0; i < RD.size(); ++i) RD[i] = lift(R.at(i));
    checked_peak();
    // All multiplicands and every partial sum are nonnegative integers <2^53.
    // Therefore binary64 multiplication, addition and fused multiply-add are exact.
    cblas_dgemm(CblasRowMajor, CblasTrans, CblasNoTrans,
                static_cast<int>(width), static_cast<int>(right_cols), static_cast<int>(n),
                1.0, UD.data(), static_cast<int>(width), RD.data(), static_cast<int>(right_cols),
                0.0, T.data(), static_cast<int>(right_cols));
    checked_peak();
    std::vector<float> output_t(width * right_cols);
    uint64_t t_nonzero = 0, maximum_dot = 0;
    for (size_t i = 0; i < T.size(); ++i) {
        const uint16_t value = exact_dot_residue(T[i], bound, maximum_dot);
        output_t[i] = canonical_output ? static_cast<float>(value) : balanced(value);
        t_nonzero += value != 0;
    }
    FreshOutput u_out(a.u_output), t_out(a.t_output);
    u_out.write(U.data(), static_cast<size_t>(u_bytes));
    t_out.write(output_t.data(), static_cast<size_t>(t_bytes));
    u_out.seal();
    t_out.seal();
    // Hash both the original mappings and the named files after all arithmetic.
    K.verify_hash(a.k101.hash);
    R.verify_hash(a.k27.hash);
    recheck(a.k101, k_bytes);
    recheck(a.k27, r_bytes);
    recheck(a.g, g_bytes);
    u_out.publish();
    t_out.publish();
    std::ostringstream out;
    out << common_json(a, t_nonzero == 0, plan, start)
        << ",\"right_kernel_cols\":" << right_cols
        << ",\"g_kernel_axis\":" << quote(a.g_kernel_axis)
        << ",\"output_representation\":" << quote(a.output_representation)
        << ",\"compatibility_zero\":" << (t_nonzero == 0 ? "true" : "false")
        << ",\"u_entries_computed\":" << uint64_t(n) * width
        << ",\"u_nonzero_entries\":" << u_nonzero
        << ",\"t_entries_checked\":" << uint64_t(width) * right_cols
        << ",\"t_nonzero_entries\":" << t_nonzero
        << ",\"t_zero_entries\":" << uint64_t(width) * right_cols - t_nonzero
        << ",\"projection_identity\":"
        << quote(kernel_on_rows ? "U=G^T*K101 mod 251" : "U=G*K101 mod 251")
        << ",\"compatibility_identity\":\"T=U^T*right_wall_kernel mod 251\""
        << ",\"sparse_arithmetic\":\"signed_int64_canonical_integer_accumulation\""
        << ",\"dense_arithmetic\":\"direct_cblas_dgemm_nonnegative_exact_integer_binary64\""
        << ",\"sparse_accumulation_bound\":" << accumulation_bound
        << ",\"maximum_sparse_absolute\":" << maximum_sparse
        << ",\"binary64_dot_bound\":" << bound << ",\"maximum_dot_integer\":" << maximum_dot
        << ",\"dgemm_calls\":1,\"g_statistics\":" << sparse_json(G)
        << ",\"inputs\":{\"g\":" << input_json(a.g, g_bytes, g_rows, g_cols, true)
        << ",\"k101\":" << input_json(a.k101, k_bytes, m, width, false)
        << ",\"right_kernel\":" << input_json(a.k27, r_bytes, n, right_cols, false) << '}'
        << ",\"u\":" << output_json(a.u_output, u_out, n, width, false, canonical_output)
        << ",\"t\":" << output_json(a.t_output, t_out, width, right_cols, false, canonical_output)
        << "}\n";
    publish_certificate(a, out.str());
}

void verify(const Argument& a, Clock::time_point start) {
    const size_t p = a.wall_pivot, q = p + a.wall_free, n = p + q, width = a.width;
    const uint64_t b_bytes = sparse_bytes(a.b), d_bytes = sparse_bytes(a.d);
    const uint64_t dense_bytes = bytes_for(n, width, 4);
    const uint64_t h_bytes = bytes_for(width, width, 4);
    const uint64_t bound = dot_bound(n);
    MemoryPlan plan;
    plan.account("U_mapping", n, width, 4);
    plan.account("V_mapping", n, width, 4);
    plan.account("B_entry_capacity", b_bytes / 10, 1, sizeof(Entry));
    plan.account("D_entry_capacity", d_bytes / 10, 1, sizeof(Entry));
    plan.account("B_row_degree", p, 1, 8);
    plan.account("B_col_degree", q, 1, 8);
    plan.account("D_row_degree", q, 1, 8);
    plan.account("D_col_degree", q, 1, 8);
    plan.account("V_canonical", n, width, 2);
    plan.account("wall_integer_accumulator", n, width, 8);
    plan.account("U_canonical_double", n, width, 8);
    plan.account("V_canonical_double", n, width, 8);
    plan.account("H2_integer_double", width, width, 8);
    plan.account("H2_balanced", width, width, 4);
    plan.check();
    Mapping U(a.u, static_cast<size_t>(dense_bytes)), V(a.v, static_cast<size_t>(dense_bytes));
    U.verify_hash(a.u.hash);
    V.verify_hash(a.v.hash);
    U.validate("U");
    V.validate("candidate full V");
    const Sparse B = read_sparse(a.b, p, q, b_bytes);
    const Sparse D = read_sparse(a.d, q, q, d_bytes);
    uint64_t maximum_degree = B.max_row_degree;
    for (size_t i = 0; i < q; ++i)
        maximum_degree = std::max(maximum_degree, add(B.col_degree[i], D.row_degree[i]));
    const uint64_t accumulation_bound = sparse_bound(maximum_degree, 250);
    std::vector<uint16_t> canonical_v(n * width);
    for (size_t i = 0; i < canonical_v.size(); ++i) canonical_v[i] = lift(V.at(i));
    std::vector<int64_t> accumulated(n * width, 0);
    uint64_t processed = 0;
    for (const Entry& e : B.entry) {
        int64_t* top = accumulated.data() + size_t(e.row) * width;
        int64_t* bottom = accumulated.data() + (p + size_t(e.col)) * width;
        const uint16_t* right = canonical_v.data() + (p + size_t(e.col)) * width;
        const uint16_t* left = canonical_v.data() + size_t(e.row) * width;
        const int64_t coefficient = e.value;
        for (size_t j = 0; j < width; ++j) {
            top[j] += coefficient * right[j];
            bottom[j] -= coefficient * left[j];
        }
        if (++processed % 65536 == 0) checked_peak();
    }
    for (const Entry& e : D.entry) {
        int64_t* target = accumulated.data() + (p + size_t(e.row)) * width;
        const uint16_t* source = canonical_v.data() + (p + size_t(e.col)) * width;
        const int64_t coefficient = e.value;
        for (size_t j = 0; j < width; ++j) target[j] += coefficient * source[j];
        if (++processed % 65536 == 0) checked_peak();
    }
    FreshOutput residual_out(a.residual_output), h_out(a.h2_output);
    std::vector<unsigned char> residual_buffer;
    residual_buffer.reserve(10 * 65536);
    std::ostringstream sample;
    sample << '[';
    uint64_t nonzero = 0, checked = 0, maximum_sparse = 0;
    for (size_t row = 0; row < n; ++row) {
        for (size_t col = 0; col < width; ++col) {
            const size_t i = row * width + col;
            const int64_t difference = accumulated[i] - lift(U.at(i));
            const uint64_t absolute = magnitude(difference);
            if (absolute > accumulation_bound)
                throw std::runtime_error("physical solve residual violated signed-int64 bound");
            maximum_sparse = std::max(maximum_sparse, absolute);
            const uint16_t value = residue(difference);
            ++checked;
            if (!value) continue;
            if (nonzero < 16) {
                if (nonzero) sample << ',';
                sample << "{\"physical_row\":" << row << ",\"rhs_column\":" << col
                       << ",\"residue\":" << value << '}';
            }
            ++nonzero;
            const size_t old = residual_buffer.size();
            residual_buffer.resize(old + 10);
            put32(residual_buffer.data() + old, static_cast<uint32_t>(row));
            put32(residual_buffer.data() + old + 4, static_cast<uint32_t>(col));
            residual_buffer[old + 8] = static_cast<unsigned char>(value);
            residual_buffer[old + 9] = static_cast<unsigned char>(value >> 8);
            if (residual_buffer.size() == 10 * 65536) {
                residual_out.write(residual_buffer.data(), residual_buffer.size());
                residual_buffer.clear();
            }
        }
        if ((row + 1) % 256 == 0) checked_peak();
    }
    residual_out.write(residual_buffer.data(), residual_buffer.size());
    sample << ']';
    if (checked != uint64_t(n) * width || residual_out.bytes != 10 * nonzero)
        throw std::runtime_error("incomplete full physical residual enumeration");
    residual_out.seal();
    std::vector<double> UD(n * width), VD(n * width), H(width * width);
    for (size_t i = 0; i < UD.size(); ++i) {
        UD[i] = lift(U.at(i));
        VD[i] = canonical_v[i];
    }
    checked_peak();
    cblas_dgemm(CblasRowMajor, CblasTrans, CblasNoTrans,
                static_cast<int>(width), static_cast<int>(width), static_cast<int>(n),
                1.0, UD.data(), static_cast<int>(width), VD.data(), static_cast<int>(width),
                0.0, H.data(), static_cast<int>(width));
    checked_peak();
    std::vector<float> output_h(width * width);
    uint64_t maximum_dot = 0, h_nonzero = 0;
    for (size_t i = 0; i < H.size(); ++i) {
        const uint16_t value = exact_dot_residue(H[i], bound, maximum_dot);
        output_h[i] = balanced(value);
        h_nonzero += value != 0;
    }
    uint64_t diagonal_nonzero = 0, alternating_pair_failures = 0;
    for (size_t i = 0; i < width; ++i) {
        diagonal_nonzero += output_h[i * width + i] != 0;
        for (size_t j = i + 1; j < width; ++j)
            alternating_pair_failures += residue(int64_t(lift(output_h[i * width + j]))
                                                  + lift(output_h[j * width + i])) != 0;
    }
    const bool alternating = diagonal_nonzero == 0 && alternating_pair_failures == 0;
    const bool full_solve = nonzero == 0;
    const bool passed = full_solve && alternating;
    h_out.write(output_h.data(), static_cast<size_t>(h_bytes));
    h_out.seal();
    U.verify_hash(a.u.hash);
    V.verify_hash(a.v.hash);
    recheck(a.u, dense_bytes);
    recheck(a.v, dense_bytes);
    recheck(a.b, b_bytes);
    recheck(a.d, d_bytes);
    residual_out.publish();
    h_out.publish();
    std::ostringstream out;
    out << common_json(a, passed, plan, start)
        << ",\"full_physical_solve_passed\":" << (full_solve ? "true" : "false")
        << ",\"residual_identity\":\"[[0,B],[-B^T,D]]*V-U mod 251\""
        << ",\"residual_entries_checked\":" << checked
        << ",\"residual_nonzero_entries\":" << nonzero
        << ",\"residual_zero_entries\":" << checked - nonzero
        << ",\"residual_complete\":true,\"residual_sample\":" << sample.str()
        << ",\"h2_identity\":\"H2=U^T*V mod 251\""
        << ",\"h2_entries_computed\":" << uint64_t(width) * width
        << ",\"h2_nonzero_entries\":" << h_nonzero
        << ",\"h2_alternating\":" << (alternating ? "true" : "false")
        << ",\"h2_diagonal_entries_checked\":" << width
        << ",\"h2_offdiagonal_pairs_checked\":" << uint64_t(width) * (width - 1) / 2
        << ",\"h2_nonzero_diagonal_entries\":" << diagonal_nonzero
        << ",\"h2_alternating_pair_failures\":" << alternating_pair_failures
        << ",\"h2_claim_valid\":" << (passed ? "true" : "false")
        << ",\"h2_claim_requires\":\"all physical solve entries vanish and H2 is alternating\""
        << ",\"sparse_arithmetic\":\"signed_int64_canonical_integer_accumulation\""
        << ",\"dense_arithmetic\":\"direct_cblas_dgemm_nonnegative_exact_integer_binary64\""
        << ",\"sparse_accumulation_bound_including_U\":" << accumulation_bound
        << ",\"maximum_sparse_absolute_including_U\":" << maximum_sparse
        << ",\"binary64_dot_bound\":" << bound << ",\"maximum_dot_integer\":" << maximum_dot
        << ",\"dgemm_calls\":1,\"b_statistics\":" << sparse_json(B)
        << ",\"d_statistics\":" << sparse_json(D)
        << ",\"inputs\":{\"b\":" << input_json(a.b, b_bytes, p, q, true)
        << ",\"d\":" << input_json(a.d, d_bytes, q, q, true)
        << ",\"u\":" << input_json(a.u, dense_bytes, n, width, false)
        << ",\"v\":" << input_json(a.v, dense_bytes, n, width, false) << '}'
        << ",\"residual\":" << output_json(a.residual_output, residual_out, n, width, true)
        << ",\"h2\":" << output_json(a.h2_output, h_out, width, width) << "}\n";
    publish_certificate(a, out.str());
}
} // namespace

int main(int argc, char** argv) {
    try {
        const Argument a = parse(argc, argv);
        const uint16_t endian = 1;
        if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
            throw std::runtime_error("little-endian storage required");
        const auto start = Clock::now();
        if (a.stage == "project") project(a, start);
        else verify(a, start);
        // A complete nonzero residual/coupling is data, not an operational failure.
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "nonic-mixed-compatible-integer-engine: " << e.what() << '\n';
        return 1;
    }
}
