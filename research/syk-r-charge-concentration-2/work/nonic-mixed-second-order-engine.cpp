// Exact second-order kernel form over F_251.
// G has rows in the old singular wall order and columns in W+U order.
// K is a kernel basis in that same old wall row order.
// With A=[[0,B],[-B^T,0]], compute U=G^T K, Z=B^-1 U_W, and
// H2=U^T A^-1 U=U_U^T Z-Z^T U_U. Only one triangular solve is needed.
// The frozen rank engine is included read-only for IO, SHA256 and FFPACK.
#define main nonic_rank_engine_unused_entry
#include "nonic-wall-rank-engine.cpp"
#undef main

#include <cmath>
#include <filesystem>
#include <set>

namespace {
using SecondField = Givaro::ModularBalanced<float>;
using SecondElement = SecondField::Element;
struct SecondDelete {
    void operator()(SecondElement* data) const { FFLAS::fflas_delete(data); }
};
using SecondBuffer = std::unique_ptr<SecondElement, SecondDelete>;

struct SecondArgument {
    size_t b_size = 0, kernel_rows = 0, kernel_cols = 0;
    unsigned prime = 251;
    std::string g_input, g_sha256, kernel_input, kernel_sha256;
    std::string factor_input, factor_sha256;
    std::string row_order, row_order_sha256, column_order, column_order_sha256;
    std::string u_output, z_output, matrix_output, output;
    size_t incoming_cols = 0;
    std::string incoming_input, incoming_sha256;
    std::string kernel_coordinate_rows, kernel_coordinate_rows_sha256;
    bool plan_only = false;
};

SecondArgument second_parse(int argc, char** argv) {
    SecondArgument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (!seen.insert(key).second) throw std::runtime_error("repeated option: " + key);
        if (key == "--help") {
            std::cout
                << "Required: --b-size N --kernel-rows M --kernel-cols H\n"
                << "  --g-input G.bin --g-sha256 HASH\n"
                << "  --kernel-input K.f32 --kernel-sha256 HASH\n"
                << "  --factor-input B.factor.f32 --factor-sha256 HASH\n"
                << "  --row-order P.u32 --row-order-sha256 HASH\n"
                << "  --column-order Q.u32 --column-order-sha256 HASH\n"
                << "  --u-output U.f32 --z-output Z.f32 --matrix-output H2.f32 --output JSON\n"
                << "Optional: --prime 251 --plan-only\n"
                << "Optional incoming consistency (all five flags together):\n"
                << "  --incoming-input V.bin --incoming-sha256 HASH --incoming-cols L\n"
                << "  --kernel-coordinate-rows I.u32 --kernel-coordinate-rows-sha256 HASH\n"
                << "G: packed little-endian <IIH>, M by 2N, duplicates added mod 251.\n"
                << "K: M by H; U: 2N by H; Z: N by H; H2: H by H.\n"
                << "V: packed little-endian <IIH>, M by L; K[I,:] must equal I_H.\n"
                << "Dense arrays: little-endian row-major float32 field elements.\n"
                << "Orders: packed little-endian uint32, factor position to original index.\n";
            std::exit(0);
        }
        if (key == "--plan-only") { a.plan_only = true; continue; }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--b-size") a.b_size = number(value);
        else if (key == "--kernel-rows") a.kernel_rows = number(value);
        else if (key == "--kernel-cols") a.kernel_cols = number(value);
        else if (key == "--prime") {
            if (number(value) != 251) throw std::runtime_error("only prime 251 is supported");
        } else if (key == "--g-input") a.g_input = value;
        else if (key == "--g-sha256") a.g_sha256 = value;
        else if (key == "--kernel-input") a.kernel_input = value;
        else if (key == "--kernel-sha256") a.kernel_sha256 = value;
        else if (key == "--factor-input") a.factor_input = value;
        else if (key == "--factor-sha256") a.factor_sha256 = value;
        else if (key == "--row-order") a.row_order = value;
        else if (key == "--row-order-sha256") a.row_order_sha256 = value;
        else if (key == "--column-order") a.column_order = value;
        else if (key == "--column-order-sha256") a.column_order_sha256 = value;
        else if (key == "--u-output") a.u_output = value;
        else if (key == "--z-output") a.z_output = value;
        else if (key == "--matrix-output") a.matrix_output = value;
        else if (key == "--output") a.output = value;
        else if (key == "--incoming-input") a.incoming_input = value;
        else if (key == "--incoming-sha256") a.incoming_sha256 = value;
        else if (key == "--incoming-cols") a.incoming_cols = number(value);
        else if (key == "--kernel-coordinate-rows") a.kernel_coordinate_rows = value;
        else if (key == "--kernel-coordinate-rows-sha256") a.kernel_coordinate_rows_sha256 = value;
        else throw std::runtime_error("unknown second-order option: " + key);
    }
    if (!a.b_size || !a.kernel_rows || !a.kernel_cols || a.output.empty())
        throw std::runtime_error("positive dimensions and output are required");
    if (a.b_size > UINT32_MAX / 2 || a.kernel_rows > UINT32_MAX
        || a.kernel_cols > UINT32_MAX)
        throw std::runtime_error("dimension exceeds uint32 index range");
    const bool incoming_requested = a.incoming_cols || !a.incoming_input.empty()
        || !a.incoming_sha256.empty() || !a.kernel_coordinate_rows.empty()
        || !a.kernel_coordinate_rows_sha256.empty();
    if (incoming_requested && (!a.incoming_cols || a.incoming_input.empty()
        || a.incoming_sha256.empty() || a.kernel_coordinate_rows.empty()
        || a.kernel_coordinate_rows_sha256.empty()))
        throw std::runtime_error("incoming consistency requires all five incoming options");
    if (a.incoming_cols > a.kernel_cols || (incoming_requested && a.kernel_cols > a.kernel_rows))
        throw std::runtime_error("incoming consistency dimensions must satisfy L <= H <= M");
    if (a.plan_only) return a;
    for (const auto* path : {&a.g_input, &a.kernel_input, &a.factor_input,
                            &a.row_order, &a.column_order, &a.u_output,
                            &a.z_output, &a.matrix_output})
        if (path->empty()) throw std::runtime_error("missing required second-order path");
    for (const auto* digest : {&a.g_sha256, &a.kernel_sha256, &a.factor_sha256,
                              &a.row_order_sha256, &a.column_order_sha256,
                              &a.incoming_sha256, &a.kernel_coordinate_rows_sha256}) {
        if (digest->empty() && !incoming_requested
            && (digest == &a.incoming_sha256 || digest == &a.kernel_coordinate_rows_sha256))
            continue;
        if (digest->size() != 64
            || digest->find_first_not_of("0123456789abcdef") != std::string::npos)
            throw std::runtime_error("SHA256 must be 64 lowercase hexadecimal characters");
    }
    std::set<std::filesystem::path> input_path, output_path;
    for (const auto* path : {&a.g_input, &a.kernel_input, &a.factor_input,
                            &a.row_order, &a.column_order})
        input_path.insert(std::filesystem::weakly_canonical(*path));
    if (incoming_requested) {
        input_path.insert(std::filesystem::weakly_canonical(a.incoming_input));
        input_path.insert(std::filesystem::weakly_canonical(a.kernel_coordinate_rows));
    }
    for (const auto* path : {&a.u_output, &a.z_output, &a.matrix_output, &a.output}) {
        const auto canonical = std::filesystem::weakly_canonical(*path);
        if (input_path.count(canonical) || !output_path.insert(canonical).second)
            throw std::runtime_error("output must be distinct from all inputs and other outputs");
        if (std::filesystem::exists(*path))
            throw std::runtime_error("output already exists; choose a new output path: " + *path);
    }
    return a;
}

