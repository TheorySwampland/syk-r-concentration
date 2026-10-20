// Compatible projected inverse form for D=[[0,b],[-b^T,0]] with singular b.
// A separately certified rank-r minor M=b[R,C], its factors, and the compact
// left/right kernels are inputs. No factorization of b is repeated.
// Record hashes of this source and the included frozen helper source.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
struct SpectatorArgument {
    size_t size = 0, rank = 0, width = 0;
    unsigned prime = 251;
    std::string factor, factor_hash, row_order, column_order, rows, columns;
    std::string x, x_hash, y, y_hash, rhs, rhs_hash;
    std::string z_output, form_output, output;
};

SpectatorArgument parse_spectator(int argc, char** argv) {
    SpectatorArgument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--size N --rank R --rhs-width K --prime 251\n"
                << "--minor-factor RAW --minor-factor-sha256 HASH\n"
                << "--minor-row-order U32 --minor-column-order U32\n"
                << "--pivot-rows U32 --pivot-columns U32\n"
                << "--x RAW --x-sha256 HASH --y RAW --y-sha256 HASH\n"
                << "--rhs RAW --rhs-sha256 HASH\n"
                << "--z-output RAW --form-output RAW --output JSON\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--size") a.size = number(value);
        else if (key == "--rank") a.rank = number(value);
        else if (key == "--rhs-width") a.width = number(value);
        else if (key == "--prime") {
            if (number(value) != 251) throw std::runtime_error("only prime 251 is supported");
            a.prime = 251;
        }
        else if (key == "--minor-factor") a.factor = value;
        else if (key == "--minor-factor-sha256") a.factor_hash = value;
        else if (key == "--minor-row-order") a.row_order = value;
        else if (key == "--minor-column-order") a.column_order = value;
        else if (key == "--pivot-rows") a.rows = value;
        else if (key == "--pivot-columns") a.columns = value;
        else if (key == "--x") a.x = value;
        else if (key == "--x-sha256") a.x_hash = value;
        else if (key == "--y") a.y = value;
        else if (key == "--y-sha256") a.y_hash = value;
        else if (key == "--rhs") a.rhs = value;
        else if (key == "--rhs-sha256") a.rhs_hash = value;
        else if (key == "--z-output") a.z_output = value;
        else if (key == "--form-output") a.form_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.size || !a.rank || a.rank >= a.size || !a.width
        || a.size > UINT32_MAX / 2 || a.width > UINT32_MAX)
        throw std::runtime_error("require 0 < rank < size, positive width, and uint32 dimensions");
    for (const auto& hash : {a.factor_hash, a.x_hash, a.y_hash, a.rhs_hash})
        if (hash.size() != 64)
            throw std::runtime_error("factor, X, Y and RHS require expected SHA256 digests");
    std::vector<std::string> normalized;
    for (const auto& path : {a.factor, a.row_order, a.column_order, a.rows,
                             a.columns, a.x, a.y, a.rhs}) {
        if (path.empty()) throw std::runtime_error("all input paths are required");
        normalized.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (const auto& path : {a.z_output, a.form_output, a.output}) {
        if (path.empty()) throw std::runtime_error("all output paths are required");
        if (std::filesystem::exists(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto full = std::filesystem::weakly_canonical(path).string();
        if (std::find(normalized.begin(), normalized.end(), full) != normalized.end())
            throw std::runtime_error("outputs must be distinct from all inputs and outputs");
        normalized.push_back(full);
    }
    return a;
}

using SpectatorField = Givaro::ModularBalanced<float>;
struct SpectatorDelete { void operator()(float* p) const { FFLAS::fflas_delete(p); } };
using SpectatorBuffer = std::unique_ptr<float, SpectatorDelete>;

uint64_t spectator_bytes(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(float))
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * sizeof(float);
    if (bytes > matrix_hard_limit) throw std::runtime_error("one array exceeds 2 GiB");
    return bytes;
}
SpectatorBuffer spectator_allocate(const SpectatorField& F, size_t rows, size_t columns) {
    spectator_bytes(rows, columns);
    return SpectatorBuffer(FFLAS::fflas_new(F, std::max(size_t(1), rows * columns)));
}
void spectator_validate(const float* data, size_t count, const std::string& label) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error(label + " contains a non-balanced field element");
}
void spectator_load(const std::string& path, const std::string& hash,
                    size_t rows, size_t columns, float* target) {
    Argument raw;
    raw.rows = rows; raw.cols = columns; raw.prime = 251;
    raw.input = path; raw.expected_factor_digest = hash;
    read_factor(raw, target);
    spectator_validate(target, rows * columns, path);
}
struct SpectatorIndex { std::vector<size_t> index; std::string hash; };
SpectatorIndex spectator_index(const std::string& path, size_t count, size_t bound) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open index input: " + path);
    std::vector<unsigned char> raw(4 * count), seen(bound, 0);
    if (count && !in.read(reinterpret_cast<char*>(raw.data()), raw.size()))
        throw std::runtime_error("index input is short: " + path);
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("index input has trailing bytes: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    SpectatorIndex result;
    result.hash = digest.finish();
    result.index.resize(count);
    for (size_t i = 0; i < count; ++i) {
        const size_t value = read32(raw.data() + 4 * i);
        if (value >= bound || seen[value])
            throw std::runtime_error("invalid or duplicate index: " + path);
        seen[value] = 1;
        result.index[i] = value;
    }
    return result;
}
std::vector<size_t> spectator_complement(const std::vector<size_t>& pivot, size_t size) {
    std::vector<unsigned char> marked(size, 0);
    for (auto i : pivot) marked[i] = 1;
    std::vector<size_t> result;
    result.reserve(size - pivot.size());
    for (size_t i = 0; i < size; ++i) if (!marked[i]) result.push_back(i);
    return result;
}
bool spectator_odd_order(const std::vector<size_t>& order) {
    std::vector<unsigned char> visited(order.size(), 0);
    size_t cycles = 0;
    for (size_t i = 0; i < order.size(); ++i) {
        if (visited[i]) continue;
        ++cycles;
        for (size_t j = i; !visited[j]; j = order[j]) visited[j] = 1;
    }
    return (order.size() - cycles) % 2;
}

