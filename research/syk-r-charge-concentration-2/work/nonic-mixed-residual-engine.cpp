// Thin exact first-order residual over F_251, in physical input coordinates.
// U=G^T KA, T=U^T KD. If T has full column rank, LA spans ker(T^T),
// LA[ascending_free_A_coordinates,:]=I, and Ures=U LA.
// The shared frozen engine supplies IO, SHA256 and FFPACK only.
#define main nonic_rank_engine_unused_entry
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>
#include <set>

namespace {
using ResidualField = Givaro::ModularBalanced<float>;
struct ResidualDelete {
    void operator()(float* data) const { FFLAS::fflas_delete(data); }
};
using ResidualBuffer = std::unique_ptr<float, ResidualDelete>;
constexpr size_t residual_batch_limit = 1073;

struct ResidualArgument {
    size_t a_rows = 0, a_cols = 0, d_rows = 0, d_cols = 0;
    std::string a_kernel, a_hash, d_kernel, d_hash, g_input, g_hash;
    std::string u_output, t_output, left_output, residual_output, factor_output, output;
    std::string source_hash, backend_hash;
    bool plan_only = false;
};

ResidualArgument residual_parse(int argc, char** argv) {
    ResidualArgument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (!seen.insert(key).second) throw std::runtime_error("repeated option: " + key);
        if (key == "--help") {
            std::cout
                << "Required: --a-rows nA --a-cols kA --d-rows nD --d-cols kD\n"
                << "  --a-kernel KA.f32 --a-kernel-sha256 HASH\n"
                << "  --d-kernel KD.f32 --d-kernel-sha256 HASH\n"
                << "  --g-input G.bin --g-sha256 HASH\n"
                << "  --u-output U.f32 --t-output T.f32 --left-output LA.f32\n"
                << "  --residual-output Ures.f32 --output JSON\n"
                << "Optional: --prime 251 --factor-output T.factor.f32 --plan-only\n"
                << "Optional provenance: --source-sha256 HASH --backend-sha256 HASH\n"
                << "G: packed little-endian <IIH>, nA by nD; duplicates added mod 251.\n"
                << "Dense input/output: balanced float32, little-endian row-major.\n"
                << "U: nD by kA; T: kA by kD; LA: kA by (kA-kD);\n"
                << "Ures: nD by (kA-kD), original physical D row order.\n"
                << "If rank(T)<kD, only U,T,optional factor and needs_two_sided JSON are written.\n"
                << "Native runtime cap: 300 seconds; array cap: 2 GiB; planned peak cap: 6 GiB.\n";
            std::exit(0);
        }
        if (key == "--plan-only") { a.plan_only = true; continue; }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--a-rows") a.a_rows = number(value);
        else if (key == "--a-cols") a.a_cols = number(value);
        else if (key == "--d-rows") a.d_rows = number(value);
        else if (key == "--d-cols") a.d_cols = number(value);
        else if (key == "--prime") {
            if (number(value) != 251) throw std::runtime_error("only prime 251 is supported");
        } else if (key == "--a-kernel") a.a_kernel = value;
        else if (key == "--a-kernel-sha256") a.a_hash = value;
        else if (key == "--d-kernel") a.d_kernel = value;
        else if (key == "--d-kernel-sha256") a.d_hash = value;
        else if (key == "--g-input") a.g_input = value;
        else if (key == "--g-sha256") a.g_hash = value;
        else if (key == "--u-output") a.u_output = value;
        else if (key == "--t-output") a.t_output = value;
        else if (key == "--left-output") a.left_output = value;
        else if (key == "--residual-output") a.residual_output = value;
        else if (key == "--factor-output") a.factor_output = value;
        else if (key == "--source-sha256") a.source_hash = value;
        else if (key == "--backend-sha256") a.backend_hash = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown residual option: " + key);
    }
    if (!a.a_rows || !a.a_cols || !a.d_rows || !a.d_cols || a.output.empty())
        throw std::runtime_error("positive dimensions and output are required");
    if (std::max({a.a_rows, a.a_cols, a.d_rows, a.d_cols}) > UINT32_MAX)
        throw std::runtime_error("dimension exceeds uint32 index range");
    if (a.a_cols > a.a_rows || a.d_cols > a.d_rows)
        throw std::runtime_error("kernel width exceeds physical dimension");
    std::set<std::filesystem::path> input_path, output_path;
    for (const auto* path : {&a.a_kernel, &a.d_kernel, &a.g_input}) {
        if (path->empty()) {
            if (!a.plan_only) throw std::runtime_error("missing required input path");
        } else input_path.insert(std::filesystem::weakly_canonical(*path));
    }
    for (const auto* path : {&a.u_output, &a.t_output, &a.left_output,
                            &a.residual_output, &a.factor_output, &a.output}) {
        if (path->empty()) {
            if (!a.plan_only && path != &a.factor_output)
                throw std::runtime_error("missing required output path");
            continue;
        }
        const auto canonical = std::filesystem::weakly_canonical(*path);
        if (input_path.count(canonical) || !output_path.insert(canonical).second)
            throw std::runtime_error("outputs must be distinct from inputs and each other");
        if (std::filesystem::exists(*path))
            throw std::runtime_error("output already exists: " + *path);
    }
    for (const auto* hash : {&a.a_hash, &a.d_hash, &a.g_hash,
                            &a.source_hash, &a.backend_hash}) {
        if (hash->empty() && (a.plan_only || hash == &a.source_hash || hash == &a.backend_hash))
            continue;
        if (hash->size() != 64 || hash->find_first_not_of("0123456789abcdef") != std::string::npos)
            throw std::runtime_error("SHA256 must be 64 lowercase hexadecimal characters");
    }
    return a;
}