uint64_t second_array_bytes(size_t rows, size_t cols) {
    if (cols && rows > matrix_hard_limit / sizeof(SecondElement) / cols)
        throw std::runtime_error("one second-order array exceeds 2 GiB");
    return uint64_t(rows) * cols * sizeof(SecondElement);
}

struct SecondPlan {
    uint64_t kernel, u, z, factor, matrix, incoming, coordinate;
    uint64_t auxiliary, base_peak, planned_peak;
};

SecondPlan second_plan(const SecondArgument& a) {
    SecondPlan p;
    p.kernel = second_array_bytes(a.kernel_rows, a.kernel_cols);
    p.u = second_array_bytes(2 * a.b_size, a.kernel_cols);
    p.z = second_array_bytes(a.b_size, a.kernel_cols);
    p.factor = second_array_bytes(a.b_size, a.b_size);
    p.matrix = second_array_bytes(a.kernel_cols, a.kernel_cols);
    p.incoming = second_array_bytes(a.kernel_rows, a.incoming_cols);
    p.coordinate = second_array_bytes(a.kernel_cols, a.incoming_cols);
    // Two order vectors, sparse-product counters, rank permutations and IO buffer.
    p.auxiliary = uint64_t(a.b_size) * 40 + uint64_t(a.kernel_cols) * 96
        + (uint64_t(1) << 20);
    p.base_peak = std::max({p.kernel + p.u + p.coordinate,
                           p.kernel + p.incoming + 2 * p.coordinate,
                           p.factor + p.u + p.z + p.coordinate,
                           p.u + p.matrix + 2 * p.coordinate}) + p.auxiliary;
    // The allowance is a planning reserve, not an operating-system memory limit.
    p.planned_peak = p.base_peak + (uint64_t(2) << 30);
    if (p.planned_peak > (uint64_t(6) << 30))
        throw std::runtime_error("planned base arrays plus workspace reserve exceed 6 GiB");
    return p;
}