// The compact kernel has -compact on the ordered pivot coordinates and I on
// the ascending free coordinates. This checks every entry of K^T*rhs exactly.
void spectator_compatibility(
    const SpectatorField& F, const float* rhs, size_t width,
    const std::vector<size_t>& pivot, const std::vector<size_t>& free,
    const std::string& compact_path, const std::string& compact_hash,
    const std::string& label) {
    const size_t r = pivot.size(), s = free.size(), k = width;
    auto compact = spectator_allocate(F, r, s);
    spectator_load(compact_path, compact_hash, r, s, compact.get());
    auto selected = spectator_allocate(F, r, k);
    auto residual = spectator_allocate(F, s, k);
    for (size_t i = 0; i < r; ++i)
        std::copy_n(rhs + pivot[i] * k, k, selected.get() + i * k);
    for (size_t i = 0; i < s; ++i)
        std::copy_n(rhs + free[i] * k, k, residual.get() + i * k);
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  s, k, r, F.mOne, compact.get(), s, selected.get(), k,
                  F.one, residual.get(), k);
    for (size_t i = 0; i < s * k; ++i)
        if (!F.isZero(residual.get()[i]))
            throw std::runtime_error(label + " compatibility failed at residual row "
                                     + std::to_string(i / k) + ", column "
                                     + std::to_string(i % k));
}

void spectator_index_json(std::ostream& out, const std::string& path,
                          const SpectatorIndex& index) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(index.hash)
        << ",\"format\":\"uint32-le\",\"index\":";
    array_json(out, index.index);
    out << '}';
}
void spectator_raw_json(std::ostream& out, const std::string& path,
                        const std::string& hash, size_t rows, size_t cols) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(hash)
        << ",\"rows\":" << rows << ",\"cols\":" << cols
        << ",\"byte_count\":" << spectator_bytes(rows, cols)
        << ",\"format\":\"float32-le-row-major\"}";
}

