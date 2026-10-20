// Exact projected inverse form for a certified invertible physical star wall.
// D = [[0,B],[-B^T,F]], B full row rank, S=N^T F N invertible.
// All historical engines remain unchanged; include only their frozen helpers.
// Record hashes of this file and nonic-wall-rank-engine.cpp.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
struct StarArgument {
    size_t pivot = 0, free = 0, width = 0, kernel_rows = 0, kernel_cols = 0;
    unsigned prime = 251;
    std::string b_factor, b_hash, b_rows, b_columns, x, x_hash, f, f_hash;
    std::string schur, schur_hash, s_factor, s_factor_hash, s_rows, s_columns;
    std::string rhs, rhs_hash, g, g_hash, kernel, kernel_hash, rhs_output;
    std::string factor_output, form_output, solution_output, output;
};

StarArgument parse_star(int argc, char** argv) {
    StarArgument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--pivot-size R --free-size H --rhs-width K --prime 251\n"
                << "--b-factor RAW --b-factor-sha256 HASH --b-row-order U32 --b-column-order U32\n"
                << "--x RAW --x-sha256 HASH --f TRIPLET --f-sha256 HASH\n"
                << "--schur RAW --schur-sha256 HASH --form-output RAW --output JSON\n"
                << "RHS: --rhs RAW --rhs-sha256 HASH\n"
                << " OR: --g-input TRIPLET --g-sha256 HASH --kernel-input RAW --kernel-sha256 HASH\n"
                << "     --kernel-rows A --kernel-cols K --rhs-output RAW\n"
                << "Reuse: --schur-factor RAW --schur-factor-sha256 HASH\n"
                << "       --schur-factor-row-order U32 --schur-factor-column-order U32\n"
                << "Optional: --schur-factor-output RAW --solution-output RAW\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--pivot-size") a.pivot = number(value);
        else if (key == "--free-size") a.free = number(value);
        else if (key == "--rhs-width") a.width = number(value);
        else if (key == "--prime") a.prime = number(value);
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
        else if (key == "--schur-factor") a.s_factor = value;
        else if (key == "--schur-factor-sha256") a.s_factor_hash = value;
        else if (key == "--schur-factor-row-order") a.s_rows = value;
        else if (key == "--schur-factor-column-order") a.s_columns = value;
        else if (key == "--rhs") a.rhs = value;
        else if (key == "--rhs-sha256") a.rhs_hash = value;
        else if (key == "--g-input") a.g = value;
        else if (key == "--g-sha256") a.g_hash = value;
        else if (key == "--kernel-input") a.kernel = value;
        else if (key == "--kernel-sha256") a.kernel_hash = value;
        else if (key == "--kernel-rows") a.kernel_rows = number(value);
        else if (key == "--kernel-cols") a.kernel_cols = number(value);
        else if (key == "--rhs-output") a.rhs_output = value;
        else if (key == "--schur-factor-output") a.factor_output = value;
        else if (key == "--form-output") a.form_output = value;
        else if (key == "--solution-output") a.solution_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.pivot || !a.free || !a.width || a.prime != 251
        || a.pivot > UINT32_MAX || a.free > UINT32_MAX - a.pivot
        || a.pivot > UINT32_MAX - (a.pivot + a.free))
        throw std::runtime_error("require positive uint32 dimensions and prime 251");
    const bool streamed = !a.g.empty();
    if (streamed) {
        if (!a.rhs.empty() || !a.rhs_hash.empty() || a.kernel.empty()
            || !a.kernel_rows || a.kernel_cols != a.width || a.rhs_output.empty()
            || a.g_hash.size() != 64 || a.kernel_hash.size() != 64)
            throw std::runtime_error("streamed RHS requires G, kernel, matching dimensions, hashes and fresh RHS output");
    } else if (a.rhs.empty() || a.rhs_hash.size() != 64 || !a.kernel.empty()
               || !a.rhs_output.empty() || !a.g_hash.empty() || !a.kernel_hash.empty()
               || a.kernel_rows || a.kernel_cols) {
        throw std::runtime_error("select exactly one complete RHS input mode");
    }
    if (a.s_factor.empty()) {
        if (!a.s_factor_hash.empty() || !a.s_rows.empty() || !a.s_columns.empty())
            throw std::runtime_error("partial retained Schur factor arguments");
    } else if (a.s_factor_hash.size() != 64 || a.s_rows.empty() || a.s_columns.empty()) {
        throw std::runtime_error("retained Schur factor needs hash and both local orders");
    }
    for (const auto& hash : {a.b_hash, a.x_hash, a.f_hash, a.schur_hash})
        if (hash.size() != 64) throw std::runtime_error("four primary input SHA256 digests are required");
    std::vector<std::string> inputs = {
        a.b_factor, a.b_rows, a.b_columns, a.x, a.f, a.schur
    };
    if (streamed) { inputs.push_back(a.g); inputs.push_back(a.kernel); }
    else inputs.push_back(a.rhs);
    if (!a.s_factor.empty()) {
        inputs.push_back(a.s_factor); inputs.push_back(a.s_rows); inputs.push_back(a.s_columns);
    }
    std::vector<std::string> normalized;
    for (const auto& path : inputs) {
        if (path.empty()) throw std::runtime_error("all primary input paths are required");
        normalized.push_back(std::filesystem::weakly_canonical(path).string());
    }
    if (a.form_output.empty() || a.output.empty())
        throw std::runtime_error("form-output and output are required");
    for (const auto& path : {a.form_output, a.output, a.factor_output,
                             a.solution_output, a.rhs_output}) {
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

using StarField = Givaro::ModularBalanced<float>;
struct StarDelete { void operator()(float* p) const { FFLAS::fflas_delete(p); } };
using StarBuffer = std::unique_ptr<float, StarDelete>;

uint64_t star_bytes(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(float))
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * sizeof(float);
    if (bytes > matrix_hard_limit) throw std::runtime_error("one array exceeds 2 GiB");
    return bytes;
}
StarBuffer star_allocate(const StarField& F, size_t rows, size_t columns) {
    star_bytes(rows, columns);
    return StarBuffer(FFLAS::fflas_new(F, std::max(size_t(1), rows * columns)));
}
void star_validate(const float* data, size_t count, const std::string& label) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error(label + " contains a non-balanced field element");
}
void star_load(const std::string& path, const std::string& hash,
               size_t rows, size_t columns, float* target) {
    Argument raw;
    raw.rows = rows; raw.cols = columns; raw.prime = 251;
    raw.input = path; raw.expected_factor_digest = hash;
    read_factor(raw, target);
    star_validate(target, rows * columns, path);
}
void star_hash_file(const std::string& path, const std::string& hash, uint64_t length) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open hash input: " + path);
    std::vector<unsigned char> buffer(size_t(8) << 20);
    Digest digest;
    uint64_t total = 0;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t count = static_cast<size_t>(in.gcount());
        total += count;
        if (total > length) throw std::runtime_error("raw input has trailing bytes");
        digest.update(buffer.data(), count);
    }
    if (!in.eof() || total != length || digest.finish() != hash)
        throw std::runtime_error("raw input length or SHA256 mismatch: " + path);
}
struct StarOrder { std::vector<size_t> index; std::string hash; };
StarOrder star_order(const std::string& path, size_t count) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open permutation: " + path);
    std::vector<unsigned char> raw(4 * count), seen(count, 0);
    if (count && !in.read(reinterpret_cast<char*>(raw.data()), raw.size()))
        throw std::runtime_error("permutation file is short");
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("permutation file has trailing bytes");
    Digest digest;
    digest.update(raw.data(), raw.size());
    StarOrder result;
    result.hash = digest.finish();
    result.index.resize(count);
    for (size_t i = 0; i < count; ++i) {
        const size_t value = read32(raw.data() + 4 * i);
        if (value >= count || seen[value]) throw std::runtime_error("invalid permutation");
        seen[value] = 1;
        result.index[i] = value;
    }
    return result;
}
bool star_odd_order(const std::vector<size_t>& order) {
    std::vector<unsigned char> visited(order.size(), 0);
    size_t cycles = 0;
    for (size_t i = 0; i < order.size(); ++i) {
        if (visited[i]) continue;
        ++cycles;
        for (size_t j = i; !visited[j]; j = order[j]) visited[j] = 1;
    }
    return (order.size() - cycles) % 2;
}
void star_load_b(const StarArgument& a, float* target) {
    const size_t r = a.pivot, n = r + a.free;
    std::ifstream in(a.b_factor, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open B factor input");
    std::vector<float> row(n);
    Digest digest;
    for (size_t i = 0; i < r; ++i) {
        if (!in.read(reinterpret_cast<char*>(row.data()), n * sizeof(float)))
            throw std::runtime_error("B factor file is short");
        digest.update(row.data(), n * sizeof(float));
        star_validate(row.data(), r, "B leading factor block");
        std::copy_n(row.data(), r, target + i * r);
        if (!target[i * r + i]) throw std::runtime_error("B factor contains a zero pivot");
    }
    if (in.peek() != std::char_traits<char>::eof() || digest.finish() != a.b_hash)
        throw std::runtime_error("B factor length or SHA256 mismatch");
}

struct StarSparseInfo { uint64_t records = 0, contributions = 0, reductions = 0; };
template<class Index>
StarSparseInfo star_sparse_product(
    const StarField& F, const std::string& path, const std::string& hash,
    size_t file_rows, size_t file_cols, size_t target_rows, size_t width,
    const float* source, float* target, Index map) {
    std::fill(target, target + target_rows * width, F.zero);
    std::vector<unsigned> pending(target_rows, 0);
    std::vector<unsigned char> buffer(10 * 65536);
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open triplet input: " + path);
    Digest digest;
    StarSparseInfo info;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        digest.update(buffer.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial triplet input record");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const auto row = read32(buffer.data() + offset);
            const auto col = read32(buffer.data() + offset + 4);
            const auto value = read16(buffer.data() + offset + 8);
            if (row >= file_rows || col >= file_cols || value >= 251)
                throw std::runtime_error("invalid triplet input record");
            ++info.records;
            size_t output_row, input_row;
            if (!value || !map(row, col, output_row, input_row)) continue;
            ++info.contributions;
            float* out = target + output_row * width;
            const float* inrow = source + input_row * width;
            const float c = value > 125 ? int(value) - 251 : int(value);
            for (size_t j = 0; j < width; ++j) out[j] += c * inrow[j];
            // Exact float integer accumulation: 125 + 1073*125^2 < 2^24.
            if (++pending[output_row] == 1073) {
                FFLAS::freduce(F, 1, width, out, width);
                pending[output_row] = 0;
                ++info.reductions;
            }
        }
    }
    if (!in.eof() || digest.finish() != hash)
        throw std::runtime_error("triplet input read or SHA256 failure");
    FFLAS::freduce(F, target_rows, width, target, width);
    return info;
}