void second_plan_json(std::ostream& out, const SecondPlan& p) {
    out << "{\"array_byte_cap\":" << matrix_hard_limit
        << ",\"kernel_bytes\":" << p.kernel << ",\"u_bytes\":" << p.u
        << ",\"z_bytes\":" << p.z << ",\"factor_bytes\":" << p.factor
        << ",\"matrix_bytes\":" << p.matrix << ",\"incoming_bytes\":" << p.incoming
        << ",\"incoming_coordinate_bytes\":" << p.coordinate
        << ",\"auxiliary_bytes\":" << p.auxiliary
        << ",\"base_peak_bytes\":" << p.base_peak
        << ",\"workspace_reserve_bytes\":" << (uint64_t(2) << 30)
        << ",\"planned_peak_bytes\":" << p.planned_peak
        << ",\"planned_peak_cap_bytes\":" << (uint64_t(6) << 30)
        << ",\"workspace_is_estimate\":true}";
}

std::vector<uint32_t> second_read_order(const std::string& path,
                                      const std::string& expected, size_t n) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open permutation: " + path);
    std::vector<uint32_t> order(n);
    std::vector<unsigned char> seen(n, 0);
    Digest digest;
    for (size_t i = 0; i < n; ++i) {
        unsigned char raw[4];
        if (!in.read(reinterpret_cast<char*>(raw), 4))
            throw std::runtime_error("permutation is short");
        digest.update(raw, 4);
        const uint32_t value = read32(raw);
        if (value >= n || seen[value]) throw std::runtime_error("invalid permutation");
        seen[value] = 1;
        order[i] = value;
    }
    if (in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("permutation has trailing bytes or read failure");
    if (digest.finish() != expected) throw std::runtime_error("permutation SHA256 mismatch");
    return order;
}

SecondBuffer second_new(const SecondField& F, size_t count) {
    SecondBuffer result(FFLAS::fflas_new(F, std::max(count, size_t(1))));
    if (!result) throw std::bad_alloc();
    return result;
}

void second_reduce(const SecondField& F, size_t rows, size_t cols, SecondElement* data) {
    for (size_t i = 0; i < rows * cols; ++i)
        if (!std::isfinite(data[i]) || data[i] != std::trunc(data[i]))
            throw std::runtime_error("raw field array contains a noninteger or nonfinite value");
    FFLAS::freduce(F, rows, cols, data, cols);
    for (size_t i = 0; i < rows * cols; ++i)
        if (data[i] < -125 || data[i] > 125)
            throw std::runtime_error("field reduction failed to produce balanced residues");
}

void second_read_raw(const SecondField& F, const std::string& path,
                     const std::string& digest, size_t rows, size_t cols,
                     SecondElement* data) {
    Argument raw;
    raw.rows = rows; raw.cols = cols; raw.prime = 251;
    raw.input = path; raw.expected_factor_digest = digest;
    read_factor(raw, data);
    second_reduce(F, rows, cols, data);
}

