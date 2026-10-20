// Exact physical star-wall kernel residual and prescribed identity-row check.
// Standalone integer arithmetic; no BLAS, FFLAS, FFPACK, rank search, or random projection.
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

struct Argument {
    size_t rows = 0, cols = 0, kernel_cols = 0;
    bool have_prime = false;
    std::string symmetry, residual, output;
    Input b, d, kernel, identity_rows;
};

Argument parse(int argc, char** argv) {
    Argument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--rows M --cols N --kernel-cols K --prime 251\n"
                << "--input B.bin --input-sha256 HASH --d-input D.bin --d-sha256 HASH\n"
                << "--kernel-input K.f32 --kernel-sha256 HASH\n"
                << "--identity-rows U32 --identity-rows-sha256 HASH\n"
                << "--symmetry alternating|symmetric --residual-output NEWBIN --output NEWJSON\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--rows") a.rows = number(value);
        else if (key == "--cols") a.cols = number(value);
        else if (key == "--kernel-cols") a.kernel_cols = number(value);
        else if (key == "--prime") {
            if (number(value) != prime) throw std::runtime_error("prime must be 251");
            a.have_prime = true;
        } else if (key == "--symmetry") a.symmetry = value;
        else if (key == "--input") a.b.path = value;
        else if (key == "--input-sha256") a.b.hash = expected_hash(value);
        else if (key == "--d-input") a.d.path = value;
        else if (key == "--d-sha256") a.d.hash = expected_hash(value);
        else if (key == "--kernel-input") a.kernel.path = value;
        else if (key == "--kernel-sha256") a.kernel.hash = expected_hash(value);
        else if (key == "--identity-rows") a.identity_rows.path = value;
        else if (key == "--identity-rows-sha256") a.identity_rows.hash = expected_hash(value);
        else if (key == "--residual-output") a.residual = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.rows || !a.cols || a.rows > INT32_MAX || a.cols > INT32_MAX
        || !a.kernel_cols || a.kernel_cols > a.rows + a.cols || !a.have_prime
        || (a.symmetry != "alternating" && a.symmetry != "symmetric"))
        throw std::runtime_error("invalid dimensions, prime, or symmetry");
    std::vector<std::string> occupied;
    for (Input* in : {&a.b, &a.d, &a.kernel, &a.identity_rows}) {
        if (in->path.empty() || in->hash.empty())
            throw std::runtime_error("every input requires its path and expected SHA256");
        in->path = absolute_path(in->path);
        if (std::find(occupied.begin(), occupied.end(), in->path) != occupied.end())
            throw std::runtime_error("input paths must be distinct");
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

std::vector<uint32_t> read_identity_rows(const Input& input, size_t count, size_t wall_rows) {
    std::vector<unsigned char> raw(bytes_for(count, 1, 4));
    bytes_for(wall_rows, 1, 1);
    std::vector<unsigned char> seen(wall_rows, 0);
    std::ifstream in(input.path, std::ios::binary);
    if (!in || !in.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("identity-row input has wrong byte length");
    Digest digest;
    digest.update(raw.data(), raw.size());
    if (digest.finish() != input.hash) throw std::runtime_error("identity-row SHA256 mismatch");
    std::vector<uint32_t> result(count);
    for (size_t i = 0; i < count; ++i) {
        const uint32_t row = u32(raw.data() + 4 * i);
        if (row >= wall_rows || seen[row])
            throw std::runtime_error("identity rows must be distinct physical rows in range");
        seen[row] = 1;
        result[i] = row;
    }
    return result; // The supplied order is the kernel-column correspondence.
}

struct Entry { uint32_t row, column; uint16_t value; };
static_assert(sizeof(Entry) == 12, "resource plan requires 12-byte sparse entries");
bool entry_less(const Entry& a, const Entry& b) {
    return a.row < b.row || (a.row == b.row && a.column < b.column);
}
struct Sparse {
    std::vector<Entry> entry;
    uint64_t records = 0;
};

Sparse read_sparse(const Input& input, size_t rows, size_t cols, uint64_t records) {
    Sparse result;
    result.entry.reserve(static_cast<size_t>(records));
    std::ifstream in(input.path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse input: " + input.path);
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
            if (value) result.entry.push_back({row, col, value});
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
        if (value)
            result.entry[used++] = {result.entry[i].row, result.entry[i].column,
                                   static_cast<uint16_t>(value)};
        i = j;
    }
    result.entry.resize(used); // Capacity remains at the bounded raw-record count.
    checked_peak();
    return result;
}

void verify_d_closure(const Sparse& d, bool alternating) {
    size_t checked = 0;
    for (const Entry& e : d.entry) {
        if (alternating && e.row == e.column)
            throw std::runtime_error("D closure failed: nonzero alternating diagonal");
        const Entry key{e.column, e.row, 0};
        const auto opposite = std::lower_bound(d.entry.begin(), d.entry.end(), key, entry_less);
        const unsigned required = alternating ? prime - e.value : e.value;
        if (opposite == d.entry.end() || opposite->row != key.row
            || opposite->column != key.column || opposite->value != required)
            throw std::runtime_error("D closure failed after duplicate aggregation at "
                                     + std::to_string(e.row) + "," + std::to_string(e.column));
        if (++checked % 65536 == 0) checked_peak();
    }
}

struct ResidualMismatch { uint32_t row, column; uint16_t value; };
struct IdentityMismatch {
    uint32_t identity_position, physical_row, column;
    uint16_t actual, expected, value;
};

void run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian binary32 storage required");
    const auto start = Clock::now();
    const size_t m = a.rows, n = a.cols, k = a.kernel_cols, wall_rows = m + n;
    const int sign = a.symmetry == "alternating" ? -1 : 1;
    const uint64_t b_bytes = std::filesystem::file_size(a.b.path);
    const uint64_t d_bytes = std::filesystem::file_size(a.d.path);
    if (b_bytes % 10 || d_bytes % 10)
        throw std::runtime_error("sparse byte length is not a multiple of 10");
    const uint64_t b_records = b_bytes / 10, d_records = d_bytes / 10;
    if (b_records > std::numeric_limits<size_t>::max()
        || d_records > std::numeric_limits<size_t>::max())
        throw std::runtime_error("sparse record count overflows size_t");
    const uint64_t mapped_bytes = bytes_for(wall_rows, k, sizeof(float));
    const uint64_t canonical_bytes = bytes_for(wall_rows, k, sizeof(uint16_t));
    const uint64_t residual_bytes = bytes_for(wall_rows, k, sizeof(int64_t));
    const uint64_t b_entry_bytes = bytes_for(static_cast<size_t>(b_records), 1, sizeof(Entry));
    const uint64_t d_entry_bytes = bytes_for(static_cast<size_t>(d_records), 1, sizeof(Entry));
    const uint64_t degree_bytes = bytes_for(wall_rows, 1, sizeof(uint64_t));
    bytes_for(k, 1, sizeof(uint32_t));
    bytes_for(wall_rows, 1, sizeof(unsigned char));
    const uint64_t index_allowance = 64 * (uint64_t(wall_rows) + k) + (uint64_t(8) << 20);
    const uint64_t planned_base = mapped_bytes + canonical_bytes + residual_bytes
        + b_entry_bytes + d_entry_bytes + degree_bytes + index_allowance;
    if (planned_base + workspace_reserve >= resident_limit)
        throw std::runtime_error("planned peak including 1 GiB workspace reaches 8 GiB");
    checked_peak();
    const auto identity_rows = read_identity_rows(a.identity_rows, k, wall_rows);
    Mapping kernel(a.kernel.path, static_cast<size_t>(mapped_bytes));
    kernel.verify_hash(a.kernel.hash);
    const Encoding encoding = validate_encoding(kernel, wall_rows, k, "K");
    std::vector<uint16_t> K(wall_rows * k);
    for (size_t row = 0; row < wall_rows; ++row) {
        for (size_t column = 0; column < k; ++column)
            K[row * k + column] = canonical_lift(kernel.at(row * k + column));
        if ((row + 1) % 256 == 0) checked_peak();
    }
    std::vector<IdentityMismatch> first_identity;
    first_identity.reserve(sample_limit);
    uint64_t identity_checked = 0, identity_nonzero = 0;
    for (size_t i = 0; i < k; ++i) {
        const size_t row = identity_rows[i];
        for (size_t column = 0; column < k; ++column) {
            const uint16_t actual = K[row * k + column];
            const uint16_t expected = i == column ? 1 : 0;
            const uint16_t difference = residue(int64_t(actual) - expected);
            ++identity_checked;
            if (!difference) continue;
            ++identity_nonzero;
            if (first_identity.size() < sample_limit)
                first_identity.push_back({static_cast<uint32_t>(i), static_cast<uint32_t>(row),
                                          static_cast<uint32_t>(column), actual, expected, difference});
        }
        if ((i + 1) % 256 == 0) checked_peak();
    }
    if (identity_checked != uint64_t(k) * k)
        throw std::runtime_error("incomplete identity-submatrix comparison");
    const Sparse B = read_sparse(a.b, m, n, b_records);
    const Sparse D = read_sparse(a.d, n, n, d_records);
    verify_d_closure(D, sign == -1);
    std::vector<uint64_t> degree(wall_rows, 0);
    for (const Entry& e : B.entry) {
        ++degree[e.row];
        ++degree[m + size_t(e.column)];
    }
    for (const Entry& e : D.entry) ++degree[m + size_t(e.row)];
    uint64_t maximum_degree = 0;
    for (uint64_t count : degree) maximum_degree = std::max(maximum_degree, count);
    if (maximum_degree > uint64_t(INT64_MAX) / (250 * 250))
        throw std::runtime_error("signed-int64 residual accumulator bound overflow");
    const uint64_t accumulator_bound = maximum_degree * 250 * 250;
    std::vector<int64_t> R(wall_rows * k, 0);
    checked_peak();
    const auto prepared = Clock::now();
    size_t processed = 0;
    for (const Entry& e : B.entry) {
        const uint16_t* kw = K.data() + size_t(e.row) * k;
        const uint16_t* ku = K.data() + (m + size_t(e.column)) * k;
        int64_t* rw = R.data() + size_t(e.row) * k;
        int64_t* ru = R.data() + (m + size_t(e.column)) * k;
        const int64_t coefficient = e.value;
        const int64_t transpose_coefficient = sign * coefficient;
        for (size_t column = 0; column < k; ++column) {
            rw[column] += coefficient * ku[column];
            ru[column] += transpose_coefficient * kw[column];
        }
        if (++processed % 1024 == 0) checked_peak();
    }
    processed = 0;
    for (const Entry& e : D.entry) {
        // D already contains the entire sparse matrix; do not add a transpose.
        const uint16_t* source = K.data() + (m + size_t(e.column)) * k;
        int64_t* target = R.data() + (m + size_t(e.row)) * k;
        const int64_t coefficient = e.value;
        for (size_t column = 0; column < k; ++column)
            target[column] += coefficient * source[column];
        if (++processed % 1024 == 0) checked_peak();
    }
    checked_peak();
    const auto multiplied = Clock::now();
    FreshOutput residual(a.residual);
    Digest residual_digest;
    std::vector<unsigned char> buffer;
    buffer.reserve(10 * 65536);
    auto flush = [&]() {
        residual.write(buffer.data(), buffer.size());
        residual_digest.update(buffer.data(), buffer.size());
        buffer.clear();
    };
    std::vector<ResidualMismatch> first_residual;
    first_residual.reserve(sample_limit);
    uint64_t checked = 0, nonzero = 0, w_nonzero = 0, u_nonzero = 0, maximum_absolute = 0;
    for (size_t row = 0; row < wall_rows; ++row) {
        const uint64_t row_bound = degree[row] * 250 * 250;
        for (size_t column = 0; column < k; ++column) {
            const int64_t value = R[row * k + column];
            const uint64_t absolute = static_cast<uint64_t>(value < 0 ? -value : value);
            if (absolute > row_bound)
                throw std::runtime_error("residual violated its signed-int64 row bound");
            maximum_absolute = std::max(maximum_absolute, absolute);
            const uint16_t reduced = residue(value);
            ++checked;
            if (!reduced) continue;
            ++nonzero;
            if (row < m) ++w_nonzero;
            else ++u_nonzero;
            if (first_residual.size() < sample_limit)
                first_residual.push_back({static_cast<uint32_t>(row),
                                          static_cast<uint32_t>(column), reduced});
            const size_t old = buffer.size();
            buffer.resize(old + 10);
            put32(buffer.data() + old, static_cast<uint32_t>(row));
            put32(buffer.data() + old + 4, static_cast<uint32_t>(column));
            buffer[old + 8] = static_cast<unsigned char>(reduced);
            buffer[old + 9] = static_cast<unsigned char>(reduced >> 8);
            if (buffer.size() == 10 * 65536) flush();
        }
        if ((row + 1) % 256 == 0) checked_peak();
    }
    flush();
    if (checked != uint64_t(wall_rows) * k)
        throw std::runtime_error("incomplete all-entry residual comparison");
    const std::string residual_hash = residual_digest.finish();
    kernel.verify_hash(a.kernel.hash);
    verify_file_hash(a.kernel, mapped_bytes);
    verify_file_hash(a.identity_rows, 4 * uint64_t(k));
    verify_file_hash(a.b, b_bytes);
    verify_file_hash(a.d, d_bytes);
    checked_peak();
    const bool independent = identity_nonzero == 0, annihilated = nonzero == 0;
    const bool verified = independent && annihilated;
    residual.publish();
    const auto completed = Clock::now();
    std::ostringstream out;
    out << std::setprecision(17)
        << "{\"status\":" << quote(verified ? "exact_star_kernel_verified" : "exact_star_kernel_failed")
        << ",\"prime\":251,\"rows\":" << m << ",\"cols\":" << n
        << ",\"wall_rows\":" << wall_rows << ",\"kernel_cols\":" << k
        << ",\"kernel_dimension_claimed\":" << k << ",\"symmetry\":" << quote(a.symmetry)
        << ",\"transpose_block_sign\":" << sign
        << ",\"identity_submatrix_verified\":" << (independent ? "true" : "false")
        << ",\"annihilation_verified\":" << (annihilated ? "true" : "false")
        << ",\"kernel_columns_independent\":" << (independent ? "true" : "false")
        << ",\"independent_wall_cycles_verified\":" << (verified ? "true" : "false")
        << ",\"identity_verified\":" << (verified ? "true" : "false")
        << ",\"all_entries_checked\":true,\"checked_entries\":" << checked
        << ",\"entries_checked\":" << checked << ",\"nonzero_residual_count\":" << nonzero
        << ",\"w_block_checked_entries\":" << uint64_t(m) * k
        << ",\"u_block_checked_entries\":" << uint64_t(n) * k
        << ",\"w_block_nonzero_residual_count\":" << w_nonzero
        << ",\"u_block_nonzero_residual_count\":" << u_nonzero
        << ",\"identity_entries_checked\":" << identity_checked
        << ",\"identity_nonzero_residual_count\":" << identity_nonzero
        << ",\"identity_rows_distinct\":true,\"identity_rows_prescribed_order_preserved\":true"
        << ",\"independence_certificate\":\"K[identity_rows[i],j]=delta_ij modulo 251\""
        << ",\"identity_failure_does_not_prove_column_dependence\":true"
        << ",\"wall_identity\":" << quote(sign == -1 ? "[[0,B],[-B^T,D]]*K=0 modulo 251"
                                                                  : "[[0,B],[B^T,D]]*K=0 modulo 251")
        << ",\"kernel_row_order\":\"original physical W rows followed by original physical U rows\""
        << ",\"d_closure_verified\":true,\"d_symmetry_verified\":true"
        << ",\"sparse_input_canonical_verified\":true,\"duplicate_triplet_rule\":\"addition modulo 251\""
        << ",\"b_input_record_count\":" << B.records << ",\"d_input_record_count\":" << D.records
        << ",\"b_aggregated_nonzero_count\":" << B.entry.size()
        << ",\"d_aggregated_nonzero_count\":" << D.entry.size()
        << ",\"maximum_wall_row_degree\":" << maximum_degree
        << ",\"signed_int64_absolute_bound\":" << accumulator_bound
        << ",\"maximum_observed_absolute_accumulator\":" << maximum_absolute
        << ",\"canonical_operand_interval\":[0,250],\"arithmetic\":\"exact signed-int64 sparse products and integer modulo 251\""
        << ",\"fflas_used\":false,\"ffpack_used\":false,\"blas_used\":false"
        << ",\"randomized\":false,\"rank_recomputed\":false,\"rank_certified\":false"
        << ",\"complete_kernel_certified\":false,\"kernel_completeness_requires_separate_rank_certificate\":true"
        << ",\"required_wall_rank_for_completeness\":" << wall_rows - k
        << ",\"all_input_hashes_verified\":true,\"all_expected_sha256_verified_before_and_after\":true"
        << ",\"input_path\":" << quote(a.b.path) << ",\"input_sha256\":" << quote(a.b.hash)
        << ",\"d_input_path\":" << quote(a.d.path) << ",\"d_sha256\":" << quote(a.d.hash)
        << ",\"kernel_input\":" << quote(a.kernel.path) << ",\"kernel_sha256\":" << quote(a.kernel.hash)
        << ",\"identity_rows_path\":" << quote(a.identity_rows.path)
        << ",\"identity_rows_sha256\":" << quote(a.identity_rows.hash)
        << ",\"kernel_encoding\":{\"format\":\"float32-le-row-major\",\"finite_integral_verified\":true"
        << ",\"absolute_integer_lift_limit\":" << exact_double_limit
        << ",\"observed_minimum\":" << encoding.minimum << ",\"observed_maximum\":" << encoding.maximum
        << ",\"noncanonical_count\":" << encoding.noncanonical
        << ",\"entries_checked\":" << encoding.checked
        << ",\"normalization\":\"exact int64 cast, signed integer modulo 251 to [0,250]\"}"
        << ",\"residual\":{\"path\":" << quote(a.residual) << ",\"sha256\":" << quote(residual_hash)
        << ",\"records\":" << nonzero << ",\"byte_count\":" << 10 * nonzero
        << ",\"rows\":" << wall_rows << ",\"cols\":" << k
        << ",\"format\":\"triplet-u32-u32-u16-le\",\"coordinate_order\":\"physical wall row, kernel column\""
        << ",\"stream_order\":\"physical row major\",\"sign\":\"A*K\"}"
        << ",\"first_nonzero\":";
    auto residual_json = [&](const ResidualMismatch& e) {
        out << "{\"row\":" << e.row << ",\"column\":" << e.column << ",\"value\":" << e.value
            << ",\"block\":" << quote(e.row < m ? "W" : "U")
            << ",\"block_row\":" << (e.row < m ? e.row : size_t(e.row) - m) << '}';
    };
    if (first_residual.empty()) out << "null";
    else residual_json(first_residual.front());
    out << ",\"first_mismatch\":[";
    for (size_t i = 0; i < first_residual.size(); ++i) {
        if (i) out << ',';
        residual_json(first_residual[i]);
    }
    auto identity_json = [&](const IdentityMismatch& e) {
        out << "{\"identity_position\":" << e.identity_position << ",\"physical_row\":" << e.physical_row
            << ",\"column\":" << e.column << ",\"actual\":" << e.actual
            << ",\"expected\":" << e.expected << ",\"value\":" << e.value << '}';
    };
    out << "],\"first_identity_nonzero\":";
    if (first_identity.empty()) out << "null";
    else identity_json(first_identity.front());
    out << ",\"first_identity_mismatch\":[";
    for (size_t i = 0; i < first_identity.size(); ++i) {
        if (i) out << ',';
        identity_json(first_identity[i]);
    }
    out << "],\"kernel_mapped_bytes\":" << mapped_bytes
        << ",\"kernel_canonical_bytes\":" << canonical_bytes
        << ",\"residual_array_bytes\":" << residual_bytes
        << ",\"b_entry_capacity_bytes\":" << b_entry_bytes
        << ",\"d_entry_capacity_bytes\":" << d_entry_bytes
        << ",\"row_degree_bytes\":" << degree_bytes << ",\"index_allowance_bytes\":" << index_allowance
        << ",\"planned_base_array_bytes\":" << planned_base
        << ",\"workspace_reserve_bytes\":" << workspace_reserve
        << ",\"planned_peak_with_workspace_reserve_bytes\":" << planned_base + workspace_reserve
        << ",\"single_array_byte_cap\":" << array_limit << ",\"resident_byte_cap\":" << resident_limit
        << ",\"prepare_seconds\":" << std::chrono::duration<double>(prepared - start).count()
        << ",\"sparse_product_seconds\":" << std::chrono::duration<double>(multiplied - prepared).count()
        << ",\"residual_and_hash_seconds\":" << std::chrono::duration<double>(completed - multiplied).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(completed - start).count()
        << ",\"peak_resident_bytes\":" << checked_peak()
        << ",\"actual_peak_below_cap\":true,\"numeric_time_limit_enforcement\":\"parent launcher\"}\n";
    const std::string document = out.str();
    FreshOutput certificate(a.output);
    certificate.write(document.data(), document.size());
    checked_peak();
    certificate.publish();
    std::cerr << "exact physical star kernel " << (verified ? "verified" : "failed")
              << ": checked " << checked << ", residual nonzero " << nonzero
              << ", identity mismatch " << identity_nonzero << '\n';
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0; // Completed mathematical failures are represented in JSON.
    } catch (const std::exception& error) {
        std::cerr << "nonic-star-kernel-residual-engine: " << error.what() << '\n';
        return 2;
    }
}