void run_star(const StarArgument& a) {
    const size_t r = a.pivot, h = a.free, n = r + h, wall = r + n, k = a.width;
    const auto rhs_bytes = star_bytes(wall, k);
    const auto q_bytes = star_bytes(r, k), v_bytes = star_bytes(h, k);
    const auto u_bytes = star_bytes(n, k), form_bytes = star_bytes(k, k);
    const auto b_bytes = star_bytes(r, r), x_bytes = star_bytes(r, h);
    const auto s_bytes = star_bytes(h, h);
    const uint64_t prepare_peak = rhs_bytes + (a.g.empty() ? 0 : star_bytes(a.kernel_rows, k));
    const uint64_t b_peak = rhs_bytes + b_bytes + q_bytes;
    const uint64_t f_peak = rhs_bytes + 2 * q_bytes + x_bytes + u_bytes + v_bytes + form_bytes;
    const uint64_t s_peak = s_bytes + 3 * v_bytes + form_bytes
        + (a.solution_output.empty() ? 0 : rhs_bytes + q_bytes + x_bytes);
    const uint64_t solution_peak = a.solution_output.empty() ? 0
        : 2 * rhs_bytes + b_bytes + 2 * u_bytes + form_bytes;
    const uint64_t base_peak = std::max({prepare_peak, b_peak, f_peak, s_peak, solution_peak});
    if (base_peak > (uint64_t(4) << 30))
        throw std::runtime_error("planned base-array peak exceeds 4 GiB");
    StarField F(251);
    const auto start = Clock::now();
    auto b_rows = star_order(a.b_rows, r);
    auto b_columns = star_order(a.b_columns, n);
    std::vector<size_t> inverse(n);
    for (size_t i = 0; i < n; ++i) inverse[b_columns.index[i]] = i;
    auto rhs = star_allocate(F, wall, k);
    std::string rhs_hash = a.rhs_hash;
    StarSparseInfo g_info, f_info, solution_f_info;
    if (a.g.empty()) star_load(a.rhs, a.rhs_hash, wall, k, rhs.get());
    else {
        auto kernel = star_allocate(F, a.kernel_rows, k);
        star_load(a.kernel, a.kernel_hash, a.kernel_rows, k, kernel.get());
        g_info = star_sparse_product(F, a.g, a.g_hash, a.kernel_rows, wall, wall, k,
            kernel.get(), rhs.get(), [](size_t row, size_t col, size_t& out, size_t& in) {
                out = col; in = row; return true;
            });
        rhs_hash = write_array(a.rhs_output, rhs.get(), wall, k, k);
    }
    const auto rhs_ready = Clock::now();

    auto q = star_allocate(F, r, k);
    {
        auto B = star_allocate(F, r, r);
        star_load_b(a, B.get());
        // Bp=R^T L U; q=U^-1 L^-1 R f is in saved B pivot-column order.
        for (size_t i = 0; i < r; ++i)
            std::copy_n(rhs.get() + b_rows.index[i] * k, k, q.get() + i * k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                      FFLAS::FflasUnit, r, k, F.one, B.get(), r, q.get(), k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                      FFLAS::FflasNonUnit, r, k, F.one, B.get(), r, q.get(), k);
    }
    const auto q_ready = Clock::now();
    auto X = star_allocate(F, r, h);
    star_load(a.x, a.x_hash, r, h, X.get());
    auto Fy0 = star_allocate(F, n, k);
    f_info = star_sparse_product(F, a.f, a.f_hash, n, n, n, k, q.get(), Fy0.get(),
        [&](size_t row, size_t col, size_t& out, size_t& in) {
            out = inverse[row]; in = inverse[col]; return in < r;
        });
    auto work = star_allocate(F, r, k);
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
    auto form = star_allocate(F, k, k);
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  k, k, r, F.one, q.get(), k, work.get(), k, F.zero, form.get(), k);
    // H0 = L-L^T, where L=q^T(half*F_PP*q-g_P).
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
    auto v = star_allocate(F, h, k);
    for (size_t i = 0; i < h; ++i) {
        const float* gq = rhs.get() + (r + b_columns.index[r + i]) * k;
        for (size_t j = 0; j < k; ++j)
            F.sub(v.get()[i * k + j], gq[j], Fy0.get()[(r + i) * k + j]);
    }
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  h, k, r, F.mOne, X.get(), h, work.get(), k, F.one, v.get(), k);
    Fy0.reset(); work.reset();
    if (a.solution_output.empty()) { X.reset(); q.reset(); rhs.reset(); }
    const auto projected_rhs_ready = Clock::now();

    auto S = star_allocate(F, h, h);
    std::vector<size_t> s_row_order(h), s_col_order(h);
    std::string s_row_hash, s_col_hash, factor_hash;
    if (a.s_factor.empty()) {
        star_load(a.schur, a.schur_hash, h, h, S.get());
        std::vector<size_t> P(h), Q(h);
        const size_t rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                                        h, h, S.get(), h, P.data(), Q.data());
        if (rank != h) throw std::runtime_error("certified full Schur matrix is singular");
        FFPACK::LAPACKPerm2MathPerm(s_row_order.data(), P.data(), h);
        FFPACK::LAPACKPerm2MathPerm(s_col_order.data(), Q.data(), h);
    } else {
        star_hash_file(a.schur, a.schur_hash, s_bytes);
        star_load(a.s_factor, a.s_factor_hash, h, h, S.get());
        auto rows = star_order(a.s_rows, h), columns = star_order(a.s_columns, h);
        s_row_order = std::move(rows.index); s_row_hash = rows.hash;
        s_col_order = std::move(columns.index); s_col_hash = columns.hash;
        factor_hash = a.s_factor_hash;
    }
    float s_determinant = F.one;
    for (size_t i = 0; i < h; ++i) {
        if (F.isZero(S.get()[i * h + i])) throw std::runtime_error("Schur factor contains a zero pivot");
        F.mulin(s_determinant, S.get()[i * h + i]);
    }
    if (star_odd_order(s_row_order) != star_odd_order(s_col_order)) F.negin(s_determinant);
    if (!a.factor_output.empty())
        factor_hash = write_array(a.factor_output, S.get(), h, h, h);
    const auto factor_ready = Clock::now();
    auto solved = star_allocate(F, h, k);
    for (size_t i = 0; i < h; ++i)
        std::copy_n(v.get() + s_row_order[i] * k, k, solved.get() + i * k);
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                  FFLAS::FflasUnit, h, k, F.one, S.get(), h, solved.get(), k);
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                  FFLAS::FflasNonUnit, h, k, F.one, S.get(), h, solved.get(), k);
    auto z = star_allocate(F, h, k);
    for (size_t i = 0; i < h; ++i)
        std::copy_n(solved.get() + i * k, k, z.get() + s_col_order[i] * k);
    solved.reset(); S.reset();
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                  k, k, h, F.one, v.get(), k, z.get(), k, F.one, form.get(), k);
    v.reset();
    FFLAS::freduce(F, k, k, form.get(), k);
    for (size_t i = 0; i < k; ++i) {
        if (!F.isZero(form.get()[i * k + i]))
            throw std::runtime_error("projected form has nonzero diagonal");
        for (size_t j = i + 1; j < k; ++j) {
            float sum;
            F.add(sum, form.get()[i * k + j], form.get()[j * k + i]);
            if (!F.isZero(sum)) throw std::runtime_error("projected form is not alternating");
        }
    }
    const auto projected = Clock::now();
    const auto form_hash = write_array(a.form_output, form.get(), k, k, k);
    std::string solution_hash;
    if (!a.solution_output.empty()) {
        auto y = star_allocate(F, n, k);
        std::copy_n(q.get(), r * k, y.get());
        std::copy_n(z.get(), h * k, y.get() + r * k);
        FFLAS::fgemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                      r, k, h, F.mOne, X.get(), h, z.get(), k, F.one, y.get(), k);
        X.reset(); q.reset(); z.reset();
        auto Fy = star_allocate(F, n, k);
        solution_f_info = star_sparse_product(F, a.f, a.f_hash, n, n, n, k, y.get(), Fy.get(),
            [&](size_t row, size_t col, size_t& out, size_t& in) {
                out = inverse[row]; in = inverse[col]; return true;
            });
        for (size_t i = 0; i < r; ++i) {
            const float* gp = rhs.get() + (r + b_columns.index[i]) * k;
            for (size_t j = 0; j < k; ++j) F.subin(Fy.get()[i * k + j], gp[j]);
        }
        auto B = star_allocate(F, r, r);
        star_load_b(a, B.get());
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasTrans,
                      FFLAS::FflasNonUnit, r, k, F.one, B.get(), r, Fy.get(), k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasTrans,
                      FFLAS::FflasUnit, r, k, F.one, B.get(), r, Fy.get(), k);
        auto solution = star_allocate(F, wall, k);
        for (size_t i = 0; i < r; ++i)
            std::copy_n(Fy.get() + i * k, k, solution.get() + b_rows.index[i] * k);
        for (size_t i = 0; i < n; ++i)
            std::copy_n(y.get() + i * k, k, solution.get() + (r + b_columns.index[i]) * k);
        star_validate(solution.get(), wall * k, "star inverse action");
        solution_hash = write_array(a.solution_output, solution.get(), wall, k, k);
    } else z.reset();
    rhs.reset();
    const auto solution_ready = Clock::now();
    std::vector<size_t> HP(k), HQ(k), h_rows(k), h_columns(k);
    const size_t rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                                    k, k, form.get(), k, HP.data(), HQ.data());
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
        << "{\"status\":\"exact_projected_star_inverse_form\",\"prime\":251"
        << ",\"pivot_size\":" << r << ",\"free_size\":" << h
        << ",\"wall_dimension\":" << wall << ",\"rhs_width\":" << k
        << ",\"rank\":" << rank << ",\"nullity\":" << k - rank
        << ",\"projected_rank\":" << rank << ",\"projected_nullity\":" << k - rank
        << ",\"known_full_wall_rank\":" << wall
        << ",\"identity\":\"q=Bp^-1*f; y0=(q,0); v=N^T*(g-F*y0); H=y0^T*F*y0+g^T*y0-y0^T*g+v^T*S^-1*v\""
        << ",\"projected_form_uses_b_transpose_solve\":false"
        << ",\"solution_requested\":" << (!a.solution_output.empty() ? "true" : "false")
        << ",\"projected_alternating_verified\":true"
        << ",\"input_sha256\":{\"b_factor\":" << quoted(a.b_hash)
        << ",\"b_row_order\":" << quoted(b_rows.hash)
        << ",\"b_column_order\":" << quoted(b_columns.hash)
        << ",\"x\":" << quoted(a.x_hash) << ",\"f\":" << quoted(a.f_hash)
        << ",\"schur\":" << quoted(a.schur_hash) << ",\"rhs\":" << quoted(rhs_hash);
    if (!a.g.empty())
        out << ",\"g\":" << quoted(a.g_hash) << ",\"kernel\":" << quoted(a.kernel_hash);
    if (!a.s_factor.empty())
        out << ",\"schur_factor\":" << quoted(a.s_factor_hash)
            << ",\"schur_factor_row_order\":" << quoted(s_row_hash)
            << ",\"schur_factor_column_order\":" << quoted(s_col_hash);
    out << "},\"rhs\":{\"path\":" << quoted(a.g.empty() ? a.rhs : a.rhs_output)
        << ",\"sha256\":" << quoted(rhs_hash) << ",\"rows\":" << wall << ",\"cols\":" << k
        << ",\"byte_count\":" << rhs_bytes << ",\"format\":\"float32-le-row-major\""
        << ",\"row_order\":\"original W followed by original U\""
        << ",\"constructed_from_g_transpose_kernel\":" << (!a.g.empty() ? "true" : "false") << '}'
        << ",\"schur_factorization\":{\"rank\":" << h << ",\"rows\":" << h << ",\"cols\":" << h
        << ",\"reused\":" << (!a.s_factor.empty() ? "true" : "false")
        << ",\"retained\":" << (!factor_hash.empty() ? "true" : "false")
        << ",\"determinant_mod_prime\":" << residue(raw, F, s_determinant)
        << ",\"byte_count\":" << s_bytes << ",\"format\":\"float32-le-row-major\""
        << ",\"diagonal_mode\":\"FflasNonUnit\",\"row_order\":";
    array_json(out, s_row_order);
    out << ",\"column_order\":";
    array_json(out, s_col_order);
    if (!factor_hash.empty())
        out << ",\"path\":" << quoted(a.factor_output.empty() ? a.s_factor : a.factor_output)
            << ",\"sha256\":" << quoted(factor_hash);
    out << "},\"form\":{\"path\":" << quoted(a.form_output)
        << ",\"sha256\":" << quoted(form_hash) << ",\"rows\":" << k << ",\"cols\":" << k
        << ",\"byte_count\":" << form_bytes << ",\"format\":\"float32-le-row-major\""
        << ",\"meaning\":\"rhs^T*old_wall^-1*rhs\"}";
    if (!a.solution_output.empty())
        out << ",\"solution\":{\"path\":" << quoted(a.solution_output)
            << ",\"sha256\":" << quoted(solution_hash) << ",\"rows\":" << wall << ",\"cols\":" << k
            << ",\"byte_count\":" << rhs_bytes << ",\"format\":\"float32-le-row-major\""
            << ",\"row_order\":\"original W followed by original U\"}";
    out << ",\"minor\":{\"size\":" << rank << ",\"row_index\":";
    array_json(out, h_rows, rank);
    out << ",\"column_index\":";
    array_json(out, h_columns, rank);
    out << ",\"determinant_mod_prime\":" << residue(raw, F, minor_determinant)
        << ",\"order\":\"factorization_order_not_sorted\",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << "},\"g_input_records\":" << g_info.records
        << ",\"g_contributions\":" << g_info.contributions
        << ",\"g_periodic_reductions\":" << g_info.reductions
        << ",\"f_input_records\":" << f_info.records
        << ",\"f_y0_contributions\":" << f_info.contributions
        << ",\"f_periodic_reductions\":" << f_info.reductions + solution_f_info.reductions
        << ",\"exact_accumulation_batch_limit\":1073"
        << ",\"planned_peak_base_array_bytes\":" << base_peak
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"rhs_seconds\":" << std::chrono::duration<double>(rhs_ready - start).count()
        << ",\"pivot_solve_seconds\":" << std::chrono::duration<double>(q_ready - rhs_ready).count()
        << ",\"sparse_and_projection_seconds\":" << std::chrono::duration<double>(projected_rhs_ready - q_ready).count()
        << ",\"schur_factor_seconds\":" << std::chrono::duration<double>(factor_ready - projected_rhs_ready).count()
        << ",\"schur_solve_and_form_seconds\":" << std::chrono::duration<double>(projected - factor_ready).count()
        << ",\"write_and_optional_solution_seconds\":" << std::chrono::duration<double>(solution_ready - projected).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - solution_ready).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(ranked - start).count() << "}\n";
    write_result(a.output, out.str());
    std::cerr << "projected star inverse form " << k << 'x' << k << ", rank " << rank
              << ", " << std::chrono::duration<double>(ranked - start).count() << " seconds\n";
}
} // namespace

int main(int argc, char** argv) {
    try { run_star(parse_star(argc, argv)); return 0; }
    catch (const std::exception& error) {
        std::cerr << "nonic-star-projected-engine: " << error.what() << '\n';
        return 2;
    }
}