struct SecondIncomingInfo {
    SecondBuffer coordinate;
    std::vector<uint32_t> coordinate_rows;
    std::vector<size_t> minor_row, minor_column;
    std::vector<uint64_t> diagonal;
    uint64_t records = 0, nonzero = 0, minor_determinant = 0;
    size_t rank = 0;
    std::string coordinate_sha256;
    double reconstruction_seconds = 0, annihilation_seconds = 0;
};

SecondIncomingInfo second_incoming_coordinate(const SecondArgument& a, const SecondField& F,
                                              const SecondElement* K) {
    SecondIncomingInfo result;
    if (!a.incoming_cols) return result;
    const auto start = Clock::now();
    const size_t m = a.kernel_rows, h = a.kernel_cols, l = a.incoming_cols;
    std::ifstream in(a.kernel_coordinate_rows, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open kernel coordinate row file");
    result.coordinate_rows.resize(h);
    std::set<uint32_t> seen;
    Digest order_digest;
    for (size_t i = 0; i < h; ++i) {
        unsigned char raw[4];
        if (!in.read(reinterpret_cast<char*>(raw), 4))
            throw std::runtime_error("kernel coordinate row file is short");
        order_digest.update(raw, 4);
        const uint32_t row = read32(raw);
        if (row >= m || !seen.insert(row).second)
            throw std::runtime_error("invalid kernel coordinate row");
        result.coordinate_rows[i] = row;
        for (size_t j = 0; j < h; ++j)
            if (K[size_t(row) * h + j] != (i == j ? F.one : F.zero))
                throw std::runtime_error("selected kernel rows do not form the identity");
    }
    if (in.peek() != std::char_traits<char>::eof() || in.bad())
        throw std::runtime_error("kernel coordinate row file has trailing bytes or read failure");
    if (order_digest.finish() != a.kernel_coordinate_rows_sha256)
        throw std::runtime_error("kernel coordinate row SHA256 mismatch");

    auto V = second_new(F, m * l);
    std::fill(V.get(), V.get() + m * l, F.zero);
    Argument incoming;
    incoming.rows = m; incoming.cols = l; incoming.prime = 251;
    incoming.input = a.incoming_input;
    const auto info = read_matrix(incoming, F, V.get());
    if (info.sha256 != a.incoming_sha256)
        throw std::runtime_error("incoming vector SHA256 mismatch");
    result.records = info.records;
    result.nonzero = info.nonzero;
    result.coordinate = second_new(F, h * l);
    for (size_t i = 0; i < h; ++i)
        std::copy_n(V.get() + size_t(result.coordinate_rows[i]) * l,
                    l, result.coordinate.get() + i * l);
    Digest coordinate_digest;
    coordinate_digest.update(result.coordinate.get(), h * l * sizeof(SecondElement));
    result.coordinate_sha256 = coordinate_digest.finish();
    // K has a left inverse given by the selected rows. Thus C below is the
    // unique possible coordinate matrix, and rank(K*C)=rank(C).
    FFLAS::fgemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                 m, l, h, F.one, K, h, result.coordinate.get(), l,
                 F.mOne, V.get(), l);
    FFLAS::freduce(F, m, l, V.get(), l);
    if (!FFLAS::fiszero(F, m, l, V.get(), l))
        throw std::runtime_error("incoming vectors are not reconstructed by K times coordinates");
    V.reset();

    auto rank_copy = second_new(F, h * l);
    std::copy_n(result.coordinate.get(), h * l, rank_copy.get());
    std::vector<size_t> P(h), Q(l);
    std::iota(P.begin(), P.end(), 0); std::iota(Q.begin(), Q.end(), 0);
    result.rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit, h, l,
                              rank_copy.get(), l, P.data(), Q.data());
    if (result.rank != l) throw std::runtime_error("incoming vectors are not independent");
    result.minor_row.resize(h);
    result.minor_column.resize(l);
    FFPACK::LAPACKPerm2MathPerm(result.minor_row.data(), P.data(), h);
    FFPACK::LAPACKPerm2MathPerm(result.minor_column.data(), Q.data(), l);
    result.minor_row.resize(l);
    result.diagonal.resize(l);
    SecondElement determinant = F.one;
    for (size_t i = 0; i < l; ++i) {
        if (F.isZero(rank_copy.get()[i * l + i]))
            throw std::runtime_error("zero incoming coordinate rank pivot");
        F.mulin(determinant, rank_copy.get()[i * l + i]);
        result.diagonal[i] = residue(incoming, F, rank_copy.get()[i * l + i]);
    }
    result.minor_determinant = residue(incoming, F, determinant);
    result.reconstruction_seconds = std::chrono::duration<double>(Clock::now() - start).count();
    return result;
}

