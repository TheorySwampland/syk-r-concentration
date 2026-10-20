// One fixed 8901-square PLUQ candidate with overlap-safe S/T matrix moves.
// Preserve original lda=17802 and every top-row padding entry from the same B.
// Rank certification belongs to the separate all-entry integer LU checker.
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
constexpr size_t active_size = 8901;
constexpr size_t original_size = 17802;
constexpr size_t original_stride = 17802;
constexpr unsigned prime = 251;
constexpr uint64_t array_limit = uint64_t(3) << 30;
constexpr uint64_t resident_limit = uint64_t(8) << 30;
constexpr uint64_t workspace_reserve = uint64_t(2) << 30;
constexpr const char* fixed_original_sha256 =
    "8b1523a2526853f02175fbca041f19c97f7436fa680913424841554b43ea2ab0";
constexpr const char* fixed_active_sha256 =
    "386c9e2ef360ccdf1c6707aefea1d6d387a06b24c7498436281078097ed7392b";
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
    std::string input, input_hash, active_input, active_hash, prefix, output;
};

Argument parse(int argc, char** argv) {
    Argument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--input ORIGINAL_B.bin --input-sha256 HASH\n"
                << "--active-input FIXED_8901.f32 --active-input-sha256 HASH\n"
                << "--artifact-prefix NEW_PREFIX --output NEW_JSON [--prime 251]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--active-input") a.active_input = value;
        else if (key == "--active-input-sha256") a.active_hash = value;
        else if (key == "--artifact-prefix") a.prefix = value;
        else if (key == "--output") a.output = value;
        else if (key == "--prime") {
            if (value != "251") throw std::runtime_error("prime is fixed at 251");
        } else throw std::runtime_error("unknown option: " + key);
    }
    if (a.input.empty() || a.active_input.empty() || a.prefix.empty() || a.output.empty())
        throw std::runtime_error("all input and output paths are required");
    if (a.input_hash != fixed_original_sha256 || a.active_hash != fixed_active_sha256)
        throw std::runtime_error("this executable accepts only the fixed original B and failed child snapshot");
    a.input = std::filesystem::absolute(a.input).string();
    a.active_input = std::filesystem::absolute(a.active_input).string();
    a.prefix = std::filesystem::absolute(a.prefix).string();
    a.output = std::filesystem::absolute(a.output).string();
    std::vector<std::string> paths = {
        std::filesystem::weakly_canonical(a.input).string(),
        std::filesystem::weakly_canonical(a.active_input).string()
    };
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

std::pair<uint64_t, uint64_t> load_original(const Argument& a, const Field& F, float* matrix) {
    std::ifstream input(a.input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open original sparse B");
    std::vector<unsigned char> buffer(10 * 65536);
    Digest digest;
    uint64_t records = 0, retained_records = 0;
    while (input) {
        input.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(input.gcount());
        if (bytes % 10) throw std::runtime_error("original B ends inside a packed triplet");
        digest.update(buffer.data(), bytes);
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const uint32_t row = u32(buffer.data() + offset);
            const uint32_t column = u32(buffer.data() + offset + 4);
            const unsigned value = unsigned(buffer[offset + 8])
                | (unsigned(buffer[offset + 9]) << 8);
            if (row >= original_size || column >= original_size || value >= prime)
                throw std::runtime_error("invalid canonical original B triplet");
            ++records;
            if (row < active_size) {
                float element;
                F.init(element, value);
                F.addin(matrix[row * original_stride + column], element);
                ++retained_records;
            }
        }
    }
    if (!input.eof() || digest.finish() != a.input_hash)
        throw std::runtime_error("original B input read or SHA256 mismatch");
    return {records, retained_records};
}

std::string matrix_piece_hash(const float* matrix, size_t first_column, size_t width) {
    Digest digest;
    for (size_t i = 0; i < active_size; ++i)
        digest.update(matrix + i * original_stride + first_column, width * sizeof(float));
    return digest.finish();
}

