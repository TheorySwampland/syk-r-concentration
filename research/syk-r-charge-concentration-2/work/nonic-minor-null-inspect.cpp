// Inspect a retained deficient factor; this executable never factors a matrix.
// Factorization is performed separately by the unchanged frozen rank wrapper.
// The one-column triangular solve and original sparse M*v use integer residues.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
struct InspectArgument {
    size_t size = 0, dimension = 0, rank = 0;
    std::string factor, factor_hash, input, input_hash, rows, columns, order;
    std::string vector_output, residual_output, output;
    std::string source_hash, backend_hash, factor_certificate_hash, rank_certificate_hash;
};

InspectArgument inspect_argument(int argc, char** argv) {
    InspectArgument a;
    bool have_rank = false;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout << "--size N --minor-size D --rank S --factor-input F --factor-sha256 H\n"
                << "--input ORIGINAL_B --input-sha256 H --pivot-rows R.u32 --pivot-columns C.u32\n"
                << "--column-order Q.u32 --vector-output V.u16 --residual-output RES.u16 --output JSON\n"
                << "[--source-sha256 H --backend-sha256 H --factor-certificate-sha256 H"
                << " --rank-certificate-sha256 H]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--size") a.size = number(value);
        else if (key == "--minor-size") a.dimension = number(value);
        else if (key == "--rank") { a.rank = number(value); have_rank = true; }
        else if (key == "--factor-input") a.factor = value;
        else if (key == "--factor-sha256") a.factor_hash = value;
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--pivot-rows") a.rows = value;
        else if (key == "--pivot-columns") a.columns = value;
        else if (key == "--column-order") a.order = value;
        else if (key == "--vector-output") a.vector_output = value;
        else if (key == "--residual-output") a.residual_output = value;
        else if (key == "--output") a.output = value;
        else if (key == "--source-sha256") a.source_hash = value;
        else if (key == "--backend-sha256") a.backend_hash = value;
        else if (key == "--factor-certificate-sha256") a.factor_certificate_hash = value;
        else if (key == "--rank-certificate-sha256") a.rank_certificate_hash = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!have_rank || !a.dimension || a.dimension > a.size || a.rank >= a.dimension
        || a.size > UINT32_MAX)
        throw std::runtime_error("require 0 <= rank < minor-size <= size <= UINT32_MAX");
    if (a.input_hash.size() != 64 || a.factor_hash.size() != 64)
        throw std::runtime_error("input and factor SHA256 are required");
    for (const auto& hash : {a.source_hash, a.backend_hash,
                            a.factor_certificate_hash, a.rank_certificate_hash})
        if (!hash.empty() && hash.size() != 64)
            throw std::runtime_error("metadata SHA256 must have 64 characters");
    std::vector<std::string> paths;
    for (const auto& path : {a.factor, a.input, a.rows, a.columns, a.order}) {
        if (path.empty()) throw std::runtime_error("every input path is required");
        paths.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (const auto& path : {a.vector_output, a.residual_output, a.output}) {
        if (path.empty()) throw std::runtime_error("every output path is required");
        if (std::filesystem::exists(path) || std::filesystem::is_symlink(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto normalized = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), normalized) != paths.end())
            throw std::runtime_error("outputs must differ from every input and output");
        paths.push_back(normalized);
    }
    return a;
}

struct Index {
    std::vector<size_t> value, inverse;
    std::string hash;
};