void second_incoming_annihilation(const SecondArgument& a, const SecondField& F,
                                  const SecondElement* H, SecondIncomingInfo& incoming) {
    if (!a.incoming_cols) return;
    const auto start = Clock::now();
    const size_t h = a.kernel_cols, l = a.incoming_cols;
    auto product = second_new(F, h * l);
    FFLAS::fgemm(F, FFLAS::FflasNoTrans, FFLAS::FflasNoTrans,
                 h, l, h, F.one, H, h, incoming.coordinate.get(), l,
                 F.zero, product.get(), l);
    FFLAS::freduce(F, h, l, product.get(), l);
    if (!FFLAS::fiszero(F, h, l, product.get(), l))
        throw std::runtime_error("second-order form does not annihilate incoming coordinates");
    incoming.annihilation_seconds = std::chrono::duration<double>(Clock::now() - start).count();
}

void second_incoming_json(std::ostream& out, const SecondArgument& a,
                          const SecondField& F, const SecondIncomingInfo& incoming) {
    if (!a.incoming_cols) { out << "null"; return; }
    out << "{\"input\":" << quoted(a.incoming_input)
        << ",\"sha256\":" << quoted(a.incoming_sha256)
        << ",\"rows\":" << a.kernel_rows << ",\"cols\":" << a.incoming_cols
        << ",\"input_record_count\":" << incoming.records
        << ",\"matrix_nonzero_count\":" << incoming.nonzero
        << ",\"coordinate_row_input\":" << quoted(a.kernel_coordinate_rows)
        << ",\"coordinate_row_sha256\":" << quoted(a.kernel_coordinate_rows_sha256)
        << ",\"coordinate_rows\":";
    array_json(out, incoming.coordinate_rows);
    out << ",\"selected_kernel_rows_are_identity\":true"
        << ",\"kernel_times_coordinate_equals_incoming\":true"
        << ",\"coordinate_rank\":" << incoming.rank << ",\"incoming_rank\":" << incoming.rank
        << ",\"second_order_times_coordinate_is_zero\":true"
        << ",\"second_order_rank_upper_bound\":" << a.kernel_cols - incoming.rank
        << ",\"rank_identity\":\"K[selected_rows,:]=I; V=K*C implies rank(V)=rank(C)\""
        << ",\"coordinate\":{\"rows\":" << a.kernel_cols << ",\"cols\":" << a.incoming_cols
        << ",\"raw_float32_le_sha256\":" << quoted(incoming.coordinate_sha256)
        << ",\"entry_order\":\"row-major\",\"entry_mod_prime\":[";
    Argument raw;
    raw.prime = 251;
    for (size_t i = 0; i < a.kernel_cols * a.incoming_cols; ++i) {
        if (i) out << ',';
        out << residue(raw, F, incoming.coordinate.get()[i]);
    }
    out << "]},\"coordinate_minor\":{\"size\":" << incoming.rank
        << ",\"index_base\":0,\"order\":\"factorization_order_not_sorted\",\"row_index\":";
    array_json(out, incoming.minor_row);
    out << ",\"column_index\":";
    array_json(out, incoming.minor_column);
    out << ",\"determinant_mod_prime\":" << incoming.minor_determinant
        << ",\"upper_diagonal_mod_prime\":";
    array_json(out, incoming.diagonal);
    out << "},\"reconstruction_and_rank_seconds\":" << incoming.reconstruction_seconds
        << ",\"annihilation_seconds\":" << incoming.annihilation_seconds << '}';
}

