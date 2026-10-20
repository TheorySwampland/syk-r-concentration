// Materialize a previously certified minor of a deficient spectator block.
// The frozen rank backend supplies exact field, digest, and file utilities.
// Its renamed entry point is never called, and the full B is never factored.
#define main nonic_wall_rank_engine_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>

namespace {
using SpectatorField = Givaro::ModularBalanced<float>;
struct SpectatorDelete {
    void operator()(float* data) const { FFLAS::fflas_delete(data); }
};
using SpectatorBuffer = std::unique_ptr<float, SpectatorDelete>;

struct SpectatorArgument {
    size_t size = 0, rank = 0;
    unsigned prime = 251;
    std::string input, input_hash, rows, columns;
    std::string factor_output, kernel_output, right_output, left_output, output;
    std::string source_hash, backend_hash, certificate_hash;
};

SpectatorArgument parse_spectator(int argc, char** argv) {
    SpectatorArgument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--size N --rank R --prime 251 --input TRIPLET --input-sha256 HASH\n"
                << "--pivot-rows R.u32 --pivot-columns C.u32 --factor-output M.f32\n"
                << "--kernel-output K.f32 --output JSON\n"
                << "[--right-compact-output X.f32] [--left-compact-output Y.f32]\n"
                << "[--source-sha256 HASH] [--backend-sha256 HASH]\n"
                << "[--rank-certificate-sha256 HASH]\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--size") a.size = number(value);
        else if (key == "--rank") a.rank = number(value);
        else if (key == "--prime") a.prime = number(value);
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--pivot-rows") a.rows = value;
        else if (key == "--pivot-columns") a.columns = value;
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
    if (!a.rank || a.rank >= a.size || a.prime != 251 || a.size > UINT32_MAX / 2)
        throw std::runtime_error("require 0 < R < N <= UINT32_MAX/2 and prime 251");
    if (a.input_hash.size() != 64)
        throw std::runtime_error("input SHA256 is required");
    for (const auto& hash : {a.source_hash, a.backend_hash, a.certificate_hash})
        if (!hash.empty() && hash.size() != 64)
            throw std::runtime_error("metadata SHA256 must have 64 characters");
    const std::vector<std::string> input = {a.input, a.rows, a.columns};
    std::vector<std::string> paths;
    for (const auto& path : input) {
        if (path.empty()) throw std::runtime_error("all input paths are required");
        paths.push_back(std::filesystem::weakly_canonical(path).string());
    }
    for (const auto& path : {a.factor_output, a.kernel_output, a.output}) {
        if (path.empty()) throw std::runtime_error("factor, kernel and JSON output are required");
    }
    for (const auto& path : {a.factor_output, a.kernel_output, a.output,
                            a.right_output, a.left_output}) {
        if (path.empty()) continue;
        if (std::filesystem::exists(path))
            throw std::runtime_error("refusing to overwrite output: " + path);
        const auto normalized = std::filesystem::weakly_canonical(path).string();
        if (std::find(paths.begin(), paths.end(), normalized) != paths.end())
            throw std::runtime_error("each output must differ from every input and output");
        paths.push_back(normalized);
    }
    return a;
}

uint64_t spectator_bytes(size_t rows, size_t columns) {
    if (rows && columns > std::numeric_limits<size_t>::max() / rows / sizeof(float))
        throw std::runtime_error("array size overflow");
    const uint64_t bytes = uint64_t(rows) * columns * sizeof(float);
    if (bytes > matrix_hard_limit) throw std::runtime_error("one array exceeds the 2-GiB cap");
    return bytes;
}

SpectatorBuffer spectator_allocate(const SpectatorField& F, size_t rows, size_t columns) {
    spectator_bytes(rows, columns);
    SpectatorBuffer data(FFLAS::fflas_new(F, std::max(size_t(1), rows * columns)));
    std::fill_n(data.get(), rows * columns, F.zero);
    return data;
}

struct SpectatorIndex {
    std::vector<size_t> pivot, free, inverse;
    std::string hash;
};

