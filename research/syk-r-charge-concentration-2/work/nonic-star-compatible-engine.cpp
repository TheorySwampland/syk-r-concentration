// Compatible projected inverse form for D=[[0,B],[-B^T,F]], B full row rank,
// with a singular S=N^T*F*N of separately certified rank. The ordered certified
// S minor is supplied; only that minor may be factored. Full S*z=v is checked.
// Historical engines remain unchanged. Record hashes of this source and helper.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
struct CompatibleArgument {
    size_t pivot = 0, free = 0, schur_rank = 0, width = 0;
    std::string b_factor, b_hash, b_rows, b_columns, x, x_hash, f, f_hash;
    std::string schur, schur_hash, s_rows, s_columns;
    std::string minor_factor, minor_hash, minor_rows, minor_columns;
    std::string rhs, rhs_hash, factor_output, v_output, z_output, form_output, output;
};

CompatibleArgument parse_compatible(int argc, char** argv) {
    CompatibleArgument a;
    bool have_rank = false;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--pivot-size R --free-size H --schur-rank S --rhs-width K --prime 251\n"
                << "--b-factor RAW --b-factor-sha256 HASH --b-row-order U32 --b-column-order U32\n"
                << "--x RAW --x-sha256 HASH --f TRIPLET --f-sha256 HASH\n"
                << "--schur RAW --schur-sha256 HASH\n"
                << "--schur-pivot-rows U32 --schur-pivot-columns U32\n"
                << "--rhs RAW --rhs-sha256 HASH --z-output RAW --form-output RAW --output JSON\n"
                << "Optional retained minor (all four required):\n"
                << " --schur-minor-factor RAW --schur-minor-factor-sha256 HASH\n"
                << " --schur-minor-row-order U32 --schur-minor-column-order U32\n"
                << "Optional: --schur-minor-factor-output RAW --projected-rhs-output RAW\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--pivot-size") a.pivot = number(value);
        else if (key == "--free-size") a.free = number(value);
        else if (key == "--schur-rank") { a.schur_rank = number(value); have_rank = true; }
        else if (key == "--rhs-width") a.width = number(value);
        else if (key == "--prime") {
            if (number(value) != 251) throw std::runtime_error("only prime 251 is supported");
        }
        else if (key == "--b-factor") a.b_factor = value;
        else if (key == "--b-factor-sha256") a.b_hash = value;
        else if (key == "--b-row-order") a.b_rows = value;
        else if (key == "--b-column-order") a.b_columns = value;
        else if (key == "--x") a.x = value;
        else if (key == "--x-sha256") a.x_hash = value;
        else if (key == "--f") a.f = value;
        else if (key == "--f-sha256") a.f_hash = value;
        else if (key == "--schur") a.schur = value;
        else if (key == "--schur-sha256") a.schur_hash = value;
        else if (key == "--schur-pivot-rows") a.s_rows = value;
        else if (key == "--schur-pivot-columns") a.s_columns = value;
        else if (key == "--schur-minor-factor") a.minor_factor = value;
        else if (key == "--schur-minor-factor-sha256") a.minor_hash = value;
        else if (key == "--schur-minor-row-order") a.minor_rows = value;
        else if (key == "--schur-minor-column-order") a.minor_columns = value;
        else if (key == "--rhs") a.rhs = value;
        else if (key == "--rhs-sha256") a.rhs_hash = value;
        else if (key == "--schur-minor-factor-output") a.factor_output = value;
        else if (key == "--projected-rhs-output") a.v_output = value;
        else if (key == "--z-output") a.z_output = value;
        else if (key == "--form-output") a.form_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.pivot || !a.free || !a.width || !have_rank || a.schur_rank >= a.free
        || a.schur_rank % 2 || a.width > UINT32_MAX || a.pivot > UINT32_MAX
        || a.free > UINT32_MAX - a.pivot
        || a.pivot > UINT32_MAX - (a.pivot + a.free))
        throw std::runtime_error("require positive dimensions, even 0 <= S < H, and uint32 indices");
    for (const auto& hash : {a.b_hash, a.x_hash, a.f_hash, a.schur_hash, a.rhs_hash})
        if (hash.size() != 64) throw std::runtime_error("all five primary SHA256 digests are required");
    std::vector<std::string> inputs = {
        a.b_factor, a.b_rows, a.b_columns, a.x, a.f, a.schur, a.s_rows, a.s_columns, a.rhs
    };
    if (a.minor_factor.empty()) {
        if (!a.minor_hash.empty() || !a.minor_rows.empty() || !a.minor_columns.empty())
            throw std::runtime_error("partial retained-minor input group");
    } else {
        if (a.minor_hash.size() != 64 || a.minor_rows.empty() || a.minor_columns.empty())
            throw std::runtime_error("retained minor requires its hash and both local orders");
        inputs.insert(inputs.end(), {a.minor_factor, a.minor_rows, a.minor_columns});
    }
    std::vector<std::string> normalized;
    for (const auto& path : inputs) {
        if (path.empty()) throw std::runtime_error("all primary input paths are required");
        normalized.push_back(std::filesystem::weakly_canonical(path).string());
    }
    if (a.z_output.empty() || a.form_output.empty() || a.output.empty())
        throw std::runtime_error("z-output, form-output and output are required");
    for (const auto& path : {a.z_output, a.form_output, a.output, a.factor_output, a.v_output}) {
        if (path.empty()) continue;
        if (std::filesystem::exists(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto full = std::filesystem::weakly_canonical(path).string();
        if (std::find(normalized.begin(), normalized.end(), full) != normalized.end())
            throw std::runtime_error("outputs must be distinct from all inputs and outputs");
        normalized.push_back(full);
    }
    return a;
}

using CompatibleField = Givaro::ModularBalanced<float>;
struct CompatibleDelete { void operator()(float* p) const { FFLAS::fflas_delete(p); } };
using CompatibleBuffer = std::unique_ptr<float, CompatibleDelete>;

uint64_t compatible_bytes(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(float))
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * sizeof(float);
    if (bytes > matrix_hard_limit) throw std::runtime_error("one array exceeds 2 GiB");
    return bytes;
}
CompatibleBuffer compatible_allocate(const CompatibleField& F, size_t rows, size_t cols) {
    compatible_bytes(rows, cols);
    return CompatibleBuffer(FFLAS::fflas_new(F, std::max(size_t(1), rows * cols)));
}
void compatible_validate(const float* data, size_t count, const std::string& label) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error(label + " contains a non-balanced field element");
}
void compatible_load(const std::string& path, const std::string& hash,
                     size_t rows, size_t cols, float* target) {
    Argument raw;
    raw.rows = rows; raw.cols = cols; raw.prime = 251;
    raw.input = path; raw.expected_factor_digest = hash;
    read_factor(raw, target);
    compatible_validate(target, rows * cols, path);
}
struct CompatibleIndex { std::vector<size_t> index; std::string hash; };
CompatibleIndex compatible_index(const std::string& path, size_t count, size_t bound) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open index input: " + path);
    std::vector<unsigned char> raw(4 * count), seen(bound, 0);
    if (count && !in.read(reinterpret_cast<char*>(raw.data()), raw.size()))
        throw std::runtime_error("index input is short: " + path);
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("index input has trailing bytes: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    CompatibleIndex result;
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
bool compatible_odd_order(const std::vector<size_t>& order) {
    std::vector<unsigned char> visited(order.size(), 0);
    size_t cycles = 0;
    for (size_t i = 0; i < order.size(); ++i) {
        if (visited[i]) continue;
        ++cycles;
        for (size_t j = i; !visited[j]; j = order[j]) visited[j] = 1;
    }
    return (order.size() - cycles) % 2;
}
void compatible_load_b(const CompatibleArgument& a, float* target) {
    const size_t r = a.pivot, n = r + a.free;
    std::ifstream in(a.b_factor, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open B factor input");
    std::vector<float> row(n);
    Digest digest;
    for (size_t i = 0; i < r; ++i) {
        if (!in.read(reinterpret_cast<char*>(row.data()), n * sizeof(float)))
            throw std::runtime_error("B factor input is short");
        digest.update(row.data(), n * sizeof(float));
        compatible_validate(row.data(), r, "B leading factor block");
        std::copy_n(row.data(), r, target + i * r);
        if (!target[i * r + i]) throw std::runtime_error("B factor has a zero pivot");
    }
    if (in.peek() != std::char_traits<char>::eof() || digest.finish() != a.b_hash)
        throw std::runtime_error("B factor input length or SHA256 mismatch");
}

struct CompatibleSparseInfo { uint64_t records = 0, contributions = 0, reductions = 0; };
CompatibleSparseInfo compatible_apply_f(
    const CompatibleArgument& a, const CompatibleField& F,
    const std::vector<size_t>& inverse, const float* q, float* target) {
    const size_t r = a.pivot, n = r + a.free, k = a.width;
    std::fill(target, target + n * k, F.zero);
    std::vector<unsigned> pending(n, 0);
    std::vector<unsigned char> buffer(10 * 65536);
    std::ifstream in(a.f, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse F input");
    Digest digest;
    CompatibleSparseInfo info;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        digest.update(buffer.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial sparse F record");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const auto row = read32(buffer.data() + offset);
            const auto col = read32(buffer.data() + offset + 4);
            const auto value = read16(buffer.data() + offset + 8);
            if (row >= n || col >= n || value >= 251)
                throw std::runtime_error("invalid sparse F record");
            ++info.records;
            const size_t inrow = inverse[col], outrow = inverse[row];
            if (!value || inrow >= r) continue;
            ++info.contributions;
            const float c = value > 125 ? int(value) - 251 : int(value);
            const float* input = q + inrow * k;
            float* output = target + outrow * k;
            for (size_t j = 0; j < k; ++j) output[j] += c * input[j];
            // Exact integer accumulation: 125+1073*125^2 < 2^24.
            if (++pending[outrow] == 1073) {
                FFLAS::freduce(F, 1, k, output, k);
                pending[outrow] = 0;
                ++info.reductions;
            }
        }
    }
    if (!in.eof() || digest.finish() != a.f_hash)
        throw std::runtime_error("sparse F read or SHA256 failure");
    FFLAS::freduce(F, n, k, target, k);
    return info;
}

void compatible_raw_json(std::ostream& out, const std::string& path,
                         const std::string& hash, size_t rows, size_t cols) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(hash)
        << ",\"rows\":" << rows << ",\"cols\":" << cols
        << ",\"byte_count\":" << compatible_bytes(rows, cols)
        << ",\"format\":\"float32-le-row-major\"}";
}
void compatible_index_json(std::ostream& out, const std::string& path,
                           const CompatibleIndex& index) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(index.hash)
        << ",\"format\":\"uint32-le\",\"index\":";
    array_json(out, index.index);
    out << '}';
}

