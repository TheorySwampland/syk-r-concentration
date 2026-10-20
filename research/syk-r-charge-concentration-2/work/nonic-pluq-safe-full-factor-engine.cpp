// Generic rectangular PLUQ candidate with the frozen overlap-safe S/T moves.
// One packed float32 matrix; all raw and mathematical permutations are retained.
// Rank certification belongs to the separate sparse, tiled all-entry LU checker.
#include <fflas-ffpack/fflas-ffpack.h>
#include <givaro/modular-balanced.h>
#include <CommonCrypto/CommonDigest.h>
#include <sys/resource.h>
#include <fcntl.h>
#include <unistd.h>
#include <algorithm>
#include <cerrno>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <memory>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

#ifndef FFLAS_COMPILED
#error "This isolated repair preserves the installed compiled FFLAS arithmetic."
#endif

#include "nonic-pluq-safe-st.inl"

namespace {
using Clock = std::chrono::steady_clock;
using Field = Givaro::ModularBalanced<float>;
constexpr unsigned prime = 251;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(2) << 30;
static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "packed factor requires IEEE-754 binary32");

struct Digest {
    CC_SHA256_CTX state;
    Digest() { CC_SHA256_Init(&state); }
    void update(const void* data, size_t bytes) {
        const auto* cursor = static_cast<const unsigned char*>(data);
        while (bytes) {
            const size_t piece = std::min(bytes, size_t(UINT32_MAX));
            CC_SHA256_Update(&state, cursor, static_cast<CC_LONG>(piece));
            cursor += piece;
            bytes -= piece;
        }
    }
    std::string finish() {
        unsigned char raw[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(raw, &state);
        std::ostringstream out;
        for (auto value : raw)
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

uint32_t u32(const unsigned char* raw) {
    return uint32_t(raw[0]) | (uint32_t(raw[1]) << 8)
        | (uint32_t(raw[2]) << 16) | (uint32_t(raw[3]) << 24);
}

void validate_float(float value) {
    if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
        throw std::runtime_error("nonintegral, nonfinite, or nonbalanced float32 field entry");
}

uint64_t bytes_for(size_t rows, size_t columns, size_t element_size) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / element_size)
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * element_size;
    if (bytes > array_limit) throw std::runtime_error("one array exceeds the private 3-GiB cap");
    return bytes;
}

uint64_t resident_bytes() {
    rusage usage{};
    if (getrusage(RUSAGE_SELF, &usage)) throw std::runtime_error("getrusage failed");
    const uint64_t bytes = usage.ru_maxrss;
    if (bytes >= resident_limit) throw std::runtime_error("resident memory reached the 8-GiB cap");
    return bytes;
}

struct ExclusiveOutput {
    int descriptor = -1;
    explicit ExclusiveOutput(const std::string& path) {
        descriptor = ::open(path.c_str(), O_WRONLY | O_CREAT | O_EXCL, 0644);
        if (descriptor < 0) throw std::runtime_error("cannot create fresh output: " + path);
    }
    ~ExclusiveOutput() { if (descriptor >= 0) ::close(descriptor); }
    void write(const void* data, size_t bytes) {
        const auto* cursor = static_cast<const unsigned char*>(data);
        while (bytes) {
            const ssize_t count = ::write(descriptor, cursor, bytes);
            if (count < 0 && errno == EINTR) continue;
            if (count <= 0) throw std::runtime_error("output write failed");
            cursor += count;
            bytes -= size_t(count);
        }
    }
};

struct Artifact {
    std::string path, sha256, format;
    uint64_t bytes = 0;
    size_t rows = 0, columns = 0;
};

void artifact_json(std::ostream& out, const Artifact& artifact) {
    out << "{\"path\":" << quote(artifact.path)
        << ",\"sha256\":" << quote(artifact.sha256)
        << ",\"bytes\":" << artifact.bytes << ",\"byte_count\":" << artifact.bytes
        << ",\"format\":" << quote(artifact.format)
        << ",\"rows\":" << artifact.rows << ",\"cols\":" << artifact.columns << '}';
}

struct Argument {
    size_t rows = 0, cols = 0;
    std::string input, input_hash, prefix, output;
};

uint64_t number(const std::string& value) {
    if (value.empty() || value[0] == '-') throw std::runtime_error("expected unsigned integer");
    size_t end = 0;
    const auto result = std::stoull(value, &end);
    if (end != value.size()) throw std::runtime_error("invalid unsigned integer");
    return result;
}

void validate_hash(const std::string& hash) {
    if (hash.size() != 64 || hash.find_first_not_of("0123456789abcdef") != std::string::npos)
        throw std::runtime_error("expected lowercase SHA256 digest");
}

Argument parse(int argc, char** argv) {
    Argument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--rows M --cols N --prime 251 --input TRIPLET --input-sha256 HASH\n"
                << "--artifact-prefix NEW_PREFIX --output NEW_JSON\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--rows") a.rows = number(value);
        else if (key == "--cols") a.cols = number(value);
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--artifact-prefix") a.prefix = value;
        else if (key == "--output") a.output = value;
        else if (key == "--prime") {
            if (number(value) != prime) throw std::runtime_error("prime is fixed at 251");
        } else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.rows || !a.cols || a.rows > INT32_MAX || a.cols > INT32_MAX)
        throw std::runtime_error("positive dimensions within the BLAS/index range are required");
    if (a.input.empty() || a.prefix.empty() || a.output.empty())
        throw std::runtime_error("all input and output paths are required");
    validate_hash(a.input_hash);
    a.input = std::filesystem::absolute(a.input).string();
    a.prefix = std::filesystem::absolute(a.prefix).string();
    a.output = std::filesystem::absolute(a.output).string();
    std::vector<std::string> paths = {std::filesystem::weakly_canonical(a.input).string()};
    for (const auto& path : {
            a.output, a.prefix + "-factor.f32", a.prefix + "-row-lapack.u32",
            a.prefix + "-column-lapack.u32", a.prefix + "-row-order.u32",
            a.prefix + "-column-order.u32"}) {
        if (std::filesystem::exists(path) || std::filesystem::is_symlink(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto normalized = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), normalized) != paths.end())
            throw std::runtime_error("output aliases an input or another output");
        if (!std::filesystem::is_directory(std::filesystem::path(path).parent_path()))
            throw std::runtime_error("output parent does not exist");
        paths.push_back(normalized);
    }
    return a;
}