Index read_index(const std::string& path, size_t length, size_t bound) {
    std::ifstream input(path, std::ios::binary);
    std::vector<unsigned char> raw(4 * length);
    if (!input || !input.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || input.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("wrong index file length: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    Index result;
    result.hash = digest.finish();
    result.inverse.assign(bound, bound);
    for (size_t i = 0; i < length; ++i) {
        const size_t value = read32(raw.data() + 4 * i);
        if (value >= bound || result.inverse[value] != bound)
            throw std::runtime_error("invalid or repeated index: " + path);
        result.value.push_back(value);
        result.inverse[value] = i;
    }
    return result;
}

unsigned canonical(float value) {
    if (!std::isfinite(value) || value != std::trunc(value) || value < -125 || value > 125)
        throw std::runtime_error("factor entry is not a balanced integral F_251 element");
    const int integer = static_cast<int>(value);
    return integer < 0 ? integer + 251 : integer;
}

unsigned inverse(unsigned value) {
    if (!value) throw std::runtime_error("retained U11 has a zero pivot");
    unsigned result = 1, exponent = 249;
    while (exponent) {
        if (exponent & 1) result = result * value % 251;
        value = value * value % 251;
        exponent >>= 1;
    }
    return result;
}

std::string write_residue(const std::string& path, const std::vector<unsigned>& values) {
    std::string bytes(2 * values.size(), '\0');
    for (size_t i = 0; i < values.size(); ++i) {
        bytes[2 * i] = static_cast<char>(values[i] & 255);
        bytes[2 * i + 1] = static_cast<char>(values[i] >> 8);
    }
    Digest digest;
    digest.update(bytes.data(), bytes.size());
    write_result(path, bytes);
    return digest.finish();
}

struct DeleteFactor {
    void operator()(float* data) const { FFLAS::fflas_delete(data); }
};

void inspect(const InspectArgument& a) {
    const size_t n = a.size, d = a.dimension, s = a.rank;
    if (d > matrix_hard_limit / sizeof(float) / d)
        throw std::runtime_error("retained factor exceeds the 2-GiB matrix cap");
    const uint64_t factor_bytes = uint64_t(d) * d * sizeof(float);
    const auto start = Clock::now();
    const auto rows = read_index(a.rows, d, n);
    const auto columns = read_index(a.columns, d, n);
    const auto order = read_index(a.order, d, d);
    Givaro::ModularBalanced<float> F(251);
    std::unique_ptr<float, DeleteFactor> factor(FFLAS::fflas_new(F, d * d));
    Argument read_argument;
    read_argument.rows = d;
    read_argument.cols = d;
    read_argument.input = a.factor;
    read_argument.expected_factor_digest = a.factor_hash;
    read_factor(read_argument, factor.get());
    const auto loaded = Clock::now();

    // M[p,q]=L U. Pick z_s=1, every other free z_j=0, and solve U*z=0.
    // All arithmetic below is exact unsigned integer arithmetic modulo 251.
    std::vector<unsigned> factor_vector(d, 0), vector(d, 0), residual(d, 0);
    factor_vector[s] = 1;
    for (size_t i = s; i-- > 0;) {
        const float* row = factor.get() + i * d;
        uint64_t sum = canonical(row[s]);
        for (size_t j = i + 1; j < s; ++j)
            sum += uint64_t(canonical(row[j])) * factor_vector[j];
        factor_vector[i] = ((251 - sum % 251) * inverse(canonical(row[i]))) % 251;
    }
    std::vector<unsigned> upper_residual(s, 0);
    size_t upper_residual_nonzero = 0;
    for (size_t i = 0; i < s; ++i) {
        const float* row = factor.get() + i * d;
        uint64_t sum = canonical(row[s]);
        for (size_t j = i; j < s; ++j)
            sum += uint64_t(canonical(row[j])) * factor_vector[j];
        upper_residual[i] = sum % 251;
        upper_residual_nonzero += upper_residual[i] != 0;
    }
    for (size_t j = 0; j < d; ++j) vector[order.value[j]] = factor_vector[j];
    if (vector[order.value[s]] != 1)
        throw std::runtime_error("candidate normalization failed");
    factor.reset();
    const auto solved = Clock::now();

    // Re-read ORIGINAL B, selecting supplied R and C. No extracted matrix,
    // floating GEMV, or factor data participates in this residual calculation.
    std::ifstream input(a.input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open original sparse B");
    Digest input_digest;
    uint64_t records = 0, selected_records = 0;
    std::vector<unsigned char> raw(10 * 65536);
    while (input) {
        input.read(reinterpret_cast<char*>(raw.data()), raw.size());
        const size_t bytes = static_cast<size_t>(input.gcount());
        input_digest.update(raw.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial sparse triplet");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const size_t original_row = read32(raw.data() + offset);
            const size_t original_column = read32(raw.data() + offset + 4);
            const unsigned value = read16(raw.data() + offset + 8);
            if (original_row >= n || original_column >= n || value >= 251)
                throw std::runtime_error("invalid original sparse B record");
            ++records;
            const size_t i = rows.inverse[original_row], j = columns.inverse[original_column];
            if (i < d && j < d) {
                residual[i] = (residual[i] + value * vector[j]) % 251;
                ++selected_records;
            }
        }
    }
    if (!input.eof()) throw std::runtime_error("original sparse B read failed");
    if (input_digest.finish() != a.input_hash)
        throw std::runtime_error("original sparse B SHA256 mismatch");
    const auto checked = Clock::now();
    size_t vector_nonzero = 0, residual_nonzero = 0;
    std::vector<size_t> first_nonzero;
    for (size_t i = 0; i < d; ++i) {
        vector_nonzero += vector[i] != 0;
        if (residual[i]) {
            ++residual_nonzero;
            if (first_nonzero.size() < 32) first_nonzero.push_back(i);
        }
    }
    const std::string vector_hash = write_residue(a.vector_output, vector);
    const std::string residual_hash = write_residue(a.residual_output, residual);
    const auto written = Clock::now();
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":" << quoted(residual_nonzero
            ? "selected_minor_null_candidate_has_nonzero_exact_residual"
            : "exact_selected_minor_null_vector_verified")
        << ",\"prime\":251,\"size\":" << n << ",\"minor_size\":" << d
        << ",\"retained_factor_rank\":" << s
        << ",\"factorization_performed_by_inspector\":false"
        << ",\"full_B_rank_recomputed\":false"
        << ",\"candidate_method\":\"integer modular back-substitution in retained U11\""
        << ",\"residual_method\":\"integer modular accumulation from original B triplets selected by R,C\""
        << ",\"factor_input\":" << quoted(a.factor) << ",\"factor_sha256\":" << quoted(a.factor_hash)
        << ",\"input_path\":" << quoted(a.input) << ",\"input_sha256\":" << quoted(a.input_hash)
        << ",\"input_record_count\":" << records << ",\"selected_record_count\":" << selected_records
        << ",\"source_sha256\":{\"inspector\":" << quoted(a.source_hash)
        << ",\"frozen_backend\":" << quoted(a.backend_hash) << '}'
        << ",\"factor_certificate_sha256\":" << quoted(a.factor_certificate_hash)
        << ",\"rank_certificate_sha256\":" << quoted(a.rank_certificate_hash)
        << ",\"pivot_rows\":{\"path\":" << quoted(a.rows) << ",\"sha256\":" << quoted(rows.hash)
        << ",\"index\":";
    array_json(out, rows.value);
    out << "},\"pivot_columns\":{\"path\":" << quoted(a.columns)
        << ",\"sha256\":" << quoted(columns.hash) << ",\"index\":";
    array_json(out, columns.value);
    out << "},\"local_column_order\":{\"path\":" << quoted(a.order)
        << ",\"sha256\":" << quoted(order.hash) << ",\"index\":";
    array_json(out, order.value);
    out << "},\"free_factor_column\":" << s
        << ",\"free_selected_column\":" << order.value[s]
        << ",\"free_original_B_column\":" << columns.value[order.value[s]]
        << ",\"candidate_normalized\":true,\"candidate_nonzero_count\":" << vector_nonzero
        << ",\"retained_U_candidate_residual_nonzero_count\":" << upper_residual_nonzero
        << ",\"retained_U_candidate_residual\":";
    array_json(out, upper_residual);
    out
        << ",\"exact_residual_nonzero_count\":" << residual_nonzero
        << ",\"selected_minor_singularity_proved\":" << (residual_nonzero ? "false" : "true")
        << ",\"first_nonzero_residual_index\":";
    array_json(out, first_nonzero);
    out << ",\"candidate\":{\"path\":" << quoted(a.vector_output)
        << ",\"sha256\":" << quoted(vector_hash) << ",\"length\":" << d
        << ",\"format\":\"uint16-le\",\"basis\":\"supplied ordered minor columns C\",\"residue\":";
    array_json(out, vector);
    out << "},\"residual\":{\"path\":" << quoted(a.residual_output)
        << ",\"sha256\":" << quoted(residual_hash) << ",\"length\":" << d
        << ",\"format\":\"uint16-le\",\"basis\":\"supplied ordered minor rows R\",\"residue\":";
    array_json(out, residual);
    out << "},\"matrix_bytes\":" << factor_bytes
        << ",\"matrix_byte_cap\":" << matrix_hard_limit
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"integer_solve_seconds\":" << std::chrono::duration<double>(solved - loaded).count()
        << ",\"integer_residual_seconds\":" << std::chrono::duration<double>(checked - solved).count()
        << ",\"write_seconds\":" << std::chrono::duration<double>(written - checked).count()
        << "}\n";
    write_result(a.output, out.str());
    std::cerr << "retained rank " << s << '/' << d << ", exact residual nonzero "
        << residual_nonzero << ", " << std::chrono::duration<double>(written - start).count()
        << " s\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        inspect(inspect_argument(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-minor-null-inspect: " << error.what() << '\n';
        return 2;
    }
}