void run_compatible(const CompatibleArgument& a) {
    const size_t r = a.pivot, h = a.free, s = a.schur_rank, k = a.width;
    const size_t n = r + h, wall = r + n;
    const uint64_t rhs_bytes = compatible_bytes(wall, k), q_bytes = compatible_bytes(r, k);
    const uint64_t v_bytes = compatible_bytes(h, k), form_bytes = compatible_bytes(k, k);
    const uint64_t b_bytes = compatible_bytes(r, r), x_bytes = compatible_bytes(r, h);
    const uint64_t fy_bytes = compatible_bytes(n, k), schur_bytes = compatible_bytes(h, h);
    const uint64_t minor_bytes = compatible_bytes(s, s), solve_bytes = compatible_bytes(s, k);
    compatible_bytes(r, n);
    const uint64_t b_peak = rhs_bytes + b_bytes + q_bytes;
    const uint64_t projection_peak = rhs_bytes + 2 * q_bytes + x_bytes + fy_bytes + v_bytes + form_bytes;
    const uint64_t minor_peak = schur_bytes + minor_bytes + v_bytes + form_bytes + solve_bytes;
    const uint64_t compatibility_peak = schur_bytes + 3 * v_bytes + form_bytes;
    const uint64_t scatter_peak = schur_bytes + 2 * v_bytes + form_bytes + solve_bytes;
    const uint64_t base_peak = std::max({b_peak, projection_peak, minor_peak,
                                       compatibility_peak, scatter_peak});
    const uint64_t index_allowance = 64 * uint64_t(n) + 64 * uint64_t(s)
        + 48 * uint64_t(k) + (uint64_t(2) << 20);
    if (base_peak + index_allowance > (uint64_t(4) << 30))
        throw std::runtime_error("planned arrays and index allowance exceed 4 GiB");
    CompatibleField F(251);
    const auto start = Clock::now();
    auto b_rows = compatible_index(a.b_rows, r, r);
    auto b_columns = compatible_index(a.b_columns, n, n);
    auto s_rows = compatible_index(a.s_rows, s, h);
    auto s_columns = compatible_index(a.s_columns, s, h);
    std::vector<size_t> inverse(n);
    for (size_t i = 0; i < n; ++i) inverse[b_columns.index[i]] = i;
    auto rhs = compatible_allocate(F, wall, k);
    compatible_load(a.rhs, a.rhs_hash, wall, k, rhs.get());
    const auto loaded = Clock::now();
    auto q = compatible_allocate(F, r, k);
    {
        auto B = compatible_allocate(F, r, r);
        compatible_load_b(a, B.get());
        for (size_t i = 0; i < r; ++i)
            std::copy_n(rhs.get() + b_rows.index[i] * k, k, q.get() + i * k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                      FFLAS::FflasUnit, r, k, F.one, B.get(), r, q.get(), k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                      FFLAS::FflasNonUnit, r, k, F.one, B.get(), r, q.get(), k);
    }
    const auto q_ready = Clock::now();
    auto X = compatible_allocate(F, r, h);
    compatible_load(a.x, a.x_hash, r, h, X.get());
    auto Fy0 = compatible_allocate(F, n, k);
    const auto f_info = compatible_apply_f(a, F, inverse, q.get(), Fy0.get());
    auto work = compatible_allocate(F, r, k);
    float half;
    F.init(half, 126);
    for (size_t i = 0; i < r; ++i) {
        const float* gp = rhs.get() + (r + b_columns.index[i]) * k;
        for (size_t j = 0; j < k; ++j) {
            float scaled;
            F.mul(scaled, half, Fy0.get()[i * k + j]);
            F.sub(work.get()[i * k + j], scaled, gp[j]);
        }
    }
    auto form = compatible_allocate(F, k, k);
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  k, k, r, F.one, q.get(), k, work.get(), k, F.zero, form.get(), k);
    for (size_t i = 0; i < k; ++i) {
        form.get()[i * k + i] = F.zero;
        for (size_t j = i + 1; j < k; ++j) {
            float value;
            F.sub(value, form.get()[i * k + j], form.get()[j * k + i]);
            F.assign(form.get()[i * k + j], value);
            F.neg(form.get()[j * k + i], value);
        }
    }
    for (size_t i = 0; i < r; ++i) {
        const float* gp = rhs.get() + (r + b_columns.index[i]) * k;
        for (size_t j = 0; j < k; ++j)
            F.sub(work.get()[i * k + j], gp[j], Fy0.get()[i * k + j]);
    }
    auto v = compatible_allocate(F, h, k);
    for (size_t i = 0; i < h; ++i) {
        const float* gq = rhs.get() + (r + b_columns.index[r + i]) * k;
        for (size_t j = 0; j < k; ++j)
            F.sub(v.get()[i * k + j], gq[j], Fy0.get()[(r + i) * k + j]);
    }
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  h, k, r, F.mOne, X.get(), h, work.get(), k, F.one, v.get(), k);
    Fy0.reset(); work.reset(); X.reset(); q.reset(); rhs.reset();
    const auto projected_rhs_ready = Clock::now();

    auto S = compatible_allocate(F, h, h);
    compatible_load(a.schur, a.schur_hash, h, h, S.get());
    std::vector<size_t> local_rows(s), local_columns(s);
    std::string local_row_hash, local_column_hash, factor_hash = a.minor_hash;
    auto solved = compatible_allocate(F, s, k);
    float source_minor_determinant = F.one;
    {
        auto M = compatible_allocate(F, s, s);
        if (a.minor_factor.empty()) {
            for (size_t i = 0; i < s; ++i)
                for (size_t j = 0; j < s; ++j)
                    M.get()[i * s + j] = S.get()[s_rows.index[i] * h + s_columns.index[j]];
            std::vector<size_t> P(s), Q(s);
            const size_t found = s ? FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                s, s, M.get(), s, P.data(), Q.data()) : 0;
            if (found != s) throw std::runtime_error("supplied certified Schur minor is singular");
            if (s) {
                FFPACK::LAPACKPerm2MathPerm(local_rows.data(), P.data(), s);
                FFPACK::LAPACKPerm2MathPerm(local_columns.data(), Q.data(), s);
            }
        } else {
            compatible_load(a.minor_factor, a.minor_hash, s, s, M.get());
            auto rows = compatible_index(a.minor_rows, s, s);
            auto columns = compatible_index(a.minor_columns, s, s);
            local_rows = std::move(rows.index); local_row_hash = rows.hash;
            local_columns = std::move(columns.index); local_column_hash = columns.hash;
        }
        for (size_t i = 0; i < s; ++i) {
            if (F.isZero(M.get()[i * s + i]))
                throw std::runtime_error("retained Schur minor has a zero pivot");
            F.mulin(source_minor_determinant, M.get()[i * s + i]);
            std::copy_n(v.get() + s_rows.index[local_rows[i]] * k, k, solved.get() + i * k);
        }
        if (compatible_odd_order(local_rows) != compatible_odd_order(local_columns))
            F.negin(source_minor_determinant);
        if (!a.factor_output.empty())
            factor_hash = write_array(a.factor_output, M.get(), s, s, s);
        if (s) {
            FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                          FFLAS::FflasUnit, s, k, F.one, M.get(), s, solved.get(), k);
            FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                          FFLAS::FflasNonUnit, s, k, F.one, M.get(), s, solved.get(), k);
        }
    }
    auto z = compatible_allocate(F, h, k);
    std::fill(z.get(), z.get() + h * k, F.zero);
    for (size_t i = 0; i < s; ++i)
        std::copy_n(solved.get() + i * k, k, z.get() + s_columns.index[local_columns[i]] * k);
    solved.reset();
    const auto solved_ready = Clock::now();
    {
        auto residual = compatible_allocate(F, h, k);
        std::copy_n(v.get(), h * k, residual.get());
        FFLAS::fgemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                      h, k, h, F.one, S.get(), h, z.get(), k, F.mOne, residual.get(), k);
        for (size_t i = 0; i < h * k; ++i)
            if (!F.isZero(residual.get()[i]))
                throw std::runtime_error("S*z=v compatibility failed at row "
                    + std::to_string(i / k) + ", column " + std::to_string(i % k));
    }
    S.reset();
    const auto compatibility_ready = Clock::now();
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  k, k, h, F.one, v.get(), k, z.get(), k, F.one, form.get(), k);
    FFLAS::freduce(F, k, k, form.get(), k);
    for (size_t i = 0; i < k; ++i) {
        if (!F.isZero(form.get()[i * k + i]))
            throw std::runtime_error("projected compatible form has nonzero diagonal");
        for (size_t j = i + 1; j < k; ++j) {
            float sum;
            F.add(sum, form.get()[i * k + j], form.get()[j * k + i]);
            if (!F.isZero(sum)) throw std::runtime_error("projected compatible form is not alternating");
        }
    }
    compatible_validate(z.get(), h * k, "Schur solution");
    compatible_validate(form.get(), k * k, "projected form");
    const auto projected = Clock::now();
    const auto z_hash = write_array(a.z_output, z.get(), h, k, k);
    z.reset();
    std::string v_hash;
    if (!a.v_output.empty()) v_hash = write_array(a.v_output, v.get(), h, k, k);
    v.reset();
    const auto form_hash = write_array(a.form_output, form.get(), k, k, k);
    const auto written = Clock::now();
    std::vector<size_t> HP(k), HQ(k), h_rows(k), h_columns(k);
    const size_t rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                                    k, k, form.get(), k, HP.data(), HQ.data());
    if (rank % 2) throw std::runtime_error("alternating projected form has odd computed rank");
    FFPACK::LAPACKPerm2MathPerm(h_rows.data(), HP.data(), k);
    FFPACK::LAPACKPerm2MathPerm(h_columns.data(), HQ.data(), k);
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
        << "{\"status\":\"exact_projected_compatible_singular_star_form\",\"prime\":251"
        << ",\"pivot_size\":" << r << ",\"free_size\":" << h
        << ",\"known_schur_rank\":" << s << ",\"known_wall_rank\":" << 2 * r + s
        << ",\"wall_dimension\":" << wall << ",\"rhs_width\":" << k
        << ",\"rank\":" << rank << ",\"nullity\":" << k - rank
        << ",\"projected_rank\":" << rank << ",\"projected_nullity\":" << k - rank
        << ",\"identity\":\"q=Bp^-1*f; y0=(q,0); v=N^T*(g-F*y0); "
           "L=q^T*(half*(F*y0)_P-g_P); S*z=v; H=L-L^T+v^T*z\""
        << ",\"source_precondition\":\"certified B full row rank, X=Bp^-1*Bq, "
           "S=N^T*F*N, rank(S)=s, and retained minor factors if supplied\""
        << ",\"source_certificates_reverified\":false"
        << ",\"schur_full_matrix_refactored\":false"
        << ",\"schur_compatibility_verified\":true,\"z_free_rows_zero\":true"
        << ",\"projected_alternating_verified\":true"
        << ",\"projected_form_independent_of_solution\":true"
        << ",\"b_factor\":";
    compatible_raw_json(out, a.b_factor, a.b_hash, r, n);
    out << ",\"b_row_order\":";
    compatible_index_json(out, a.b_rows, b_rows);
    out << ",\"b_column_order\":";
    compatible_index_json(out, a.b_columns, b_columns);
    out << ",\"x\":";
    compatible_raw_json(out, a.x, a.x_hash, r, h);
    out << ",\"f\":{\"path\":" << quoted(a.f) << ",\"sha256\":" << quoted(a.f_hash)
        << ",\"rows\":" << n << ",\"cols\":" << n
        << ",\"format\":\"triplet-u32-u32-u16\"},\"schur\":";
    compatible_raw_json(out, a.schur, a.schur_hash, h, h);
    out << ",\"schur_pivot_rows\":";
    compatible_index_json(out, a.s_rows, s_rows);
    out << ",\"schur_pivot_columns\":";
    compatible_index_json(out, a.s_columns, s_columns);
    out << ",\"rhs\":";
    compatible_raw_json(out, a.rhs, a.rhs_hash, wall, k);
    out << ",\"rhs_row_order\":\"original W followed by original U\""
        << ",\"schur_minor_factorization\":{\"rank\":" << s << ",\"rows\":" << s << ",\"cols\":" << s
        << ",\"reused\":" << (!a.minor_factor.empty() ? "true" : "false")
        << ",\"retained\":" << (!factor_hash.empty() ? "true" : "false")
        << ",\"determinant_mod_prime\":" << residue(raw, F, source_minor_determinant)
        << ",\"determinant_order\":\"supplied Schur pivot R and C order\""
        << ",\"byte_count\":" << minor_bytes << ",\"format\":\"float32-le-row-major\""
        << ",\"diagonal_mode\":\"FflasNonUnit\",\"row_order\":";
    array_json(out, local_rows);
    out << ",\"column_order\":";
    array_json(out, local_columns);
    if (!a.minor_factor.empty())
        out << ",\"input_path\":" << quoted(a.minor_factor)
            << ",\"input_sha256\":" << quoted(a.minor_hash)
            << ",\"row_order_path\":" << quoted(a.minor_rows)
            << ",\"row_order_sha256\":" << quoted(local_row_hash)
            << ",\"column_order_path\":" << quoted(a.minor_columns)
            << ",\"column_order_sha256\":" << quoted(local_column_hash);
    if (!factor_hash.empty())
        out << ",\"path\":" << quoted(a.factor_output.empty() ? a.minor_factor : a.factor_output)
            << ",\"sha256\":" << quoted(factor_hash);
    out << "},\"z\":";
    compatible_raw_json(out, a.z_output, z_hash, h, k);
    out << ",\"z_row_order\":\"saved B-free-column Schur coordinate order\"";
    if (!a.v_output.empty()) {
        out << ",\"projected_rhs\":";
        compatible_raw_json(out, a.v_output, v_hash, h, k);
    }
    out << ",\"form\":";
    compatible_raw_json(out, a.form_output, form_hash, k, k);
    out << ",\"form_meaning\":\"rhs^T*V for any old_wall*V=rhs\""
        << ",\"minor\":{\"size\":" << rank << ",\"row_index\":";
    array_json(out, h_rows, rank);
    out << ",\"column_index\":";
    array_json(out, h_columns, rank);
    out << ",\"determinant_mod_prime\":" << residue(raw, F, minor_determinant)
        << ",\"order\":\"factorization_order_not_sorted\",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << "},\"f_input_records\":" << f_info.records
        << ",\"f_y0_contributions\":" << f_info.contributions
        << ",\"f_periodic_reductions\":" << f_info.reductions
        << ",\"exact_accumulation_batch_limit\":1073"
        << ",\"planned_peak_base_array_bytes\":" << base_peak
        << ",\"planned_index_allowance_bytes\":" << index_allowance
        << ",\"planned_b_solve_base_array_bytes\":" << b_peak
        << ",\"planned_projection_base_array_bytes\":" << projection_peak
        << ",\"planned_schur_minor_base_array_bytes\":" << minor_peak
        << ",\"planned_compatibility_base_array_bytes\":" << compatibility_peak
        << ",\"factorization_workspace_included_in_plan\":false"
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"b_solve_seconds\":" << std::chrono::duration<double>(q_ready - loaded).count()
        << ",\"projection_seconds\":" << std::chrono::duration<double>(projected_rhs_ready - q_ready).count()
        << ",\"schur_minor_solve_seconds\":" << std::chrono::duration<double>(solved_ready - projected_rhs_ready).count()
        << ",\"compatibility_seconds\":" << std::chrono::duration<double>(compatibility_ready - solved_ready).count()
        << ",\"form_seconds\":" << std::chrono::duration<double>(projected - compatibility_ready).count()
        << ",\"write_seconds\":" << std::chrono::duration<double>(written - projected).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - written).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(ranked - start).count() << "}\n";
    write_result(a.output, out.str());
    std::cerr << "projected compatible singular star form " << k << 'x' << k
              << ", rank " << rank << ", "
              << std::chrono::duration<double>(ranked - start).count() << " seconds\n";
}
} // namespace

int main(int argc, char** argv) {
    try { run_compatible(parse_compatible(argc, argv)); return 0; }
    catch (const std::exception& error) {
        std::cerr << "nonic-star-compatible-engine: " << error.what() << '\n';
        return 2;
    }
}