void run_spectator(const SpectatorArgument& a) {
    const size_t n = a.size, r = a.rank, s = n - r, k = a.width, wall = 2 * n;
    const uint64_t rhs_bytes = spectator_bytes(wall, k);
    const uint64_t factor_bytes = spectator_bytes(r, r);
    const uint64_t compact_bytes = spectator_bytes(r, s);
    const uint64_t pivot_rhs_bytes = spectator_bytes(r, k);
    const uint64_t residual_bytes = spectator_bytes(s, k);
    const uint64_t z_bytes = spectator_bytes(n, k);
    const uint64_t form_bytes = spectator_bytes(k, k);
    const uint64_t compatibility_peak = rhs_bytes + compact_bytes + pivot_rhs_bytes + residual_bytes;
    const uint64_t solve_peak = rhs_bytes + factor_bytes + pivot_rhs_bytes;
    const uint64_t form_peak = rhs_bytes + 2 * pivot_rhs_bytes + z_bytes + form_bytes;
    const uint64_t base_peak = std::max({compatibility_peak, solve_peak, form_peak});
    const uint64_t index_allowance = 24 * uint64_t(n) + 64 * uint64_t(r)
        + 48 * uint64_t(k) + (uint64_t(1) << 20);
    if (base_peak + index_allowance > (uint64_t(4) << 30))
        throw std::runtime_error("planned arrays and index allowance exceed 4 GiB");
    const auto start = Clock::now();
    SpectatorField F(251);
    auto rows = spectator_index(a.rows, r, n);
    auto columns = spectator_index(a.columns, r, n);
    auto row_order = spectator_index(a.row_order, r, r);
    auto column_order = spectator_index(a.column_order, r, r);
    auto free_rows = spectator_complement(rows.index, n);
    auto free_columns = spectator_complement(columns.index, n);
    auto rhs = spectator_allocate(F, wall, k);
    spectator_load(a.rhs, a.rhs_hash, wall, k, rhs.get());
    const auto loaded = Clock::now();
    spectator_compatibility(F, rhs.get(), k, rows.index, free_rows,
                             a.y, a.y_hash, "left");
    const auto left_checked = Clock::now();
    spectator_compatibility(F, rhs.get() + n * k, k, columns.index, free_columns,
                             a.x, a.x_hash, "right");
    const auto compatible = Clock::now();

    auto solved = spectator_allocate(F, r, k);
    float source_minor_determinant = F.one;
    {
        auto factor = spectator_allocate(F, r, r);
        spectator_load(a.factor, a.factor_hash, r, r, factor.get());
        for (size_t i = 0; i < r; ++i) {
            if (F.isZero(factor.get()[i * r + i]))
                throw std::runtime_error("retained minor factor has a zero pivot");
            F.mulin(source_minor_determinant, factor.get()[i * r + i]);
            std::copy_n(rhs.get() + rows.index[row_order.index[i]] * k, k,
                        solved.get() + i * k);
        }
        if (spectator_odd_order(row_order.index) != spectator_odd_order(column_order.index))
            F.negin(source_minor_determinant);
        // M[local_rows,local_columns]=L*U. The solution remains in local
        // factor-column order until it is scattered to physical U coordinates.
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                      FFLAS::FflasUnit, r, k, F.one, factor.get(), r, solved.get(), k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                      FFLAS::FflasNonUnit, r, k, F.one, factor.get(), r, solved.get(), k);
    }
    spectator_validate(solved.get(), r * k, "minor solution");
    const auto solve_ready = Clock::now();
    auto z = spectator_allocate(F, n, k);
    std::fill(z.get(), z.get() + n * k, F.zero);
    auto selected_u = spectator_allocate(F, r, k);
    for (size_t i = 0; i < r; ++i) {
        const size_t physical = columns.index[column_order.index[i]];
        std::copy_n(solved.get() + i * k, k, z.get() + physical * k);
        std::copy_n(rhs.get() + (n + physical) * k, k, selected_u.get() + i * k);
    }
    auto form = spectator_allocate(F, k, k);
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  k, k, r, F.one, selected_u.get(), k, solved.get(), k,
                  F.zero, form.get(), k);
    // H=UU^T*Z-Z^T*UU equals rhs^T*V for any D*V=rhs. Both compatibility
    // checks above are needed for existence and independence of the choice V.
    for (size_t i = 0; i < k; ++i) {
        form.get()[i * k + i] = F.zero;
        for (size_t j = i + 1; j < k; ++j) {
            float value;
            F.sub(value, form.get()[i * k + j], form.get()[j * k + i]);
            F.assign(form.get()[i * k + j], value);
            F.neg(form.get()[j * k + i], value);
        }
    }
    spectator_validate(form.get(), k * k, "projected form");
    selected_u.reset(); solved.reset(); rhs.reset();
    const auto projected = Clock::now();
    const auto z_hash = write_array(a.z_output, z.get(), n, k, k);
    z.reset();
    const auto form_hash = write_array(a.form_output, form.get(), k, k, k);
    const auto written = Clock::now();

    std::vector<size_t> P(k), Q(k), h_rows(k), h_columns(k);
    const size_t rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                                    k, k, form.get(), k, P.data(), Q.data());
    if (rank % 2) throw std::runtime_error("alternating projected form has odd computed rank");
    FFPACK::LAPACKPerm2MathPerm(h_rows.data(), P.data(), k);
    FFPACK::LAPACKPerm2MathPerm(h_columns.data(), Q.data(), k);
    float minor_determinant = F.one;
    std::vector<uint64_t> diagonal(rank);
    Argument raw; raw.prime = 251;
    for (size_t i = 0; i < rank; ++i) {
        F.mulin(minor_determinant, form.get()[i * k + i]);
        diagonal[i] = residue(raw, F, form.get()[i * k + i]);
    }
    const auto ranked = Clock::now();
    rusage usage{}; getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_projected_singular_spectator_form\",\"prime\":251"
        << ",\"size\":" << n << ",\"known_rank\":" << r << ",\"free_size\":" << s
        << ",\"wall_dimension\":" << wall << ",\"known_wall_rank\":" << 2 * r
        << ",\"rhs_width\":" << k << ",\"rank\":" << rank << ",\"nullity\":" << k - rank
        << ",\"projected_rank\":" << rank << ",\"projected_nullity\":" << k - rank
        << ",\"identity\":\"Z_C=M^-1*UW_R; Z_Cfree=0; H=UU^T*Z-Z^T*UU\""
        << ",\"source_precondition\":\"certified rank(b)=r; M=b[R,C]; "
           "X=M^-1*b[R,Cfree]; Y=M^-T*b[Rfree,C]^T; retained M PLUQ factors\""
        << ",\"source_certificates_reverified\":false"
        << ",\"compatibility_left_verified\":true,\"compatibility_right_verified\":true"
        << ",\"compatibility_left_identity\":\"UW_Rfree-Y^T*UW_R=0\""
        << ",\"compatibility_right_identity\":\"UU_Cfree-X^T*UU_C=0\""
        << ",\"full_bz_equals_uw_follows_from_certified_left_kernel\":true"
        << ",\"projected_form_independent_of_solution\":true"
        << ",\"projected_alternating_by_construction\":true"
        << ",\"pivot_rows\":";
    spectator_index_json(out, a.rows, rows);
    out << ",\"pivot_columns\":";
    spectator_index_json(out, a.columns, columns);
    out << ",\"free_rows\":";
    array_json(out, free_rows);
    out << ",\"free_columns\":";
    array_json(out, free_columns);
    out << ",\"minor_factor\":";
    spectator_raw_json(out, a.factor, a.factor_hash, r, r);
    out << ",\"minor_row_order\":";
    spectator_index_json(out, a.row_order, row_order);
    out << ",\"minor_column_order\":";
    spectator_index_json(out, a.column_order, column_order);
    out << ",\"source_minor_determinant_mod_prime\":"
        << residue(raw, F, source_minor_determinant)
        << ",\"source_minor_determinant_order\":\"supplied R and C order\""
        << ",\"right_compact\":";
    spectator_raw_json(out, a.x, a.x_hash, r, s);
    out << ",\"left_compact\":";
    spectator_raw_json(out, a.y, a.y_hash, r, s);
    out << ",\"rhs\":";
    spectator_raw_json(out, a.rhs, a.rhs_hash, wall, k);
    out << ",\"rhs_row_order\":\"original W followed by original U\""
        << ",\"z\":";
    spectator_raw_json(out, a.z_output, z_hash, n, k);
    out << ",\"z_row_order\":\"original U\""
        << ",\"z_free_rows_zero\":true,\"form\":";
    spectator_raw_json(out, a.form_output, form_hash, k, k);
    out << ",\"form_meaning\":\"rhs^T*V for any D*V=rhs\""
        << ",\"minor\":{\"size\":" << rank << ",\"row_index\":";
    array_json(out, h_rows, rank);
    out << ",\"column_index\":";
    array_json(out, h_columns, rank);
    out << ",\"determinant_mod_prime\":" << residue(raw, F, minor_determinant)
        << ",\"order\":\"factorization_order_not_sorted\",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << "},\"planned_peak_base_array_bytes\":" << base_peak
        << ",\"planned_index_allowance_bytes\":" << index_allowance
        << ",\"planned_compatibility_base_array_bytes\":" << compatibility_peak
        << ",\"planned_solve_base_array_bytes\":" << solve_peak
        << ",\"planned_form_base_array_bytes\":" << form_peak
        << ",\"factorization_workspace_included_in_plan\":false"
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"left_compatibility_seconds\":" << std::chrono::duration<double>(left_checked - loaded).count()
        << ",\"right_compatibility_seconds\":" << std::chrono::duration<double>(compatible - left_checked).count()
        << ",\"minor_solve_seconds\":" << std::chrono::duration<double>(solve_ready - compatible).count()
        << ",\"form_seconds\":" << std::chrono::duration<double>(projected - solve_ready).count()
        << ",\"write_seconds\":" << std::chrono::duration<double>(written - projected).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - written).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(ranked - start).count() << "}\n";
    write_result(a.output, out.str());
    std::cerr << "projected singular spectator form " << k << 'x' << k
              << ", rank " << rank << ", "
              << std::chrono::duration<double>(ranked - start).count() << " seconds\n";
}
} // namespace

int main(int argc, char** argv) {
    try { run_spectator(parse_spectator(argc, argv)); return 0; }
    catch (const std::exception& error) {
        std::cerr << "nonic-spectator-projected-engine: " << error.what() << '\n';
        return 2;
    }
}
