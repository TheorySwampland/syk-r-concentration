// Deterministic rectangular PLUQ residual against a selected dense source.
// Derived from preserved nonic-pluq-safe-full-residual-engine.cpp.
// No FFLAS/FFPACK calls, sparse conversion, or full original-matrix copy.
// Both source A and factor are mapped; B=A[selected_rows,selected_columns].
// Binary64 tiles are L[panel,R], U[R,column_tile], C[panel,column_tile].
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
#include <vector>

namespace {
using Clock = std::chrono::steady_clock;
constexpr unsigned prime = 251;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(1) << 30;
constexpr size_t sample_limit = 16;
static_assert(sizeof(float) == 4 && sizeof(double) == 8, "IEEE storage widths required");
static_assert(std::numeric_limits<float>::is_iec559
              && std::numeric_limits<double>::is_iec559, "IEEE754 required");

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
        unsigned char result[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(result, &state);
        std::ostringstream out;
        for (unsigned char value : result)
            out << std::hex << std::setw(2) << std::setfill('0') << unsigned(value);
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
    if (value.size() != 64) throw std::runtime_error("SHA256 must have 64 hexadecimal characters");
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
void put32(unsigned char* b, uint32_t value) {
    for (unsigned i = 0; i < 4; ++i) b[i] = static_cast<unsigned char>(value >> (8 * i));
}

uint64_t bytes_for(size_t rows, size_t cols, size_t width) {
    if (rows && cols > std::numeric_limits<size_t>::max() / rows / width)
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * cols * width;
    if (bytes > array_limit) throw std::runtime_error("one array or mapping exceeds 3 GiB");
    return bytes;
}

uint64_t checked_peak() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF, &usage)) throw std::runtime_error("getrusage failed");
    const uint64_t bytes = static_cast<uint64_t>(usage.ru_maxrss); // macOS: bytes.
    if (bytes >= resident_limit) throw std::runtime_error("actual peak resident memory reaches 8 GiB");
    return bytes;
}

struct Argument {
    size_t rows = 0, cols = 0, rank = 0, panel = 256, column_tile = 1024;
    size_t input_rows = 0, input_cols = 0;
    bool have_rank = false, have_prime = false, have_format = false, double_factor = false;
    bool selected = false;
    std::string factor, factor_hash, input, input_hash;
    std::string row_order, row_hash, column_order, column_hash, residual, output;
    std::string selected_rows, selected_row_hash, selected_columns, selected_column_hash;
};

