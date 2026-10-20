// Recover an old physical-wall kernel from its certified star decomposition.
// The historical rank backend is included read-only for field and file helpers.
// Its entry point is renamed and is never called by this executable.
// Record hashes of this source and nonic-wall-rank-engine.cpp.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <cstring>
#include <filesystem>

namespace {
struct KernelArgument {
    size_t pivot = 0, free = 0, schur_rank = 0;
    unsigned prime = 251;
    std::string b_factor, b_hash, b_rows, b_columns;
    std::string x, x_hash, d, d_hash, schur, schur_hash;
    std::string s_rows, s_columns, schur_factor_output, kernel_output, output;
    bool check_schur_kernel = false;
};

KernelArgument parse_kernel(int argc, char** argv) {
    KernelArgument a;
    bool have_rank = false;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--check-schur-kernel") { a.check_schur_kernel = true; continue; }
        if (key == "--help") {
            std::cout
                << "--pivot-size R --free-size H --schur-rank S --prime 251\n"
                << "--b-factor RAW --b-factor-sha256 HASH --b-row-order U32 --b-column-order U32\n"
                << "--x RAW --x-sha256 HASH --d TRIPLETS --d-sha256 HASH\n"
                << "--schur RAW --schur-sha256 HASH --schur-pivot-rows U32\n"
                << "--schur-pivot-columns U32 --kernel-output RAW --output JSON\n"
                << "[--check-schur-kernel] [--schur-factor-output RAW]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--pivot-size") a.pivot = number(value);
        else if (key == "--free-size") a.free = number(value);
        else if (key == "--schur-rank") { a.schur_rank = number(value); have_rank = true; }
        else if (key == "--prime") a.prime = number(value);
        else if (key == "--b-factor") a.b_factor = value;
        else if (key == "--b-factor-sha256") a.b_hash = value;
        else if (key == "--b-row-order") a.b_rows = value;
        else if (key == "--b-column-order") a.b_columns = value;
        else if (key == "--x") a.x = value;
        else if (key == "--x-sha256") a.x_hash = value;
        else if (key == "--d") a.d = value;
        else if (key == "--d-sha256") a.d_hash = value;
        else if (key == "--schur") a.schur = value;
        else if (key == "--schur-sha256") a.schur_hash = value;
        else if (key == "--schur-pivot-rows") a.s_rows = value;
        else if (key == "--schur-pivot-columns") a.s_columns = value;
        else if (key == "--schur-factor-output") a.schur_factor_output = value;
        else if (key == "--kernel-output") a.kernel_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!a.pivot || !a.free || !have_rank || a.schur_rank >= a.free || a.prime != 251)
        throw std::runtime_error("require positive dimensions, 0 <= Schur rank < H, and prime 251");
    if (a.pivot > UINT32_MAX || a.free > UINT32_MAX - a.pivot)
        throw std::runtime_error("dimensions exceed uint32 index range");
    for (const auto& hash : {a.b_hash, a.x_hash, a.d_hash, a.schur_hash})
        if (hash.size() != 64) throw std::runtime_error("four expected SHA256 digests are required");
    std::vector<std::string> paths = {
        a.b_factor, a.b_rows, a.b_columns, a.x, a.d, a.schur,
        a.s_rows, a.s_columns, a.kernel_output, a.output
    };
    std::vector<std::string> normalized;
    for (const auto& path : paths) {
        if (path.empty()) throw std::runtime_error("all input and output paths are required");
        normalized.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (size_t i = paths.size() - 2; i < paths.size(); ++i) {
        if (std::filesystem::exists(paths[i]))
            throw std::runtime_error("refusing to overwrite output: " + paths[i]);
        for (size_t j = 0; j < i; ++j)
            if (normalized[i] == normalized[j])
                throw std::runtime_error("outputs must be distinct from all inputs");
    }
    if (!a.schur_factor_output.empty()) {
        if (std::filesystem::exists(a.schur_factor_output))
            throw std::runtime_error("refusing to overwrite Schur factor output");
        const auto factor_path = std::filesystem::weakly_canonical(a.schur_factor_output).string();
        if (std::find(normalized.begin(), normalized.end(), factor_path) != normalized.end())
            throw std::runtime_error("Schur factor output must be a separate fresh file");
    }
    return a;
}

struct IndexInput { std::vector<size_t> index; std::string hash; };
IndexInput read_index(const std::string& path, size_t count, size_t bound) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open index file: " + path);
    std::vector<unsigned char> raw(4 * count), seen(bound, 0);
    if (count && !in.read(reinterpret_cast<char*>(raw.data()), raw.size()))
        throw std::runtime_error("index file is short: " + path);
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("index file has trailing bytes: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    IndexInput result;
    result.hash = digest.finish();
    result.index.reserve(count);
    for (size_t i = 0; i < count; ++i) {
        const auto index = read32(raw.data() + 4 * i);
        if (index >= bound || seen[index])
            throw std::runtime_error("index file contains an invalid or duplicate index: " + path);
        seen[index] = 1;
        result.index.push_back(index);
    }
    return result;
}

struct FloatDelete { void operator()(float* p) const { FFLAS::fflas_delete(p); } };
using FloatBuffer = std::unique_ptr<float, FloatDelete>;
using KernelField = Givaro::ModularBalanced<float>;

uint64_t float_bytes(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(float))
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * sizeof(float);
    if (bytes > matrix_hard_limit) throw std::runtime_error("one array exceeds the 2-GiB cap");
    return bytes;
}
FloatBuffer allocate_float(const KernelField& F, size_t rows, size_t columns) {
    float_bytes(rows, columns);
    return FloatBuffer(FFLAS::fflas_new(F, std::max(size_t(1), rows * columns)));
}
void validate_balanced(const float* data, size_t count, const std::string& label) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error(label + " contains a non-balanced field element");
}
void load_raw(const std::string& path, const std::string& hash,
              size_t rows, size_t columns, float* data) {
    Argument raw;
    raw.rows = rows; raw.cols = columns; raw.prime = 251;
    raw.input = path; raw.expected_factor_digest = hash;
    read_factor(raw, data);
    validate_balanced(data, rows * columns, path);
}