uint64_t residual_bytes(size_t rows, size_t cols) {
    if (cols && rows > matrix_hard_limit / sizeof(float) / cols)
        throw std::runtime_error("one residual array exceeds 2 GiB");
    return uint64_t(rows) * cols * sizeof(float);
}

struct ResidualPlan {
    uint64_t ka, kd, u, t, la, rhs, residual, check, auxiliary, base_peak, planned_peak;
};

ResidualPlan residual_plan(const ResidualArgument& a) {
    const size_t h = a.a_cols > a.d_cols ? a.a_cols - a.d_cols : 0;
    ResidualPlan p;
    p.ka = residual_bytes(a.a_rows, a.a_cols);
    p.kd = residual_bytes(a.d_rows, a.d_cols);
    p.u = residual_bytes(a.d_rows, a.a_cols);
    p.t = residual_bytes(a.a_cols, a.d_cols);
    p.la = residual_bytes(a.a_cols, h);
    p.rhs = residual_bytes(a.d_cols, h);
    p.residual = residual_bytes(a.d_rows, h);
    p.check = residual_bytes(a.d_cols, h);
    p.auxiliary = uint64_t(a.d_rows) * 10
        + uint64_t(a.a_cols + a.d_cols) * 96 + (uint64_t(1) << 20);
    p.base_peak = std::max({p.ka + p.u, p.u + p.kd + p.t,
                           p.u + 2 * p.t + p.la + p.rhs + p.check,
                           p.u + p.la + p.residual,
                           p.kd + p.residual + p.check}) + p.auxiliary;
    p.planned_peak = p.base_peak + (uint64_t(2) << 30);
    if (p.planned_peak > (uint64_t(6) << 30))
        throw std::runtime_error("planned base arrays plus workspace reserve exceed 6 GiB");
    return p;
}