SpectatorIndex spectator_index(const std::string& path, size_t n, size_t r) {
    std::ifstream input(path, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open index: " + path);
    std::vector<unsigned char> raw(4 * r);
    if (!input.read(reinterpret_cast<char*>(raw.data()), raw.size())
        || input.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("wrong index-file byte length: " + path);
    Digest digest;
    digest.update(raw.data(), raw.size());
    SpectatorIndex result;
    result.hash = digest.finish();
    result.inverse.assign(n, n);
    for (size_t i = 0; i < r; ++i) {
        const size_t index = read32(raw.data() + 4 * i);
        if (index >= n || result.inverse[index] != n)
            throw std::runtime_error("invalid or repeated pivot index: " + path);
        result.pivot.push_back(index);
        result.inverse[index] = i;
    }
    for (size_t i = 0; i < n; ++i) {
        if (result.inverse[i] != n) continue;
        result.inverse[i] = r + result.free.size();
        result.free.push_back(i);
    }
    return result;
}

uint64_t spectator_load(const SpectatorArgument& a, const SpectatorField& F,
                        const SpectatorIndex& rows, const SpectatorIndex& columns,
                        float* minor, float* right, float* left) {
    const size_t r = a.rank, h = a.size - r;
    std::ifstream input(a.input, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open sparse B");
    Digest digest;
    uint64_t records = 0;
    std::vector<unsigned char> raw(10 * 65536);
    while (input) {
        input.read(reinterpret_cast<char*>(raw.data()), raw.size());
        const size_t bytes = static_cast<size_t>(input.gcount());
        digest.update(raw.data(), bytes);
        if (bytes % 10) throw std::runtime_error("partial triplet record");
        for (size_t offset = 0; offset < bytes; offset += 10) {
            const size_t row = read32(raw.data() + offset);
            const size_t column = read32(raw.data() + offset + 4);
            const auto value = read16(raw.data() + offset + 8);
            if (row >= a.size || column >= a.size || value >= 251)
                throw std::runtime_error("invalid sparse B record");
            ++records;
            const size_t i = rows.inverse[row], j = columns.inverse[column];
            const float coefficient = value > 125 ? int(value) - 251 : int(value);
            if (i < r && j < r) F.addin(minor[i * r + j], coefficient);
            else if (i < r) F.addin(right[i * h + j - r], coefficient);
            else if (j < r) F.addin(left[j * h + i - r], coefficient);
        }
    }
    if (!input.eof()) throw std::runtime_error("sparse B read failed");
    if (digest.finish() != a.input_hash) throw std::runtime_error("sparse B SHA256 mismatch");
    return records;
}

void spectator_validate(const float* data, size_t count) {
    for (size_t i = 0; i < count; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i])
            || data[i] < -125 || data[i] > 125)
            throw std::runtime_error("non-balanced field output");
}

void spectator_run(const SpectatorArgument& a) {
    const size_t n = a.size, r = a.rank, h = n - r, k = 2 * h;
    const uint64_t factor_bytes = spectator_bytes(r, r);
    const uint64_t compact_bytes = spectator_bytes(r, h);
    const uint64_t kernel_bytes = spectator_bytes(2 * n, k);
    const uint64_t index_bytes = sizeof(size_t) * (4 * n + 6 * r + 2 * h);
    const uint64_t base_peak = std::max(factor_bytes + 2 * compact_bytes,
                                      kernel_bytes + 2 * compact_bytes) + index_bytes + 655360;
    if (base_peak > (uint64_t(4) << 30))
        throw std::runtime_error("planned base-array peak exceeds 4 GiB");
    const auto started = Clock::now();
    SpectatorField F(251);
    auto rows = spectator_index(a.rows, n, r);
    auto columns = spectator_index(a.columns, n, r);
    auto M = spectator_allocate(F, r, r);
    auto X = spectator_allocate(F, r, h);
    auto Y = spectator_allocate(F, r, h);
    const auto records = spectator_load(a, F, rows, columns, M.get(), X.get(), Y.get());
    const auto loaded = Clock::now();
    std::vector<size_t> P(r), Q(r);
    std::iota(P.begin(), P.end(), 0);
    std::iota(Q.begin(), Q.end(), 0);
    const size_t reconstructed_rank = FFPACK::PLUQ(
        F, FFLAS::FflasNonUnit, r, r, M.get(), r, P.data(), Q.data());
    if (reconstructed_rank != r) throw std::runtime_error("the supplied certified minor is singular");
    const auto factored = Clock::now();
    std::vector<size_t> local_rows(r), local_columns(r), physical_rows(r), physical_columns(r);
    FFPACK::LAPACKPerm2MathPerm(local_rows.data(), P.data(), r);
    FFPACK::LAPACKPerm2MathPerm(local_columns.data(), Q.data(), r);
    float determinant = F.one;
    unsigned odd = 0;
    for (size_t i = 0; i < r; ++i) {
        F.mulin(determinant, M.get()[i * r + i]);
        odd ^= P[i] != i;
        odd ^= Q[i] != i;
        physical_rows[i] = rows.pivot[local_rows[i]];
        physical_columns[i] = columns.pivot[local_columns[i]];
    }
    if (odd) F.negin(determinant);
    const std::string factor_hash = write_array(a.factor_output, M.get(), r, r, r);

    // M[local_rows,local_columns] = L U. Return X in the original C order.
    FFPACK::applyP(F, FFLAS::FflasLeft, FFLAS::FflasNoTrans, h, 0, r, X.get(), h, P.data());
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                  FFLAS::FflasUnit, r, h, F.one, M.get(), r, X.get(), h);
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                  FFLAS::FflasNonUnit, r, h, F.one, M.get(), r, X.get(), h);
    FFPACK::applyP(F, FFLAS::FflasLeft, FFLAS::FflasTrans, h, 0, r, X.get(), h, Q.data());
    // M^T Y = B[free_rows,C]^T. Return Y in the original R order.
    FFPACK::applyP(F, FFLAS::FflasLeft, FFLAS::FflasNoTrans, h, 0, r, Y.get(), h, Q.data());
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasTrans,
                  FFLAS::FflasNonUnit, r, h, F.one, M.get(), r, Y.get(), h);
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasTrans,
                  FFLAS::FflasUnit, r, h, F.one, M.get(), r, Y.get(), h);
    FFPACK::applyP(F, FFLAS::FflasLeft, FFLAS::FflasTrans, h, 0, r, Y.get(), h, P.data());
    M.reset();
    spectator_validate(X.get(), r * h);
    spectator_validate(Y.get(), r * h);
    const auto solved = Clock::now();
    std::string right_hash, left_hash;
    if (!a.right_output.empty()) right_hash = write_array(a.right_output, X.get(), r, h, h);
    if (!a.left_output.empty()) left_hash = write_array(a.left_output, Y.get(), r, h, h);

    auto K = spectator_allocate(F, 2 * n, k);
    for (size_t i = 0; i < r; ++i) {
        for (size_t j = 0; j < h; ++j) {
            K.get()[rows.pivot[i] * k + j] = -Y.get()[i * h + j];
            K.get()[(n + columns.pivot[i]) * k + h + j] = -X.get()[i * h + j];
        }
    }
    std::vector<size_t> coordinate_rows(k);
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
    Argument field_argument;
    field_argument.prime = 251;
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_spectator_kernel_from_certified_minor\",\"prime\":251"
        << ",\"size\":" << n << ",\"rank\":" << r << ",\"known_block_rank\":" << r
        << ",\"known_wall_rank\":" << 2 * r << ",\"kernel_dimension\":" << k
        << ",\"reconstructed_minor_rank\":" << reconstructed_rank
        << ",\"reconstructed_minor_determinant_mod_prime\":"
        << residue(field_argument, F, determinant)
        << ",\"full_matrix_rank_recomputed\":false,\"kernel_residual_checked\":false"
        << ",\"rank_precondition\":\"rank(B)=R is certified separately; only B[pivot_rows,pivot_columns] is factored\""
        << ",\"wall_identity\":\"D=[[0,B],[-B^T,0]] in physical W then U order\""
        << ",\"kernel_identity\":\"K=diag(L,N); L[R,:]=-Y,L[P,:]=I; N[C,:]=-X,N[Q,:]=I; X=M^-1*B[R,Q]; Y=M^-T*B[P,C]^T\""
        << ",\"input_path\":" << quoted(a.input) << ",\"input_sha256\":" << quoted(a.input_hash)
        << ",\"input_record_count\":" << records << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"source_sha256\":{\"engine\":" << quoted(a.source_hash)
        << ",\"frozen_backend\":" << quoted(a.backend_hash) << '}'
        << ",\"rank_certificate_sha256\":" << quoted(a.certificate_hash)
        << ",\"pivot_rows\":{\"path\":" << quoted(a.rows) << ",\"sha256\":" << quoted(rows.hash)
        << ",\"index\":";
    array_json(out, rows.pivot);
    out << "},\"pivot_columns\":{\"path\":" << quoted(a.columns)
        << ",\"sha256\":" << quoted(columns.hash) << ",\"index\":";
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
        << ",\"format\":\"float32-le-row-major\",\"diagonal_convention\":\"unit L; stored U diagonal\""
        << ",\"meaning\":\"PLUQ of the ordered certified minor M=B[R,C]\""
        << ",\"row_order\":";
    array_json(out, local_rows);
    out << ",\"column_order\":";
    array_json(out, local_columns);
    out << ",\"physical_row_order\":";
    array_json(out, physical_rows);
    out << ",\"physical_column_order\":";
    array_json(out, physical_columns);
    out << ",\"row_lapack\":";
    array_json(out, P);
    out << ",\"column_lapack\":";
    array_json(out, Q);
    out << '}';
    if (!a.right_output.empty())
        out << ",\"right_compact\":{\"path\":" << quoted(a.right_output)
            << ",\"sha256\":" << quoted(right_hash) << ",\"rows\":" << r << ",\"cols\":" << h
            << ",\"byte_count\":" << compact_bytes << ",\"format\":\"float32-le-row-major\""
            << ",\"meaning\":\"X=M^-1*B[R,Q]; rows follow supplied C; columns follow ascending free Q\"}";
    if (!a.left_output.empty())
        out << ",\"left_compact\":{\"path\":" << quoted(a.left_output)
            << ",\"sha256\":" << quoted(left_hash) << ",\"rows\":" << r << ",\"cols\":" << h
            << ",\"byte_count\":" << compact_bytes << ",\"format\":\"float32-le-row-major\""
            << ",\"meaning\":\"Y=M^-T*B[P,C]^T; rows follow supplied R; columns follow ascending free P\"}";
    out << ",\"kernel\":{\"path\":" << quoted(a.kernel_output)
        << ",\"sha256\":" << quoted(kernel_hash) << ",\"rows\":" << 2 * n << ",\"cols\":" << k
        << ",\"byte_count\":" << kernel_bytes << ",\"format\":\"float32-le-row-major\""
        << ",\"row_order\":\"original W row order followed by original U column order\""
        << ",\"column_order\":\"left kernel in ascending free W order, then right kernel in ascending free U order\""
        << ",\"coordinate_identity\":\"K[coordinate_rows,:]=I\"}"
        << ",\"planned_peak_base_array_bytes\":" << base_peak
        << ",\"single_array_byte_cap\":" << matrix_hard_limit
        << ",\"factorization_workspace_included_in_plan\":false"
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - started).count()
        << ",\"minor_factor_seconds\":" << std::chrono::duration<double>(factored - loaded).count()
        << ",\"factor_write_and_solve_seconds\":" << std::chrono::duration<double>(solved - factored).count()
        << ",\"compact_and_kernel_write_seconds\":" << std::chrono::duration<double>(written - solved).count()
        << "}\n";
    write_result(a.output, out.str());
    std::cerr << "spectator kernel " << 2 * n << 'x' << k << ", certified minor "
              << r << 'x' << r << ", "
              << std::chrono::duration<double>(written - started).count() << " s\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        spectator_run(parse_spectator(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-spectator-kernel-engine: " << error.what() << '\n';
        return 2;
    }
}
