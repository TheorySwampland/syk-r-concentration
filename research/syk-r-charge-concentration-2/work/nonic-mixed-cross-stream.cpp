// Generic mixed physical cross block with exact exterior-algebra signs.
// Build: c++ -O3 -std=c++17 nonic-mixed-cross-stream.cpp -o /tmp/nonic-mixed-cross-stream
// Basis input: headerless little-endian uint32 masks of degree 11 in 31 coordinates.
// Coefficient input: headerless packed <IH> (uint32 mask, uint16 canonical value).
// Output: headerless packed <IIH> (uint32 row, uint32 column, uint16 value).
// Both supplied basis orders are preserved; no coordinate filter is applied.
//
// Reuses the unchanged historical helpers through a renamed main.
// Historical source SHA-256:
// 3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e
#define main nonic_wall_star_stream_historical_main
#include "nonic-wall-star-stream.cpp"
#undef main

namespace {
struct MixedArgument {
    std::string row_basis, column_basis, coefficient, output;
    unsigned prime = 251;
};

MixedArgument mixed_parse(int argc, char** argv) {
    MixedArgument a;
    std::unordered_set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--row-basis ROW_U32LE --column-basis COLUMN_U32LE\n"
                << "--coeff COEFF_U32_U16LE --output TRIPLET_U32_U32_U16LE\n"
                << "[--prime 251]\n"
                << "Both basis orders are preserved, with no coordinate filter.\n"
                << "Existing output files are not overwritten. Summary JSON goes to stdout.\n";
            std::exit(0);
        }
        if (!seen.insert(key).second)
            throw std::runtime_error("duplicate argument: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--row-basis") a.row_basis = value;
        else if (key == "--column-basis") a.column_basis = value;
        else if (key == "--coeff") a.coefficient = value;
        else if (key == "--output") a.output = value;
        else if (key == "--prime") a.prime = number(value);
        else throw std::runtime_error("unknown argument: " + key);
    }
    if (a.row_basis.empty() || a.column_basis.empty()
        || a.coefficient.empty() || a.output.empty())
        throw std::runtime_error("row-basis, column-basis, coeff and output are required");
    if (a.prime != 251) throw std::runtime_error("this generator requires prime 251");
    std::unordered_set<std::string> paths;
    for (const auto& path : {a.row_basis, a.column_basis, a.coefficient, a.output}) {
        if (!paths.insert(std::filesystem::weakly_canonical(path).string()).second)
            throw std::runtime_error("input and output paths must be distinct");
    }
    if (std::filesystem::exists(a.output))
        throw std::runtime_error("refusing to overwrite output: " + a.output);
    return a;
}

std::vector<uint32_t> mixed_basis(const std::string& path) {
    std::vector<uint32_t> basis;
    std::unordered_set<uint32_t> seen;
    records<4>(path, [&](const unsigned char* record) {
        const uint32_t mask = read32(record);
        if ((mask & ~all) || __builtin_popcount(mask) != 11)
            throw std::runtime_error("basis mask is not a degree-11 subset of [0,30]: " + path);
        if (!seen.insert(mask).second)
            throw std::runtime_error("duplicate basis mask: " + path);
        basis.push_back(mask);
    });
    if (basis.empty()) throw std::runtime_error("empty basis: " + path);
    if (basis.size() > UINT32_MAX)
        throw std::runtime_error("basis dimension exceeds uint32: " + path);
    return basis;
}

int mixed_run(const MixedArgument& a) {
    const auto start = std::chrono::steady_clock::now();
    const auto rows = mixed_basis(a.row_basis);
    const auto columns = mixed_basis(a.column_basis);
    std::unordered_map<uint32_t, uint32_t> row_index;
    row_index.reserve(rows.size() * 2);
    for (size_t i = 0; i < rows.size(); ++i)
        row_index.emplace(rows[i], uint32_t(i));

    std::vector<Coefficient> coefficient;
    std::unordered_set<uint32_t> seen_coefficient;
    uint64_t zero_count = 0;
    records<6>(a.coefficient, [&](const unsigned char* record) {
        const uint32_t mask = read32(record);
        const uint16_t value = read16(record + 4);
        if ((mask & ~all) || __builtin_popcount(mask) != 9)
            throw std::runtime_error("coefficient mask is not a degree-9 subset of [0,30]");
        if (!seen_coefficient.insert(mask).second)
            throw std::runtime_error("duplicate coefficient mask");
        if (value >= a.prime) throw std::runtime_error("coefficient is not canonical");
        if (!value) ++zero_count;
        coefficient.push_back({mask, lower_parity_mask(mask), value});
    });
    if (coefficient.empty()) throw std::runtime_error("empty coefficient input");

    Output output(a.output);
    uint64_t nonzero = 0, closed_pairs = 0;
    std::array<unsigned char, 10> record{};
    for (size_t j = 0; j < columns.size(); ++j) {
        const uint32_t u = columns[j];
        const unsigned tail_sign = wedge_parity(all ^ u, u);
        for (const auto& c : coefficient) {
            if (u & c.mask) continue;
            const uint32_t w = all ^ (u | c.mask);
            const auto found = row_index.find(w);
            if (found == row_index.end())
                throw std::runtime_error("basis/coefficient closure failed at source mask "
                                         + std::to_string(u) + ", coefficient mask "
                                         + std::to_string(c.mask));
            ++closed_pairs;
            // Validate closure for zero-valued input records too.
            if (!c.value) continue;
            // First merge w,c, then merge their union with u.
            const unsigned sign = __builtin_parity(w & c.lower_parity) ^ tail_sign;
            const uint16_t value = sign ? a.prime - c.value : c.value;
            put32(record.data(), found->second);
            put32(record.data() + 4, uint32_t(j));
            put16(record.data() + 8, value);
            output.bytes(record.data(), record.size());
            ++nonzero;
        }
    }
    // Each (row,column) determines c = all xor row xor column.
    // Unique input masks therefore imply unique output matrix coordinates.
    output.publish();
    const double seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - start).count();
    std::cout << "{\"status\":\"exact physical mixed cross-block generated\","
              << "\"ambient_dimension\":31,\"basis_degree\":11,\"coefficient_degree\":9,"
              << "\"prime\":" << a.prime
              << ",\"rows\":" << rows.size() << ",\"columns\":" << columns.size()
              << ",\"coefficient_records\":" << coefficient.size()
              << ",\"coefficient_zero\":" << zero_count
              << ",\"closed_disjoint_pairs\":" << closed_pairs
              << ",\"nonzero_records\":" << nonzero
              << ",\"matrix_bytes\":" << nonzero * 10
              << ",\"seconds\":" << seconds
              << ",\"pairing\":\"top(row wedge coefficient wedge column)\","
              << "\"basis_order\":\"supplied input order for each basis\","
              << "\"coordinate_filter\":false,"
              << "\"record_format\":\"little-endian packed <IIH>\"}\n";
    return 0;
}
} // namespace

int main(int argc, char** argv) {
    try { return mixed_run(mixed_parse(argc, argv)); }
    catch (const std::exception& error) {
        std::cerr << "nonic-mixed-cross-stream: " << error.what() << '\n';
        return 1;
    }
}
