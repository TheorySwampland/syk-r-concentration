// Deterministic all-entry verification of a fixed 8901-by-8901 active block.
// No FFLAS/FFPACK dependency: direct binary64 CBLAS, with nonnegative integer
// summands bounded by R*250^2 <= 556312500 < 2^53.
#include <Accelerate/Accelerate.h>
#include <CommonCrypto/CommonDigest.h>
#include <mach-o/dyld.h>
#include <sys/resource.h>
#include <fcntl.h>
#include <unistd.h>

#include <algorithm>
#include <array>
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
constexpr size_t dimension = 8901;
constexpr size_t panel_rows = 256;
constexpr unsigned prime = 251;
constexpr uint64_t array_cap = uint64_t(3) << 30;
constexpr uint64_t peak_cap = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(1) << 30;
constexpr size_t mismatch_sample_limit = 16;
static_assert(sizeof(float) == 4 && sizeof(double) == 8, "IEEE storage widths required");
static_assert(std::numeric_limits<float>::is_iec559
              && std::numeric_limits<double>::is_iec559, "IEEE754 required");
static_assert(uint64_t(dimension) * 250 * 250 == 556312500, "fixed exact-product bound");

class Digest {
    CC_SHA256_CTX state;
public:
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

std::string quote(const std::string& text) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : text) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c < 32)
            out << "\\u" << std::hex << std::setw(4) << std::setfill('0')
                << unsigned(c) << std::dec;
        else out << c;
    }
    return out.str() + '"';
}

uint64_t unsigned_number(const std::string& text) {
    if (text.empty() || text.find_first_not_of("0123456789") != std::string::npos)
        throw std::runtime_error("expected an unsigned decimal integer");
    size_t end = 0;
    const uint64_t value = std::stoull(text, &end);
    if (end != text.size()) throw std::runtime_error("invalid unsigned integer");
    return value;
}

std::string checked_hash(std::string text) {
    if (text.size() != 64) throw std::runtime_error("SHA256 must have 64 hexadecimal characters");
    for (char& c : text) {
        if (c >= 'A' && c <= 'F') c += 'a' - 'A';
        if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f')))
            throw std::runtime_error("invalid SHA256 character");
    }
    return text;
}

std::string absolute_path(const std::string& path) {
    return std::filesystem::weakly_canonical(std::filesystem::absolute(path)).string();
}

uint64_t array_bytes(size_t rows, size_t cols, size_t width) {
    if (rows && cols > std::numeric_limits<size_t>::max() / rows / width)
        throw std::runtime_error("array byte-count overflow");
    const uint64_t bytes = uint64_t(rows) * cols * width;
    if (bytes > array_cap) throw std::runtime_error("one array exceeds the private 3-GiB cap");
    return bytes;
}

uint64_t checked_peak() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF, &usage)) throw std::runtime_error("getrusage failed");
    const uint64_t bytes = static_cast<uint64_t>(usage.ru_maxrss); // macOS reports bytes.
    if (bytes > peak_cap) throw std::runtime_error("actual peak resident memory exceeds 8 GiB");
    return bytes;
}

std::string file_hash(const std::string& path) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open provenance file: " + path);
    std::array<char, 262144> buffer;
    Digest digest;
    while (in) {
        in.read(buffer.data(), buffer.size());
        digest.update(buffer.data(), static_cast<size_t>(in.gcount()));
    }
    if (!in.eof() || in.bad()) throw std::runtime_error("provenance file read failed: " + path);
    return digest.finish();
}

std::string executable_path() {
    uint32_t size = 0;
    _NSGetExecutablePath(nullptr, &size);
    std::vector<char> buffer(size);
    if (_NSGetExecutablePath(buffer.data(), &size))
        throw std::runtime_error("cannot resolve executable path");
    return absolute_path(buffer.data());
}

struct Argument {
    size_t rank = 0;
    bool have_rank = false;
    std::string factor, factor_hash, input, input_hash;
    std::string row_order, row_hash, column_order, column_hash, output;
};