struct InputInfo { uint64_t records = 0, nonzero = 0; };

InputInfo load_original(const Argument& a, const Field& F, float* matrix) {
    std::ifstream input(a.input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open original sparse matrix");
    std::vector<unsigned char> buffer(10 * 65536);
    Digest digest;
    InputInfo info;
    while (input) {
        input.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(input.gcount());
        if (bytes % 10) throw std::runtime_error("original matrix ends inside a packed triplet");
        digest.update(buffer.data(), bytes);
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const uint32_t row = u32(buffer.data() + offset);
            const uint32_t column = u32(buffer.data() + offset + 4);
            const unsigned value = unsigned(buffer[offset + 8])
                | (unsigned(buffer[offset + 9]) << 8);
            if (row >= a.rows || column >= a.cols)
                throw std::runtime_error("triplet index out of range");
            if (value >= prime)
                throw std::runtime_error("binary value is not a canonical field residue");
            float element;
            F.init(element, uint32_t(value));
            // Same binary triplet rule as frozen read_matrix: add duplicates in F_251.
            F.addin(matrix[size_t(row) * a.cols + column], element);
            ++info.records;
        }
    }
    if (!input.eof() || digest.finish() != a.input_hash)
        throw std::runtime_error("original input read or SHA256 mismatch");
    for (size_t i = 0; i < a.rows * a.cols; ++i)
        if (!F.isZero(matrix[i])) ++info.nonzero;
    return info;
}

void validate_bijection(const std::vector<size_t>& order) {
    std::vector<unsigned char> seen(order.size(), 0);
    for (auto value : order) {
        if (value >= order.size() || seen[value])
            throw std::runtime_error("decoded permutation is not a bijection");
        seen[value] = 1;
    }
}

Artifact write_order(const std::string& path, const std::vector<size_t>& values) {
    std::vector<unsigned char> raw(4 * values.size());
    for (size_t i = 0; i < values.size(); ++i) {
        if (values[i] >= values.size()) throw std::runtime_error("permutation index exceeds its dimension");
        for (unsigned byte = 0; byte < 4; ++byte)
            raw[4 * i + byte] = static_cast<unsigned char>(values[i] >> (8 * byte));
    }
    ExclusiveOutput output(path);
    output.write(raw.data(), raw.size());
    Digest digest;
    digest.update(raw.data(), raw.size());
    return {path, digest.finish(), "uint32-le", uint64_t(raw.size()), values.size(), 1};
}

