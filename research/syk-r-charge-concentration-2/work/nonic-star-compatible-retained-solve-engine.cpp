// Candidate inverse action for A=[[0,B],[-B^T,F]] from retained factors.
// This translation unit performs arithmetic and never computes a rank or factorization.
// All orders are mathematical gather orders, not a sequence of pivot swaps.
// The independent integer full-wall residual oracle must accept A*V=RHS.
#include <givaro/modular-balanced.h>
#include <fflas-ffpack/fflas/fflas.h>
#include <CommonCrypto/CommonDigest.h>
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
#include <map>
#include <memory>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Clock = std::chrono::steady_clock;
using Field = Givaro::ModularBalanced<float>;
constexpr unsigned prime = 251;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(2) << 30;
constexpr unsigned sparse_reduction_interval = 1073;
static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "IEEE754 binary32 is required");

struct Digest {
    CC_SHA256_CTX state;
    Digest() { CC_SHA256_Init(&state); }
    void update(const void* data, size_t bytes) {
        const auto* cursor = static_cast<const unsigned char*>(data);
        while (bytes) {
            const size_t part = std::min(bytes, size_t(UINT32_MAX));
            CC_SHA256_Update(&state, cursor, static_cast<CC_LONG>(part));
            cursor += part;
            bytes -= part;
        }
    }
    std::string finish() {
        unsigned char value[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(value, &state);
        std::ostringstream out;
        for (unsigned char byte : value)
            out << std::hex << std::setw(2) << std::setfill('0') << unsigned(byte);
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

std::string checked_hash(std::string value) {
    if (value.size() != 64) throw std::runtime_error("every input requires a SHA256 digest");
    for (char& c : value) {
        if (c >= 'A' && c <= 'F') c += 'a' - 'A';
        if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f')))
            throw std::runtime_error("invalid SHA256 character");
    }
    return value;
}

uint64_t bytes_for(size_t rows, size_t columns, size_t width = sizeof(float)) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / width)
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * width;
    if (bytes > array_limit) throw std::runtime_error("one array exceeds 3 GiB");
    return bytes;
}

uint64_t checked_peak() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF, &usage)) throw std::runtime_error("getrusage failed");
    const uint64_t bytes = static_cast<uint64_t>(usage.ru_maxrss); // macOS: bytes.
    if (bytes >= resident_limit) throw std::runtime_error("actual peak resident memory reaches 8 GiB");
    return bytes;
}

uint32_t u32(const unsigned char* b) {
    return uint32_t(b[0]) | (uint32_t(b[1]) << 8)
        | (uint32_t(b[2]) << 16) | (uint32_t(b[3]) << 24);
}
unsigned u16(const unsigned char* b) { return unsigned(b[0]) | (unsigned(b[1]) << 8); }

struct Input { std::string path, hash; };
struct Argument {
    size_t pivot = 0, free = 0, schur_rank = 0, width = 0;
    bool have_rank = false, have_prime = false;
    Input b_factor, b_rows, b_columns, x, f, schur, s_rows, s_columns;
    Input minor_factor, minor_rows, minor_columns, rhs;
    std::string solution_output, z_output, projected_output, form_output, output;
};