void verify_active_snapshot(const Argument& a, const float* matrix) {
    std::ifstream input(a.active_input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open fixed active snapshot");
    std::vector<float> row(active_size);
    Digest digest;
    for (size_t i = 0; i < active_size; ++i) {
        if (!input.read(reinterpret_cast<char*>(row.data()), active_size * sizeof(float)))
            throw std::runtime_error("fixed active snapshot has wrong byte length");
        digest.update(row.data(), active_size * sizeof(float));
        for (size_t j = 0; j < active_size; ++j) {
            validate_float(row[j]);
            if (row[j] != matrix[i * original_stride + j])
                throw std::runtime_error("reconstructed original active block differs from the fixed snapshot");
        }
    }
    if (input.peek() != std::char_traits<char>::eof() || digest.finish() != a.active_hash)
        throw std::runtime_error("fixed active snapshot length or SHA256 mismatch");
    if (matrix_piece_hash(matrix, 0, active_size) != a.active_hash)
        throw std::runtime_error("active original B bytes do not match the fixed snapshot hash");
}

void validate_bijection(const std::vector<size_t>& order) {
    std::vector<unsigned char> seen(active_size, 0);
    for (auto value : order) {
        if (value >= active_size || seen[value])
            throw std::runtime_error("decoded permutation is not a bijection");
        seen[value] = 1;
    }
}

Artifact write_order(const std::string& path, const std::vector<size_t>& values) {
    std::vector<unsigned char> raw(4 * values.size());
    for (size_t i = 0; i < values.size(); ++i) {
        if (values[i] >= active_size) throw std::runtime_error("permutation index exceeds fixed dimension");
        for (unsigned byte = 0; byte < 4; ++byte)
            raw[4 * i + byte] = static_cast<unsigned char>(values[i] >> (8 * byte));
    }
    ExclusiveOutput output(path);
    output.write(raw.data(), raw.size());
    Digest digest;
    digest.update(raw.data(), raw.size());
    return {path, digest.finish(), "uint32-le", uint64_t(raw.size()), values.size(), 1};
}

Artifact write_factor(const std::string& path, const float* matrix) {
    ExclusiveOutput output(path);
    Digest digest;
    for (size_t i = 0; i < active_size; ++i) {
        const auto* row = matrix + i * original_stride;
        for (size_t j = 0; j < active_size; ++j) validate_float(row[j]);
        output.write(row, active_size * sizeof(float));
        digest.update(row, active_size * sizeof(float));
    }
    return {path, digest.finish(), "float32-le-row-major",
            bytes_for(active_size, active_size, sizeof(float)), active_size, active_size};
}

void run(const Argument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("little-endian machine required");
    const uint64_t matrix_bytes = bytes_for(active_size, original_stride, sizeof(float));
    const uint64_t packed_bytes = bytes_for(active_size, active_size, sizeof(float));
    const uint64_t auxiliary_bytes = 64 * uint64_t(original_size) + (uint64_t(8) << 20);
    const uint64_t base_plan = matrix_bytes + packed_bytes + auxiliary_bytes;
    const uint64_t planned_peak = base_plan + workspace_reserve;
    if (planned_peak >= resident_limit)
        throw std::runtime_error("planned peak including workspace reserve reaches 8 GiB");
    const auto started = Clock::now();
    const Field F(prime);
    auto delete_array = [](float* data) { FFLAS::fflas_delete(data); };
    std::unique_ptr<float, decltype(delete_array)> matrix(
        FFLAS::fflas_new(F, active_size * original_stride), delete_array);
    std::fill_n(matrix.get(), active_size * original_stride, F.zero);
    const auto [original_records, retained_records] = load_original(a, F, matrix.get());
    verify_active_snapshot(a, matrix.get());
    const auto padding_hash = matrix_piece_hash(matrix.get(), active_size, original_size - active_size);
    const auto loaded = Clock::now();
    resident_bytes();
    std::vector<size_t> P(active_size), Q(active_size), rows(active_size), columns(active_size);
    nonic_safe_st::statistics = {};
    // Direct unique entry; the local body names this same entry in all four recursive calls.
    const size_t rank = FFPACK::_PLUQ_nonic_safe_st(
        F, FFLAS::FflasNonUnit, active_size, active_size,
        matrix.get(), original_stride, P.data(), Q.data(), size_t(256));
    const auto ranked = Clock::now();
    if (rank > active_size) throw std::runtime_error("candidate rank exceeds fixed dimension");
    const auto& counters = nonic_safe_st::statistics;
    if (counters.entered_calls <= 1 || !counters.safe_s_calls || !counters.safe_t_calls
        || counters.completed_calls != counters.entered_calls || counters.depth != 0)
        throw std::runtime_error("unique recursive entry or local safe S/T paths were not completed");
    resident_bytes();
    FFPACK::LAPACKPerm2MathPerm(rows.data(), P.data(), active_size);
    FFPACK::LAPACKPerm2MathPerm(columns.data(), Q.data(), active_size);
    validate_bijection(rows);
    validate_bijection(columns);
    if (matrix_piece_hash(matrix.get(), active_size, original_size - active_size) != padding_hash)
        throw std::runtime_error("fixed original row padding was modified");
    unsigned determinant = 1;
    for (size_t i = 0; i < rank; ++i) {
        const float value = matrix.get()[i * original_stride + i];
        validate_float(value);
        if (!value) throw std::runtime_error("candidate U diagonal contains zero");
        const unsigned canonical = (int(value) + int(prime)) % prime;
        determinant = determinant * canonical % prime;
    }
    const auto factor = write_factor(a.prefix + "-factor.f32", matrix.get());
    const auto row_lapack = write_order(a.prefix + "-row-lapack.u32", P);
    const auto column_lapack = write_order(a.prefix + "-column-lapack.u32", Q);
    const auto row_order = write_order(a.prefix + "-row-order.u32", rows);
    const auto column_order = write_order(a.prefix + "-column-order.u32", columns);
    const auto written = Clock::now();
    const auto peak = resident_bytes();
    std::ostringstream out;
    out << std::setprecision(12)
        << "{\"status\":\"candidate_factor_saved\",\"prime\":251"
        << ",\"rows\":" << active_size << ",\"cols\":" << active_size
        << ",\"rank\":" << rank << ",\"nullity\":" << active_size - rank
        << ",\"rank_certified\":false,\"all_entry_residual_pending\":true"
        << ",\"scope\":\"fixed original 8901-square child only; no whole-B rank claim\""
        << ",\"entry_function\":\"FFPACK::_PLUQ_nonic_safe_st\""
        << ",\"direct_unique_recursive_entry\":true,\"recursive_call_sites\":4"
        << ",\"compiled_fflas_arithmetic_preserved\":true"
        << ",\"permutation_index_algebra_preserved\":true"
        << ",\"basecase\":\"original PLUQ_basecaseCrout\",\"basecase_threshold\":256"
        << ",\"source_dimension\":" << original_size << ",\"leading_dimension\":" << original_stride
        << ",\"field_storage\":\"float\",\"storage_bits\":32"
        << ",\"input_path\":" << quote(a.input) << ",\"input_sha256\":" << quote(a.input_hash)
        << ",\"input_record_count\":" << original_records
        << ",\"retained_top_row_record_count\":" << retained_records
        << ",\"active_input_path\":" << quote(a.active_input)
        << ",\"active_input_sha256\":" << quote(a.active_hash)
        << ",\"active_input_entrywise_match\":true,\"active_input_hash_match\":true"
        << ",\"original_top_rows_and_padding_loaded\":true,\"padding_unchanged\":true"
        << ",\"padding_sha256\":" << quote(padding_hash)
        << ",\"permutation_bijective\":true,\"normalized_residue_valid\":true"
        << ",\"nonzero_u_diagonal_count\":" << rank
        << ",\"candidate_minor_determinant_mod_prime\":" << determinant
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
        << ",\"single_array_byte_cap\":" << array_limit
        << ",\"planned_peak_base_array_bytes\":" << base_plan
        << ",\"backend_workspace_reserve_bytes\":" << workspace_reserve
        << ",\"backend_workspace_reserve_is_estimate\":true"
        << ",\"planned_peak_bytes\":" << planned_peak
        << ",\"measured_resident_byte_cap\":" << resident_limit
        << ",\"peak_resident_bytes\":" << peak
        << ",\"load_and_fixed_input_check_seconds\":"
        << std::chrono::duration<double>(loaded - started).count()
        << ",\"factor_seconds\":" << std::chrono::duration<double>(ranked - loaded).count()
        << ",\"validation_and_write_seconds\":" << std::chrono::duration<double>(written - ranked).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(written - started).count() << "}\n";
    ExclusiveOutput certificate(a.output);
    const auto text = out.str();
    certificate.write(text.data(), text.size());
    std::cerr << "fixed safe-S/T PLUQ candidate rank " << rank << '/' << active_size
              << "; independent all-entry residual pending\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        run(parse(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-pluq-safe-st-engine: " << error.what() << '\n';
        return 2;
    }
}