struct SecondProductInfo {
    uint64_t records = 0, nonzero_records = 0, max_target_degree = 0;
    uint64_t periodic_reductions = 0, batch_limit = 0;
};

SecondProductInfo second_sparse_product(const SecondArgument& a, const SecondField& F,
                                       const SecondElement* K, SecondElement* U) {
    std::ifstream in(a.g_input, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open sparse G");
    const size_t h = a.kernel_cols, target_rows = 2 * a.b_size;
    std::vector<uint64_t> degree(target_rows, 0);
    std::vector<uint16_t> batch(target_rows, 0);
    std::fill(U, U + target_rows * h, F.zero);
    SecondProductInfo info;
    const uint64_t exact_limit = uint64_t(1) << std::numeric_limits<SecondElement>::digits;
    info.batch_limit = (exact_limit - 125) / (125 * 125);
    if (info.batch_limit != 1073) throw std::runtime_error("unexpected float exactness bound");
    Digest digest;
    std::array<unsigned char, 10 * 65536> buffer;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t count = static_cast<size_t>(in.gcount());
        if (count % 10) throw std::runtime_error("truncated sparse G record");
        digest.update(buffer.data(), count);
        for (size_t offset = 0; offset < count; offset += 10) {
            const unsigned char* record = buffer.data() + offset;
            const size_t row = read32(record), col = read32(record + 4);
            const unsigned residue_value = read16(record + 8);
            if (row >= a.kernel_rows || col >= target_rows || residue_value >= 251)
                throw std::runtime_error("invalid sparse G index or field residue");
            ++info.records;
            if (!residue_value) continue;
            ++info.nonzero_records;
            const SecondElement coefficient = residue_value > 125
                ? int(residue_value) - 251 : int(residue_value);
            const SecondElement* source = K + row * h;
            SecondElement* target = U + col * h;
            // Each product is at most 125^2; every partial sum is bounded by
            // 125+1073*125^2 < 2^24, so all float operations remain exact.
            for (size_t j = 0; j < h; ++j) target[j] += coefficient * source[j];
            ++degree[col];
            if (++batch[col] == info.batch_limit) {
                FFLAS::freduce(F, h, target, 1);
                batch[col] = 0;
                ++info.periodic_reductions;
            }
        }
    }
    if (in.bad()) throw std::runtime_error("sparse G read failure");
    if (digest.finish() != a.g_sha256) throw std::runtime_error("sparse G SHA256 mismatch");
    FFLAS::freduce(F, target_rows, h, U, h);
    for (uint64_t d : degree) info.max_target_degree = std::max(info.max_target_degree, d);
    return info;
}

bool second_odd_permutation(const std::vector<size_t>& order) {
    std::vector<unsigned char> visited(order.size(), 0);
    size_t cycles = 0;
    for (size_t i = 0; i < order.size(); ++i) {
        if (visited[i]) continue;
        ++cycles;
        for (size_t j = i; !visited[j]; j = order[j]) visited[j] = 1;
    }
    return (order.size() - cycles) % 2;
}

void second_raw_json(std::ostream& out, const std::string& path, const std::string& digest,
                     size_t rows, size_t cols) {
    out << "{\"path\":" << quoted(path) << ",\"sha256\":" << quoted(digest)
        << ",\"rows\":" << rows << ",\"cols\":" << cols
        << ",\"byte_count\":" << uint64_t(rows) * cols * sizeof(SecondElement)
        << ",\"format\":\"float32-le-row-major\"}";
}