Argument parse(int argc, char** argv) {
    Argument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--rows M --cols N --input-rows M0 --input-cols N0 --rank R --prime 251\n"
                << "--factor-input RAW\n"
                << "--factor-format float32-le-row-major|float64-le-row-major --factor-sha256 HASH\n"
                << "--input ORIGINAL.f32 --input-sha256 HASH\n"
                << "Optional all together: --selected-rows R.u32 --selected-rows-sha256 HASH\n"
                << "  --selected-columns C.u32 --selected-columns-sha256 HASH\n"
                << "--row-order U32 --row-order-sha256 HASH\n"
                << "--column-order U32 --column-order-sha256 HASH\n"
                << "--residual-output NEWTRIPLET --output NEWJSON\n"
                << "[--row-panel 256] [--column-tile 1024]\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--rows") a.rows = number(value);
        else if (key == "--cols") a.cols = number(value);
        else if (key == "--input-rows") a.input_rows = number(value);
        else if (key == "--input-cols") a.input_cols = number(value);
        else if (key == "--rank") { a.rank = number(value); a.have_rank = true; }
        else if (key == "--prime") {
            if (number(value) != prime) throw std::runtime_error("prime must be 251");
            a.have_prime = true;
        } else if (key == "--row-panel") a.panel = number(value);
        else if (key == "--column-tile") a.column_tile = number(value);
        else if (key == "--factor-input") a.factor = value;
        else if (key == "--factor-sha256") a.factor_hash = expected_hash(value);
        else if (key == "--factor-format") {
            if (value != "float32-le-row-major" && value != "float64-le-row-major")
                throw std::runtime_error("unsupported factor format");
            a.double_factor = value == "float64-le-row-major";
            a.have_format = true;
        } else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = expected_hash(value);
        else if (key == "--selected-rows") a.selected_rows = value;
        else if (key == "--selected-rows-sha256") a.selected_row_hash = expected_hash(value);
        else if (key == "--selected-columns") a.selected_columns = value;
        else if (key == "--selected-columns-sha256") a.selected_column_hash = expected_hash(value);
        else if (key == "--row-order") a.row_order = value;
        else if (key == "--row-order-sha256") a.row_hash = expected_hash(value);
        else if (key == "--column-order") a.column_order = value;
        else if (key == "--column-order-sha256") a.column_hash = expected_hash(value);
        else if (key == "--residual-output") a.residual = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.rows || !a.cols || !a.have_rank || a.rank > std::min(a.rows, a.cols)
        || !a.panel || !a.column_tile || a.rows > INT32_MAX || a.cols > INT32_MAX
        || a.panel > INT32_MAX || a.column_tile > INT32_MAX || !a.have_prime || !a.have_format
        || !a.input_rows || !a.input_cols || a.input_rows > UINT32_MAX || a.input_cols > UINT32_MAX
        || a.rows > a.input_rows || a.cols > a.input_cols)
        throw std::runtime_error("invalid dimensions, rank, prime, or missing factor format");
    a.selected = !a.selected_rows.empty() || !a.selected_row_hash.empty()
        || !a.selected_columns.empty() || !a.selected_column_hash.empty();
    if (a.selected && (a.selected_rows.empty() || a.selected_row_hash.empty()
        || a.selected_columns.empty() || a.selected_column_hash.empty()))
        throw std::runtime_error("source selectors require both paths and both expected SHA256 values");
    if (!a.selected && (a.rows != a.input_rows || a.cols != a.input_cols))
        throw std::runtime_error("without selectors, working and source dimensions must agree");
    if (a.factor_hash.empty() || a.input_hash.empty() || a.row_hash.empty() || a.column_hash.empty())
        throw std::runtime_error("all four expected SHA256 values are required");
    std::vector<std::string> occupied;
    for (auto* path : {&a.factor, &a.input, &a.row_order, &a.column_order}) {
        if (path->empty()) throw std::runtime_error("all four input paths are required");
        *path = absolute_path(*path);
        occupied.push_back(*path);
    }
    if (a.selected) {
        for (auto* path : {&a.selected_rows, &a.selected_columns}) {
            *path = absolute_path(*path);
            occupied.push_back(*path);
        }
    }
    for (auto* path : {&a.residual, &a.output}) {
        if (path->empty() || std::filesystem::exists(*path) || std::filesystem::is_symlink(*path))
            throw std::runtime_error("both output paths must be fresh and nonempty");
        *path = absolute_path(*path);
        if (std::find(occupied.begin(), occupied.end(), *path) != occupied.end())
            throw std::runtime_error("outputs must differ from every input and output");
        occupied.push_back(*path);
    }
    return a;
}

class Mapping {
    int descriptor = -1;
public:
    void* data = MAP_FAILED;
    size_t bytes;
    Mapping(const std::string& path, size_t length) : bytes(length) {
        descriptor = ::open(path.c_str(), O_RDONLY);
        if (descriptor < 0) throw std::runtime_error("cannot open mapped input: " + path);
        struct stat info{};
        if (fstat(descriptor, &info) || info.st_size < 0 || uint64_t(info.st_size) != length) {
            ::close(descriptor);
            throw std::runtime_error("mapped input has wrong length: " + path);
        }
        data = mmap(nullptr, length, PROT_READ, MAP_PRIVATE, descriptor, 0);
        if (data == MAP_FAILED) {
            ::close(descriptor);
            throw std::runtime_error("input mmap failed: " + path);
        }
    }
    Mapping(const Mapping&) = delete;
    Mapping& operator=(const Mapping&) = delete;
    ~Mapping() {
        if (data != MAP_FAILED) munmap(data, bytes);
        if (descriptor >= 0) ::close(descriptor);
    }
    double at(size_t index, bool wide) const {
        return wide ? static_cast<const double*>(data)[index] : static_cast<const float*>(data)[index];
    }
};

