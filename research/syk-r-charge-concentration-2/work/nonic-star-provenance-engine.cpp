// Exact verification of retained star X and Schur matrices.
// No FFLAS/FFPACK, rank search, factorization, or random projection.
// X and S are read-only binary32 mappings. Sparse products use signed int64;
// the Schur left product uses bounded, nonnegative binary64 DGEMM tiles.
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
#include <memory>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Clock = std::chrono::steady_clock;
constexpr uint16_t prime = 251;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(1) << 30;
constexpr uint64_t exact_double_limit = uint64_t(1) << 53;
constexpr size_t sample_limit = 16;
static_assert(sizeof(float) == 4 && sizeof(double) == 8, "IEEE storage widths required");
static_assert(std::numeric_limits<float>::is_iec559
              && std::numeric_limits<double>::is_iec559, "IEEE754 required");

uint64_t checked_peak() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF, &usage)) throw std::runtime_error("getrusage failed");
    const uint64_t bytes = static_cast<uint64_t>(usage.ru_maxrss); // macOS: bytes.
    if (bytes >= resident_limit)
        throw std::runtime_error("actual peak resident memory reaches 8 GiB");
    return bytes;
}

uint64_t bytes_for(size_t rows, size_t cols, size_t width) {
    if (!width || (rows && cols > std::numeric_limits<size_t>::max() / rows / width))
        throw std::runtime_error("array byte-count overflow");
    const uint64_t bytes = uint64_t(rows) * cols * width;
    if (bytes > array_limit) throw std::runtime_error("one array or mapping exceeds 3 GiB");
    return bytes;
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

uint64_t number(const std::string& value) {
    if (value.empty() || value.find_first_not_of("0123456789") != std::string::npos)
        throw std::runtime_error("expected an unsigned decimal integer");
    size_t end = 0;
    const uint64_t result = std::stoull(value, &end);
    if (end != value.size()) throw std::runtime_error("invalid unsigned integer");
    return result;
}

std::string expected_hash(std::string value) {
    if (value.size() != 64) throw std::runtime_error("SHA256 must contain 64 hex characters");
    for (char& c : value) {
        if (c >= 'A' && c <= 'F') c += 'a' - 'A';
        if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f')))
            throw std::runtime_error("invalid SHA256 character");
    }
    return value;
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
uint16_t canonical_lift(float value) {
    // All entries were validated as exact integers with absolute value <= 2^53.
    return residue(static_cast<int64_t>(value));
}

struct Input {
    std::string path, hash;
};
struct Argument {
    std::string stage, symmetry;
    size_t rows = 0, cols = 0, panel = 256, tile = 1024;
    bool have_prime = false;
    Input b, d, order, x, schur;
    std::string residual, output;
};

Argument parse(int argc, char** argv) {
    Argument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--stage x|schur --rows M --cols N --prime 251\n"
                << "--column-order U32 --column-order-sha256 HASH\n"
                << "--x-input X.f32 --x-sha256 HASH\n"
                << "x: --input B.bin --input-sha256 HASH\n"
                << "schur: --d-input D.bin --d-sha256 HASH --schur-input S.f32\n"
                << "       --schur-sha256 HASH --symmetry alternating|symmetric\n"
                << "--residual-output NEWBIN --output NEWJSON\n"
                << "[--column-tile 1024] [--row-panel 256]\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string v = argv[++i];
        if (key == "--stage") a.stage = v;
        else if (key == "--rows") a.rows = number(v);
        else if (key == "--cols") a.cols = number(v);
        else if (key == "--prime") {
            if (number(v) != prime) throw std::runtime_error("prime must be 251");
            a.have_prime = true;
        } else if (key == "--row-panel") a.panel = number(v);
        else if (key == "--column-tile") a.tile = number(v);
        else if (key == "--symmetry") a.symmetry = v;
        else if (key == "--input") a.b.path = v;
        else if (key == "--input-sha256") a.b.hash = expected_hash(v);
        else if (key == "--d-input") a.d.path = v;
        else if (key == "--d-sha256") a.d.hash = expected_hash(v);
        else if (key == "--column-order") a.order.path = v;
        else if (key == "--column-order-sha256") a.order.hash = expected_hash(v);
        else if (key == "--x-input") a.x.path = v;
        else if (key == "--x-sha256") a.x.hash = expected_hash(v);
        else if (key == "--schur-input") a.schur.path = v;
        else if (key == "--schur-sha256") a.schur.hash = expected_hash(v);
        else if (key == "--residual-output") a.residual = v;
        else if (key == "--output") a.output = v;
        else throw std::runtime_error("unknown option: " + key);
    }
    if ((a.stage != "x" && a.stage != "schur") || !a.rows || a.cols <= a.rows
        || a.cols > INT32_MAX || !a.have_prime || !a.panel || a.panel > 256
        || !a.tile || a.tile > 1024)
        throw std::runtime_error("invalid stage, dimensions, prime, panel, or tile");
    if (a.stage == "schur" && a.symmetry != "alternating" && a.symmetry != "symmetric")
        throw std::runtime_error("Schur stage requires --symmetry alternating|symmetric");
    if (a.stage == "x" && !a.symmetry.empty())
        throw std::runtime_error("--symmetry is only used by the Schur stage");
    const Input& unused = a.stage == "x" ? a.d : a.b;
    if (!unused.path.empty() || !unused.hash.empty()
        || (a.stage == "x" && (!a.schur.path.empty() || !a.schur.hash.empty())))
        throw std::runtime_error("an input was supplied for the wrong stage");
    std::vector<Input*> inputs{&a.order, &a.x, a.stage == "x" ? &a.b : &a.d};
    if (a.stage == "schur") inputs.push_back(&a.schur);
    std::vector<std::string> occupied;
    for (Input* in : inputs) {
        if (in->path.empty() || in->hash.empty())
            throw std::runtime_error("every stage input requires its path and expected SHA256");
        in->path = absolute_path(in->path);
        if (std::find(occupied.begin(), occupied.end(), in->path) != occupied.end())
            throw std::runtime_error("stage input paths must be distinct");
        occupied.push_back(in->path);
    }
    for (std::string* path : {&a.residual, &a.output}) {
        if (path->empty() || std::filesystem::exists(*path) || std::filesystem::is_symlink(*path))
            throw std::runtime_error("output paths must be fresh and nonempty");
        *path = absolute_path(*path);
        if (std::find(occupied.begin(), occupied.end(), *path) != occupied.end())
            throw std::runtime_error("each output must differ from all inputs and outputs");
        occupied.push_back(*path);
    }
    return a;
}

void verify_file_hash(const Input& input, uint64_t expected_bytes) {
    std::ifstream in(input.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open input: " + input.path);
    std::vector<unsigned char> buffer(size_t(1) << 20);
    Digest digest;
    uint64_t count = 0;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        if (bytes > expected_bytes - std::min(count, expected_bytes))
            throw std::runtime_error("input byte length changed: " + input.path);
        count += bytes;
        digest.update(buffer.data(), bytes);
        checked_peak();
    }
    if (!in.eof() || in.bad() || count != expected_bytes || digest.finish() != input.hash)
        throw std::runtime_error("input read, byte length, or SHA256 mismatch: " + input.path);
}

class Mapping {
    int descriptor = -1;
public:
    void* data = MAP_FAILED;
    size_t bytes;
    Mapping(const std::string& path, size_t length) : bytes(length) {
        descriptor = ::open(path.c_str(), O_RDONLY);
        if (descriptor < 0) throw std::runtime_error("cannot open float mapping: " + path);
        struct stat st{};
        if (fstat(descriptor, &st) || st.st_size < 0 || uint64_t(st.st_size) != length) {
            ::close(descriptor);
            throw std::runtime_error("float input has wrong byte length: " + path);
        }
        data = mmap(nullptr, length, PROT_READ, MAP_PRIVATE, descriptor, 0);
        if (data == MAP_FAILED) {
            ::close(descriptor);
            throw std::runtime_error("read-only mmap failed: " + path);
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
        for (size_t offset = 0; offset < bytes;) {
            const size_t count = std::min(size_t(8) << 20, bytes - offset);
            digest.update(cursor + offset, count);
            offset += count;
            checked_peak();
        }
        if (digest.finish() != expected) throw std::runtime_error("mapped input SHA256 mismatch");
    }
};

struct Encoding {
    double minimum = std::numeric_limits<double>::infinity();
    double maximum = -std::numeric_limits<double>::infinity();
    uint64_t noncanonical = 0, checked = 0;
};
Encoding validate_encoding(const Mapping& mapped, size_t rows, size_t cols,
                           const std::string& name) {
    Encoding result;
    for (size_t i = 0; i < rows; ++i) {
        for (size_t j = 0; j < cols; ++j) {
            const double value = mapped.at(i * cols + j);
            if (!std::isfinite(value) || value != std::trunc(value)
                || std::abs(value) > static_cast<double>(exact_double_limit))
                throw std::runtime_error("encoding error: " + name
                    + " must be finite integral binary32 with abs <= 2^53 at "
                    + std::to_string(i) + "," + std::to_string(j));
            result.minimum = std::min(result.minimum, value);
            result.maximum = std::max(result.maximum, value);
            if (value < 0 || value >= prime) ++result.noncanonical;
            ++result.checked;
        }
        if ((i + 1) % 256 == 0) checked_peak();
    }
    return result;
}

class FreshOutput {
    std::string destination, temporary;
    int descriptor = -1;
    bool published = false;
public:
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
    void write(const void* data, size_t bytes) {
        const auto* cursor = static_cast<const unsigned char*>(data);
        while (bytes) {
            const ssize_t count = ::write(descriptor, cursor, std::min(bytes, size_t(8) << 20));
            if (count < 0 && errno == EINTR) continue;
            if (count <= 0) throw std::runtime_error("output write failed");
            cursor += count;
            bytes -= static_cast<size_t>(count);
        }
    }
    void publish() {
        if (::fsync(descriptor)) throw std::runtime_error("output fsync failed");
        const int result = ::close(descriptor);
        descriptor = -1;
        if (result) throw std::runtime_error("output close failed");
        if (::link(temporary.c_str(), destination.c_str()))
            throw std::runtime_error("cannot publish output without overwriting: " + destination);
        published = true;
        ::unlink(temporary.c_str());
    }
};

struct Order { std::vector<uint32_t> index, inverse; };
Order read_order(const Input& input, size_t count) {
    std::vector<unsigned char> raw(bytes_for(count, 1, 4)), seen(count, 0);
    std::ifstream in(input.path, std::ios::binary);
    if (!in || !in.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("column order has wrong byte length");
    Digest digest;
    digest.update(raw.data(), raw.size());
    if (digest.finish() != input.hash) throw std::runtime_error("column-order SHA256 mismatch");
    Order result;
    result.index.resize(count);
    result.inverse.resize(count);
    for (size_t i = 0; i < count; ++i) {
        const uint32_t v = u32(raw.data() + 4 * i);
        if (v >= count || seen[v]) throw std::runtime_error("column order is not a bijection");
        seen[v] = 1;
        result.index[i] = v;
        result.inverse[v] = static_cast<uint32_t>(i);
    }
    return result;
}

struct Entry { uint32_t row, column; uint16_t value; };
static_assert(sizeof(Entry) == 12, "resource plan requires 12-byte sparse entries");
bool entry_less(const Entry& a, const Entry& b) {
    return a.row < b.row || (a.row == b.row && a.column < b.column);
}
struct Sparse {
    std::vector<Entry> entry;
    std::vector<uint64_t> offset;
    uint64_t records = 0, maximum_degree = 0;
};
Sparse read_sparse(const Input& input, size_t rows, size_t cols, const Order& order,
                   bool permute_rows, uint64_t records) {
    Sparse result;
    result.entry.reserve(static_cast<size_t>(records));
    std::ifstream in(input.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse input");
    std::vector<unsigned char> buffer(10 * 65536);
    Digest digest;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        if (bytes % 10) throw std::runtime_error("partial sparse record");
        digest.update(buffer.data(), bytes);
        for (size_t p = 0; p < bytes; p += 10) {
            const uint32_t row = u32(buffer.data() + p), col = u32(buffer.data() + p + 4);
            const uint16_t value = u16(buffer.data() + p + 8);
            if (row >= rows || col >= cols || value >= prime)
                throw std::runtime_error("invalid sparse index or noncanonical residue");
            if (result.records >= records) throw std::runtime_error("sparse input length increased");
            ++result.records;
            if (value)
                result.entry.push_back({permute_rows ? order.inverse[row] : row,
                                        order.inverse[col], value});
        }
        checked_peak();
    }
    if (!in.eof() || in.bad() || result.records != records || digest.finish() != input.hash)
        throw std::runtime_error("sparse input byte length, read, or SHA256 mismatch");
    std::sort(result.entry.begin(), result.entry.end(), entry_less);
    size_t used = 0;
    for (size_t i = 0; i < result.entry.size();) {
        size_t j = i + 1;
        unsigned value = result.entry[i].value;
        while (j < result.entry.size() && result.entry[j].row == result.entry[i].row
               && result.entry[j].column == result.entry[i].column) {
            value = (value + result.entry[j].value) % prime;
            ++j;
        }
        if (value) result.entry[used++] = {result.entry[i].row, result.entry[i].column,
                                         static_cast<uint16_t>(value)};
        i = j;
    }
    result.entry.resize(used); // Capacity remains at the bounded raw-record count.
    result.offset.assign(rows + 1, 0);
    for (const Entry& e : result.entry) ++result.offset[size_t(e.row) + 1];
    for (size_t i = 1; i <= rows; ++i) {
        result.maximum_degree = std::max(result.maximum_degree, result.offset[i]);
        result.offset[i] += result.offset[i - 1];
    }
    checked_peak();
    return result;
}

void verify_symmetry(const Sparse& matrix, bool alternating) {
    size_t checked = 0;
    for (const Entry& e : matrix.entry) {
        if (alternating && e.row == e.column)
            throw std::runtime_error("D symmetry precondition failed: nonzero alternating diagonal");
        const Entry key{e.column, e.row, 0};
        const auto opposite = std::lower_bound(matrix.entry.begin(), matrix.entry.end(), key, entry_less);
        const unsigned required = alternating ? prime - e.value : e.value;
        if (opposite == matrix.entry.end() || opposite->row != key.row
            || opposite->column != key.column || opposite->value != required)
            throw std::runtime_error("D symmetry precondition failed after duplicate aggregation at "
                                     + std::to_string(e.row) + "," + std::to_string(e.column));
        if (++checked % 65536 == 0) checked_peak();
    }
}

struct Mismatch {
    uint32_t row, column, physical_row, physical_column;
    uint16_t value, original, product;
};
class Residual {
    FreshOutput file;
    Digest digest;
    std::vector<unsigned char> buffer;
public:
    uint64_t count = 0, checked = 0;
    std::vector<Mismatch> first;
    explicit Residual(const std::string& path) : file(path) {
        buffer.reserve(10 * 65536);
        first.reserve(sample_limit);
    }
    void flush() {
        file.write(buffer.data(), buffer.size());
        digest.update(buffer.data(), buffer.size());
        buffer.clear();
    }
    void compare(uint32_t row, uint32_t column, uint32_t physical_row,
                 uint32_t physical_column, uint16_t product, uint16_t original) {
        ++checked;
        const uint16_t value = residue(int64_t(product) - original);
        if (!value) return;
        ++count;
        if (first.size() < sample_limit)
            first.push_back({row, column, physical_row, physical_column, value, original, product});
        const size_t old = buffer.size();
        buffer.resize(old + 10);
        put32(buffer.data() + old, row);
        put32(buffer.data() + old + 4, column);
        buffer[old + 8] = static_cast<unsigned char>(value);
        buffer[old + 9] = static_cast<unsigned char>(value >> 8);
        if (buffer.size() == 10 * 65536) flush();
    }
    std::string finish() { flush(); return digest.finish(); }
    void publish() { file.publish(); }
};

void run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian binary32 storage required");
    const auto start = Clock::now();
    const bool schur_stage = a.stage == "schur";
    const size_t m = a.rows, n = a.cols, h = n - m;
    const size_t tile = std::min(a.tile, h), panel = std::min(a.panel, h);
    const size_t sparse_rows = schur_stage ? n : m;
    const Input& sparse_input = schur_stage ? a.d : a.b;
    const uint64_t sparse_bytes = std::filesystem::file_size(sparse_input.path);
    if (sparse_bytes % 10) throw std::runtime_error("sparse byte length is not a multiple of 10");
    const uint64_t records = sparse_bytes / 10;
    if (records > std::numeric_limits<size_t>::max())
        throw std::runtime_error("sparse record count overflows size_t");
    const uint64_t x_bytes = bytes_for(m, h, sizeof(float));
    const uint64_t s_bytes = schur_stage ? bytes_for(h, h, sizeof(float)) : 0;
    const uint64_t n_tile_bytes = bytes_for(m, tile, sizeof(uint16_t));
    const uint64_t w_bytes = bytes_for(sparse_rows, tile, sizeof(int64_t));
    const uint64_t wp_bytes = schur_stage ? bytes_for(m, tile, sizeof(double)) : 0;
    const uint64_t xp_bytes = schur_stage ? bytes_for(panel, m, sizeof(double)) : 0;
    const uint64_t c_bytes = schur_stage ? bytes_for(panel, tile, sizeof(double)) : 0;
    const uint64_t entry_bytes = bytes_for(static_cast<size_t>(records), 1, sizeof(Entry));
    const uint64_t offset_bytes = bytes_for(sparse_rows + 1, 1, sizeof(uint64_t));
    bytes_for(n, 1, sizeof(uint32_t));
    const uint64_t index_allowance = 64 * (uint64_t(m) + n) + (uint64_t(8) << 20);
    const uint64_t planned_base = x_bytes + s_bytes + n_tile_bytes + w_bytes + wp_bytes
        + xp_bytes + c_bytes + entry_bytes + offset_bytes + index_allowance;
    if (planned_base + workspace_reserve >= resident_limit)
        throw std::runtime_error("planned peak including 1 GiB workspace reaches 8 GiB");
    const uint64_t dot_bound = uint64_t(m) * 250 * 250;
    if (dot_bound >= exact_double_limit)
        throw std::runtime_error("binary64 dot-product bound is not below 2^53");
    checked_peak();
    const Order order = read_order(a.order, n);
    Mapping X(a.x.path, static_cast<size_t>(x_bytes));
    X.verify_hash(a.x.hash);
    const Encoding x_encoding = validate_encoding(X, m, h, "X");
    std::unique_ptr<Mapping> S;
    Encoding s_encoding;
    if (schur_stage) {
        S = std::make_unique<Mapping>(a.schur.path, static_cast<size_t>(s_bytes));
        S->verify_hash(a.schur.hash);
        s_encoding = validate_encoding(*S, h, h, "S");
    }
    const Sparse sparse = read_sparse(sparse_input, sparse_rows, n, order, schur_stage, records);
    if (schur_stage) verify_symmetry(sparse, a.symmetry == "alternating");
    if (sparse.maximum_degree > uint64_t(INT64_MAX) / (250 * 250))
        throw std::runtime_error("sparse signed-int64 accumulator bound overflow");
    const uint64_t sparse_bound = sparse.maximum_degree * 250 * 250;
    const auto prepared = Clock::now();
    std::vector<uint16_t> Ntile(m * tile);
    std::vector<int64_t> W(sparse_rows * tile);
    std::vector<double> WP(schur_stage ? m * tile : 0);
    std::vector<double> XP(schur_stage ? panel * m : 0);
    std::vector<double> C(schur_stage ? panel * tile : 0);
    Residual residual(a.residual);
    uint64_t calls = 0, maximum_product = 0, maximum_sparse_absolute = 0;
    for (size_t column_begin = 0; column_begin < h; column_begin += tile) {
        const size_t width = std::min(tile, h - column_begin);
        for (size_t k = 0; k < m; ++k) {
            for (size_t j = 0; j < width; ++j) {
                const uint16_t x = canonical_lift(X.at(k * h + column_begin + j));
                Ntile[k * width + j] = schur_stage && x ? prime - x : x;
            }
            if ((k + 1) % 256 == 0) checked_peak();
        }
        std::fill_n(W.data(), sparse_rows * width, int64_t(0));
        for (size_t row = 0; row < sparse_rows; ++row) {
            int64_t* target = W.data() + row * width;
            for (uint64_t p = sparse.offset[row]; p < sparse.offset[row + 1]; ++p) {
                const Entry& e = sparse.entry[static_cast<size_t>(p)];
                if (e.column < m) {
                    const uint16_t* source = Ntile.data() + size_t(e.column) * width;
                    const int64_t coefficient = e.value;
                    for (size_t j = 0; j < width; ++j)
                        target[j] += coefficient * source[j];
                } else {
                    const size_t free_column = e.column - m;
                    if (free_column >= column_begin && free_column - column_begin < width)
                        target[free_column - column_begin] += schur_stage
                            ? int64_t(e.value) : -int64_t(e.value);
                }
            }
            for (size_t j = 0; j < width; ++j) {
                const int64_t value = target[j];
                const uint64_t absolute = static_cast<uint64_t>(value < 0 ? -value : value);
                if (absolute > sparse_bound)
                    throw std::runtime_error("sparse product violated the signed-int64 bound");
                maximum_sparse_absolute = std::max(maximum_sparse_absolute, absolute);
                target[j] = residue(value);
            }
            if ((row + 1) % 256 == 0) checked_peak();
        }
        if (!schur_stage) {
            // W already contains B_P X - B_R. Recover B_R for diagnostic samples.
            for (size_t row = 0; row < m; ++row) {
                for (size_t j = 0; j < width; ++j) {
                    const uint16_t difference = static_cast<uint16_t>(W[row * width + j]);
                    uint16_t original = 0;
                    if (difference && residual.first.size() < sample_limit) {
                        const Entry key{static_cast<uint32_t>(row),
                                        static_cast<uint32_t>(m + column_begin + j), 0};
                        const auto it = std::lower_bound(sparse.entry.begin(), sparse.entry.end(),
                                                         key, entry_less);
                        if (it != sparse.entry.end() && it->row == key.row
                            && it->column == key.column) original = it->value;
                    }
                    const uint16_t product = residue(int64_t(difference) + original);
                    residual.compare(static_cast<uint32_t>(row),
                                     static_cast<uint32_t>(column_begin + j),
                                     static_cast<uint32_t>(row), order.index[m + column_begin + j],
                                     product, original);
                }
                if ((row + 1) % 256 == 0) checked_peak();
            }
            continue;
        }
        // W=D*N_J has been reduced to canonical residues before the DGEMM.
        for (size_t k = 0; k < m; ++k)
            for (size_t j = 0; j < width; ++j)
                WP[k * width + j] = static_cast<double>(W[k * width + j]);
        for (size_t row_begin = 0; row_begin < h; row_begin += panel) {
            const size_t height = std::min(panel, h - row_begin);
            for (size_t i = 0; i < height; ++i)
                for (size_t k = 0; k < m; ++k)
                    XP[i * m + k] = canonical_lift(X.at(k * h + row_begin + i));
            cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                        static_cast<int>(height), static_cast<int>(width), static_cast<int>(m),
                        1.0, XP.data(), static_cast<int>(m), WP.data(), static_cast<int>(width),
                        0.0, C.data(), static_cast<int>(width));
            ++calls;
            checked_peak();
            for (size_t i = 0; i < height; ++i) {
                const size_t row = row_begin + i;
                for (size_t j = 0; j < width; ++j) {
                    const double value = C[i * width + j];
                    if (!std::isfinite(value) || value != std::trunc(value)
                        || value < 0 || value > static_cast<double>(dot_bound))
                        throw std::runtime_error("DGEMM product violated the exact-integer bound");
                    const uint64_t integer = static_cast<uint64_t>(value);
                    maximum_product = std::max(maximum_product, integer);
                    const uint16_t product = residue(W[(m + row) * width + j]
                                                     - int64_t(integer % prime));
                    residual.compare(static_cast<uint32_t>(row),
                                     static_cast<uint32_t>(column_begin + j), order.index[m + row],
                                     order.index[m + column_begin + j], product,
                                     canonical_lift(S->at(row * h + column_begin + j)));
                }
            }
        }
    }
    const uint64_t expected_entries = uint64_t(schur_stage ? h : m) * h;
    if (residual.checked != expected_entries)
        throw std::runtime_error("incomplete all-entry comparison");
    const std::string residual_hash = residual.finish();
    // Recheck the actual mapped bytes and every named file after computation.
    X.verify_hash(a.x.hash);
    verify_file_hash(a.x, x_bytes);
    if (schur_stage) {
        S->verify_hash(a.schur.hash);
        verify_file_hash(a.schur, s_bytes);
    }
    verify_file_hash(a.order, 4 * uint64_t(n));
    verify_file_hash(sparse_input, sparse_bytes);
    checked_peak();
    const bool verified = residual.count == 0;
    residual.publish();
    const auto completed = Clock::now();
    std::ostringstream out;
    out << std::setprecision(17)
        << "{\"status\":" << quote("exact_star_" + a.stage
                                  + (verified ? "_identity_verified" : "_identity_failed"))
        << ",\"stage\":" << quote(a.stage) << ",\"prime\":251,\"rows\":" << m
        << ",\"cols\":" << n << ",\"free_size\":" << h
        << ",\"identity_verified\":" << (verified ? "true" : "false")
        << ",\"x_identity_verified\":" << (schur_stage ? "null" : (verified ? "true" : "false"))
        << ",\"schur_provenance_verified\":" << (schur_stage ? (verified ? "true" : "false") : "null")
        << ",\"all_entries_checked\":true,\"checked_entries\":" << residual.checked
        << ",\"entries_checked\":" << residual.checked
        << ",\"nonzero_residual_count\":" << residual.count
        << ",\"rank_certified\":false,\"rank_recomputed\":false,\"randomized\":false"
        << ",\"kernel_completeness_requires_separate_full_row_rank_certificate\":true"
        << ",\"schur_as_kernel_restriction_requires_separate_x_identity_certificate\":"
        << (schur_stage ? "true" : "false")
        << ",\"identity\":" << quote(schur_stage ? "S=N^T*D*N modulo 251; N[column_order,:]=[-X;I]"
                                               : "B[:,column_order[:M]]*X=B[:,column_order[M:]] modulo 251")
        << ",\"residual_sign\":" << quote(schur_stage ? "computed N^T*D*N minus saved S"
                                                     : "B_P*X minus B_R")
        << ",\"column_order_convention\":\"mathematical gather order; first M pivot columns, then free columns\""
        << ",\"permutation_bijective\":true,\"symmetry\":"
        << (schur_stage ? quote(a.symmetry) : "null")
        << ",\"d_symmetry_verified\":" << (schur_stage ? "true" : "null")
        << ",\"d_closure_verified\":" << (schur_stage ? "true" : "null")
        << ",\"schur_symmetry_follows_from_full_identity\":"
        << (schur_stage ? (verified ? "true" : "false") : "null")
        << ",\"sparse_input_canonical_verified\":true,\"duplicate_triplet_rule\":\"addition modulo 251\""
        << ",\"input_record_count\":" << sparse.records
        << ",\"aggregated_nonzero_count\":" << sparse.entry.size()
        << ",\"maximum_sparse_row_degree\":" << sparse.maximum_degree
        << ",\"sparse_signed_int64_absolute_bound\":" << sparse_bound
        << ",\"maximum_observed_sparse_absolute_sum\":" << maximum_sparse_absolute
        << ",\"canonical_operand_interval\":[0,250],\"exact_integer_dot_bound\":" << dot_bound
        << ",\"exact_integer_limit\":" << exact_double_limit
        << ",\"maximum_observed_integer_product\":" << maximum_product
        << ",\"arithmetic\":" << quote(schur_stage
            ? "signed-int64 sparse D*N, modulo 251, then direct nonnegative binary64 cblas_dgemm for X^T*W_P"
            : "signed-int64 sparse B_P*X-B_R, then integer modulo 251")
        << ",\"fflas_used\":false,\"ffpack_used\":false,\"dgemm_calls\":" << calls
        << ",\"all_input_hashes_verified\":true"
        << ",\"all_expected_sha256_verified_before_and_after\":true"
        << ",\"x_input\":" << quote(a.x.path) << ",\"x_sha256\":" << quote(a.x.hash)
        << ",\"column_order_path\":" << quote(a.order.path)
        << ",\"column_order_sha256\":" << quote(a.order.hash);
    if (schur_stage)
        out << ",\"d_input_path\":" << quote(a.d.path) << ",\"d_sha256\":" << quote(a.d.hash)
            << ",\"schur_input\":" << quote(a.schur.path)
            << ",\"schur_sha256\":" << quote(a.schur.hash);
    else
        out << ",\"input_path\":" << quote(a.b.path) << ",\"input_sha256\":" << quote(a.b.hash);
    auto input_json = [&](const char* name, const Input& in, uint64_t bytes) {
        out << ',' << quote(name) << ":{\"path\":" << quote(in.path) << ",\"sha256\":" << quote(in.hash)
            << ",\"byte_count\":" << bytes << '}';
    };
    input_json(schur_stage ? "d_artifact" : "b_artifact", sparse_input, sparse_bytes);
    input_json("column_order_artifact", a.order, 4 * uint64_t(n));
    input_json("x_artifact", a.x, x_bytes);
    if (schur_stage) input_json("schur_artifact", a.schur, s_bytes);
    auto encoding_json = [&](const char* name, const Encoding& e) {
        out << ',' << quote(name) << ":{\"format\":\"float32-le-row-major\""
            << ",\"finite_integral_verified\":true,\"absolute_integer_lift_limit\":" << exact_double_limit
            << ",\"observed_minimum\":" << e.minimum << ",\"observed_maximum\":" << e.maximum
            << ",\"noncanonical_count\":" << e.noncanonical << ",\"entries_checked\":" << e.checked
            << ",\"normalization\":\"exact int64 cast, signed integer modulo 251 to [0,250]\"}";
    };
    encoding_json("x_encoding", x_encoding);
    if (schur_stage) encoding_json("schur_encoding", s_encoding);
    out << ",\"residual\":{\"path\":" << quote(a.residual) << ",\"sha256\":" << quote(residual_hash)
        << ",\"records\":" << residual.count << ",\"byte_count\":" << 10 * residual.count
        << ",\"rows\":" << (schur_stage ? h : m) << ",\"cols\":" << h
        << ",\"format\":\"triplet-u32-u32-u16-le\",\"coordinate_order\":"
        << quote(schur_stage ? "saved S row and column positions, both in the supplied free-column order"
                            : "original physical B row and supplied free-column position")
        << ",\"stream_order\":\"free column tile, row panel or row, local column\"}"
        << ",\"first_nonzero\":";
    auto mismatch_json = [&](const Mismatch& e) {
        out << "{\"row\":" << e.row << ",\"column\":" << e.column
            << ",\"physical_row\":" << e.physical_row << ",\"physical_column\":" << e.physical_column
            << ",\"value\":" << e.value << ",\"original_matrix_value\":" << e.original
            << ",\"product_mod_prime\":" << e.product << '}';
    };
    if (residual.first.empty()) out << "null";
    else mismatch_json(residual.first.front());
    out << ",\"first_mismatch\":[";
    for (size_t i = 0; i < residual.first.size(); ++i) {
        if (i) out << ',';
        mismatch_json(residual.first[i]);
    }
    out << "],\"row_panel\":" << panel << ",\"column_tile\":" << tile
        << ",\"full_N_allocated\":false,\"full_double_X_allocated\":false,\"full_W_allocated\":false"
        << ",\"x_mapped_bytes\":" << x_bytes << ",\"schur_mapped_bytes\":" << s_bytes
        << ",\"n_pivot_tile_bytes\":" << n_tile_bytes << ",\"w_tile_bytes\":" << w_bytes
        << ",\"w_pivot_double_tile_bytes\":" << wp_bytes << ",\"x_transpose_panel_bytes\":" << xp_bytes
        << ",\"product_panel_bytes\":" << c_bytes << ",\"sparse_entry_capacity_bytes\":" << entry_bytes
        << ",\"sparse_offset_bytes\":" << offset_bytes << ",\"index_allowance_bytes\":" << index_allowance
        << ",\"planned_base_array_bytes\":" << planned_base
        << ",\"workspace_reserve_bytes\":" << workspace_reserve
        << ",\"planned_peak_with_workspace_reserve_bytes\":" << planned_base + workspace_reserve
        << ",\"single_array_byte_cap\":" << array_limit << ",\"resident_byte_cap\":" << resident_limit
        << ",\"prepare_seconds\":" << std::chrono::duration<double>(prepared - start).count()
        << ",\"full_residual_seconds\":" << std::chrono::duration<double>(completed - prepared).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(completed - start).count()
        << ",\"peak_resident_bytes\":" << checked_peak()
        << ",\"actual_peak_below_cap\":true,\"numeric_time_limit_enforcement\":\"parent launcher\"}\n";
    const std::string document = out.str();
    FreshOutput certificate(a.output);
    certificate.write(document.data(), document.size());
    checked_peak();
    certificate.publish();
    std::cerr << "exact star " << a.stage << " identity " << (verified ? "verified" : "failed")
              << ": checked " << residual.checked << ", residual nonzero " << residual.count << '\n';
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0; // Completed nonzero residuals are reported by JSON, not by exit status.
    } catch (const std::exception& error) {
        std::cerr << "nonic-star-provenance-engine: " << error.what() << '\n';
        return 2;
    }
}