void second_run(const SecondArgument& a) {
    const auto plan = second_plan(a);
    const size_t n = a.b_size, m = a.kernel_rows, h = a.kernel_cols;
    if (a.plan_only) {
        std::ostringstream out;
        out << "{\"status\":\"allocation_plan_only\",\"b_size\":" << n
            << ",\"kernel_rows\":" << m << ",\"kernel_cols\":" << h << ",\"memory_plan\":";
        second_plan_json(out, plan);
        out << "}\n";
        write_result(a.output, out.str());
        return;
    }
    const auto start = Clock::now();
    const SecondField F(251);
    auto row_order = second_read_order(a.row_order, a.row_order_sha256, n);
    auto column_order = second_read_order(a.column_order, a.column_order_sha256, n);
    auto K = second_new(F, m * h);
    second_read_raw(F, a.kernel_input, a.kernel_sha256, m, h, K.get());
    auto incoming = second_incoming_coordinate(a, F, K.get());
    auto U = second_new(F, 2 * n * h);
    const auto loaded = Clock::now();
    const auto product = second_sparse_product(a, F, K.get(), U.get());
    K.reset();
    const auto product_done = Clock::now();
    const auto u_digest = write_array(a.u_output, U.get(), 2 * n, h, h);
    const auto u_written = Clock::now();

    auto factor = second_new(F, n * n);
    second_read_raw(F, a.factor_input, a.factor_sha256, n, n, factor.get());
    for (size_t i = 0; i < n; ++i)
        if (F.isZero(factor.get()[i * n + i]))
            throw std::runtime_error("B factor is not full rank");
    auto solve = second_new(F, n * h);
    // The saved factor satisfies B[row_order,column_order]=L*Upper.
    // Gather row_order on the RHS; the solution is then in column_order.
    for (size_t i = 0; i < n; ++i)
        std::copy_n(U.get() + size_t(row_order[i]) * h, h, solve.get() + i * h);
    const auto factor_loaded = Clock::now();
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasLower, FFLAS::FflasNoTrans,
                 FFLAS::FflasUnit, n, h, F.one, factor.get(), n, solve.get(), h);
    FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper, FFLAS::FflasNoTrans,
                 FFLAS::FflasNonUnit, n, h, F.one, factor.get(), n, solve.get(), h);
    factor.reset();
    // The on-disk U is already preserved. Its first half can now hold Z.
    for (size_t i = 0; i < n; ++i)
        std::copy_n(solve.get() + i * h, h, U.get() + size_t(column_order[i]) * h);
    solve.reset();
    FFLAS::freduce(F, n, h, U.get(), h);
    const auto solved = Clock::now();
    const auto z_digest = write_array(a.z_output, U.get(), n, h, h);
    const auto z_written = Clock::now();

    auto H = second_new(F, h * h);
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                 h, h, n, F.one, U.get() + n * h, h, U.get(), h,
                 F.zero, H.get(), h);
    U.reset();
    FFLAS::freduce(F, h, h, H.get(), h);
    for (size_t i = 0; i < h; ++i) {
        H.get()[i * h + i] = F.zero;
        for (size_t j = i + 1; j < h; ++j) {
            SecondElement value;
            F.sub(value, H.get()[i * h + j], H.get()[j * h + i]);
            H.get()[i * h + j] = value;
            F.neg(H.get()[j * h + i], value);
        }
    }
    const auto assembled = Clock::now();
    // Publish the untouched second-order form before destructive rank reduction.
    const auto matrix_digest = write_array(a.matrix_output, H.get(), h, h, h);
    const auto matrix_written = Clock::now();
    second_incoming_annihilation(a, F, H.get(), incoming);
    const auto consistency_done = Clock::now();
    std::vector<size_t> P(h), Q(h), minor_row(h), minor_column(h);
    std::iota(P.begin(), P.end(), 0); std::iota(Q.begin(), Q.end(), 0);
    const size_t rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit, h, h,
                                    H.get(), h, P.data(), Q.data());
    const auto ranked = Clock::now();
    if (rank % 2) throw std::runtime_error("alternating second-order matrix has odd rank");
    if (a.incoming_cols && rank > h - incoming.rank)
        throw std::runtime_error("second-order rank exceeds the certified incoming upper bound");
    FFPACK::LAPACKPerm2MathPerm(minor_row.data(), P.data(), h);
    FFPACK::LAPACKPerm2MathPerm(minor_column.data(), Q.data(), h);
    SecondElement determinant = F.one;
    std::vector<uint64_t> diagonal(rank);
    Argument raw;
    raw.prime = 251;
    for (size_t i = 0; i < rank; ++i) {
        if (F.isZero(H.get()[i * h + i])) throw std::runtime_error("zero rank pivot");
        F.mulin(determinant, H.get()[i * h + i]);
        diagonal[i] = residue(raw, F, H.get()[i * h + i]);
    }
    SecondElement full_determinant = rank == h ? determinant : F.zero;
    if (rank == h && second_odd_permutation(minor_row) != second_odd_permutation(minor_column))
        F.negin(full_determinant);
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_second_order_kernel_form_rank\",\"prime\":251"
        << ",\"b_size\":" << n << ",\"kernel_rows\":" << m << ",\"kernel_cols\":" << h
        << ",\"rank\":" << rank << ",\"nullity\":" << h - rank
        << ",\"determinant_mod_prime\":" << residue(raw, F, full_determinant)
        << ",\"identity\":\"U=G^T K; Z=B^-1 U_W; H2=U_U^T Z-Z^T U_U=U^T A^-1 U\""
        << ",\"a_block_convention\":\"A=[[0,B],[-B^T,0]], row and column order W+U\""
        << ",\"factor_identity\":\"B[row_order,column_order]=L*Upper; unit L\""
        << ",\"factor_input\":" << quoted(a.factor_input)
        << ",\"factor_sha256\":" << quoted(a.factor_sha256)
        << ",\"row_order_input\":" << quoted(a.row_order)
        << ",\"row_order_sha256\":" << quoted(a.row_order_sha256)
        << ",\"column_order_input\":" << quoted(a.column_order)
        << ",\"column_order_sha256\":" << quoted(a.column_order_sha256)
        << ",\"g_input\":" << quoted(a.g_input) << ",\"g_sha256\":" << quoted(a.g_sha256)
        << ",\"kernel_input\":" << quoted(a.kernel_input)
        << ",\"kernel_sha256\":" << quoted(a.kernel_sha256)
        << ",\"g_input_record_count\":" << product.records
        << ",\"g_nonzero_record_count\":" << product.nonzero_records
        << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"maximum_g_column_record_degree\":" << product.max_target_degree
        << ",\"exact_accumulation_batch_limit\":" << product.batch_limit
        << ",\"periodic_target_reduction_count\":" << product.periodic_reductions
        << ",\"alternating_by_construction\":true"
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"memory_plan\":";
    second_plan_json(out, plan);
    out << ",\"load_kernel_and_order_seconds\":"
        << std::chrono::duration<double>(loaded - start).count() - incoming.reconstruction_seconds
        << ",\"sparse_product_seconds\":" << std::chrono::duration<double>(product_done - loaded).count()
        << ",\"u_write_seconds\":" << std::chrono::duration<double>(u_written - product_done).count()
        << ",\"factor_load_seconds\":" << std::chrono::duration<double>(factor_loaded - u_written).count()
        << ",\"solve_seconds\":" << std::chrono::duration<double>(solved - factor_loaded).count()
        << ",\"z_write_seconds\":" << std::chrono::duration<double>(z_written - solved).count()
        << ",\"form_seconds\":" << std::chrono::duration<double>(assembled - z_written).count()
        << ",\"matrix_write_seconds\":" << std::chrono::duration<double>(matrix_written - assembled).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - consistency_done).count()
        << ",\"incoming_consistency\":";
    second_incoming_json(out, a, F, incoming);
    out
        << ",\"u\":";
    second_raw_json(out, a.u_output, u_digest, 2 * n, h);
    out << ",\"z\":";
    second_raw_json(out, a.z_output, z_digest, n, h);
    out << ",\"matrix\":";
    second_raw_json(out, a.matrix_output, matrix_digest, h, h);
    out << ",\"minor\":{\"size\":" << rank
        << ",\"index_base\":0,\"order\":\"factorization_order_not_sorted\",\"row_index\":";
    array_json(out, minor_row, rank);
    out << ",\"column_index\":";
    array_json(out, minor_column, rank);
    out << ",\"determinant_mod_prime\":" << residue(raw, F, determinant)
        << ",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << ",\"identity\":\"H2[row_index,column_index]=L11*U11; L11 is unit lower triangular\"}}\n";
    write_result(a.output, out.str());
    std::cerr << "second-order rank " << rank << '/' << h << ", "
              << std::chrono::duration<double>(ranked - start).count()
              << " s, peak RSS " << usage.ru_maxrss << " bytes\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        second_run(second_parse(argc, argv));
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-mixed-second-order-engine: " << error.what() << '\n';
        return 2;
    }
}