Argument parse(int argc, char** argv) {
    Argument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "Fixed n=8901, prime=251; no arithmetic is performed by --help.\n"
                << "--factor PACKED.f32 --factor-sha256 HASH --rank R\n"
                << "--row-order FULL.u32 --row-order-sha256 HASH\n"
                << "--column-order FULL.u32 --column-order-sha256 HASH\n"
                << "--input PACKED-ACTIVE.f32 --input-sha256 HASH --output FRESH.json\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--rank") {
            const uint64_t rank = unsigned_number(value);
            if (rank > dimension) throw std::runtime_error("rank exceeds fixed dimension 8901");
            a.rank = static_cast<size_t>(rank);
            a.have_rank = true;
        } else if (key == "--factor") a.factor = value;
        else if (key == "--factor-sha256") a.factor_hash = checked_hash(value);
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = checked_hash(value);
        else if (key == "--row-order") a.row_order = value;
        else if (key == "--row-order-sha256") a.row_hash = checked_hash(value);
        else if (key == "--column-order") a.column_order = value;
        else if (key == "--column-order-sha256") a.column_hash = checked_hash(value);
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.have_rank || a.factor.empty() || a.input.empty() || a.row_order.empty()
        || a.column_order.empty() || a.output.empty() || a.factor_hash.empty()
        || a.input_hash.empty() || a.row_hash.empty() || a.column_hash.empty())
        throw std::runtime_error("rank, four inputs, four SHA256 values, and output are required");
    if (std::filesystem::exists(a.output) || std::filesystem::is_symlink(a.output))
        throw std::runtime_error("refusing to overwrite output");
    a.output = absolute_path(a.output);
    for (auto* path : {&a.factor, &a.input, &a.row_order, &a.column_order}) {
        *path = absolute_path(*path);
        if (*path == a.output) throw std::runtime_error("output aliases an input");
    }
    return a;
}