Argument parse(int argc, char** argv) {
    Argument a;
    const std::map<std::string, Input*> input_option = {
        {"--b-factor", &a.b_factor}, {"--b-row-order", &a.b_rows},
        {"--b-column-order", &a.b_columns}, {"--x", &a.x}, {"--f", &a.f},
        {"--schur", &a.schur}, {"--schur-pivot-rows", &a.s_rows},
        {"--schur-pivot-columns", &a.s_columns},
        {"--schur-minor-factor", &a.minor_factor},
        {"--schur-minor-row-order", &a.minor_rows},
        {"--schur-minor-column-order", &a.minor_columns}, {"--rhs", &a.rhs}
    };
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--pivot-size R --free-size H --schur-rank S --rhs-width K --prime 251\n"
                << "Every input below requires its corresponding --NAME-sha256 HASH:\n"
                << "--b-factor RAW --b-row-order U32 --b-column-order U32\n"
                << "--x RAW --f TRIPLET --schur RAW\n"
                << "--schur-pivot-rows U32 --schur-pivot-columns U32\n"
                << "--schur-minor-factor RAW --schur-minor-row-order U32\n"
                << "--schur-minor-column-order U32 --rhs RAW\n"
                << "--solution-output NEWRAW --output NEWJSON\n"
                << "[--z-output NEWRAW] [--projected-rhs-output NEWRAW] [--form-output NEWRAW]\n"
                << "RAW: float32-le-row-major; U32: uint32-le; TRIPLET: triplet-u32-u32-u16.\n"
                << "Retained factors and all local orders are mandatory, including S=0.\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        auto found = input_option.find(key);
        if (found != input_option.end()) { found->second->path = value; continue; }
        const std::string suffix = "-sha256";
        if (key.size() > suffix.size()
            && key.compare(key.size() - suffix.size(), suffix.size(), suffix) == 0) {
            found = input_option.find(key.substr(0, key.size() - suffix.size()));
            if (found == input_option.end()) throw std::runtime_error("unknown option: " + key);
            found->second->hash = checked_hash(value);
            continue;
        }
        if (key == "--pivot-size") a.pivot = number(value);
        else if (key == "--free-size") a.free = number(value);
        else if (key == "--schur-rank") { a.schur_rank = number(value); a.have_rank = true; }
        else if (key == "--rhs-width") a.width = number(value);
        else if (key == "--prime") {
            if (number(value) != prime) throw std::runtime_error("only prime 251 is supported");
            a.have_prime = true;
        }
        else if (key == "--solution-output") a.solution_output = value;
        else if (key == "--z-output") a.z_output = value;
        else if (key == "--projected-rhs-output") a.projected_output = value;
        else if (key == "--form-output") a.form_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.pivot || !a.free || !a.width || !a.have_rank || !a.have_prime
        || a.schur_rank > a.free || a.width > UINT32_MAX || a.pivot > UINT32_MAX
        || a.free > UINT32_MAX - a.pivot
        || a.pivot > UINT32_MAX - (a.pivot + a.free))
        throw std::runtime_error("require positive R,H,K; 0<=S<=H; explicit prime; uint32 dimensions");
    std::set<std::string> paths;
    for (const auto& entry : input_option) {
        const Input& in = *entry.second;
        if (in.path.empty() || in.hash.empty())
            throw std::runtime_error("required input path or SHA256 missing: " + entry.first);
        paths.insert(std::filesystem::weakly_canonical(std::filesystem::absolute(in.path)).string());
    }
    if (a.solution_output.empty() || a.output.empty())
        throw std::runtime_error("solution-output and output are required");
    for (const auto& path : {a.solution_output, a.z_output, a.projected_output,
                             a.form_output, a.output}) {
        if (path.empty()) continue;
        struct stat info{};
        if (::lstat(path.c_str(), &info) == 0 || errno != ENOENT)
            throw std::runtime_error("output exists or cannot be checked: " + path);
        const auto full = std::filesystem::weakly_canonical(std::filesystem::absolute(path)).string();
        if (!paths.insert(full).second)
            throw std::runtime_error("output must differ from all other input and output paths");
    }
    return a;
}

struct BufferDelete { void operator()(float* data) const { FFLAS::fflas_delete(data); } };
using Buffer = std::unique_ptr<float, BufferDelete>;
Buffer allocate(const Field& field, size_t rows, size_t columns) {
    bytes_for(rows, columns);
    Buffer data(FFLAS::fflas_new(field, std::max(size_t(1), rows * columns)));
    if (!data) throw std::bad_alloc();
    checked_peak();
    return data;
}

