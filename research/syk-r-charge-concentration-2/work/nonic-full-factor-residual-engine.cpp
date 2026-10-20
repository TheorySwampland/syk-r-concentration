// Deterministic full PLUQ residual. No rank elimination or modular FFLAS calls.
// Direct binary64 BLAS products are exact integers: r*125^2 < 2^53.
#include <Accelerate/Accelerate.h>
#include <CommonCrypto/CommonDigest.h>
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
using Clock = std::chrono::steady_clock;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;

struct Digest {
    CC_SHA256_CTX state;
    Digest() { CC_SHA256_Init(&state); }
    void update(const void* raw, size_t bytes) {
        const auto* cursor = static_cast<const unsigned char*>(raw);
        while (bytes) {
            const size_t piece = std::min(bytes, size_t(UINT32_MAX));
            CC_SHA256_Update(&state, cursor, static_cast<CC_LONG>(piece));
            cursor += piece; bytes -= piece;
        }
    }
    std::string finish() {
        unsigned char raw[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(raw, &state);
        std::ostringstream out;
        for (auto value : raw) out << std::hex << std::setw(2) << std::setfill('0') << unsigned(value);
        return out.str();
    }
};
std::string quote(const std::string& value) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : value) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c < 32) out << "\\u" << std::hex << std::setw(4) << std::setfill('0') << unsigned(c) << std::dec;
        else out << c;
    }
    return out.str() + '"';
}
uint64_t number(const std::string& value) {
    if (value.empty() || value[0] == '-') throw std::runtime_error("expected unsigned integer");
    size_t end = 0;
    const auto result = std::stoull(value, &end);
    if (end != value.size()) throw std::runtime_error("invalid unsigned integer");
    return result;
}
uint32_t u32(const unsigned char* b) {
    return uint32_t(b[0]) | (uint32_t(b[1]) << 8) | (uint32_t(b[2]) << 16) | (uint32_t(b[3]) << 24);
}
uint16_t u16(const unsigned char* b) { return uint16_t(b[0]) | (uint16_t(b[1]) << 8); }
void put32(unsigned char* b, uint32_t value) {
    for (unsigned i = 0; i < 4; ++i) b[i] = static_cast<unsigned char>(value >> (8 * i));
}
uint64_t bytes_for(size_t rows, size_t cols, size_t element) {
    if (rows && cols > std::numeric_limits<size_t>::max() / rows / element)
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * cols * element;
    if (bytes > array_limit) throw std::runtime_error("one array or mapped factor exceeds 3 GiB");
    return bytes;
}
struct Argument {
    size_t rows = 0, cols = 0, rank = 0, panel = 256, tile = 1024;
    bool have_rank = false, double_factor = false;
    std::string factor, factor_hash, input, input_hash, row_order, column_order, residual, output;
};
Argument parse(int argc, char** argv) {
    Argument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout << "--rows M --cols N --rank R --prime 251 --factor-input RAW\n"
                << "--factor-format float32-le-row-major|float64-le-row-major --factor-sha256 HASH\n"
                << "--input TRIPLET --input-sha256 HASH --row-order U32 --column-order U32\n"
                << "--residual-output TRIPLET --output JSON [--row-panel 256] [--inner-tile 1024]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--rows") a.rows = number(value);
        else if (key == "--cols") a.cols = number(value);
        else if (key == "--rank") { a.rank = number(value); a.have_rank = true; }
        else if (key == "--prime") { if (number(value) != 251) throw std::runtime_error("prime must be 251"); }
        else if (key == "--row-panel") a.panel = number(value);
        else if (key == "--inner-tile") a.tile = number(value);
        else if (key == "--factor-input") a.factor = value;
        else if (key == "--factor-sha256") a.factor_hash = value;
        else if (key == "--factor-format") {
            if (value != "float32-le-row-major" && value != "float64-le-row-major")
                throw std::runtime_error("unsupported factor format");
            a.double_factor = value == "float64-le-row-major";
        }
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--row-order") a.row_order = value;
        else if (key == "--column-order") a.column_order = value;
        else if (key == "--residual-output") a.residual = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.rows || !a.cols || !a.have_rank || a.rank > std::min(a.rows, a.cols)
        || !a.panel || !a.tile || a.rows > INT32_MAX || a.cols > INT32_MAX
        || a.panel > INT32_MAX || a.tile > INT32_MAX)
        throw std::runtime_error("invalid positive dimensions or rank");
    if (a.factor_hash.size() != 64 || a.input_hash.size() != 64)
        throw std::runtime_error("expected factor and input SHA256 digests are required");
    std::vector<std::string> paths;
    for (const auto& path : {a.factor, a.input, a.row_order, a.column_order}) {
        if (path.empty()) throw std::runtime_error("all input paths are required");
        paths.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (const auto& path : {a.residual, a.output}) {
        if (path.empty() || std::filesystem::exists(path) || std::filesystem::is_symlink(path))
            throw std::runtime_error("all output paths must be fresh and nonempty");
        const auto full = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), full) != paths.end())
            throw std::runtime_error("outputs must differ from every input and output");
        paths.push_back(full);
    }
    return a;
}

