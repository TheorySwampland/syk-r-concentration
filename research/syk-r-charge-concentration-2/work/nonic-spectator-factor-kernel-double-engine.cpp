// Isolated double-storage recovery from an already certified full PLUQ array.
// Stream the original factor unchanged; retain only its leading factor block
// and two narrow off-diagonal blocks. No rank elimination is performed.
// Prime 251 only; private 3-GiB array cap and 8-GiB planned peak cap.
// Disable FFLAS's small-prime conversion from double arithmetic to float.
#define DOUBLE_TO_FLOAT_CROSSOVER 0
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
constexpr uint64_t retained_double_array_limit = uint64_t(3) << 30;
constexpr uint64_t retained_double_peak_limit = uint64_t(8) << 30;
constexpr uint64_t retained_double_workspace_reserve = uint64_t(2) << 30;
static_assert(sizeof(double) == 8 && std::numeric_limits<double>::is_iec559,
              "float64 storage requires an IEEE-754 64-bit double");
using RetainedField = Givaro::ModularBalanced<double>;
struct RetainedDelete {
    void operator()(double* data) const { FFLAS::fflas_delete(data); }
};
using RetainedBuffer = std::unique_ptr<double, RetainedDelete>;

struct RetainedArgument {
    size_t size = 0, rank = 0;
    unsigned prime = 251, determinant = 0;
    std::string input, input_hash, row_order, column_order;
    std::string factor_output, kernel_output, right_output, left_output, output;
    std::string source_hash, backend_hash, certificate_hash;
};

RetainedArgument parse_retained(int argc, char** argv) {
    RetainedArgument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--size N --rank R --prime 251 --factor-input FULL.f64 --factor-sha256 HASH\n"
                << "--row-order ALL.u32 --column-order ALL.u32 --minor-determinant D\n"
                << "--factor-output M.f64 --kernel-output K.f64\n"
                << "--right-compact-output X.f64 --left-compact-output Y.f64 --output JSON\n"
                << "[--source-sha256 HASH] [--backend-sha256 HASH]\n"
                << "[--rank-certificate-sha256 HASH]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--size") a.size = number(value);
        else if (key == "--rank") a.rank = number(value);
        else if (key == "--prime") a.prime = number(value);
        else if (key == "--minor-determinant") a.determinant = number(value);
        else if (key == "--factor-input") a.input = value;
        else if (key == "--factor-sha256") a.input_hash = value;
        else if (key == "--row-order") a.row_order = value;
        else if (key == "--column-order") a.column_order = value;
        else if (key == "--factor-output") a.factor_output = value;
        else if (key == "--kernel-output") a.kernel_output = value;
        else if (key == "--right-compact-output") a.right_output = value;
        else if (key == "--left-compact-output") a.left_output = value;
        else if (key == "--output") a.output = value;
        else if (key == "--source-sha256") a.source_hash = value;
        else if (key == "--backend-sha256") a.backend_hash = value;
        else if (key == "--rank-certificate-sha256") a.certificate_hash = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.rank || a.rank >= a.size || a.size > UINT32_MAX / 2 || a.prime != 251)
        throw std::runtime_error("require 0 < R < N <= UINT32_MAX/2 and prime 251");
    if (!a.determinant || a.determinant >= 251 || a.input_hash.size() != 64)
        throw std::runtime_error("require nonzero certified minor determinant and input SHA256");
    for (const auto& hash : {a.source_hash, a.backend_hash, a.certificate_hash})
        if (!hash.empty() && hash.size() != 64)
            throw std::runtime_error("metadata SHA256 must have 64 characters");
    std::vector<std::string> paths;
    for (const auto& path : {a.input, a.row_order, a.column_order}) {
        if (path.empty()) throw std::runtime_error("all input paths are required");
        paths.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (const auto& path : {a.factor_output, a.kernel_output, a.right_output,
                            a.left_output, a.output}) {
        if (path.empty()) throw std::runtime_error("all five output paths are required");
        if (std::filesystem::exists(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto normalized = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), normalized) != paths.end())
            throw std::runtime_error("each output must differ from every input and output");
        paths.push_back(normalized);
    }
    return a;
}

uint64_t retained_bytes(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(double))
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * sizeof(double);
    if (bytes > retained_double_array_limit) throw std::runtime_error("one array exceeds the private 3-GiB cap");
    return bytes;
}

