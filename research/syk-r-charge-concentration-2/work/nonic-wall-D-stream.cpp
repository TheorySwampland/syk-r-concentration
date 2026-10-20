// Sparse residual physical pairing D on the coordinate-omitting E11 basis.
// Build: c++ -O3 -std=c++17 nonic-wall-D-stream.cpp -o /tmp/nonic-wall-D-stream
// Read-only reuse preserves the historical B generator source and its digest.
// Record SHA-256 of BOTH this source and nonic-wall-star-stream.cpp.
// The included generator's entry point is renamed and never called here.
#define main nonic_wall_star_generator_unused_main
#include "nonic-wall-star-stream.cpp"
#undef main

namespace {
struct ResidualArgument {
    std::string basis, coefficient, output;
    unsigned prime = 251, coordinate = 0;
};

ResidualArgument parse_residual(int argc, char** argv) {
    ResidualArgument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--basis U_BASIS_U32LE --coeff COEFF_U32_U16LE\n"
                << "--output D_TRIPLET_U32_U32_U16LE [--prime 251] [--coordinate 0]\n"
                << "The U basis gives BOTH row and column order. All its masks omit coordinate.\n"
                << "Only coefficient terms containing coordinate contribute.\n"
                << "Both skew entries are emitted. Existing output is not overwritten.\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--basis") a.basis = value;
        else if (key == "--coeff") a.coefficient = value;
        else if (key == "--output") a.output = value;
        else if (key == "--prime") a.prime = number(value);
        else if (key == "--coordinate") a.coordinate = number(value);
        else throw std::runtime_error("unknown argument: " + key);
    }
    if (a.basis.empty() || a.coefficient.empty() || a.output.empty())
        throw std::runtime_error("basis, coeff, and output are required");
    if (!prime(a.prime)) throw std::runtime_error("prime must be odd and fit uint16");
    if (a.coordinate >= 31) throw std::runtime_error("coordinate must be in [0,30]");
    std::unordered_set<std::string> paths;
    for (const auto& p : {a.basis, a.coefficient, a.output})
        if (!paths.insert(std::filesystem::weakly_canonical(p).string()).second)
            throw std::runtime_error("input and output paths must be distinct");
    if (std::filesystem::exists(a.output))
        throw std::runtime_error("refusing to overwrite output: " + a.output);
    return a;
}

int run_residual(const ResidualArgument& a) {
    const auto start = std::chrono::steady_clock::now();
    const uint32_t coordinate = UINT32_C(1) << a.coordinate;
    std::vector<uint32_t> basis;
    std::unordered_map<uint32_t, uint32_t> index;
    records<4>(a.basis, [&](const unsigned char* record) {
        const uint32_t mask = read32(record);
        if ((mask & ~all) || __builtin_popcount(mask) != 11)
            throw std::runtime_error("basis mask is not a degree-11 subset of [0,30]");
        if (mask & coordinate)
            throw std::runtime_error("residual basis mask contains selected coordinate");
        if (basis.size() == UINT32_MAX) throw std::runtime_error("basis exceeds uint32");
        if (!index.emplace(mask, static_cast<uint32_t>(basis.size())).second)
            throw std::runtime_error("duplicate basis mask");
        basis.push_back(mask);
    });
    if (basis.empty()) throw std::runtime_error("empty residual basis");
    std::vector<Coefficient> coefficient;
    std::unordered_set<uint32_t> seen;
    uint64_t coefficient_count = 0, coordinate_absent = 0, selected_zero = 0;
    records<6>(a.coefficient, [&](const unsigned char* record) {
        const uint32_t mask = read32(record);
        const uint16_t value = read16(record + 4);
        if ((mask & ~all) || __builtin_popcount(mask) != 9)
            throw std::runtime_error("coefficient mask is not a degree-9 subset of [0,30]");
        if (!seen.insert(mask).second) throw std::runtime_error("duplicate coefficient mask");
        if (value >= a.prime) throw std::runtime_error("coefficient is not canonical");
        ++coefficient_count;
        if (!(mask & coordinate)) { ++coordinate_absent; return; }
        if (!value) { ++selected_zero; return; }
        coefficient.push_back({mask, lower_parity_mask(mask), value});
    });
    if (!coefficient_count) throw std::runtime_error("empty coefficient input");
    Output matrix(a.output);
    std::array<unsigned char, 10> record{};
    std::vector<uint32_t> degree(basis.size(), 0);
    uint64_t nonzero = 0;
    for (size_t j = 0; j < basis.size(); ++j) {
        const uint32_t u = basis[j];
        const unsigned tail_sign = wedge_parity(all ^ u, u);
        for (const auto& c : coefficient) {
            if (u & c.mask) continue;
            const uint32_t w = all ^ u ^ c.mask;
            const auto found = index.find(w);
            if (found == index.end())
                throw std::runtime_error("basis/coefficient closure failed at source mask "
                                         + std::to_string(u) + ", coefficient mask "
                                         + std::to_string(c.mask));
            if (found->second == j) throw std::runtime_error("unexpected diagonal pairing");
            const unsigned sign = __builtin_parity(w & c.lower_parity) ^ tail_sign;
            put32(record.data(), found->second);
            put32(record.data() + 4, static_cast<uint32_t>(j));
            put16(record.data() + 8, sign ? a.prime - c.value : c.value);
            matrix.bytes(record.data(), record.size());
            ++degree[found->second];
            ++nonzero;
        }
    }
    if (nonzero & 1) throw std::runtime_error("residual skew stream has odd record count");
    matrix.publish();
    const auto degree_range = std::minmax_element(degree.begin(), degree.end());
    const double seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - start).count();
    std::cout << "{\"status\":\"exact physical residual pairing generated\","
              << "\"ambient_dimension\":31,\"basis_degree\":11,\"coefficient_degree\":9,"
              << "\"prime\":" << a.prime << ",\"coordinate\":" << a.coordinate
              << ",\"rows\":" << basis.size() << ",\"columns\":" << basis.size()
              << ",\"coefficient_records\":" << coefficient_count
              << ",\"coefficient_coordinate_absent\":" << coordinate_absent
              << ",\"coefficient_zero_with_coordinate\":" << selected_zero
              << ",\"coefficient_used\":" << coefficient.size()
              << ",\"nonzero_records\":" << nonzero
              << ",\"minimum_row_degree\":" << *degree_range.first
              << ",\"maximum_row_degree\":" << *degree_range.second
              << ",\"matrix_bytes\":" << nonzero * 10
              << ",\"seconds\":" << seconds
              << ",\"pairing\":\"top(row wedge coefficient wedge column)\","
              << "\"basis_order\":\"same input basis for row and column\","
              << "\"record_format\":\"little-endian packed <IIH>\","
              << "\"both_skew_entries_emitted\":true}\n";
    return 0;
}
} // namespace

int main(int argc, char** argv) {
    try { return run_residual(parse_residual(argc, argv)); }
    catch (const std::exception& error) {
        std::cerr << "nonic-wall-D-stream: " << error.what() << '\n';
        return 1;
    }
}