struct Mapping {
    int descriptor = -1;
    void* data = MAP_FAILED;
    size_t bytes;
    Mapping(const std::string& path, size_t length) : bytes(length) {
        descriptor = ::open(path.c_str(), O_RDONLY);
        if (descriptor < 0) throw std::runtime_error("cannot open factor");
        struct stat info{};
        if (fstat(descriptor, &info) || uint64_t(info.st_size) != length) {
            close(descriptor); throw std::runtime_error("factor file has wrong length");
        }
        data = mmap(nullptr, length, PROT_READ, MAP_PRIVATE, descriptor, 0);
        if (data == MAP_FAILED) { close(descriptor); throw std::runtime_error("factor mmap failed"); }
    }
    ~Mapping() { if (data != MAP_FAILED) munmap(data, bytes); if (descriptor >= 0) close(descriptor); }
    double at(size_t index, bool wide) const {
        return wide ? static_cast<const double*>(data)[index] : static_cast<const float*>(data)[index];
    }
};
struct Order { std::vector<uint32_t> index, inverse; std::string hash; };
Order read_order(const std::string& path, size_t n) {
    bytes_for(n, 1, sizeof(uint32_t));
    std::ifstream in(path, std::ios::binary);
    std::vector<unsigned char> raw(4 * n), seen(n, 0);
    if (!in || !in.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || in.peek() != std::char_traits<char>::eof()) throw std::runtime_error("invalid order file length");
    Order out; out.index.resize(n); out.inverse.resize(n);
    Digest digest; digest.update(raw.data(), raw.size()); out.hash = digest.finish();
    for (size_t i = 0; i < n; ++i) {
        const auto value = u32(raw.data() + 4 * i);
        if (value >= n || seen[value]) throw std::runtime_error("order is not a bijection");
        seen[value] = 1; out.index[i] = value; out.inverse[value] = i;
    }
    return out;
}
template<class Action>
uint64_t read_triplets(const Argument& a, Action action) {
    std::ifstream in(a.input, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open original sparse matrix");
    std::vector<unsigned char> buffer(10 * 65536);
    Digest digest;
    uint64_t count = 0;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        if (bytes % 10) throw std::runtime_error("partial original sparse record");
        digest.update(buffer.data(), bytes);
        for (size_t p = 0; p < bytes; p += 10) {
            const auto row = u32(buffer.data() + p), col = u32(buffer.data() + p + 4);
            const auto value = u16(buffer.data() + p + 8);
            if (row >= a.rows || col >= a.cols || value >= 251)
                throw std::runtime_error("invalid original sparse record");
            action(row, col, value); ++count;
        }
    }
    if (!in.eof() || digest.finish() != a.input_hash)
        throw std::runtime_error("original sparse input read or SHA256 mismatch");
    return count;
}