RetainedBuffer retained_allocate(const RetainedField& F, size_t rows, size_t columns) {
    retained_bytes(rows, columns);
    RetainedBuffer data(FFLAS::fflas_new(F, std::max(size_t(1), rows * columns)));
    std::fill_n(data.get(), rows * columns, F.zero);
    return data;
}

void retained_validate(const double* data, size_t count) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error("factor or solve contains a non-balanced field element");
}

struct RetainedIndex {
    std::vector<size_t> order, pivot, free, free_position;
    std::string hash, pivot_hash;
};

RetainedIndex retained_index(const std::string& path, size_t n, size_t r) {
    std::ifstream input(path, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open permutation: " + path);
    std::vector<unsigned char> raw(4 * n), seen(n, 0);
    if (!input.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || input.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("wrong permutation-file byte length: " + path);
    Digest digest, pivot_digest;
    digest.update(raw.data(), raw.size());
    pivot_digest.update(raw.data(), 4 * r);
    RetainedIndex result;
    result.hash = digest.finish();
    result.pivot_hash = pivot_digest.finish();
    result.order.resize(n);
    result.free_position.assign(n, n);
    for (size_t i = 0; i < n; ++i) {
        const size_t index = read32(raw.data() + 4 * i);
        if (index >= n || seen[index])
            throw std::runtime_error("invalid permutation: " + path);
        seen[index] = 1;
        result.order[i] = index;
    }
    result.pivot.assign(result.order.begin(), result.order.begin() + r);
    std::fill(seen.begin(), seen.end(), 0);
    for (auto index : result.pivot) seen[index] = 1;
    for (size_t i = 0; i < n; ++i) {
        if (seen[i]) continue;
        result.free_position[i] = result.free.size();
        result.free.push_back(i);
    }
    return result;
}

unsigned retained_load(const RetainedArgument& a, const RetainedField& F,
                       const RetainedIndex& rows, const RetainedIndex& columns,
                       double* leading, double* right, double* left) {
    const size_t n = a.size, r = a.rank, h = n - r;
    std::ifstream input(a.input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open retained full factor");
    std::vector<double> row(n);
    Digest digest;
    double determinant = F.one;
    for (size_t i = 0; i < n; ++i) {
        if (!input.read(reinterpret_cast<char*>(row.data()), n * sizeof(double)))
            throw std::runtime_error("full factor has wrong byte length");
        digest.update(row.data(), n * sizeof(double));
        retained_validate(row.data(), n);
        if (i < r) {
            std::copy_n(row.data(), r, leading + i * r);
            if (F.isZero(row[i])) throw std::runtime_error("retained minor has a zero diagonal");
            F.mulin(determinant, row[i]);
            for (size_t j = r; j < n; ++j)
                right[i * h + columns.free_position[columns.order[j]]] = row[j];
        } else {
            const size_t position = rows.free_position[rows.order[i]];
            for (size_t j = 0; j < r; ++j) left[j * h + position] = row[j];
        }
    }
    if (input.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("full factor has trailing bytes");
    if (digest.finish() != a.input_hash) throw std::runtime_error("full factor SHA256 mismatch");
    Argument field_argument;
    field_argument.prime = 251;
    const unsigned value = residue(field_argument, F, determinant);
    if (value != a.determinant)
        throw std::runtime_error("leading factor determinant disagrees with the closed rank certificate");
    return value;
}

void retained_run(const RetainedArgument& a) {
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("raw factor storage requires a little-endian machine");
    const size_t n = a.size, r = a.rank, h = n - r, k = 2 * h;
    const uint64_t full_bytes = retained_bytes(n, n);
    const uint64_t factor_bytes = retained_bytes(r, r);
    const uint64_t compact_bytes = retained_bytes(r, h);
    const uint64_t kernel_bytes = retained_bytes(2 * n, k);
    const uint64_t auxiliary_bytes = sizeof(size_t) * (6 * n + r + 2 * h) + 16 * n;
    const uint64_t base_peak = std::max(factor_bytes + 2 * compact_bytes,
                                      kernel_bytes + 2 * compact_bytes) + auxiliary_bytes;
    const uint64_t planned_peak = base_peak + retained_double_workspace_reserve;
    if (planned_peak > retained_double_peak_limit)
        throw std::runtime_error("planned peak with workspace reserve exceeds the private 8-GiB cap");
    const auto started = Clock::now();
    RetainedField F(251);
    const auto rows = retained_index(a.row_order, n, r);
    const auto columns = retained_index(a.column_order, n, r);
    auto M = retained_allocate(F, r, r);
    auto X = retained_allocate(F, r, h);
    auto Y = retained_allocate(F, r, h);
    const unsigned determinant = retained_load(a, F, rows, columns, M.get(), X.get(), Y.get());
    const auto loaded = Clock::now();
    const auto factor_hash = write_array(a.factor_output, M.get(), r, r, r);
    // X=U11^-1 U12, with U12 columns already sorted by original free columns.
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                  FFLAS::FflasNonUnit, r, h, F.one, M.get(), r, X.get(), h);
    // Y=L11^-T L21^T, with L21 rows already sorted by original free rows.
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasTrans,
                  FFLAS::FflasUnit, r, h, F.one, M.get(), r, Y.get(), h);
    M.reset();
    retained_validate(X.get(), r * h);
    retained_validate(Y.get(), r * h);
    const auto solved = Clock::now();
    const auto right_hash = write_array(a.right_output, X.get(), r, h, h);
    const auto left_hash = write_array(a.left_output, Y.get(), r, h, h);
    auto K = retained_allocate(F, 2 * n, k);
    for (size_t i = 0; i < r; ++i) {
        for (size_t j = 0; j < h; ++j) {
            K.get()[rows.pivot[i] * k + j] = -Y.get()[i * h + j];
            K.get()[(n + columns.pivot[i]) * k + h + j] = -X.get()[i * h + j];
        }
    }
    std::vector<size_t> coordinate_rows(k), identity(r);
    std::iota(identity.begin(), identity.end(), 0);
    for (size_t j = 0; j < h; ++j) {
        K.get()[rows.free[j] * k + j] = F.one;
        K.get()[(n + columns.free[j]) * k + h + j] = F.one;
        coordinate_rows[j] = rows.free[j];
        coordinate_rows[h + j] = n + columns.free[j];
    }
    X.reset();
    Y.reset();
    const auto kernel_hash = write_array(a.kernel_output, K.get(), 2 * n, k, k);
    const auto written = Clock::now();
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_spectator_kernel_from_retained_factor\",\"prime\":251"
        << ",\"field_storage\":\"double\",\"storage_bits\":64"
        << ",\"engine_scope\":\"isolated double prime-251 retained-factor recovery\""
        << ",\"double_to_float_crossover\":0"
        << ",\"size\":" << n << ",\"rank\":" << r << ",\"known_block_rank\":" << r
        << ",\"known_wall_rank\":" << 2 * r << ",\"kernel_dimension\":" << k
        << ",\"retained_minor_rank\":" << r
        << ",\"retained_minor_determinant_mod_prime\":" << determinant
        << ",\"known_minor_determinant_mod_prime\":" << a.determinant
        << ",\"rank_recomputed\":false,\"full_matrix_rank_recomputed\":false"
        << ",\"kernel_residual_checked\":false"
        << ",\"rank_precondition\":\"the supplied full PLUQ and rank are certified separately; only triangular solves are performed\""
        << ",\"wall_identity\":\"D=[[0,B],[-B^T,0]] in physical W then U order\""
        << ",\"kernel_identity\":\"K=diag(L,N); L[R,:]=-Y,L[P,:]=I; N[C,:]=-X,N[Q,:]=I; X=U11^-1*U12=M^-1*B[R,Q]; Y=L11^-T*L21^T=M^-T*B[P,C]^T\""
        << ",\"input_path\":" << quoted(a.input) << ",\"input_sha256\":" << quoted(a.input_hash)
        << ",\"input_format\":\"float64-le-row-major-full-PLUQ\""
        << ",\"source_sha256\":{\"engine\":" << quoted(a.source_hash)
        << ",\"frozen_backend\":" << quoted(a.backend_hash) << '}'
        << ",\"rank_certificate_sha256\":" << quoted(a.certificate_hash)
        << ",\"full_input_factor\":{\"path\":" << quoted(a.input)
        << ",\"sha256\":" << quoted(a.input_hash) << ",\"rows\":" << n << ",\"cols\":" << n
        << ",\"byte_count\":" << full_bytes << ",\"format\":\"float64-le-row-major\""
        << ",\"diagonal_convention\":\"unit L; stored U diagonal\""
        << ",\"row_order_input\":" << quoted(a.row_order)
        << ",\"row_order_sha256\":" << quoted(rows.hash)
        << ",\"column_order_input\":" << quoted(a.column_order)
        << ",\"column_order_sha256\":" << quoted(columns.hash) << '}'
        << ",\"pivot_rows\":{\"sha256\":" << quoted(rows.pivot_hash)
        << ",\"hash_encoding\":\"uint32-le\",\"index\":";
    array_json(out, rows.pivot);
    out << "},\"pivot_columns\":{\"sha256\":" << quoted(columns.pivot_hash)
        << ",\"hash_encoding\":\"uint32-le\",\"index\":";
    array_json(out, columns.pivot);
    out << "},\"free_row_index\":";
    array_json(out, rows.free);
    out << ",\"free_column_index\":";
    array_json(out, columns.free);
    out << ",\"coordinate_rows\":";
    array_json(out, coordinate_rows);
    out << ",\"factorization\":{\"path\":" << quoted(a.factor_output)
        << ",\"sha256\":" << quoted(factor_hash) << ",\"rows\":" << r << ",\"cols\":" << r
        << ",\"rank\":" << r << ",\"byte_count\":" << factor_bytes
        << ",\"format\":\"float64-le-row-major\",\"diagonal_convention\":\"unit L; stored U diagonal\""
        << ",\"meaning\":\"retained leading L11/U11 for ordered minor M=B[R,C]; M=L11*U11 with identity local permutations\""
        << ",\"row_order\":";
    array_json(out, identity);
    out << ",\"column_order\":";
    array_json(out, identity);
    out << ",\"physical_row_order\":";
    array_json(out, rows.pivot);
    out << ",\"physical_column_order\":";
    array_json(out, columns.pivot);
    out << ",\"row_lapack\":";
    array_json(out, identity);
    out << ",\"column_lapack\":";
    array_json(out, identity);
    out << '}'
        << ",\"right_compact\":{\"path\":" << quoted(a.right_output)
        << ",\"sha256\":" << quoted(right_hash) << ",\"rows\":" << r << ",\"cols\":" << h
        << ",\"byte_count\":" << compact_bytes << ",\"format\":\"float64-le-row-major\""
        << ",\"meaning\":\"X=M^-1*B[R,Q]; rows follow supplied C; columns follow ascending free Q\"}"
        << ",\"left_compact\":{\"path\":" << quoted(a.left_output)
        << ",\"sha256\":" << quoted(left_hash) << ",\"rows\":" << r << ",\"cols\":" << h
        << ",\"byte_count\":" << compact_bytes << ",\"format\":\"float64-le-row-major\""
        << ",\"meaning\":\"Y=M^-T*B[P,C]^T; rows follow supplied R; columns follow ascending free P\"}"
        << ",\"kernel\":{\"path\":" << quoted(a.kernel_output)
        << ",\"sha256\":" << quoted(kernel_hash) << ",\"rows\":" << 2 * n << ",\"cols\":" << k
        << ",\"byte_count\":" << kernel_bytes << ",\"format\":\"float64-le-row-major\""
        << ",\"row_order\":\"original W row order followed by original U column order\""
        << ",\"column_order\":\"left kernel in ascending free W order, then right kernel in ascending free U order\""
        << ",\"coordinate_identity\":\"K[coordinate_rows,:]=I\"}"
        << ",\"planned_peak_base_array_bytes\":" << base_peak
        << ",\"single_array_byte_cap\":" << retained_double_array_limit
        << ",\"backend_workspace_included_in_plan\":true"
        << ",\"backend_workspace_reserve_bytes\":" << retained_double_workspace_reserve
        << ",\"backend_workspace_reserve_is_estimate\":true"
        << ",\"planned_peak_bytes\":" << planned_peak
        << ",\"planned_peak_byte_cap\":" << retained_double_peak_limit
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - started).count()
        << ",\"factor_write_and_solve_seconds\":" << std::chrono::duration<double>(solved - loaded).count()
        << ",\"compact_and_kernel_write_seconds\":" << std::chrono::duration<double>(written - solved).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(written - started).count()
        << "}\n";
    write_result(a.output, out.str());
    std::cerr << "retained-factor spectator kernel " << 2 * n << 'x' << k
              << ", no rank elimination, "
              << std::chrono::duration<double>(written - started).count() << " s\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        retained_run(parse_retained(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-spectator-factor-kernel-double-engine: " << error.what() << '\n';
        return 2;
    }
}