void residual_plan_json(std::ostream& out, const ResidualPlan& p) {
    out << "{\"a_kernel_bytes\":" << p.ka << ",\"d_kernel_bytes\":" << p.kd
        << ",\"u_bytes\":" << p.u << ",\"t_bytes\":" << p.t
        << ",\"left_kernel_bytes\":" << p.la << ",\"solve_rhs_bytes\":" << p.rhs
        << ",\"residual_bytes\":" << p.residual << ",\"check_bytes\":" << p.check
        << ",\"auxiliary_bytes\":" << p.auxiliary << ",\"base_peak_bytes\":" << p.base_peak
        << ",\"workspace_reserve_bytes\":" << (uint64_t(2) << 30)
        << ",\"planned_peak_bytes\":" << p.planned_peak
        << ",\"array_byte_cap\":" << matrix_hard_limit
        << ",\"planned_peak_cap_bytes\":" << (uint64_t(6) << 30)
        << ",\"workspace_is_estimate\":true}";
}

ResidualBuffer residual_new(const ResidualField& F, size_t rows, size_t cols) {
    residual_bytes(rows, cols);
    ResidualBuffer result(FFLAS::fflas_new(F, std::max(rows * cols, size_t(1))));
    if (!result) throw std::bad_alloc();
    return result;
}

void residual_validate(const float* data, size_t count) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error("dense field array must contain balanced integer residues");
}

void residual_read(const std::string& path, const std::string& hash,
                   size_t rows, size_t cols, float* data) {
    Argument a;
    a.rows = rows; a.cols = cols; a.prime = 251;
    a.input = path; a.expected_factor_digest = hash;
    read_factor(a, data);
    residual_validate(data, rows * cols);
}

// For balanced inputs every dot-product chunk, including its previous reduced
// value, has magnitude <=125+1073*125^2<2^24. BLAS float operations are exact.
void residual_gemm(const ResidualField& F, FFLAS::FFLAS_TRANSPOSE ta,
                   FFLAS::FFLAS_TRANSPOSE tb, size_t m, size_t n, size_t k,
                   const float* A, size_t lda, const float* B, size_t ldb,
                   float* C, size_t ldc) {
    if (!m || !n) return;
    for (size_t i = 0; i < m; ++i) std::fill_n(C + i * ldc, n, F.zero);
    for (size_t start = 0; start < k; start += residual_batch_limit) {
        const size_t length = std::min(residual_batch_limit, k - start);
        FFLAS::fgemm(F, ta, tb, m, n, length, F.one,
                     A + (ta == FFLAS::FflasNoTrans ? start : start * lda), lda,
                     B + (tb == FFLAS::FflasNoTrans ? start * ldb : start), ldb,
                     F.one, C, ldc);
        FFLAS::freduce(F, m, n, C, ldc);
    }
}

struct ResidualProductInfo {
    uint64_t records = 0, nonzero = 0, maximum_degree = 0, reductions = 0;
};

ResidualProductInfo residual_sparse(const ResidualArgument& a, const ResidualField& F,
                                    const float* K, float* U) {
    std::ifstream in(a.g_input, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse G");
    const size_t h = a.a_cols;
    std::vector<uint64_t> degree(a.d_rows, 0);
    std::vector<uint16_t> batch(a.d_rows, 0);
    std::fill_n(U, a.d_rows * h, F.zero);
    ResidualProductInfo info;
    if (((uint64_t(1) << std::numeric_limits<float>::digits) - 125) / (125 * 125)
        != residual_batch_limit) throw std::runtime_error("unexpected float exactness bound");
    Digest digest;
    std::array<unsigned char, 10 * 65536> buffer;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t count = static_cast<size_t>(in.gcount());
        if (count % 10) throw std::runtime_error("truncated sparse G record");
        digest.update(buffer.data(), count);
        for (size_t offset = 0; offset < count; offset += 10) {
            const auto* record = buffer.data() + offset;
            const size_t row = read32(record), col = read32(record + 4);
            const unsigned value = read16(record + 8);
            if (row >= a.a_rows || col >= a.d_rows || value >= 251)
                throw std::runtime_error("invalid sparse G index or field residue");
            ++info.records;
            if (!value) continue;
            ++info.nonzero;
            const float coefficient = value > 125 ? int(value) - 251 : int(value);
            const float* source = K + row * h;
            float* target = U + col * h;
            for (size_t j = 0; j < h; ++j) target[j] += coefficient * source[j];
            ++degree[col];
            if (++batch[col] == residual_batch_limit) {
                FFLAS::freduce(F, h, target, 1);
                batch[col] = 0;
                ++info.reductions;
            }
        }
    }
    if (in.bad()) throw std::runtime_error("sparse G read failure");
    if (digest.finish() != a.g_hash) throw std::runtime_error("sparse G SHA256 mismatch");
    FFLAS::freduce(F, a.d_rows, h, U, h);
    residual_validate(U, a.d_rows * h);
    for (auto value : degree) info.maximum_degree = std::max(info.maximum_degree, value);
    return info;
}