void run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian storage required");
    const auto start = Clock::now();
    const size_t m = a.rows, n = a.cols, r = a.rank;
    const size_t b = std::min(a.panel, m), t = std::min(a.tile, r);
    const uint64_t factor_bytes = bytes_for(m, n, a.double_factor ? 8 : 4);
    const uint64_t l_bytes = bytes_for(b, t, 8), u_bytes = bytes_for(t, n, 8);
    const uint64_t c_bytes = bytes_for(b, n, 8);
    const uint64_t sparse_bytes = std::filesystem::file_size(a.input);
    if (sparse_bytes % 10) throw std::runtime_error("original sparse file length is not a record multiple");
    const uint64_t records = sparse_bytes / 10;
    const uint64_t csr_bytes = bytes_for(records, 1, 4) + bytes_for(records, 1, 2);
    const uint64_t index_allowance = 64 * (uint64_t(m) + n) + (uint64_t(8) << 20);
    const uint64_t planned_peak = factor_bytes + l_bytes + u_bytes + c_bytes + csr_bytes
        + index_allowance + (uint64_t(1) << 30);
    if (planned_peak >= resident_limit) throw std::runtime_error("plan including 1-GiB workspace reserve reaches 8 GiB");
    const uint64_t dot_bound = uint64_t(r) * 125 * 125;
    if (dot_bound >= (uint64_t(1) << 53)) throw std::runtime_error("integer dot product is not exactly representable");
    Mapping factor(a.factor, factor_bytes);
    Digest factor_digest; factor_digest.update(factor.data, factor_bytes);
    if (factor_digest.finish() != a.factor_hash) throw std::runtime_error("factor SHA256 mismatch");
    for (size_t i = 0; i < m * n; ++i) {
        const double value = factor.at(i, a.double_factor);
        if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
            throw std::runtime_error("factor contains a noncanonical balanced residue");
    }
    for (size_t i = 0; i < r; ++i)
        if (factor.at(i * n + i, a.double_factor) == 0) throw std::runtime_error("claimed U11 has a zero diagonal");
    const auto rows = read_order(a.row_order, m), columns = read_order(a.column_order, n);
    std::vector<uint64_t> offset(m + 1, 0);
    const auto count = read_triplets(a, [&](uint32_t row, uint32_t, uint16_t) {
        ++offset[rows.inverse[row] + 1];
    });
    if (count != records) throw std::runtime_error("original input length changed");
    for (size_t i = 1; i <= m; ++i) offset[i] += offset[i - 1];
    std::vector<uint64_t> cursor = offset;
    std::vector<uint32_t> column(records);
    std::vector<uint16_t> value(records);
    read_triplets(a, [&](uint32_t row, uint32_t col, uint16_t entry) {
        const auto position = cursor[rows.inverse[row]]++;
        if (position >= offset[rows.inverse[row] + 1]) throw std::runtime_error("original sparse input changed");
        column[position] = columns.inverse[col]; value[position] = entry;
    });
    cursor.clear(); cursor.shrink_to_fit();
    const auto prepared = Clock::now();
    std::vector<double> L(b * t), U(t * n), C(b * n);
    const std::string temporary = a.residual + ".partial." + std::to_string(getpid());
    std::ofstream residual(temporary, std::ios::binary | std::ios::trunc);
    if (!residual) throw std::runtime_error("cannot open residual output");
    Digest residual_digest;
    uint64_t nonzero = 0, calls = 0, max_absolute = 0;
    uint32_t first_row = 0, first_col = 0, first_value = 0;
    uint32_t first_original = 0, first_product = 0;
    size_t first_factor_row = 0, first_factor_col = 0;
    std::vector<unsigned char> buffer;
    buffer.reserve(10 * 65536);
    auto flush = [&]() {
        residual.write(reinterpret_cast<const char*>(buffer.data()), buffer.size());
        if (!residual) throw std::runtime_error("residual write failed");
        residual_digest.update(buffer.data(), buffer.size()); buffer.clear();
    };
    for (size_t begin = 0; begin < m; begin += b) {
        const size_t height = std::min(b, m - begin);
        std::fill_n(C.data(), height * n, 0.0);
        for (size_t inner = 0; inner < r; inner += t) {
            const size_t width = std::min(t, r - inner);
            for (size_t i = 0; i < height; ++i)
                for (size_t k = 0; k < width; ++k) {
                    const size_t row = begin + i, col = inner + k;
                    L[i * width + k] = col < row ? factor.at(row * n + col, a.double_factor)
                        : (col == row ? 1.0 : 0.0);
                }
            for (size_t k = 0; k < width; ++k)
                for (size_t j = 0; j < n; ++j)
                    U[k * n + j] = j >= inner + k ? factor.at((inner + k) * n + j, a.double_factor) : 0.0;
            cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                static_cast<int>(height), static_cast<int>(n), static_cast<int>(width),
                1.0, L.data(), static_cast<int>(width), U.data(), static_cast<int>(n),
                inner ? 1.0 : 0.0, C.data(), static_cast<int>(n));
            ++calls;
        }
        for (size_t i = 0; i < height * n; ++i) {
            const double x = C[i];
            if (!std::isfinite(x) || x != std::trunc(x) || std::abs(x) > dot_bound)
                throw std::runtime_error("binary64 product violated the exact-integer bound");
            const int64_t integer = static_cast<int64_t>(x);
            max_absolute = std::max(max_absolute, uint64_t(integer < 0 ? -integer : integer));
            int residue = integer % 251;
            if (residue < 0) residue += 251;
            C[i] = residue;
        }
        for (size_t i = 0; i < height; ++i) {
            const size_t row = begin + i;
            for (uint64_t p = offset[row]; p < offset[row + 1]; ++p) {
                const size_t index = i * n + column[p];
                int entry = static_cast<int>(C[index]) - value[p];
                if (entry < 0) entry += 251;
                C[index] = entry;
            }
            for (size_t j = 0; j < n; ++j) {
                const auto entry = static_cast<uint16_t>(C[i * n + j]);
                if (!entry) continue;
                if (!nonzero) {
                    first_row = rows.index[row]; first_col = columns.index[j]; first_value = entry;
                    first_factor_row = row; first_factor_col = j;
                    for (uint64_t p = offset[row]; p < offset[row + 1]; ++p)
                        if (column[p] == j) first_original = (first_original + value[p]) % 251;
                    first_product = (first_original + first_value) % 251;
                }
                ++nonzero;
                const size_t old = buffer.size(); buffer.resize(old + 10);
                put32(buffer.data() + old, rows.index[row]); put32(buffer.data() + old + 4, columns.index[j]);
                buffer[old + 8] = static_cast<unsigned char>(entry);
                buffer[old + 9] = static_cast<unsigned char>(entry >> 8);
                if (buffer.size() == 10 * 65536) flush();
            }
        }
    }
    flush(); residual.close();
    if (!residual || std::rename(temporary.c_str(), a.residual.c_str()))
        throw std::runtime_error("cannot publish complete residual output");
    const auto residual_hash = residual_digest.finish();
    Digest factor_after; factor_after.update(factor.data, factor_bytes);
    if (factor_after.finish() != a.factor_hash) throw std::runtime_error("factor changed during residual verification");
    const auto checked = Clock::now();
    rusage usage{}; getrusage(RUSAGE_SELF, &usage);
    if (uint64_t(usage.ru_maxrss) >= resident_limit) throw std::runtime_error("peak resident memory reached 8 GiB");
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":" << quote(nonzero ? "exact_full_pluq_residual_nonzero" : "exact_full_pluq_residual_zero")
        << ",\"prime\":251,\"rows\":" << m << ",\"cols\":" << n << ",\"claimed_rank\":" << r
        << ",\"factorization_verified\":" << (nonzero ? "false" : "true")
        << ",\"rank_certified_by_full_identity\":" << (nonzero ? "false" : "true")
        << ",\"all_entries_checked\":true,\"entries_checked\":" << uint64_t(m) * n
        << ",\"nonzero_residual_count\":" << nonzero
        << ",\"identity\":\"B[row_order,column_order]=L*U over F_251\""
        << ",\"residual_sign\":\"L*U minus permuted original B\""
        << ",\"rank_recomputed\":false,\"randomized\":false,\"u_diagonal_nonzero\":true"
        << ",\"arithmetic\":\"direct cblas_dgemm binary64; no modular FFLAS calls\""
        << ",\"exact_integer_dot_bound\":" << dot_bound << ",\"maximum_observed_absolute_product\":" << max_absolute
        << ",\"factor_input\":" << quote(a.factor) << ",\"factor_sha256\":" << quote(a.factor_hash)
        << ",\"factor_sha256_verified_before_and_after\":true"
        << ",\"factor_format\":" << quote(a.double_factor ? "float64-le-row-major" : "float32-le-row-major")
        << ",\"input_path\":" << quote(a.input) << ",\"input_sha256\":" << quote(a.input_hash)
        << ",\"input_record_count\":" << records << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"row_order_path\":" << quote(a.row_order) << ",\"row_order_sha256\":" << quote(rows.hash)
        << ",\"column_order_path\":" << quote(a.column_order) << ",\"column_order_sha256\":" << quote(columns.hash)
        << ",\"residual\":{\"path\":" << quote(a.residual) << ",\"sha256\":" << quote(residual_hash)
        << ",\"records\":" << nonzero << ",\"byte_count\":" << 10 * nonzero
        << ",\"format\":\"triplet-u32-u32-u16\",\"coordinate_order\":\"original physical rows and columns\"}"
        << ",\"first_nonzero\":";
    if (nonzero) out << "{\"row\":" << first_row << ",\"column\":" << first_col << ",\"value\":" << first_value
                    << ",\"factor_row\":" << first_factor_row << ",\"factor_column\":" << first_factor_col
                    << ",\"original_matrix_value\":" << first_original << ",\"product_mod_prime\":" << first_product << '}';
    else out << "null";
    out << ",\"row_panel\":" << b << ",\"inner_tile\":" << t << ",\"dgemm_calls\":" << calls
        << ",\"factor_mapped_bytes\":" << factor_bytes << ",\"l_panel_bytes\":" << l_bytes
        << ",\"u_tile_bytes\":" << u_bytes << ",\"output_panel_bytes\":" << c_bytes
        << ",\"sparse_csr_entry_bytes\":" << csr_bytes << ",\"planned_peak_with_workspace_reserve_bytes\":" << planned_peak
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"prepare_seconds\":" << std::chrono::duration<double>(prepared - start).count()
        << ",\"full_residual_seconds\":" << std::chrono::duration<double>(checked - prepared).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(checked - start).count() << "}\n";
    const auto json_temporary = a.output + ".partial." + std::to_string(getpid());
    { std::ofstream json(json_temporary); if (!json || !(json << out.str())) throw std::runtime_error("cannot write result"); }
    if (std::rename(json_temporary.c_str(), a.output.c_str())) throw std::runtime_error("cannot publish result");
    std::cerr << "full deterministic residual: " << nonzero << " nonzero entries of "
              << uint64_t(m) * n << ", " << std::chrono::duration<double>(checked - start).count() << " seconds\n";
}
} // namespace

int main(int argc, char** argv) {
    try { run(parse(argc, argv)); return 0; }
    catch (const std::exception& error) { std::cerr << "nonic-full-factor-residual-engine: " << error.what() << '\n'; return 2; }
}
