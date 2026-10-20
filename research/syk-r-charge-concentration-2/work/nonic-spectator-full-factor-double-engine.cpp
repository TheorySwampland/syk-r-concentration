// Force double field storage for one full spectator PLUQ with raw LAPACK P/Q.
// The allocation, read_matrix, field and single PLUQ call are the frozen
// backend's except for the explicitly authorized 3-GiB double array cap.
// Decoded physical transports are recorded, not independently proved.
// FFLAS otherwise converts small-prime double fgemm/fgemv/fger work to float.
#ifdef DOUBLE_TO_FLOAT_CROSSOVER
#undef DOUBLE_TO_FLOAT_CROSSOVER
#endif
#define DOUBLE_TO_FLOAT_CROSSOVER 0
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main
#include <filesystem>

static_assert(DOUBLE_TO_FLOAT_CROSSOVER == 0, "automatic float conversion must remain disabled");

namespace {
std::string full_factor_index_hash(const std::vector<size_t>& values) {
    Digest digest;
    for (size_t value : values) {
        if (value > UINT32_MAX) throw std::runtime_error("permutation index exceeds uint32");
        const unsigned char bytes[] = {
            static_cast<unsigned char>(value), static_cast<unsigned char>(value >> 8),
            static_cast<unsigned char>(value >> 16), static_cast<unsigned char>(value >> 24)
        };
        digest.update(bytes, sizeof(bytes));
    }
    return digest.finish();
}

void full_factor_run(const Argument& a) {
    using Field = Givaro::ModularBalanced<double>;
    using Element = Field::Element;
    if (!a.rows || a.rows != a.cols || a.prime != 251 || a.factor_output.empty()
        || a.plan_only || a.solve_factor)
        throw std::runtime_error("require positive square dimensions, prime 251 and factor-output; factor mode only");
    std::vector<std::string> paths = {std::filesystem::weakly_canonical(a.input).string()};
    for (const auto& path : {a.output, a.factor_output}) {
        if (std::filesystem::exists(path) || std::filesystem::is_symlink(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto full = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), full) != paths.end())
            throw std::runtime_error("input and output paths must be distinct");
        paths.push_back(full);
    }
    if (a.rows > std::numeric_limits<size_t>::max() / a.cols / sizeof(Element))
        throw std::runtime_error("matrix size overflow");
    const size_t cells = a.rows * a.cols;
    const uint64_t bytes = cells * sizeof(Element);
    if (bytes > a.max_matrix_bytes)
        throw std::runtime_error("matrix entry array exceeds the configured byte cap");
    Field F(a.prime);
    const auto start = Clock::now();
    auto deleter = [](Element* data) { FFLAS::fflas_delete(data); };
    std::unique_ptr<Element, decltype(deleter)> data(FFLAS::fflas_new(F, cells), deleter);
    Element* A = data.get();
    std::fill(A, A + cells, F.zero);
    const InputInfo input = read_matrix(a, F, A);
    const auto loaded = Clock::now();
    std::vector<size_t> P(a.rows), Q(a.cols);
    std::iota(P.begin(), P.end(), 0);
    std::iota(Q.begin(), Q.end(), 0);
    const size_t rank = FFPACK::PLUQ(
        F, FFLAS::FflasNonUnit, a.rows, a.cols, A, a.cols, P.data(), Q.data());
    const auto ranked = Clock::now();
    const auto p_hash = full_factor_index_hash(P), q_hash = full_factor_index_hash(Q);
    std::vector<size_t> row_order(a.rows), col_order(a.cols);
    FFPACK::LAPACKPerm2MathPerm(row_order.data(), P.data(), a.rows);
    FFPACK::LAPACKPerm2MathPerm(col_order.data(), Q.data(), a.cols);
    const auto row_hash = full_factor_index_hash(row_order), col_hash = full_factor_index_hash(col_order);
    std::vector<uint64_t> diagonal(rank);
    Element determinant = F.one;
    for (size_t i = 0; i < rank; ++i) {
        if (F.isZero(A[i * a.cols + i])) throw std::runtime_error("zero reported pivot");
        F.mulin(determinant, A[i * a.cols + i]);
        diagonal[i] = residue(a, F, A[i * a.cols + i]);
    }
    const auto factor_start = Clock::now();
    const auto factor_digest = write_array(a.factor_output, A, a.rows, a.cols, a.cols);
    const auto factor_end = Clock::now();
    rusage usage{}; getrusage(RUSAGE_SELF, &usage);
    if (uint64_t(usage.ru_maxrss) >= (uint64_t(8) << 30))
        throw std::runtime_error("peak resident memory exceeded 8 GiB");
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_rank_and_retained_pluq\",\"method\":\"FFPACK_PLUQ_in_place\""
        << ",\"rows\":" << a.rows << ",\"cols\":" << a.cols << ",\"prime\":" << a.prime
        << ",\"rank\":" << rank << ",\"nullity\":" << a.cols - rank
        << ",\"field_storage\":\"double\",\"matrix_bytes\":" << bytes
        << ",\"matrix_byte_cap\":" << a.max_matrix_bytes
        << ",\"input_format\":" << quoted(a.format) << ",\"input_path\":" << quoted(a.input)
        << ",\"input_sha256\":" << quoted(input.sha256)
        << ",\"input_record_count\":" << input.records << ",\"matrix_nonzero_count\":" << input.nonzero
        << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - loaded).count()
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss << ",\"metadata\":";
    metadata_json(out, a);
    out << ",\"physical_minor_transport_verified\":false"
        << ",\"permutation_decode\":\"frozen FFPACK::LAPACKPerm2MathPerm\""
        << ",\"minor\":{\"size\":" << rank << ",\"index_base\":0"
        << ",\"order\":\"factorization_order_not_sorted\",\"row_index\":";
    array_json(out, row_order, rank);
    out << ",\"column_index\":";
    array_json(out, col_order, rank);
    out << ",\"determinant_mod_prime\":" << residue(a, F, determinant)
        << ",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << ",\"physical_index_identity_verified\":false"
        << ",\"identity\":\"leading factor-coordinate L11*U11; decoded physical transport requires separate recovery\"}"
        << ",\"factorization\":{\"path\":" << quoted(a.factor_output)
        << ",\"sha256\":" << quoted(factor_digest) << ",\"format\":\"float64-le-row-major\""
        << ",\"rows\":" << a.rows << ",\"cols\":" << a.cols << ",\"byte_count\":" << bytes
        << ",\"diagonal_convention\":\"unit L; stored U diagonal\",\"row_order\":";
    array_json(out, row_order);
    out << ",\"column_order\":";
    array_json(out, col_order);
    out << ",\"row_lapack\":";
    array_json(out, P);
    out << ",\"column_lapack\":";
    array_json(out, Q);
    out << ",\"permutation_hash_encoding\":\"uint32-le\""
        << ",\"row_order_sha256\":" << quoted(row_hash)
        << ",\"column_order_sha256\":" << quoted(col_hash)
        << ",\"row_lapack_sha256\":" << quoted(p_hash)
        << ",\"column_lapack_sha256\":" << quoted(q_hash)
        << ",\"write_seconds\":" << std::chrono::duration<double>(factor_end - factor_start).count()
        << "},\"pluq_call_count\":1,\"raw_lapack_pivots_retained\":true"
        << ",\"double_to_float_crossover\":0,\"automatic_float_conversion_disabled\":true"
        << ",\"working_directory\":" << quoted(std::filesystem::current_path().string())
        << ",\"total_seconds\":" << std::chrono::duration<double>(factor_end - start).count() << "}\n";
    write_result(a.output, out.str());
    std::cerr << "retained double full spectator PLUQ rank " << rank << '/' << a.rows
              << ", raw P/Q saved, " << std::chrono::duration<double>(ranked - loaded).count()
              << " seconds\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        // Leave the frozen parser's 2-GiB policy unchanged. Only this separately
        // authorized double executable accepts a matrix cap up to 3 GiB.
        const uint64_t double_cap = uint64_t(3) << 30;
        uint64_t requested_cap = double_cap;
        bool cap_seen = false;
        std::vector<char*> argument{argv[0]};
        for (int i = 1; i < argc; ++i) {
            if (std::string(argv[i]) != "--max-matrix-bytes") {
                argument.push_back(argv[i]);
                continue;
            }
            if (cap_seen || i + 1 == argc)
                throw std::runtime_error("repeated or incomplete --max-matrix-bytes");
            cap_seen = true;
            requested_cap = number(argv[++i]);
            if (!requested_cap || requested_cap > double_cap)
                throw std::runtime_error("double matrix cap must be positive and at most 3 GiB");
        }
        Argument a = parse(static_cast<int>(argument.size()), argument.data());
        a.max_matrix_bytes = requested_cap;
        full_factor_run(a);
        return 0;
    }
    catch (const std::exception& error) {
        std::cerr << "nonic-spectator-full-factor-double-engine: " << error.what() << '\n';
        return 2;
    }
}
