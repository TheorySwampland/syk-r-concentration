// Exact sparse-to-dense symmetric Schur reduction, reusing solved PLUQ data.
// The shared rank engine is included read-only for hashing, array IO, and FFPACK.
#define main undecic_rank_engine_unused_entry
#include "undecic-wall-rank-engine.cpp"
#undef main

#include <cmath>

namespace {
struct SchurArgument {
    size_t pivot = 0, free = 0;
    unsigned prime = 0;
    std::string x_input, x_sha256, order_input, d_input, d_sha256, output, matrix_output;
};

SchurArgument schur_parse(int argc, char** argv) {
    SchurArgument a;
    for (int i = 1; i < argc; ++i) {
        std::string key = argv[i];
        if (i + 1 == argc) throw std::runtime_error("missing option value");
        std::string value = argv[++i];
        if (key == "--pivot-size") a.pivot = number(value);
        else if (key == "--free-size") a.free = number(value);
        else if (key == "--prime") {
            uint64_t p = number(value);
            if (p != 251) throw std::runtime_error("undecic backend supports prime 251");
            a.prime = static_cast<unsigned>(p);
        } else if (key == "--x-input") a.x_input = value;
        else if (key == "--x-sha256") a.x_sha256 = value;
        else if (key == "--column-order") a.order_input = value;
        else if (key == "--d-input") a.d_input = value;
        else if (key == "--d-sha256") a.d_sha256 = value;
        else if (key == "--output") a.output = value;
        else if (key == "--matrix-output") a.matrix_output = value;
        else throw std::runtime_error("unknown Schur option: " + key);
    }
    if (!a.pivot || !a.free || !a.prime || a.x_input.empty() || a.order_input.empty()
        || a.d_input.empty() || a.output.empty() || a.matrix_output.empty()
        || a.x_sha256.size() != 64 || a.d_sha256.size() != 64)
        throw std::runtime_error("missing required Schur argument");
    if (a.pivot > UINT32_MAX || a.free > UINT32_MAX - a.pivot)
        throw std::runtime_error("dimension exceeds index range");
    if (a.matrix_output == a.x_input || a.matrix_output == a.d_input
        || a.matrix_output == a.output)
        throw std::runtime_error("Schur output must be separate from input and certificate");
    return a;
}

std::vector<uint32_t> inverse_order(const SchurArgument& a) {
    size_t n = a.pivot + a.free;
    std::ifstream in(a.order_input, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open column permutation");
    std::vector<uint32_t> inverse(n, UINT32_MAX);
    for (size_t i = 0; i < n; ++i) {
        unsigned char raw[4];
        if (!in.read(reinterpret_cast<char*>(raw), 4))
            throw std::runtime_error("column permutation is short");
        uint32_t original = read32(raw);
        if (original >= n || inverse[original] != UINT32_MAX)
            throw std::runtime_error("invalid column permutation");
        inverse[original] = static_cast<uint32_t>(i);
    }
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("column permutation has trailing bytes");
    return inverse;
}

struct SparseEntry { uint32_t row, col; int32_t value; };
static_assert(sizeof(SparseEntry) == 12, "sparse resource contract requires 12-byte entries");
bool entry_less(const SparseEntry& a, const SparseEntry& b) {
    return a.row < b.row || (a.row == b.row && a.col < b.col);
}

bool odd_permutation(const std::vector<size_t>& order) {
    std::vector<unsigned char> visited(order.size(), 0);
    size_t cycles = 0;
    for (size_t i = 0; i < order.size(); ++i) {
        if (visited[i]) continue;
        ++cycles;
        for (size_t j = i; !visited[j]; j = order[j]) visited[j] = 1;
    }
    return (order.size() - cycles) % 2;
}

std::vector<SparseEntry> read_sparse(const SchurArgument& a,
                                    const std::vector<uint32_t>& inverse,
                                    uint64_t& record_count) {
    std::ifstream in(a.d_input, std::ios::binary | std::ios::ate);
    if (!in) throw std::runtime_error("cannot open sparse D");
    auto length = in.tellg();
    if (length < 0 || uint64_t(length) % 10 || uint64_t(length) > (uint64_t(64) << 20))
        throw std::runtime_error("sparse D byte count is invalid or above 64 MiB");
    in.seekg(0);
    std::vector<SparseEntry> entries;
    entries.reserve(static_cast<size_t>(length) / 10);
    Digest digest;
    std::array<unsigned char, 10 * 32768> buffer;
    record_count = 0;
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        size_t count = static_cast<size_t>(in.gcount());
        if (count % 10) throw std::runtime_error("truncated sparse D record");
        digest.update(buffer.data(), count);
        for (size_t offset = 0; offset < count; offset += 10) {
            uint32_t row = read32(buffer.data() + offset);
            uint32_t col = read32(buffer.data() + offset + 4);
            int32_t value = read16(buffer.data() + offset + 8);
            if (row >= inverse.size() || col >= inverse.size() || unsigned(value) >= a.prime)
                throw std::runtime_error("invalid sparse D entry");
            if (unsigned(value) > a.prime / 2) value -= a.prime;
            if (value) entries.push_back({inverse[row], inverse[col], value});
            ++record_count;
        }
    }
    if (in.bad() || digest.finish() != a.d_sha256)
        throw std::runtime_error("sparse D read or SHA256 check failed");
    std::sort(entries.begin(), entries.end(), entry_less);
    size_t used = 0;
    for (size_t i = 0; i < entries.size();) {
        size_t j = i + 1;
        int64_t value = entries[i].value;
        while (j < entries.size() && entries[j].row == entries[i].row
               && entries[j].col == entries[i].col)
            value += entries[j++].value;
        value %= a.prime;
        if (value > int64_t(a.prime / 2)) value -= a.prime;
        if (value < -int64_t(a.prime / 2)) value += a.prime;
        if (value) entries[used++] = {entries[i].row, entries[i].col, int32_t(value)};
        i = j;
    }
    entries.resize(used);
    // Verify the hypothesis needed by the half-symmetrization identity.
    for (const auto& entry : entries) {
        SparseEntry key{entry.col, entry.row, 0};
        auto opposite = std::lower_bound(entries.begin(), entries.end(), key, entry_less);
        if (opposite == entries.end() || opposite->row != key.row || opposite->col != key.col
            || opposite->value != entry.value)
            throw std::runtime_error("D is not exactly symmetric");
    }
    return entries;
}

template<class Field>
void schur_run(const SchurArgument& a) {
    using Element = typename Field::Element;
    const size_t r = a.pivot, h = a.free, n = r + h;
    if (r > matrix_hard_limit / sizeof(Element) / h
        || h > matrix_hard_limit / sizeof(Element) / h)
        throw std::runtime_error("one Schur array exceeds the byte cap");
    const uint64_t x_bytes = uint64_t(r) * h * sizeof(Element);
    const uint64_t e_bytes = uint64_t(h) * h * sizeof(Element);
    if (x_bytes > matrix_hard_limit || e_bytes > matrix_hard_limit)
        throw std::runtime_error("one Schur array exceeds 3 GiB");
    const uint64_t workspace_reserve = uint64_t(3) << 30;
    const uint64_t misc_reserve = uint64_t(64) << 20;
    const uint64_t peak_budget = uint64_t(8) << 30;
    if (2 * x_bytes + e_bytes + workspace_reserve + misc_reserve > peak_budget)
        throw std::runtime_error("Schur arrays plus reserves exceed the 8-GiB planning budget");
    Field F(a.prime);
    auto start = Clock::now();
    auto inverse = inverse_order(a);
    uint64_t input_records = 0;
    auto entries = read_sparse(a, inverse, input_records);
    const uint64_t planned_peak = 2 * x_bytes + e_bytes + workspace_reserve
        + misc_reserve + entries.capacity() * sizeof(SparseEntry);
    if (planned_peak > peak_budget)
        throw std::runtime_error("Schur arrays, sparse storage, and reserves exceed 8 GiB");
    std::vector<size_t> row_start(n + 1, 0);
    for (const auto& entry : entries) ++row_start[entry.row + 1];
    for (size_t i = 1; i <= n; ++i) row_start[i] += row_start[i - 1];
    auto deleter = [](Element* data) { FFLAS::fflas_delete(data); };
    using Buffer = std::unique_ptr<Element, decltype(deleter)>;
    Buffer X(FFLAS::fflas_new(F, r * h), deleter);
    Argument raw;
    raw.rows = r; raw.cols = h; raw.prime = a.prime;
    raw.input = a.x_input; raw.expected_factor_digest = a.x_sha256;
    read_factor(raw, X.get());
    const Element half_bound = Element(a.prime / 2);
    for (size_t i = 0; i < r * h; ++i)
        if (!std::isfinite(X.get()[i]) || X.get()[i] != std::trunc(X.get()[i]))
            throw std::runtime_error("X contains a noninteger floating-point value");
    FFLAS::freduce(F, r, h, X.get(), h);
    for (size_t i = 0; i < r * h; ++i)
        if (X.get()[i] < -half_bound || X.get()[i] > half_bound)
            throw std::runtime_error("X reduction did not produce balanced residues");
    Buffer Y(FFLAS::fflas_new(F, r * h), deleter);
    std::fill(Y.get(), Y.get() + r * h, F.zero);
    uint64_t pp_count = 0, pq_count = 0, qq_count = 0, max_pp_degree = 0;
    for (const auto& entry : entries) {
        if (entry.row < r && entry.col >= r) {
            F.init(Y.get()[entry.row * h + entry.col - r], int64_t(-entry.value));
            ++pq_count;
        } else if (entry.row < r && entry.col < r) ++pp_count;
        else if (entry.row >= r && entry.col >= r) ++qq_count;
    }
    const uint64_t exact_limit = uint64_t(1) << std::numeric_limits<Element>::digits;
    const uint64_t half = a.prime / 2;
    const uint64_t batch_limit = (exact_limit - half) / (half * half);
    uint64_t periodic_reductions = 0;
    auto loaded = Clock::now();
    for (size_t row = 0; row < r; ++row) {
        Element* target = Y.get() + row * h;
        uint64_t batch = 0, degree = 0;
        for (size_t index = row_start[row]; index < row_start[row + 1]; ++index) {
            const auto& entry = entries[index];
            if (entry.col >= r) break;
            Element coefficient;
            F.init(coefficient, int64_t(entry.value) * int64_t((a.prime + 1) / 2));
            const Element* source = X.get() + size_t(entry.col) * h;
            // Integer products and sums stay exactly representable until reduction.
            for (size_t col = 0; col < h; ++col)
                target[col] += coefficient * source[col];
            ++degree;
            if (++batch == batch_limit) {
                FFLAS::freduce(F, h, target, 1);
                batch = 0;
                ++periodic_reductions;
            }
        }
        max_pp_degree = std::max(max_pp_degree, degree);
        FFLAS::freduce(F, h, target, 1);
    }
    auto sparse_done = Clock::now();
    Buffer E(FFLAS::fflas_new(F, h * h), deleter);
    FFLAS::fgemm(F, FFLAS::FflasTrans, FFLAS::FflasNoTrans,
                 h, h, r, F.one, X.get(), h, Y.get(), h, F.zero, E.get(), h);
    auto gemm_done = Clock::now();
    X.reset(); Y.reset();
    for (size_t i = 0; i < h; ++i) {
        F.addin(E.get()[i * h + i], E.get()[i * h + i]);
        for (size_t j = i + 1; j < h; ++j) {
            Element value;
            F.add(value, E.get()[i * h + j], E.get()[j * h + i]);
            E.get()[i * h + j] = value;
            E.get()[j * h + i] = value;
        }
    }
    for (const auto& entry : entries) {
        if (entry.row >= r && entry.col >= r) {
            Element coefficient;
            F.init(coefficient, int64_t(entry.value));
            F.addin(E.get()[(entry.row - r) * h + entry.col - r], coefficient);
        }
    }
    size_t nonzero_diagonal = 0;
    for (size_t i = 0; i < h; ++i) {
        nonzero_diagonal += !F.isZero(E.get()[i * h + i]);
        for (size_t j = i + 1; j < h; ++j)
            if (E.get()[i * h + j] != E.get()[j * h + i])
                throw std::runtime_error("Schur symmetry check failed");
    }
    std::string matrix_digest = write_array(a.matrix_output, E.get(), h, h, h);
    auto assembled = Clock::now();
    std::vector<size_t> P(h), Q(h), row_order(h), col_order(h);
    std::iota(P.begin(), P.end(), 0); std::iota(Q.begin(), Q.end(), 0);
    size_t residual_rank = FFPACK::PLUQ(F, FFLAS::FflasNonUnit,
                                       h, h, E.get(), h, P.data(), Q.data());
    auto ranked = Clock::now();
    FFPACK::LAPACKPerm2MathPerm(row_order.data(), P.data(), h);
    FFPACK::LAPACKPerm2MathPerm(col_order.data(), Q.data(), h);
    Element determinant = F.one;
    std::vector<uint64_t> diagonal(residual_rank);
    for (size_t i = 0; i < residual_rank; ++i) {
        F.mulin(determinant, E.get()[i * h + i]);
        diagonal[i] = residue(raw, F, E.get()[i * h + i]);
    }
    Element full_determinant = residual_rank == h ? determinant : F.zero;
    if (residual_rank == h && odd_permutation(row_order) != odd_permutation(col_order))
        F.negin(full_determinant);
    rusage usage{}; getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_physical_schur_rank\",\"prime\":" << a.prime
        << ",\"pivot_size\":" << r << ",\"residual_dimension\":" << h
        << ",\"residual_rank\":" << residual_rank << ",\"residual_nullity\":" << h - residual_rank
        << ",\"residual_determinant_mod_prime\":" << residue(raw, F, full_determinant)
        << ",\"physical_wall_dimension\":" << 2 * r + h
        << ",\"physical_wall_rank\":" << 2 * r + residual_rank
        << ",\"identity\":\"Y=half*D_PP*X-D_PQ; S=D_QQ+X^T*Y+Y^T*X\""
        << ",\"d_sha256\":" << quoted(a.d_sha256) << ",\"x_sha256\":" << quoted(a.x_sha256)
        << ",\"d_input_record_count\":" << input_records << ",\"d_nonzero_count\":" << entries.size()
        << ",\"d_pp_count\":" << pp_count << ",\"d_pq_count\":" << pq_count
        << ",\"d_qq_count\":" << qq_count << ",\"maximum_pp_row_degree\":" << max_pp_degree
        << ",\"exact_accumulation_batch_limit\":" << batch_limit
        << ",\"periodic_row_reduction_count\":" << periodic_reductions
        << ",\"d_symmetric_verified\":true,\"schur_symmetric_verified\":true"
        << ",\"schur_nonzero_diagonal_count\":" << nonzero_diagonal
        << ",\"base_array_bytes\":" << 2 * x_bytes + e_bytes
        << ",\"planned_peak_bytes\":" << planned_peak
        << ",\"matrix_byte_cap\":" << matrix_hard_limit
        << ",\"peak_budget_bytes\":" << peak_budget
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"sparse_product_seconds\":" << std::chrono::duration<double>(sparse_done - loaded).count()
        << ",\"gemm_seconds\":" << std::chrono::duration<double>(gemm_done - sparse_done).count()
        << ",\"symmetrize_and_write_seconds\":" << std::chrono::duration<double>(assembled - gemm_done).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - assembled).count()
        << ",\"matrix\":{\"path\":" << quoted(a.matrix_output)
        << ",\"sha256\":" << quoted(matrix_digest) << ",\"byte_count\":" << e_bytes
        << ",\"format\":" << quoted(sizeof(Element) == 4 ? "float32-le-row-major" : "float64-le-row-major")
        << "},\"minor\":{\"size\":" << residual_rank << ",\"row_index\":";
    array_json(out, row_order, residual_rank);
    out << ",\"column_index\":";
    array_json(out, col_order, residual_rank);
    out << ",\"order\":\"factorization_order_not_sorted\",\"determinant_mod_prime\":"
        << residue(raw, F, determinant) << ",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << "}}\n";
    write_result(a.output, out.str());
    std::cerr << "Schur rank " << residual_rank << '/' << h << ", physical rank "
              << 2 * r + residual_rank << '/' << 2 * r + h << ", "
              << std::chrono::duration<double>(ranked - start).count() << " s\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        auto a = schur_parse(argc, argv);
        if (a.prime == 251) schur_run<Givaro::ModularBalanced<float>>(a);
        else schur_run<Givaro::ModularBalanced<double>>(a);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "undecic-wall-schur-engine: " << error.what() << '\n';
        return 2;
    }
}