Artifact write_factor(const std::string& path, const float* matrix, size_t rows, size_t cols) {
    ExclusiveOutput output(path);
    Digest digest;
    for (size_t i = 0; i < rows; ++i) {
        const auto* row = matrix + i * cols;
        for (size_t j = 0; j < cols; ++j) validate_float(row[j]);
        output.write(row, cols * sizeof(float));
        digest.update(row, cols * sizeof(float));
    }
    return {path, digest.finish(), "float32-le-row-major",
            bytes_for(rows, cols, sizeof(float)), rows, cols};
}

void run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian machine required");
    const size_t m = a.rows, n = a.cols;
    const uint64_t matrix_bytes = bytes_for(m, n, sizeof(float));
    // Safe S is at most floor(M/2)*N elements. Its buffer is released before
    // the next recursion or safe T; ordinary R3*R2 temporaries are smaller.
    const uint64_t safe_temporary_bound = bytes_for(m / 2, n, sizeof(float));
    const uint64_t auxiliary_bytes = 64 * (uint64_t(m) + n) + (uint64_t(8) << 20);
    const uint64_t base_plan = matrix_bytes + safe_temporary_bound + auxiliary_bytes;
    const uint64_t planned_peak = base_plan + workspace_reserve;
    if (planned_peak >= resident_limit)
        throw std::runtime_error("planned peak including workspace reserve reaches 8 GiB");
    const auto started = Clock::now();
    const Field F(prime);
    auto delete_array = [](float* data) { FFLAS::fflas_delete(data); };
    std::unique_ptr<float, decltype(delete_array)> matrix(
        FFLAS::fflas_new(F, m * n), delete_array);
    if (!matrix) throw std::runtime_error("matrix allocation failed");
    std::fill_n(matrix.get(), m * n, F.zero);
    const auto input = load_original(a, F, matrix.get());
    const auto loaded = Clock::now();
    resident_bytes();
    std::vector<size_t> P(m), Q(n), rows(m), columns(n);
    nonic_safe_st::statistics = {};
    // The entry and all four recursive sites use the same frozen local body.
    const size_t rank = FFPACK::_PLUQ_nonic_safe_st(
        F, FFLAS::FflasNonUnit, m, n, matrix.get(), n,
        P.data(), Q.data(), size_t(256));
    const auto ranked = Clock::now();
    if (rank > std::min(m, n)) throw std::runtime_error("candidate rank exceeds matrix dimensions");
    const auto& counters = nonic_safe_st::statistics;
    if (!counters.entered_calls || counters.completed_calls != counters.entered_calls || counters.depth != 0)
        throw std::runtime_error("unique local recursive entry was not completed");
    // Some rectangular/basecase inputs need no S or T move; report their counters
    // without requiring a nonzero count for every generic input.
    resident_bytes();
    for (const auto value : P) if (value >= m) throw std::runtime_error("raw P index out of range");
    for (const auto value : Q) if (value >= n) throw std::runtime_error("raw Q index out of range");
    FFPACK::LAPACKPerm2MathPerm(rows.data(), P.data(), m);
    FFPACK::LAPACKPerm2MathPerm(columns.data(), Q.data(), n);
    validate_bijection(rows);
    validate_bijection(columns);
    unsigned determinant = 1;
    for (size_t i = 0; i < rank; ++i) {
        const float value = matrix.get()[i * n + i];
        validate_float(value);
        if (!value) throw std::runtime_error("candidate U diagonal contains zero");
        const unsigned canonical = (int(value) + int(prime)) % prime;
        determinant = determinant * canonical % prime;
    }
    const auto factor = write_factor(a.prefix + "-factor.f32", matrix.get(), m, n);
    const auto row_lapack = write_order(a.prefix + "-row-lapack.u32", P);
    const auto column_lapack = write_order(a.prefix + "-column-lapack.u32", Q);
    const auto row_order = write_order(a.prefix + "-row-order.u32", rows);
    const auto column_order = write_order(a.prefix + "-column-order.u32", columns);
    const auto written = Clock::now();
    const auto peak = resident_bytes();
    std::ostringstream out;
    out << std::setprecision(12)
        << "{\"status\":\"candidate_factor_saved\",\"prime\":251"
        << ",\"rows\":" << m << ",\"cols\":" << n
        << ",\"rank\":" << rank << ",\"nullity\":" << n - rank
        << ",\"left_nullity\":" << m - rank << ",\"right_nullity\":" << n - rank
        << ",\"rank_certified\":false,\"all_entry_residual_pending\":true"
        << ",\"scope\":\"generic rectangular candidate; independent full residual required\""
        << ",\"entry_function\":\"FFPACK::_PLUQ_nonic_safe_st\""
        << ",\"direct_unique_recursive_entry\":true,\"recursive_call_sites\":4"
        << ",\"compiled_fflas_arithmetic_preserved\":true"
        << ",\"permutation_index_algebra_preserved\":true"
        << ",\"basecase\":\"original PLUQ_basecaseCrout\",\"basecase_threshold\":256"
        << ",\"leading_dimension\":" << n
        << ",\"field_storage\":\"float\",\"storage_bits\":32"
        << ",\"input_path\":" << quote(a.input) << ",\"input_sha256\":" << quote(a.input_hash)
        << ",\"input_format\":\"triplet-u32-u32-u16\",\"input_sha256_verified\":true"
        << ",\"input_record_count\":" << input.records << ",\"matrix_nonzero_count\":" << input.nonzero
        << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"permutation_bijective\":true,\"normalized_residue_valid\":true"
        << ",\"nonzero_u_diagonal_count\":" << rank
        << ",\"candidate_minor_determinant_mod_prime\":" << determinant
        << ",\"minor_order\":\"row_order[0:rank],column_order[0:rank]; no sign correction\""
        << ",\"factor_convention\":\"unit lower L and stored upper U; candidate A[row_order,column_order]=L*U\""
        << ",\"factor\":";
    artifact_json(out, factor);
    out << ",\"row_lapack\":";
    artifact_json(out, row_lapack);
    out << ",\"column_lapack\":";
    artifact_json(out, column_lapack);
    out << ",\"row_order\":";
    artifact_json(out, row_order);
    out << ",\"column_order\":";
    artifact_json(out, column_order);
    out << ",\"counters\":{\"entered_calls\":" << counters.entered_calls
        << ",\"completed_calls\":" << counters.completed_calls
        << ",\"basecase_calls\":" << counters.basecase_calls
        << ",\"maximum_depth\":" << counters.maximum_depth
        << ",\"safe_s_calls\":" << counters.safe_s_calls
        << ",\"safe_t_calls\":" << counters.safe_t_calls
        << ",\"s_assigned_entries\":" << counters.s_assigned_entries
        << ",\"t_assigned_entries\":" << counters.t_assigned_entries << '}'
        << ",\"matrix_storage_bytes\":" << matrix_bytes
        << ",\"factor_streamed_without_full_copy\":true"
        << ",\"single_array_byte_cap\":" << array_limit
        << ",\"safe_move_temporary_bound_bytes\":" << safe_temporary_bound
        << ",\"planned_peak_base_array_bytes\":" << base_plan
        << ",\"backend_workspace_reserve_bytes\":" << workspace_reserve
        << ",\"backend_workspace_reserve_is_estimate\":true"
        << ",\"planned_peak_bytes\":" << planned_peak
        << ",\"measured_resident_byte_cap\":" << resident_limit
        << ",\"peak_resident_bytes\":" << peak
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - started).count()
        << ",\"factor_seconds\":" << std::chrono::duration<double>(ranked - loaded).count()
        << ",\"validation_and_write_seconds\":" << std::chrono::duration<double>(written - ranked).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(written - started).count() << "}\n";
    ExclusiveOutput certificate(a.output);
    const auto text = out.str();
    certificate.write(text.data(), text.size());
    std::cerr << "safe-S/T PLUQ candidate rank " << rank << '/' << std::min(m, n)
              << " for " << m << 'x' << n << "; independent all-entry residual pending\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-pluq-safe-full-factor-engine: " << error.what() << '\n';
        return 2;
    }
}