void residual_array_json(std::ostream& out, const std::string& path, const std::string& hash,
                         size_t rows, size_t cols) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(hash)
        << ",\"rows\":" << rows << ",\"cols\":" << cols
        << ",\"byte_count\":" << uint64_t(rows) * cols * sizeof(float)
        << ",\"format\":\"float32-le-row-major\"}";
}

void residual_run(const ResidualArgument& a) {
    const auto p = residual_plan(a);
    if (a.plan_only) {
        std::ostringstream out;
        out << "{\"status\":\"allocation_plan_only\",\"memory_plan\":";
        residual_plan_json(out, p);
        out << "}\n";
        write_result(a.output, out.str());
        return;
    }
    // Parent wrappers also kill the whole process group at this bound.
    alarm(300);
    const auto started = Clock::now();
    const ResidualField F(251);
    const size_t m = a.a_cols, n = a.d_cols;
    auto KA = residual_new(F, a.a_rows, m);
    residual_read(a.a_kernel, a.a_hash, a.a_rows, m, KA.get());
    auto U = residual_new(F, a.d_rows, m);
    const auto product = residual_sparse(a, F, KA.get(), U.get());
    KA.reset();
    const std::string u_hash = write_array(a.u_output, U.get(), a.d_rows, m, m);
    const auto u_done = Clock::now();
    auto KD = residual_new(F, a.d_rows, n);
    residual_read(a.d_kernel, a.d_hash, a.d_rows, n, KD.get());
    auto T = residual_new(F, m, n);
    residual_gemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  m, n, a.d_rows, U.get(), m, KD.get(), n, T.get(), n);
    KD.reset();
    residual_validate(T.get(), m * n);
    const std::string t_hash = write_array(a.t_output, T.get(), m, n, n);
    const auto t_done = Clock::now();

    auto factor = residual_new(F, m, n);
    std::copy_n(T.get(), m * n, factor.get());
    std::vector<size_t> P(m), Q(n), row_order(m), column_order(n);
    std::iota(P.begin(), P.end(), 0); std::iota(Q.begin(), Q.end(), 0);
    const size_t rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                                    m, n, factor.get(), n, P.data(), Q.data());
    FFPACK::LAPACKPerm2MathPerm(row_order.data(), P.data(), m);
    FFPACK::LAPACKPerm2MathPerm(column_order.data(), Q.data(), n);
    std::string factor_hash;
    if (!a.factor_output.empty())
        factor_hash = write_array(a.factor_output, factor.get(), m, n, n);
    Argument field_argument;
    field_argument.prime = 251;
    float determinant = F.one;
    std::vector<uint64_t> diagonal(rank);
    for (size_t i = 0; i < rank; ++i) {
        if (F.isZero(factor.get()[i * n + i])) throw std::runtime_error("zero rank pivot");
        F.mulin(determinant, factor.get()[i * n + i]);
        diagonal[i] = residue(field_argument, F, factor.get()[i * n + i]);
    }
    std::vector<size_t> minor_row(row_order.begin(), row_order.begin() + rank);
    std::vector<size_t> minor_column(column_order.begin(), column_order.begin() + rank);
    const auto ranked = Clock::now();
    const bool full_column = rank == n;
    size_t h = 0;
    std::vector<size_t> free;
    std::string left_hash, residual_hash;
    double left_seconds = 0, residual_seconds = 0, compatibility_seconds = 0;
    if (full_column) {
        h = m - n;
        free.assign(row_order.begin() + n, row_order.end());
        std::sort(free.begin(), free.end());
        std::vector<size_t> inverse_order(m);
        for (size_t i = 0; i < m; ++i) inverse_order[row_order[i]] = i;
        auto LA = residual_new(F, m, h);
        auto rhs = residual_new(F, n, h);
        std::fill_n(LA.get(), m * h, F.zero);
        // T[row_order,column_order]=L*Upper. In reordered row coordinates,
        // L11^T*x_pivot=-L21^T*x_free; no column permutation remains in ker(T^T).
        for (size_t j = 0; j < h; ++j) {
            LA.get()[free[j] * h + j] = F.one;
            for (size_t i = 0; i < n; ++i)
                rhs.get()[i * h + j] = -factor.get()[inverse_order[free[j]] * n + i];
        }
        if (h) {
            FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasTrans,
                         FFLAS::FflasUnit, n, h, F.one, factor.get(), n, rhs.get(), h);
            FFLAS::freduce(F, n, h, rhs.get(), h);
        }
        for (size_t i = 0; i < n; ++i)
            std::copy_n(rhs.get() + i * h, h, LA.get() + row_order[i] * h);
        rhs.reset();
        residual_validate(LA.get(), m * h);
        auto check = residual_new(F, n, h);
        residual_gemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                      n, h, m, T.get(), n, LA.get(), h, check.get(), h);
        if (h && !FFLAS::fiszero(F, n, h, check.get(), h))
            throw std::runtime_error("T^T LA is nonzero");
        for (size_t i = 0; i < h; ++i)
            for (size_t j = 0; j < h; ++j)
                if (LA.get()[free[i] * h + j] != (i == j ? F.one : F.zero))
                    throw std::runtime_error("free rows of LA are not the identity");
        T.reset(); factor.reset(); check.reset();
        left_hash = write_array(a.left_output, LA.get(), m, h, h);
        const auto left_done = Clock::now();
        left_seconds = std::chrono::duration<double>(left_done - ranked).count();
        auto R = residual_new(F, a.d_rows, h);
        residual_gemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                      a.d_rows, h, m, U.get(), m, LA.get(), h, R.get(), h);
        U.reset(); LA.reset();
        residual_validate(R.get(), a.d_rows * h);
        residual_hash = write_array(a.residual_output, R.get(), a.d_rows, h, h);
        const auto residual_done = Clock::now();
        residual_seconds = std::chrono::duration<double>(residual_done - left_done).count();
        KD = residual_new(F, a.d_rows, n);
        residual_read(a.d_kernel, a.d_hash, a.d_rows, n, KD.get());
        check = residual_new(F, n, h);
        residual_gemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                      n, h, a.d_rows, KD.get(), n, R.get(), h, check.get(), h);
        if (h && !FFLAS::fiszero(F, n, h, check.get(), h))
            throw std::runtime_error("KD^T Ures is nonzero");
        compatibility_seconds = std::chrono::duration<double>(Clock::now() - residual_done).count();
    }
    const auto finished = Clock::now();
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":" << quoted(full_column ? "exact_first_order_residual" : "needs_two_sided")
        << ",\"prime\":251,\"a_rows\":" << a.a_rows << ",\"a_cols\":" << m
        << ",\"d_rows\":" << a.d_rows << ",\"d_cols\":" << n
        << ",\"rank\":" << rank << ",\"full_column_rank\":" << (full_column ? "true" : "false")
        << ",\"left_nullity\":" << m - rank << ",\"right_nullity\":" << n - rank
        << ",\"residual_dimension\":" << m - rank
        << ",\"first_order_rank_gain\":" << 2 * rank
        << ",\"residual_width\":" << (full_column ? std::to_string(h) : "null")
        << ",\"identity\":\"U=G^T KA; T=U^T KD; LA=ker(T^T); Ures=U LA\""
        << ",\"kernel_precondition\":\"KA and KD are separately certified full-column kernel bases of A and D in the supplied physical row orders\""
        << ",\"a_kernel_input\":" << quoted(a.a_kernel) << ",\"a_kernel_sha256\":" << quoted(a.a_hash)
        << ",\"d_kernel_input\":" << quoted(a.d_kernel) << ",\"d_kernel_sha256\":" << quoted(a.d_hash)
        << ",\"g_input\":" << quoted(a.g_input) << ",\"g_sha256\":" << quoted(a.g_hash)
        << ",\"source_sha256\":{\"nonic-mixed-residual-engine.cpp\":" << quoted(a.source_hash)
        << ",\"nonic-wall-rank-engine.cpp\":" << quoted(a.backend_hash) << '}'
        << ",\"g_input_record_count\":" << product.records << ",\"g_nonzero_record_count\":" << product.nonzero
        << ",\"maximum_g_column_record_degree\":" << product.maximum_degree
        << ",\"periodic_target_reduction_count\":" << product.reductions
        << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"exact_accumulation_batch_limit\":" << residual_batch_limit
        << ",\"dense_dot_product_chunk_limit\":" << residual_batch_limit
        << ",\"minor\":{\"size\":" << rank << ",\"index_base\":0"
        << ",\"order\":\"factorization_order_not_sorted\",\"row_index\":";
    array_json(out, minor_row);
    out << ",\"column_index\":"; array_json(out, minor_column);
    out << ",\"determinant_mod_prime\":" << residue(field_argument, F, determinant)
        << ",\"upper_diagonal_mod_prime\":"; array_json(out, diagonal);
    out << "},\"factorization\":{\"row_order\":"; array_json(out, row_order);
    out << ",\"column_order\":"; array_json(out, column_order);
    out << ",\"row_lapack\":"; array_json(out, P);
    out << ",\"column_lapack\":"; array_json(out, Q);
    out << ",\"identity\":\"T[row_order,column_order]=L*Upper; unit L\"";
    if (!a.factor_output.empty()) {
        out << ",\"array\":";
        residual_array_json(out, a.factor_output, factor_hash, m, n);
    }
    out << "},\"u\":";
    residual_array_json(out, a.u_output, u_hash, a.d_rows, m);
    out << ",\"t\":";
    residual_array_json(out, a.t_output, t_hash, m, n);
    if (full_column) {
        out << ",\"left_kernel\":";
        residual_array_json(out, a.left_output, left_hash, m, h);
        out << ",\"residual\":";
        residual_array_json(out, a.residual_output, residual_hash, a.d_rows, h);
        out << ",\"free_a_coordinate_index\":"; array_json(out, free);
        out << ",\"free_coordinate_order\":\"ascending original KA column index\""
            << ",\"residual_row_order\":\"original KD physical row order\""
            << ",\"free_rows_are_identity\":true,\"t_transpose_times_left_is_zero\":true"
            << ",\"d_kernel_transpose_times_residual_is_zero\":true";
    } else {
        out << ",\"left_kernel\":null,\"residual\":null"
            << ",\"next_step\":\"T has a right kernel; the one-sided residual mode does not apply\"";
    }
    out << ",\"memory_plan\":"; residual_plan_json(out, p);
    out << ",\"native_wall_time_limit_seconds\":300,\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"u_seconds\":" << std::chrono::duration<double>(u_done - started).count()
        << ",\"t_seconds\":" << std::chrono::duration<double>(t_done - u_done).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - t_done).count()
        << ",\"left_kernel_seconds\":" << left_seconds << ",\"residual_seconds\":" << residual_seconds
        << ",\"compatibility_seconds\":" << compatibility_seconds
        << ",\"total_seconds\":" << std::chrono::duration<double>(finished - started).count() << "}\n";
    write_result(a.output, out.str());
    alarm(0);
    std::cerr << "first-order T " << m << 'x' << n << ", rank " << rank
              << ", residual width " << (full_column ? std::to_string(h) : "needs_two_sided")
              << ", " << std::chrono::duration<double>(finished - started).count() << " s\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        residual_run(residual_parse(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-mixed-residual-engine: " << error.what() << '\n';
        return 2;
    }
}