void validate(const float* data, size_t count, const std::string& label,
              bool canonical_allowed = false) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > (canonical_allowed ? 250 : 125))
            throw std::runtime_error(label + " contains an invalid field element at "
                                     + std::to_string(i));
}
void reduce_and_validate(const Field& field, float* data, size_t rows, size_t columns,
                         const std::string& label) {
    if (rows && columns) FFLAS::freduce(field, rows, columns, data, columns);
    validate(data, rows * columns, label);
    checked_peak();
}

void read_matrix(const Input& input, size_t rows, size_t columns, float* data,
                 bool canonical_allowed = false) {
    const size_t bytes = bytes_for(rows, columns);
    std::ifstream in(input.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open input: " + input.path);
    Digest hash;
    auto* cursor = reinterpret_cast<unsigned char*>(data);
    for (size_t offset = 0; offset < bytes;) {
        const size_t part = std::min(bytes - offset, size_t(8) << 20);
        if (!in.read(reinterpret_cast<char*>(cursor + offset), part))
            throw std::runtime_error("short matrix input: " + input.path);
        hash.update(cursor + offset, part);
        offset += part;
    }
    if (in.peek() != std::char_traits<char>::eof() || !in.eof()
        || hash.finish() != input.hash)
        throw std::runtime_error("matrix length, read, or SHA256 failure: " + input.path);
    validate(data, rows * columns, input.path, canonical_allowed);
    if (canonical_allowed)
        for (size_t i = 0; i < rows * columns; ++i)
            if (data[i] > 125) data[i] -= 251;
    checked_peak();
}

void read_b(const Argument& a, float* data) {
    const size_t r = a.pivot, n = r + a.free;
    // The full rectangular retained file is hashed; only its leading square is owned.
    bytes_for(1, n);
    std::vector<float> row(n);
    std::ifstream in(a.b_factor.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open B factor");
    Digest hash;
    for (size_t i = 0; i < r; ++i) {
        if (!in.read(reinterpret_cast<char*>(row.data()), n * sizeof(float)))
            throw std::runtime_error("short rectangular B factor");
        hash.update(row.data(), n * sizeof(float));
        validate(row.data(), n, "rectangular B factor");
        std::copy_n(row.data(), r, data + i * r);
        if (!data[i * r + i]) throw std::runtime_error("zero pivot in retained B factor");
    }
    if (in.peek() != std::char_traits<char>::eof() || !in.eof()
        || hash.finish() != a.b_factor.hash)
        throw std::runtime_error("B factor length, read, or SHA256 failure");
    checked_peak();
}

struct Order { std::vector<uint32_t> index; };
Order read_order(const Input& input, size_t count, size_t bound) {
    bytes_for(1, count, sizeof(uint32_t));
    bytes_for(1, bound, sizeof(unsigned char));
    std::ifstream in(input.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open order: " + input.path);
    std::vector<unsigned char> seen(bound, 0);
    Order result;
    result.index.resize(count);
    Digest hash;
    unsigned char raw[4];
    for (size_t i = 0; i < count; ++i) {
        if (!in.read(reinterpret_cast<char*>(raw), sizeof(raw)))
            throw std::runtime_error("short order input: " + input.path);
        hash.update(raw, sizeof(raw));
        const uint32_t value = u32(raw);
        if (value >= bound || seen[value])
            throw std::runtime_error("invalid or duplicate order entry: " + input.path);
        seen[value] = 1;
        result.index[i] = value;
    }
    if (in.peek() != std::char_traits<char>::eof() || !in.eof()
        || hash.finish() != input.hash)
        throw std::runtime_error("order length, read, or SHA256 failure: " + input.path);
    return result;
}

// Exact binary32 accumulation: 125+1073*125^2 < 2^24.
void reduce_sparse_row(float* row, size_t width) {
    for (size_t j = 0; j < width; ++j) {
        int value = static_cast<int>(row[j]) % int(prime);
        if (value > 125) value -= prime;
        if (value < -125) value += prime;
        row[j] = static_cast<float>(value);
    }
}
struct SparseInfo { uint64_t records = 0, contributions = 0, reductions = 0; };
SparseInfo apply_f(const Argument& a, const std::vector<uint32_t>& inverse,
                   const float* input, size_t input_rows, float* output) {
    const size_t n = a.pivot + a.free, k = a.width;
    std::fill_n(output, n * k, 0.0f);
    std::vector<unsigned> pending(n, 0);
    std::vector<unsigned char> buffer(10 * 65536);
    std::ifstream in(a.f.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse F");
    Digest hash;
    SparseInfo result;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        hash.update(buffer.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial sparse F record");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const uint32_t row = u32(buffer.data() + offset);
            const uint32_t col = u32(buffer.data() + offset + 4);
            const unsigned value = u16(buffer.data() + offset + 8);
            if (row >= n || col >= n || value >= prime)
                throw std::runtime_error("invalid sparse F record");
            ++result.records;
            const size_t outrow = inverse[row], inrow = inverse[col];
            if (!value || inrow >= input_rows) continue;
            ++result.contributions;
            const float c = static_cast<float>(value > 125 ? int(value) - 251 : int(value));
            float* target = output + outrow * k;
            const float* source = input + inrow * k;
            for (size_t j = 0; j < k; ++j) target[j] += c * source[j];
            if (++pending[outrow] == sparse_reduction_interval) {
                reduce_sparse_row(target, k);
                pending[outrow] = 0;
                ++result.reductions;
            }
        }
    }
    if (!in.eof() || hash.finish() != a.f.hash)
        throw std::runtime_error("sparse F read or SHA256 failure");
    for (size_t i = 0; i < n; ++i) reduce_sparse_row(output + i * k, k);
    validate(output, n * k, "sparse F product");
    checked_peak();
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
        if (descriptor < 0) throw std::runtime_error("cannot create exclusive temporary: " + temporary);
    }
    FreshOutput(const FreshOutput&) = delete;
    FreshOutput& operator=(const FreshOutput&) = delete;
    ~FreshOutput() {
        if (descriptor >= 0) ::close(descriptor);
        if (!published) ::unlink(temporary.c_str());
    }
    void write(const void* raw, size_t bytes) {
        const auto* cursor = static_cast<const unsigned char*>(raw);
        while (bytes) {
            const size_t part = std::min(bytes, size_t(8) << 20);
            const ssize_t count = ::write(descriptor, cursor, part);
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
            throw std::runtime_error("cannot publish without overwriting: " + destination);
        published = true;
        ::unlink(temporary.c_str());
    }
};

std::string save_matrix(const std::string& path, const float* data,
                        size_t rows, size_t columns) {
    const size_t bytes = bytes_for(rows, columns);
    validate(data, rows * columns, "candidate output");
    Digest hash;
    hash.update(data, bytes);
    const std::string result = hash.finish();
    FreshOutput out(path);
    out.write(data, bytes);
    out.publish();
    return result;
}

void raw_json(std::ostream& out, const std::string& path, const std::string& hash,
              size_t rows, size_t columns) {
    out << "{\"path\":" << quote(path) << ",\"sha256\":" << quote(hash)
        << ",\"rows\":" << rows << ",\"cols\":" << columns
        << ",\"byte_count\":" << uint64_t(rows) * columns * sizeof(float)
        << ",\"format\":\"float32-le-row-major\"}";
}
void order_json(std::ostream& out, const Input& input, size_t count, size_t bound,
                const std::string& meaning) {
    out << "{\"path\":" << quote(input.path) << ",\"sha256\":" << quote(input.hash)
        << ",\"count\":" << count << ",\"bound\":" << bound
        << ",\"byte_count\":" << 4 * uint64_t(count)
        << ",\"format\":\"uint32-le\",\"injective\":true,\"meaning\":" << quote(meaning) << '}';
}
void sparse_json(std::ostream& out, const SparseInfo& info) {
    out << "{\"records\":" << info.records << ",\"contributions\":" << info.contributions
        << ",\"periodic_row_reductions\":" << info.reductions << '}';
}
double seconds(Clock::time_point start, Clock::time_point end) {
    return std::chrono::duration<double>(end - start).count();
}

void run(const Argument& a) {
    const uint32_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian host is required");
    const size_t r = a.pivot, h = a.free, s = a.schur_rank, k = a.width;
    const size_t n = r + h, wall = r + n;
    // Deliberately count every owned dense array, including arrays whose lifetimes
    // do not overlap. Reserve an additional 2 GiB for the arithmetic backend.
    const uint64_t b_bytes = bytes_for(r, r), x_bytes = bytes_for(r, h);
    const uint64_t schur_bytes = bytes_for(h, h), minor_bytes = bytes_for(s, s);
    const uint64_t rhs_bytes = bytes_for(wall, k), q_bytes = bytes_for(r, k);
    const uint64_t projected_bytes = bytes_for(h, k), fy_bytes = bytes_for(n, k);
    const uint64_t solve_bytes = bytes_for(s, k);
    const uint64_t form_bytes = a.form_output.empty() ? 0 : bytes_for(k, k);
    const uint64_t dense_total = b_bytes + x_bytes + schur_bytes + minor_bytes
        + 2 * rhs_bytes + 2 * q_bytes + 3 * projected_bytes + 2 * fy_bytes
        + solve_bytes + form_bytes;
    const uint64_t index_allowance = 64 * uint64_t(n) + 64 * uint64_t(s)
        + 32 * uint64_t(k) + (uint64_t(4) << 20);
    const uint64_t planned_peak = dense_total + index_allowance + workspace_reserve;
    if (planned_peak >= resident_limit)
        throw std::runtime_error("planned arrays plus backend reserve reach 8 GiB");
    checked_peak();
    const auto start = Clock::now();
    const Field field(prime);
    const auto b_rows = read_order(a.b_rows, r, r);
    const auto b_columns = read_order(a.b_columns, n, n);
    const auto s_rows = read_order(a.s_rows, s, h);
    const auto s_columns = read_order(a.s_columns, s, h);
    const auto local_rows = read_order(a.minor_rows, s, s);
    const auto local_columns = read_order(a.minor_columns, s, s);
    std::vector<uint32_t> inverse(n);
    for (size_t i = 0; i < n; ++i) inverse[b_columns.index[i]] = static_cast<uint32_t>(i);

    auto rhs = allocate(field, wall, k);
    auto B = allocate(field, r, r);
    auto X = allocate(field, r, h);
    auto S = allocate(field, h, h);
    auto M = allocate(field, s, s);
    read_matrix(a.rhs, wall, k, rhs.get(), true);
    read_b(a, B.get());
    read_matrix(a.x, r, h, X.get(), true);
    read_matrix(a.schur, h, h, S.get(), true);
    read_matrix(a.minor_factor, s, s, M.get());
    for (size_t i = 0; i < s; ++i)
        if (!M.get()[i * s + i]) throw std::runtime_error("zero pivot in retained Schur minor");
    const auto loaded = Clock::now();

    // B[b_rows,b_columns]=L[U11 U12]. q is in the leading b_columns order.
    auto q = allocate(field, r, k);
    for (size_t i = 0; i < r; ++i)
        std::copy_n(rhs.get() + b_rows.index[i] * k, k, q.get() + i * k);
    FFLAS::ftrsm(field, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                  FFLAS::FflasUnit, r, k, field.one, B.get(), r, q.get(), k);
    FFLAS::ftrsm(field, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                  FFLAS::FflasNonUnit, r, k, field.one, B.get(), r, q.get(), k);
    reduce_and_validate(field, q.get(), r, k, "B forward solve candidate");
    const auto q_ready = Clock::now();

    auto Fy = allocate(field, n, k);
    const auto initial_f_info = apply_f(a, inverse, q.get(), r, Fy.get());
    auto work = allocate(field, r, k);
    auto v = allocate(field, h, k);
    for (size_t i = 0; i < r; ++i)
        for (size_t j = 0; j < k; ++j)
            field.sub(work.get()[i * k + j],
                      rhs.get()[(r + b_columns.index[i]) * k + j], Fy.get()[i * k + j]);
    for (size_t i = 0; i < h; ++i)
        for (size_t j = 0; j < k; ++j)
            field.sub(v.get()[i * k + j],
                      rhs.get()[(r + b_columns.index[r + i]) * k + j],
                      Fy.get()[(r + i) * k + j]);
    // v=(g-F*y0)_Q-X^T*(g-F*y0)_P, in the source Schur coordinate system.
    FFLAS::fgemm(field, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  h, k, r, field.mOne, X.get(), h, work.get(), k,
                  field.one, v.get(), k);
    reduce_and_validate(field, v.get(), h, k, "projected RHS candidate");
    work.reset();
    const auto projected = Clock::now();

    auto solved = allocate(field, s, k);
    for (size_t i = 0; i < s; ++i)
        std::copy_n(v.get() + s_rows.index[local_rows.index[i]] * k,
                    k, solved.get() + i * k);
    if (s) {
        FFLAS::ftrsm(field, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                      FFLAS::FflasUnit, s, k, field.one, M.get(), s, solved.get(), k);
        FFLAS::ftrsm(field, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                      FFLAS::FflasNonUnit, s, k, field.one, M.get(), s, solved.get(), k);
        reduce_and_validate(field, solved.get(), s, k, "Schur minor solve candidate");
    }
    M.reset();
    auto z = allocate(field, h, k);
    std::fill_n(z.get(), h * k, field.zero);
    for (size_t i = 0; i < s; ++i)
        std::copy_n(solved.get() + i * k, k,
                    z.get() + s_columns.index[local_columns.index[i]] * k);
    solved.reset();
    const auto z_ready = Clock::now();
    {
        auto residual = allocate(field, h, k);
        std::copy_n(v.get(), h * k, residual.get());
        FFLAS::fgemm(field, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                      h, k, h, field.one, S.get(), h, z.get(), k,
                      field.mOne, residual.get(), k);
        reduce_and_validate(field, residual.get(), h, k, "internal Schur residual");
        for (size_t i = 0; i < h * k; ++i)
            if (residual.get()[i] != 0)
                throw std::runtime_error("internal S*z=v check failed at row "
                    + std::to_string(i / k) + ", column " + std::to_string(i % k));
    }
    S.reset();
    const auto compatible = Clock::now();

    auto y = allocate(field, n, k);
    std::copy_n(q.get(), r * k, y.get());
    std::copy_n(z.get(), h * k, y.get() + r * k);
    FFLAS::fgemm(field, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                  r, k, h, field.mOne, X.get(), h, z.get(), k,
                  field.one, y.get(), k);
    reduce_and_validate(field, y.get(), n, k, "physical U solution before scatter");
    X.reset();
    q.reset();
    const auto solution_f_info = apply_f(a, inverse, y.get(), n, Fy.get());
    for (size_t i = 0; i < r; ++i)
        for (size_t j = 0; j < k; ++j)
            field.subin(Fy.get()[i * k + j],
                        rhs.get()[(r + b_columns.index[i]) * k + j]);
    // t=(F*y-g)_P is already in b_columns[:r] order. In the transpose solve,
    // U11^T then L^T returns the solution in b_rows order.
    FFLAS::ftrsm(field, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasTrans,
                  FFLAS::FflasNonUnit, r, k, field.one, B.get(), r, Fy.get(), k);
    FFLAS::ftrsm(field, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasTrans,
                  FFLAS::FflasUnit, r, k, field.one, B.get(), r, Fy.get(), k);
    reduce_and_validate(field, Fy.get(), r, k, "B transpose solve candidate");
    B.reset();
    auto solution = allocate(field, wall, k);
    for (size_t i = 0; i < r; ++i)
        std::copy_n(Fy.get() + i * k, k, solution.get() + b_rows.index[i] * k);
    for (size_t i = 0; i < n; ++i)
        std::copy_n(y.get() + i * k, k, solution.get() + (r + b_columns.index[i]) * k);
    validate(solution.get(), wall * k, "physical full-wall solution candidate");
    Fy.reset();
    y.reset();
    const auto physical = Clock::now();

    Buffer form;
    if (!a.form_output.empty()) {
        form = allocate(field, k, k);
        FFLAS::fgemm(field, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                      k, k, wall, field.one, rhs.get(), k, solution.get(), k,
                      field.zero, form.get(), k);
        reduce_and_validate(field, form.get(), k, k, "RHS transpose times solution candidate");
    }
    rhs.reset();
    const auto form_ready = Clock::now();
    const auto solution_hash = save_matrix(a.solution_output, solution.get(), wall, k);
    std::string z_hash, projected_hash, form_hash;
    if (!a.z_output.empty()) z_hash = save_matrix(a.z_output, z.get(), h, k);
    if (!a.projected_output.empty()) projected_hash = save_matrix(a.projected_output, v.get(), h, k);
    if (!a.form_output.empty()) form_hash = save_matrix(a.form_output, form.get(), k, k);
    const uint64_t peak = checked_peak();
    const auto written = Clock::now();
    std::ostringstream out;
    out << std::setprecision(17)
        << "{\"status\":\"retained_compatible_solve_candidate_saved\",\"prime\":251"
        << ",\"rank_certified\":false,\"full_wall_residual_pending\":true"
        << ",\"full_wall_residual_verified\":false,\"factorization_call_count\":0"
        << ",\"retained_factor_identities_checked_here\":false"
        << ",\"retained_factor_certificates_required_externally\":true"
        << ",\"method\":\"retained triangular solves and matrix products; candidate only\""
        << ",\"pivot_size\":" << r << ",\"free_size\":" << h
        << ",\"schur_rank\":" << s << ",\"schur_rank_is_supplied\":true"
        << ",\"rhs_width\":" << k << ",\"wall_size\":" << wall
        << ",\"block_convention\":\"A=[[0,B],[-B^T,F]]; physical W rows then U rows\""
        << ",\"b_factor_identity\":\"B[b_row_order,b_column_order]=L*[U11 U12]\""
        << ",\"x_convention\":\"X=B_P^{-1}*B_Q in leading and trailing b_column_order\""
        << ",\"source_schur_identity\":\"S=N^T*F*N; N=[-X;I] in b_column_order\""
        << ",\"minor_factor_identity\":\"S[R[local_rows],C[local_columns]]=L_minor*U_minor\""
        << ",\"z_gather_scatter\":\"gather v[R[local_rows]], solve L then U, scatter z[C[local_columns]]\""
        << ",\"physical_solution\":\"y_P=q-X*z; y_Q=z; x=B_P^{-T}*(F*y-g)_P; scatter x by b_row_order and y by b_column_order\""
        << ",\"all_expected_input_sha256_verified\":true"
        << ",\"sparse_f_sha256_verified_twice\":true"
        << ",\"all_order_inputs_injective\":true,\"full_local_orders_bijective\":true"
        << ",\"internal_schur_compatibility_passed\":true"
        << ",\"internal_schur_check_is_independent\":false"
        << ",\"internal_schur_checked_entries\":" << uint64_t(h) * k
        << ",\"internal_schur_nonzero_residual_count\":0"
        << ",\"b_factor\":";
    raw_json(out, a.b_factor.path, a.b_factor.hash, r, n);
    out << ",\"b_row_order\":";
    order_json(out, a.b_rows, r, r, "factor row to physical W row");
    out << ",\"b_column_order\":";
    order_json(out, a.b_columns, n, n, "factor column to physical U row");
    out << ",\"x\":";
    raw_json(out, a.x.path, a.x.hash, r, h);
    out << ",\"f\":{\"path\":" << quote(a.f.path) << ",\"sha256\":" << quote(a.f.hash)
        << ",\"rows\":" << n << ",\"cols\":" << n
        << ",\"records\":" << initial_f_info.records
        << ",\"byte_count\":" << 10 * initial_f_info.records
        << ",\"format\":\"triplet-u32-u32-u16\",\"duplicate_rule\":\"addition_mod_prime\"}"
        << ",\"schur\":";
    raw_json(out, a.schur.path, a.schur.hash, h, h);
    out << ",\"schur_pivot_rows\":";
    order_json(out, a.s_rows, s, h, "ordered source Schur row selector R");
    out << ",\"schur_pivot_columns\":";
    order_json(out, a.s_columns, s, h, "ordered source Schur column selector C");
    out << ",\"schur_minor_factor\":";
    raw_json(out, a.minor_factor.path, a.minor_factor.hash, s, s);
    out << ",\"schur_minor_row_order\":";
    order_json(out, a.minor_rows, s, s, "factor row to local selected minor row");
    out << ",\"schur_minor_column_order\":";
    order_json(out, a.minor_columns, s, s, "factor column to local selected minor column");
    out << ",\"rhs\":";
    raw_json(out, a.rhs.path, a.rhs.hash, wall, k);
    out << ",\"solution\":";
    raw_json(out, a.solution_output, solution_hash, wall, k);
    out << ",\"solution_coordinate_order\":\"physical W then U; RHS column order preserved\"";
    if (!a.z_output.empty()) {
        out << ",\"z\":";
        raw_json(out, a.z_output, z_hash, h, k);
    }
    if (!a.projected_output.empty()) {
        out << ",\"projected_rhs\":";
        raw_json(out, a.projected_output, projected_hash, h, k);
    }
    if (!a.form_output.empty()) {
        out << ",\"form\":";
        raw_json(out, a.form_output, form_hash, k, k);
        out << ",\"form_definition\":\"RHS^T*solution\",\"form_rank_certified\":false";
    }
    out << ",\"arithmetic\":\"Givaro ModularBalanced<float>; FFLAS ftrsm, fgemm, freduce\""
#ifdef FFLAS_COMPILED
        << ",\"fflas_compiled_macro\":true"
#else
        << ",\"fflas_compiled_macro\":false"
#endif
        << ",\"sparse_accumulation_reduction_interval\":" << sparse_reduction_interval
        << ",\"initial_f_product\":";
    sparse_json(out, initial_f_info);
    out << ",\"solution_f_product\":";
    sparse_json(out, solution_f_info);
    out << ",\"single_array_byte_cap\":" << array_limit
        << ",\"owned_dense_array_bytes_conservative_sum\":" << dense_total
        << ",\"index_and_stream_allowance_bytes\":" << index_allowance
        << ",\"backend_workspace_reserve_bytes\":" << workspace_reserve
        << ",\"planned_peak_bytes\":" << planned_peak
        << ",\"peak_resident_bytes\":" << peak
        << ",\"resident_byte_cap\":" << resident_limit
        << ",\"memory_plan_counts_nonoverlapping_arrays_together\":true"
        << ",\"seconds\":{\"load\":" << seconds(start, loaded)
        << ",\"b_forward_solve\":" << seconds(loaded, q_ready)
        << ",\"projection\":" << seconds(q_ready, projected)
        << ",\"retained_minor_solve\":" << seconds(projected, z_ready)
        << ",\"internal_schur_check\":" << seconds(z_ready, compatible)
        << ",\"physical_solution\":" << seconds(compatible, physical)
        << ",\"optional_form\":" << seconds(physical, form_ready)
        << ",\"output\":" << seconds(form_ready, written)
        << ",\"total\":" << seconds(start, written) << "}}\n";
    const auto contents = out.str();
    FreshOutput certificate(a.output);
    certificate.write(contents.data(), contents.size());
    certificate.publish();
    std::cerr << "retained compatible solution candidate " << wall << 'x' << k
              << " saved; independent full-wall residual pending\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-star-compatible-retained-solve-engine: " << error.what() << '\n';
        return 2;
    }
}