class FreshOutput {
    std::string destination, temporary;
    int descriptor = -1;
    bool published = false;
public:
    explicit FreshOutput(const std::string& path)
        : destination(path), temporary(path + ".partial." + std::to_string(getpid())) {
        descriptor = ::open(temporary.c_str(), O_WRONLY | O_CREAT | O_EXCL, 0600);
        if (descriptor < 0) throw std::runtime_error("cannot create exclusive output temporary: " + temporary);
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
        // An existing destination makes link() fail, without overwriting it.
        if (::link(temporary.c_str(), destination.c_str()))
            throw std::runtime_error("cannot publish output without overwriting: " + destination);
        published = true;
        ::unlink(temporary.c_str());
    }
};

struct Order {
    std::vector<uint32_t> index, inverse;
    std::string hash;
};

Order read_order(const std::string& path, const std::string& expected, size_t count) {
    bytes_for(count, 1, sizeof(uint32_t));
    std::vector<unsigned char> raw(4 * count), seen(count, 0);
    std::ifstream in(path, std::ios::binary);
    if (!in || !in.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("wrong permutation-file byte length: " + path);
    Order result;
    result.index.resize(count);
    result.inverse.resize(count);
    Digest digest;
    digest.update(raw.data(), raw.size());
    result.hash = digest.finish();
    if (result.hash != expected) throw std::runtime_error("permutation SHA256 mismatch: " + path);
    for (size_t i = 0; i < count; ++i) {
        const uint32_t value = u32(raw.data() + 4 * i);
        if (value >= count || seen[value]) throw std::runtime_error("permutation is not a bijection: " + path);
        seen[value] = 1;
        result.index[i] = value;
        result.inverse[value] = static_cast<uint32_t>(i);
    }
    return result;
}

struct Selection {
    std::vector<uint32_t> index;
    std::string hash;
};

Selection read_selection(const std::string& path, const std::string& expected,
                         size_t count, size_t bound, bool selected) {
    bytes_for(count, 1, sizeof(uint32_t));
    Selection result;
    result.index.resize(count);
    if (!selected) {
        for (size_t i = 0; i < count; ++i) result.index[i] = static_cast<uint32_t>(i);
        return result;
    }
    std::vector<unsigned char> raw(4 * count);
    std::ifstream in(path, std::ios::binary);
    if (!in || !in.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("wrong source-selector byte length: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    result.hash = digest.finish();
    if (result.hash != expected) throw std::runtime_error("source-selector SHA256 mismatch: " + path);
    for (size_t i = 0; i < count; ++i) {
        result.index[i] = u32(raw.data() + 4 * i);
        if (result.index[i] >= bound) throw std::runtime_error("source selector is out of range: " + path);
    }
    // Sort a copy only: the requested selector order remains unchanged.
    std::vector<uint32_t> sorted = result.index;
    std::sort(sorted.begin(), sorted.end());
    if (std::adjacent_find(sorted.begin(), sorted.end()) != sorted.end())
        throw std::runtime_error("source selector is not injective: " + path);
    return result;
}

double canonical(double value) {
    return value < 0 ? value + prime : value;
}

struct Mismatch {
    uint32_t row, column;
    uint32_t working_row, working_column;
    size_t factor_row, factor_column;
    uint16_t residual, original, product;
};

void run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian factor storage required");
    const auto start = Clock::now();
    const size_t m = a.rows, n = a.cols, r = a.rank;
    const size_t panel = std::min(a.panel, m), column_tile = std::min(a.column_tile, n);
    const uint64_t factor_bytes = bytes_for(m, n, a.double_factor ? sizeof(double) : sizeof(float));
    const uint64_t input_bytes = bytes_for(a.input_rows, a.input_cols, sizeof(float));
    const uint64_t l_bytes = bytes_for(panel, r, sizeof(double));
    const uint64_t u_bytes = bytes_for(r, column_tile, sizeof(double));
    const uint64_t c_bytes = bytes_for(panel, column_tile, sizeof(double));
    const uint64_t index_allowance = 64 * (uint64_t(m) + n) + (uint64_t(8) << 20);
    const uint64_t planned_base = factor_bytes + input_bytes + l_bytes + u_bytes + c_bytes + index_allowance;
    const uint64_t planned_peak = planned_base + workspace_reserve;
    if (planned_peak >= resident_limit)
        throw std::runtime_error("planned peak including 1-GiB workspace reserve reaches 8 GiB");
    const uint64_t dot_bound = uint64_t(r) * 250 * 250;
    if (dot_bound >= (uint64_t(1) << 53))
        throw std::runtime_error("nonnegative integer dot-product bound is not below 2^53");
    checked_peak();
    Mapping original(a.input, static_cast<size_t>(input_bytes));
    Mapping factor(a.factor, static_cast<size_t>(factor_bytes));
    Digest input_before;
    input_before.update(original.data, static_cast<size_t>(input_bytes));
    if (input_before.finish() != a.input_hash) throw std::runtime_error("dense source SHA256 mismatch");
    Digest factor_before;
    factor_before.update(factor.data, static_cast<size_t>(factor_bytes));
    if (factor_before.finish() != a.factor_hash) throw std::runtime_error("factor SHA256 mismatch");
    for (size_t i = 0; i < a.input_rows; ++i) {
        for (size_t j = 0; j < a.input_cols; ++j) {
            const double value = original.at(i * a.input_cols + j, false);
            if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 250)
                throw std::runtime_error("dense source has a nonfinite, nonintegral, or out-of-range entry at "
                                         + std::to_string(i) + "," + std::to_string(j));
        }
        if ((i + 1) % panel == 0) checked_peak();
    }
    for (size_t i = 0; i < m; ++i) {
        for (size_t j = 0; j < n; ++j) {
            const double value = factor.at(i * n + j, a.double_factor);
            if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
                throw std::runtime_error("factor has a nonfinite, nonintegral, or unbalanced entry at "
                                         + std::to_string(i) + "," + std::to_string(j));
        }
        if ((i + 1) % panel == 0) checked_peak();
    }
    uint64_t nonzero_diagonal_count = 0, determinant = 1;
    for (size_t i = 0; i < r; ++i) {
        const auto value = static_cast<uint64_t>(canonical(factor.at(i * n + i, a.double_factor)));
        if (value) ++nonzero_diagonal_count;
        determinant = determinant * value % prime;
    }
    const auto rows = read_order(a.row_order, a.row_hash, m);
    const auto columns = read_order(a.column_order, a.column_hash, n);
    const auto selected_rows = read_selection(a.selected_rows, a.selected_row_hash,
                                              m, a.input_rows, a.selected);
    const auto selected_columns = read_selection(a.selected_columns, a.selected_column_hash,
                                                 n, a.input_cols, a.selected);
    checked_peak();
    const auto prepared = Clock::now();
    std::vector<double> L(std::max(size_t(1), panel * r));
    std::vector<double> U(std::max(size_t(1), r * column_tile));
    std::vector<double> C(panel * column_tile);
    FreshOutput residual(a.residual);
    Digest residual_digest;
    std::vector<unsigned char> buffer;
    buffer.reserve(10 * 65536);
    auto flush = [&]() {
        residual.write(buffer.data(), buffer.size());
        residual_digest.update(buffer.data(), buffer.size());
        buffer.clear();
    };
    std::vector<Mismatch> first;
    first.reserve(sample_limit);
    uint64_t nonzero = 0, checked_entries = 0, calls = 0, maximum_sum = 0;
    for (size_t column_begin = 0; column_begin < n; column_begin += column_tile) {
        const size_t width = std::min(column_tile, n - column_begin);
        // Pack only the current U columns, with the actual edge-tile stride.
        for (size_t k = 0; k < r; ++k)
            for (size_t j = 0; j < width; ++j) {
                const size_t global_column = column_begin + j;
                U[k * width + j] = global_column >= k
                    ? canonical(factor.at(k * n + global_column, a.double_factor)) : 0.0;
            }
        for (size_t row_begin = 0; row_begin < m; row_begin += panel) {
            const size_t height = std::min(panel, m - row_begin);
            if (r) {
                for (size_t i = 0; i < height; ++i)
                    for (size_t k = 0; k < r; ++k) {
                        const size_t global_row = row_begin + i;
                        L[i * r + k] = global_row > k
                            ? canonical(factor.at(global_row * n + k, a.double_factor))
                            : (global_row == k ? 1.0 : 0.0);
                    }
                cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                            static_cast<int>(height), static_cast<int>(width), static_cast<int>(r),
                            1.0, L.data(), static_cast<int>(r), U.data(), static_cast<int>(width),
                            0.0, C.data(), static_cast<int>(width));
                ++calls;
            } else {
                std::fill_n(C.data(), height * width, 0.0);
            }
            checked_peak();
            for (size_t i = 0; i < height * width; ++i) {
                const double value = C[i];
                if (!std::isfinite(value) || value != std::trunc(value)
                    || value < 0 || value > static_cast<double>(dot_bound))
                    throw std::runtime_error("binary64 tile product violated the exact-integer bound");
                const uint64_t integer = static_cast<uint64_t>(value);
                maximum_sum = std::max(maximum_sum, integer);
                C[i] = static_cast<double>(integer % prime);
            }
            for (size_t i = 0; i < height; ++i) {
                const size_t row = row_begin + i;
                const uint32_t working_row = rows.index[row];
                const uint32_t source_row = selected_rows.index[working_row];
                for (size_t j = 0; j < width; ++j) {
                    const size_t column = column_begin + j;
                    const uint32_t working_column = columns.index[column];
                    const uint32_t source_column = selected_columns.index[working_column];
                    const auto original_value = static_cast<uint16_t>(canonical(
                        original.at(size_t(source_row) * a.input_cols + source_column, false)));
                    const auto product_value = static_cast<uint16_t>(C[i * width + j]);
                    const auto value = static_cast<uint16_t>(
                        (unsigned(product_value) + prime - original_value) % prime);
                    ++checked_entries;
                    if (!value) continue;
                    ++nonzero;
                    if (first.size() < sample_limit) {
                        first.push_back({source_row, source_column, working_row, working_column,
                                         row, column, value, original_value, product_value});
                    }
                    const size_t old = buffer.size();
                    buffer.resize(old + 10);
                    put32(buffer.data() + old, source_row);
                    put32(buffer.data() + old + 4, source_column);
                    buffer[old + 8] = static_cast<unsigned char>(value);
                    buffer[old + 9] = static_cast<unsigned char>(value >> 8);
                    if (buffer.size() == 10 * 65536) flush();
                }
            }
        }
    }
    flush();
    if (checked_entries != uint64_t(m) * n) throw std::runtime_error("incomplete all-entry comparison");
    Digest factor_after;
    factor_after.update(factor.data, static_cast<size_t>(factor_bytes));
    if (factor_after.finish() != a.factor_hash)
        throw std::runtime_error("factor changed during verification");
    Digest input_after;
    input_after.update(original.data, static_cast<size_t>(input_bytes));
    if (input_after.finish() != a.input_hash)
        throw std::runtime_error("dense source changed during verification");
    const std::string residual_hash = residual_digest.finish();
    const bool identity_verified = nonzero == 0;
    const bool rank_verified = identity_verified && nonzero_diagonal_count == r;
    checked_peak();
    residual.publish();
    const auto completed = Clock::now();
    std::ostringstream out;
    out << std::setprecision(12)
        << "{\"status\":" << quote(identity_verified
            ? "exact_factor_identity_verified" : "exact_factor_identity_failed")
        << ",\"prime\":251,\"rows\":" << m << ",\"cols\":" << n << ",\"claimed_rank\":" << r
        << ",\"working_rows\":" << m << ",\"working_cols\":" << n
        << ",\"input_rows\":" << a.input_rows << ",\"input_cols\":" << a.input_cols
        << ",\"rank_scope\":\"working matrix B=A[selected_rows,selected_columns] in supplied selector order\""
        << ",\"factorization_verified\":" << (identity_verified ? "true" : "false")
        << ",\"rank_certified_by_full_identity\":" << (rank_verified ? "true" : "false")
        << ",\"certified_rank\":";
    if (rank_verified) out << r;
    else out << "null";
    out << ",\"all_entries_checked\":true,\"checked_entries\":" << checked_entries
        << ",\"entries_checked\":" << checked_entries << ",\"nonzero_residual_count\":" << nonzero
        << ",\"nonzero_u_diagonal_count\":" << nonzero_diagonal_count
        << ",\"u_diagonal_nonzero\":" << (nonzero_diagonal_count == r ? "true" : "false")
        << ",\"permutation_bijective\":true,\"normalized_residue_valid\":true"
        << ",\"identity\":\"A[selected_rows[row_order],selected_columns[column_order]]=L*U modulo 251\""
        << ",\"working_matrix_identity\":\"B=A[selected_rows,selected_columns]\""
        << ",\"residual_sign\":\"L*U minus selected and locally permuted original A\""
        << ",\"permutation_convention\":\"local full mathematical gather orders; factor index maps to working B index\""
        << ",\"selector_convention\":\"working B index maps to original A index; supplied order is preserved\""
        << ",\"selection_mode\":" << quote(a.selected ? "explicit_ordered_indices" : "identity")
        << ",\"source_selectors_present\":" << (a.selected ? "true" : "false")
        << ",\"source_selectors_injective\":true,\"source_selector_order_preserved\":true"
        << ",\"factor_convention\":\"packed unit-L/stored-U PLUQ; L is M by R and U is R by N\""
        << ",\"L_unit_lower_trapezoidal_by_construction\":true,\"U_upper_trapezoidal_by_construction\":true"
        << ",\"ordered_pivot_minor_determinant_mod_prime\":" << determinant
        << ",\"minor_order\":\"selected_rows[row_order[:R]] and selected_columns[column_order[:R]], unsorted; no permutation sign\""
        << ",\"factor_finite_integral_balanced_verified\":true,\"balanced_interval\":[-125,125]"
        << ",\"input_finite_integral_range_verified\":true,\"input_allowed_interval\":[-125,250]"
        << ",\"input_normalization\":\"negative entries are increased by 251; nonnegative entries are already canonical\""
        << ",\"canonical_operand_interval\":[0,250],\"input_canonical_residue_verified\":true"
        << ",\"product_finite_integer_bound_verified\":true,\"rank_recomputed\":false,\"randomized\":false"
        << ",\"arithmetic\":\"direct cblas_dgemm on nonnegative exact binary64 integers, then integer modulo 251\""
        << ",\"fflas_used\":false,\"ffpack_used\":false"
        << ",\"exact_integer_dot_bound\":" << dot_bound << ",\"exact_integer_limit\":9007199254740992"
        << ",\"maximum_observed_integer_product\":" << maximum_sum
        << ",\"factor_input\":" << quote(a.factor) << ",\"factor_sha256\":" << quote(a.factor_hash)
        << ",\"factor_sha256_verified_before_and_after\":true"
        << ",\"factor_format\":" << quote(a.double_factor ? "float64-le-row-major" : "float32-le-row-major")
        << ",\"input_path\":" << quote(a.input) << ",\"input_sha256\":" << quote(a.input_hash)
        << ",\"input_format\":\"float32-le-row-major\",\"input_sha256_verified_before_and_after\":true"
        << ",\"input_entry_count\":" << uint64_t(a.input_rows) * a.input_cols
        << ",\"all_source_entries_range_checked\":true"
        << ",\"row_order_path\":" << quote(a.row_order) << ",\"row_order_sha256\":" << quote(rows.hash)
        << ",\"column_order_path\":" << quote(a.column_order)
        << ",\"column_order_sha256\":" << quote(columns.hash)
        << ",\"all_four_expected_sha256_verified\":true"
        << ",\"selected_rows_path\":" << (a.selected ? quote(a.selected_rows) : "null")
        << ",\"selected_rows_sha256\":" << (a.selected ? quote(selected_rows.hash) : "null")
        << ",\"selected_rows_count\":" << m << ",\"selected_rows_bound\":" << a.input_rows
        << ",\"selected_columns_path\":" << (a.selected ? quote(a.selected_columns) : "null")
        << ",\"selected_columns_sha256\":" << (a.selected ? quote(selected_columns.hash) : "null")
        << ",\"selected_columns_count\":" << n << ",\"selected_columns_bound\":" << a.input_cols
        << ",\"all_expected_input_sha256_verified\":true"
        << ",\"residual\":{\"path\":" << quote(a.residual) << ",\"sha256\":" << quote(residual_hash)
        << ",\"records\":" << nonzero << ",\"byte_count\":" << 10 * nonzero
        << ",\"format\":\"triplet-u32-u32-u16\",\"coordinate_order\":\"original source A rows and columns\""
        << ",\"rows\":" << a.input_rows << ",\"cols\":" << a.input_cols
        << ",\"scope\":\"nonzero residuals of the selected working matrix, embedded in original source coordinates\""
        << ",\"stream_order\":\"factor column tile, factor row panel, local row, local column\"}"
        << ",\"first_nonzero\":";
    auto mismatch_json = [&](const Mismatch& value) {
        out << "{\"row\":" << value.row << ",\"column\":" << value.column
            << ",\"source_row\":" << value.row << ",\"source_column\":" << value.column
            << ",\"working_row\":" << value.working_row << ",\"working_column\":" << value.working_column
            << ",\"value\":" << value.residual << ",\"factor_row\":" << value.factor_row
            << ",\"factor_column\":" << value.factor_column
            << ",\"original_matrix_value\":" << value.original
            << ",\"product_mod_prime\":" << value.product << '}';
    };
    if (first.empty()) out << "null";
    else mismatch_json(first.front());
    out << ",\"first_mismatch\":[";
    for (size_t i = 0; i < first.size(); ++i) {
        if (i) out << ',';
        mismatch_json(first[i]);
    }
    out << "],\"row_panel\":" << panel << ",\"column_tile\":" << column_tile
        << ",\"dgemm_calls\":" << calls
        << ",\"full_L_allocated\":false,\"full_U_allocated\":false,\"dense_original_allocated\":false"
        << ",\"original_and_factor_mapped_read_only\":true,\"canonical_full_original_copy\":false"
        << ",\"dense_to_triplet_conversion\":false,\"csr_allocated\":false"
        << ",\"factor_mapped_bytes\":" << factor_bytes << ",\"l_panel_bytes\":" << l_bytes
        << ",\"u_tile_bytes\":" << u_bytes << ",\"output_panel_bytes\":" << c_bytes
        << ",\"original_mapped_bytes\":" << input_bytes << ",\"index_allowance_bytes\":" << index_allowance
        << ",\"planned_base_array_bytes\":" << planned_base
        << ",\"workspace_reserve_bytes\":" << workspace_reserve
        << ",\"planned_peak_with_workspace_reserve_bytes\":" << planned_peak
        << ",\"single_array_byte_cap\":" << array_limit << ",\"resident_byte_cap\":" << resident_limit
        << ",\"prepare_seconds\":" << std::chrono::duration<double>(prepared - start).count()
        << ",\"full_residual_seconds\":" << std::chrono::duration<double>(completed - prepared).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(completed - start).count()
        << ",\"numeric_time_limit_enforcement\":\"parent launcher\"";
    std::string document = out.str();
    document.reserve(document.size() + 160);
    const uint64_t peak = checked_peak();
    document += ",\"peak_resident_bytes\":" + std::to_string(peak)
        + ",\"actual_peak_below_cap\":true}\n";
    FreshOutput certificate(a.output);
    certificate.write(document.data(), document.size());
    checked_peak();
    certificate.publish();
    std::cerr << "dense-source deterministic factor identity " << (identity_verified ? "verified" : "failed")
              << ": checked " << checked_entries << ", residual nonzero " << nonzero
              << ", nonzero U pivots " << nonzero_diagonal_count << '/' << r << '\n';
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0; // Completed identity failures are represented by JSON status.
    } catch (const std::exception& error) {
        std::cerr << "nonic-pluq-safe-dense-residual-engine: " << error.what() << '\n';
        return 2;
    }
}