std::vector<uint32_t> read_order(const std::string& path, const std::string& expected) {
    std::array<unsigned char, 4 * dimension> raw;
    std::array<unsigned char, dimension> seen{};
    std::ifstream in(path, std::ios::binary);
    if (!in || !in.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("permutation must contain exactly 8901 uint32 entries: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    if (digest.finish() != expected) throw std::runtime_error("permutation SHA256 mismatch: " + path);
    std::vector<uint32_t> result(dimension);
    for (size_t i = 0; i < dimension; ++i) {
        const auto* b = raw.data() + 4 * i;
        const uint32_t value = uint32_t(b[0]) | (uint32_t(b[1]) << 8)
            | (uint32_t(b[2]) << 16) | (uint32_t(b[3]) << 24);
        if (value >= dimension || seen[value])
            throw std::runtime_error("permutation is not a bijection: " + path);
        seen[value] = 1;
        result[i] = value;
    }
    return result;
}

uint16_t canonical(float value, size_t row, size_t col, const std::string& label) {
    if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
        throw std::runtime_error(label + " has a nonfinite, nonintegral, or unbalanced entry at "
                                 + std::to_string(row) + "," + std::to_string(col));
    const int integer = static_cast<int>(value);
    return static_cast<uint16_t>(integer < 0 ? integer + prime : integer);
}

template<class Consume>
void read_packed(const std::string& path, const std::string& expected, Consume consume) {
    const uint64_t bytes = array_bytes(dimension, dimension, sizeof(float));
    if (std::filesystem::file_size(path) != bytes)
        throw std::runtime_error("packed f32 input has wrong byte length: " + path);
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open packed input: " + path);
    std::vector<float> row(dimension);
    Digest digest;
    for (size_t i = 0; i < dimension; ++i) {
        if (!in.read(reinterpret_cast<char*>(row.data()), dimension * sizeof(float)))
            throw std::runtime_error("short packed input: " + path);
        digest.update(row.data(), dimension * sizeof(float));
        for (size_t j = 0; j < dimension; ++j)
            consume(i, j, canonical(row[j], i, j, path));
        if ((i + 1) % panel_rows == 0) checked_peak();
    }
    if (in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("packed input has trailing bytes or a read error: " + path);
    if (digest.finish() != expected) throw std::runtime_error("packed input SHA256 mismatch: " + path);
}

void publish_fresh(const std::string& path, const std::string& text) {
    const std::string temporary = path + ".partial." + std::to_string(getpid());
    int fd = ::open(temporary.c_str(), O_WRONLY | O_CREAT | O_EXCL, 0600);
    if (fd < 0) throw std::runtime_error("cannot create fresh temporary output");
    try {
        size_t offset = 0;
        while (offset < text.size()) {
            const ssize_t count = ::write(fd, text.data() + offset, text.size() - offset);
            if (count < 0 && errno == EINTR) continue;
            if (count <= 0) throw std::runtime_error("certificate write failed");
            offset += static_cast<size_t>(count);
        }
        if (::fsync(fd)) throw std::runtime_error("certificate fsync failed");
        const int result = ::close(fd);
        fd = -1;
        if (result) throw std::runtime_error("certificate close failed");
        // link() publishes atomically and refuses an existing destination.
        if (::link(temporary.c_str(), path.c_str()))
            throw std::runtime_error("cannot publish certificate without overwriting");
        ::unlink(temporary.c_str());
    } catch (...) {
        if (fd >= 0) ::close(fd);
        ::unlink(temporary.c_str());
        throw;
    }
}

struct Mismatch {
    size_t row, column;
    uint32_t original_row, original_column;
    uint16_t expected, actual;
};

bool run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("packed f32 storage requires a little-endian machine");
    const auto start = Clock::now();
    const uint64_t packed_bytes = array_bytes(dimension, dimension, sizeof(float));
    const uint64_t original_bytes = array_bytes(dimension, dimension, sizeof(uint16_t));
    const uint64_t l_bytes = array_bytes(dimension, a.rank, sizeof(double));
    const uint64_t u_bytes = array_bytes(a.rank, dimension, sizeof(double));
    const uint64_t product_bytes = array_bytes(panel_rows, dimension, sizeof(double));
    const uint64_t auxiliary_allowance = uint64_t(16) << 20;
    const uint64_t planned_base = original_bytes + l_bytes + u_bytes + product_bytes
        + auxiliary_allowance;
    const uint64_t planned_peak = planned_base + workspace_reserve;
    if (planned_peak > peak_cap) throw std::runtime_error("planned peak including workspace reserve exceeds 8 GiB");
    const uint64_t dot_bound = uint64_t(a.rank) * 250 * 250;
    if (dot_bound >= (uint64_t(1) << 53))
        throw std::runtime_error("integer dot-product bound is not below 2^53");
    checked_peak();
    const std::string source_path = absolute_path(__FILE__);
    const std::string source_hash = file_hash(source_path);
    const std::string binary_path = executable_path();
    const std::string binary_hash = file_hash(binary_path);
    const auto rows = read_order(a.row_order, a.row_hash);
    const auto columns = read_order(a.column_order, a.column_hash);
    std::vector<uint16_t> original(dimension * dimension);
    read_packed(a.input, a.input_hash, [&](size_t i, size_t j, uint16_t value) {
        original[i * dimension + j] = value;
    });
    std::vector<double> L(std::max(size_t(1), dimension * a.rank), 0.0);
    std::vector<double> U(std::max(size_t(1), a.rank * dimension), 0.0);
    uint64_t pivot_determinant = 1, nonzero_diagonal_count = 0;
    read_packed(a.factor, a.factor_hash, [&](size_t i, size_t j, uint16_t value) {
        if (j < a.rank && i > j) L[i * a.rank + j] = value;
        if (i < a.rank && j >= i) U[i * dimension + j] = value;
        if (i == j && i < a.rank) {
            if (value) ++nonzero_diagonal_count;
            L[i * a.rank + i] = 1.0;
            pivot_determinant = pivot_determinant * value % prime;
        }
    });
    checked_peak();
    const auto loaded = Clock::now();
    std::vector<double> product(panel_rows * dimension, 0.0);
    std::vector<Mismatch> first;
    first.reserve(mismatch_sample_limit);
    uint64_t mismatches = 0, entries_checked = 0, calls = 0, maximum_sum = 0;
    for (size_t begin = 0; begin < dimension; begin += panel_rows) {
        const size_t height = std::min(panel_rows, dimension - begin);
        if (a.rank) {
            cblas_dgemm(CblasRowMajor, CblasNoTrans, CblasNoTrans,
                        static_cast<int>(height), static_cast<int>(dimension),
                        static_cast<int>(a.rank), 1.0, L.data() + begin * a.rank,
                        static_cast<int>(a.rank), U.data(), static_cast<int>(dimension),
                        0.0, product.data(), static_cast<int>(dimension));
            ++calls;
        } else {
            std::fill_n(product.data(), height * dimension, 0.0);
        }
        checked_peak();
        for (size_t i = 0; i < height; ++i) {
            const size_t row = begin + i;
            const uint16_t* expected_row = original.data() + size_t(rows[row]) * dimension;
            for (size_t j = 0; j < dimension; ++j) {
                const double value = product[i * dimension + j];
                if (!std::isfinite(value) || value != std::trunc(value)
                    || value < 0 || value > static_cast<double>(dot_bound))
                    throw std::runtime_error("dgemm violated exact nonnegative integer bound at "
                                             + std::to_string(row) + "," + std::to_string(j));
                const uint64_t sum = static_cast<uint64_t>(value);
                maximum_sum = std::max(maximum_sum, sum);
                const uint16_t actual = static_cast<uint16_t>(sum % prime);
                const uint16_t expected = expected_row[columns[j]];
                ++entries_checked;
                if (actual == expected) continue;
                ++mismatches;
                if (first.size() < mismatch_sample_limit)
                    first.push_back({row, j, rows[row], columns[j], expected, actual});
            }
        }
    }
    if (entries_checked != uint64_t(dimension) * dimension)
        throw std::runtime_error("incomplete all-entry comparison");
    if (file_hash(source_path) != source_hash)
        throw std::runtime_error("checker source changed during verification");
    const auto finished = Clock::now();
    const uint64_t peak = checked_peak();
    const bool success = mismatches == 0;
    const bool rank_proved = success && nonzero_diagonal_count == a.rank;
    std::ostringstream out;
    out << std::setprecision(12)
        << "{\"status\":" << quote(success ? "exact_factor_identity_verified" : "exact_factor_identity_failed")
        << ",\"prime\":251,\"rows\":8901,\"cols\":8901,\"claimed_rank\":" << a.rank
        << ",\"factor_identity_verified\":" << (success ? "true" : "false")
        << ",\"rank_proof_complete\":" << (rank_proved ? "true" : "false")
        << ",\"exact_rank_candidate\":";
    if (rank_proved) out << a.rank;
    else out << "null";
    out << ",\"scope\":\"the supplied fixed 8901-by-8901 active input only\""
        << ",\"identity\":\"input[row_order,column_order]=L*U modulo 251\""
        << ",\"factor_convention\":\"packed f32; unit L; stored U diagonal; full mathematical gather orders\""
        << ",\"L_shape\":[8901," << a.rank << "],\"U_shape\":[" << a.rank << ",8901]"
        << ",\"L_unit_lower_trapezoidal_by_construction\":true"
        << ",\"U_upper_trapezoidal_by_construction\":true"
        << ",\"u_diagonal_nonzero\":" << (nonzero_diagonal_count == a.rank ? "true" : "false")
        << ",\"nonzero_u_diagonal_count\":" << nonzero_diagonal_count
        << ",\"ordered_pivot_minor_determinant_mod_prime\":" << pivot_determinant
        << ",\"minor_order\":\"first R supplied row_order entries and first R supplied column_order entries\""
        << ",\"row_order_bijective\":true,\"column_order_bijective\":true,\"permutation_bijective\":true"
        << ",\"input_finite_integral_balanced_verified\":true"
        << ",\"factor_finite_integral_balanced_verified\":true"
        << ",\"balanced_interval\":[-125,125],\"product_operand_interval\":[0,250]"
        << ",\"canonicalization\":\"negative balanced entries are increased by 251\""
        << ",\"normalized_residue_valid\":true"
        << ",\"all_entries_checked\":true,\"checked_entries\":" << entries_checked
        << ",\"nonzero_residual_count\":" << mismatches
        << ",\"mismatch_count\":" << mismatches << ",\"first_mismatch\":[";
    for (size_t i = 0; i < first.size(); ++i) {
        if (i) out << ',';
        const auto& item = first[i];
        out << "{\"factor_row\":" << item.row << ",\"factor_column\":" << item.column
            << ",\"input_row\":" << item.original_row << ",\"input_column\":" << item.original_column
            << ",\"expected_mod_prime\":" << item.expected << ",\"product_mod_prime\":" << item.actual
            << ",\"residual_mod_prime\":" << (unsigned(item.actual) + prime - item.expected) % prime << '}';
    }
    auto artifact = [&](const std::string& name, const std::string& path,
                        const std::string& hash, uint64_t bytes, const std::string& format) {
        out << ',' << quote(name) << ":{\"path\":" << quote(path) << ",\"sha256\":" << quote(hash)
            << ",\"byte_count\":" << bytes << ",\"format\":" << quote(format) << '}';
    };
    out << ']';
    artifact("factor", a.factor, a.factor_hash, packed_bytes, "float32-le-row-major");
    artifact("input", a.input, a.input_hash, packed_bytes, "float32-le-row-major");
    artifact("row_order", a.row_order, a.row_hash, 4 * dimension, "uint32-le-no-header");
    artifact("column_order", a.column_order, a.column_hash, 4 * dimension, "uint32-le-no-header");
    out << ",\"all_input_sha256_verified\":true"
        << ",\"source\":{\"path\":" << quote(source_path) << ",\"sha256\":" << quote(source_hash)
        << ",\"hash_scope\":\"source file at execution; unchanged through comparison\"}"
        << ",\"executable\":{\"path\":" << quote(binary_path) << ",\"sha256\":" << quote(binary_hash) << '}'
        << ",\"arithmetic\":\"direct CBLAS dgemm on exact nonnegative binary64 integers, followed by integer modulo 251\""
        << ",\"fflas_used\":false,\"ffpack_used\":false,\"randomized\":false,\"rank_elimination_run\":false"
        << ",\"row_panel\":256,\"dgemm_calls\":" << calls
        << ",\"integer_dot_product_bound\":" << dot_bound
        << ",\"fixed_maximum_dot_product_bound\":556312500"
        << ",\"exact_integer_limit\":9007199254740992,\"product_finite_integer_bound_verified\":true"
        << ",\"maximum_observed_integer_product\":" << maximum_sum
        << ",\"single_array_byte_cap\":" << array_cap << ",\"peak_byte_cap\":" << peak_cap
        << ",\"original_canonical_array_bytes\":" << original_bytes
        << ",\"L_array_bytes\":" << l_bytes << ",\"U_array_bytes\":" << u_bytes
        << ",\"product_tile_bytes\":" << product_bytes
        << ",\"auxiliary_allowance_bytes\":" << auxiliary_allowance
        << ",\"planned_base_bytes\":" << planned_base
        << ",\"workspace_reserve_bytes\":" << workspace_reserve
        << ",\"planned_peak_bytes\":" << planned_peak
        << ",\"peak_resident_bytes\":" << peak << ",\"actual_peak_within_cap\":true"
        << ",\"time_limit_enforcement\":\"parent launcher\""
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"all_entry_comparison_seconds\":" << std::chrono::duration<double>(finished - loaded).count()
        << ",\"elapsed_seconds\":" << std::chrono::duration<double>(finished - start).count() << "}\n";
    checked_peak();
    publish_fresh(a.output, out.str());
    std::cerr << (success ? "exact active-block factor identity verified" : "all-entry LU residual failed")
              << ": rank " << a.rank << ", checked " << entries_checked
              << ", nonzero U pivots " << nonzero_diagonal_count
              << ", mismatches " << mismatches << '\n';
    return success;
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0; // A completed failed identity is reported in the JSON status.
    } catch (const std::exception& error) {
        std::cerr << "nonic-pluq-safe-st-residual-engine: " << error.what() << '\n';
        return 2;
    }
}