// Read/hash every byte of the saved r x (r+h) factor array, retaining only L/U11.
void load_compact_b(const KernelArgument& a, float* factors) {
    const size_t r = a.pivot, n = r + a.free;
    std::ifstream in(a.b_factor, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open B factors");
    std::vector<float> row(n);
    Digest digest;
    for (size_t i = 0; i < r; ++i) {
        if (!in.read(reinterpret_cast<char*>(row.data()), n * sizeof(float)))
            throw std::runtime_error("B factor file is short");
        digest.update(row.data(), n * sizeof(float));
        validate_balanced(row.data(), r, "B leading factor block");
        std::copy_n(row.data(), r, factors + i * r);
        if (factors[i * r + i] == 0) throw std::runtime_error("B factor has a zero pivot");
    }
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("B factor file has trailing bytes");
    if (digest.finish() != a.b_hash) throw std::runtime_error("B factor SHA256 mismatch");
}

struct SparseProductInfo { uint64_t records = 0, reductions = 0; };
SparseProductInfo lift_right_hand_side(
    const KernelArgument& a, const KernelField& F, const std::vector<size_t>& inverse,
    const float* u_kernel, size_t width, float* rhs) {
    const size_t r = a.pivot, n = r + a.free;
    std::fill(rhs, rhs + r * width, F.zero);
    std::vector<unsigned> row_count(r, 0);
    std::ifstream in(a.d, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse D");
    std::vector<unsigned char> raw(10 * 65536);
    Digest digest;
    SparseProductInfo result;
    while (in) {
        in.read(reinterpret_cast<char*>(raw.data()), raw.size());
        const size_t bytes = static_cast<size_t>(in.gcount());
        digest.update(raw.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial sparse D record");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const auto row = read32(raw.data() + offset);
            const auto col = read32(raw.data() + offset + 4);
            const auto value = read16(raw.data() + offset + 8);
            if (row >= n || col >= n || value >= 251)
                throw std::runtime_error("invalid sparse D record");
            ++result.records;
            const size_t target = inverse[row];
            if (target >= r || value == 0) continue;
            const float coefficient = value > 125 ? int(value) - 251 : int(value);
            float* output = rhs + target * width;
            const float* source = u_kernel + size_t(col) * width;
            for (size_t j = 0; j < width; ++j) output[j] += coefficient * source[j];
            // 125 + 1073*125^2 < 2^24: all float operations are exact integers.
            if (++row_count[target] == 1073) {
                FFLAS::freduce(F, 1, width, output, width);
                row_count[target] = 0;
                ++result.reductions;
            }
        }
    }
    if (!in.eof()) throw std::runtime_error("failed reading sparse D");
    if (digest.finish() != a.d_hash) throw std::runtime_error("sparse D SHA256 mismatch");
    FFLAS::freduce(F, r, width, rhs, width);
    return result;
}

void run_kernel(const KernelArgument& a) {
    const size_t r = a.pivot, h = a.free, n = r + h, s = a.schur_rank, k = h - s;
    const size_t wall = r + n;
    const uint64_t stage_one = float_bytes(h, h) + float_bytes(s, s)
        + float_bytes(s, k) + float_bytes(h, k)
        + (a.check_schur_kernel ? float_bytes(h, k) : 0);
    const uint64_t stage_two = float_bytes(r, h) + float_bytes(h, k)
        + float_bytes(wall, k) + float_bytes(r, k);
    const uint64_t stage_three = float_bytes(r, r) + float_bytes(wall, k)
        + float_bytes(r, k);
    const uint64_t base_peak = std::max({stage_one, stage_two, stage_three});
    if (base_peak > (uint64_t(4) << 30))
        throw std::runtime_error("planned base-array peak exceeds 4 GiB");
    KernelField F(251);
    const auto start = Clock::now();
    auto row_order = read_index(a.b_rows, r, r);
    auto col_order = read_index(a.b_columns, n, n);
    auto s_rows = read_index(a.s_rows, s, h);
    auto s_cols = read_index(a.s_columns, s, h);
    std::vector<size_t> inverse(n), free_column;
    for (size_t i = 0; i < n; ++i) inverse[col_order.index[i]] = i;
    std::vector<unsigned char> pivot_column(h, 0);
    for (auto i : s_cols.index) pivot_column[i] = 1;
    for (size_t i = 0; i < h; ++i) if (!pivot_column[i]) free_column.push_back(i);
    auto S = allocate_float(F, h, h);
    load_raw(a.schur, a.schur_hash, h, h, S.get());
    auto M = allocate_float(F, s, s);
    auto right = allocate_float(F, s, k);
    for (size_t i = 0; i < s; ++i) {
        const float* source = S.get() + s_rows.index[i] * h;
        for (size_t j = 0; j < s; ++j) M.get()[i * s + j] = source[s_cols.index[j]];
        for (size_t j = 0; j < k; ++j) right.get()[i * k + j] = -source[free_column[j]];
    }
    const auto loaded = Clock::now();
    std::vector<size_t> P(s), Q(s);
    const size_t reconstructed_rank = s ? FFPACK::PLUQ(
        F, FFLAS::FflasNonUnit, s, s, M.get(), s, P.data(), Q.data()) : 0;
    if (reconstructed_rank != s)
        throw std::runtime_error("saved Schur pivot minor is singular");
    float determinant = F.one;
    unsigned odd = 0;
    for (size_t i = 0; i < s; ++i) {
        F.mulin(determinant, M.get()[i * s + i]);
        odd ^= P[i] != i;
        odd ^= Q[i] != i;
    }
    if (odd) F.negin(determinant);
    std::string schur_factor_hash;
    if (!a.schur_factor_output.empty())
        schur_factor_hash = write_array(a.schur_factor_output, M.get(), s, s, s);
    if (s) {
        FFPACK::applyP(F, FFLAS::FflasLeft, FFLAS::FflasNoTrans,
                       k, 0, s, right.get(), k, P.data());
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                      FFLAS::FflasUnit, s, k, F.one, M.get(), s, right.get(), k);
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                      FFLAS::FflasNonUnit, s, k, F.one, M.get(), s, right.get(), k);
        FFPACK::applyP(F, FFLAS::FflasLeft, FFLAS::FflasTrans,
                       k, 0, s, right.get(), k, Q.data());
    }
    auto Z = allocate_float(F, h, k);
    std::fill(Z.get(), Z.get() + h * k, F.zero);
    for (size_t i = 0; i < s; ++i)
        std::copy_n(right.get() + i * k, k, Z.get() + s_cols.index[i] * k);
    for (size_t j = 0; j < k; ++j) Z.get()[free_column[j] * k + j] = F.one;
    if (a.check_schur_kernel) {
        auto residual = allocate_float(F, h, k);
        FFLAS::fgemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                      h, k, h, F.one, S.get(), h, Z.get(), k, F.zero, residual.get(), k);
        for (size_t i = 0; i < h * k; ++i)
            if (!F.isZero(residual.get()[i])) throw std::runtime_error("S*Z is nonzero");
    }
    const auto kernel_solved = Clock::now();
    M.reset(); right.reset(); S.reset();

    auto X = allocate_float(F, r, h);
    load_raw(a.x, a.x_hash, r, h, X.get());
    auto K = allocate_float(F, wall, k);
    auto T = allocate_float(F, r, k);
    FFLAS::fgemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                  r, k, h, F.mOne, X.get(), h, Z.get(), k, F.zero, T.get(), k);
    for (size_t i = 0; i < r; ++i)
        std::copy_n(T.get() + i * k, k, K.get() + (r + col_order.index[i]) * k);
    for (size_t i = 0; i < h; ++i)
        std::copy_n(Z.get() + i * k, k, K.get() + (r + col_order.index[r + i]) * k);
    X.reset(); Z.reset();
    const auto u_lifted = Clock::now();
    const auto sparse_info = lift_right_hand_side(a, F, inverse, K.get() + r * k, k, T.get());
    const auto d_applied = Clock::now();
    auto B = allocate_float(F, r, r);
    load_compact_b(a, B.get());
    // B_P = R^T L U, hence B_P^T x = rhs is solved by U^T, L^T, then R^T.
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasTrans,
                  FFLAS::FflasNonUnit, r, k, F.one, B.get(), r, T.get(), k);
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasTrans,
                  FFLAS::FflasUnit, r, k, F.one, B.get(), r, T.get(), k);
    for (size_t i = 0; i < r; ++i)
        std::copy_n(T.get() + i * k, k, K.get() + row_order.index[i] * k);
    B.reset(); T.reset();
    validate_balanced(K.get(), wall * k, "lifted kernel");
    const auto lifted = Clock::now();
    const auto kernel_hash = write_array(a.kernel_output, K.get(), wall, k, k);
    const auto written = Clock::now();
    rusage usage{}; getrusage(RUSAGE_SELF, &usage);
    Argument raw; raw.prime = 251;
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_old_wall_kernel_recovered\",\"prime\":251"
        << ",\"pivot_size\":" << r << ",\"free_size\":" << h
        << ",\"known_schur_rank\":" << s << ",\"kernel_dimension\":" << k
        << ",\"known_wall_rank\":" << 2 * r + s
        << ",\"reconstructed_minor_rank\":" << reconstructed_rank
        << ",\"reconstructed_minor_determinant_mod_prime\":" << residue(raw, F, determinant)
        << ",\"schur_kernel_residual_checked\":" << (a.check_schur_kernel ? "true" : "false")
        << ",\"rank_precondition\":\"the supplied Schur rank is certified separately\""
        << ",\"kernel_identity\":\"Z[C,:]=-S[R,C]^-1*S[R,Q]; Z[Q,:]=I; K=(Bp^-T*(D*N*Z)_P,N*Z)\""
        << ",\"schur_free_column_index\":";
    array_json(out, free_column);
    out << ",\"input_sha256\":{\"b_factor\":" << quoted(a.b_hash)
        << ",\"b_row_order\":" << quoted(row_order.hash)
        << ",\"b_column_order\":" << quoted(col_order.hash)
        << ",\"x\":" << quoted(a.x_hash) << ",\"d\":" << quoted(a.d_hash)
        << ",\"schur\":" << quoted(a.schur_hash)
        << ",\"schur_pivot_rows\":" << quoted(s_rows.hash)
        << ",\"schur_pivot_columns\":" << quoted(s_cols.hash) << '}'
        ;
    if (!a.schur_factor_output.empty()) {
        std::vector<size_t> minor_rows(s), minor_columns(s);
        FFPACK::LAPACKPerm2MathPerm(minor_rows.data(), P.data(), s);
        FFPACK::LAPACKPerm2MathPerm(minor_columns.data(), Q.data(), s);
        out << ",\"schur_minor_factorization\":{\"path\":" << quoted(a.schur_factor_output)
            << ",\"sha256\":" << quoted(schur_factor_hash)
            << ",\"rows\":" << s << ",\"cols\":" << s << ",\"rank\":" << s
            << ",\"byte_count\":" << float_bytes(s, s)
            << ",\"format\":\"float32-le-row-major\","
            << "\"diagonal_mode\":\"FflasNonUnit\","
            << "\"meaning\":\"PLUQ of the ordered saved minor S[R,C]; unit L and stored U diagonal\","
            << "\"schur_row_index\":";
        array_json(out, s_rows.index);
        out << ",\"schur_column_index\":";
        array_json(out, s_cols.index);
        out << ",\"row_order\":";
        array_json(out, minor_rows);
        out << ",\"column_order\":";
        array_json(out, minor_columns);
        out << ",\"row_lapack\":";
        array_json(out, P);
        out << ",\"column_lapack\":";
        array_json(out, Q);
        out << '}';
    }
    out << ",\"kernel\":{\"path\":" << quoted(a.kernel_output)
        << ",\"sha256\":" << quoted(kernel_hash) << ",\"rows\":" << wall
        << ",\"cols\":" << k << ",\"byte_count\":" << float_bytes(wall, k)
        << ",\"format\":\"float32-le-row-major\","
        << "\"row_order\":\"original W row-mask order followed by original U column-mask order\"}"
        << ",\"sparse_d_records\":" << sparse_info.records
        << ",\"sparse_periodic_reductions\":" << sparse_info.reductions
        << ",\"exact_accumulation_batch_limit\":1073"
        << ",\"planned_peak_base_array_bytes\":" << base_peak
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"minor_reconstruction_seconds\":" << std::chrono::duration<double>(kernel_solved - loaded).count()
        << ",\"u_lift_seconds\":" << std::chrono::duration<double>(u_lifted - kernel_solved).count()
        << ",\"d_apply_seconds\":" << std::chrono::duration<double>(d_applied - u_lifted).count()
        << ",\"b_transpose_solve_seconds\":" << std::chrono::duration<double>(lifted - d_applied).count()
        << ",\"write_seconds\":" << std::chrono::duration<double>(written - lifted).count()
        << ",\"total_seconds\":" << std::chrono::duration<double>(written - start).count() << "}\n";
    write_result(a.output, out.str());
    std::cerr << "recovered physical kernel " << wall << 'x' << k << " in "
              << std::chrono::duration<double>(written - start).count() << " seconds\n";
}
} // namespace

int main(int argc, char** argv) {
    try { run_kernel(parse_kernel(argc, argv)); return 0; }
    catch (const std::exception& error) {
        std::cerr << "nonic-mixed-kernel-engine: " << error.what() << '\n';
        return 2;
    }
}
