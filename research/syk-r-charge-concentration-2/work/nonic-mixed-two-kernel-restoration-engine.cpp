// Exact saved two-kernel identities; ordinary u/z/h2 reuse the frozen engine.
// No rank search or solve. Every output coordinate is compared and failures kept.
#define main frozen_saved_product_main
#include "nonic-mixed-saved-product-engine.cpp"
#undef main

namespace {
struct TwoArgument {
    std::string stage, residual, output;
    size_t rows = 0, acols = 0, dcols = 0, lcols = 0;
    bool prime_seen = false;
    std::map<std::string, Input> input;
};

TwoArgument two_parse(int argc, char** argv) {
    TwoArgument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout << "Ordinary u/z/h2: frozen saved-product CLI.\n"
                << "Thin: --stage t|la|ures --partner-rows D --a-cols A --d-cols K "
                << "--residual-cols L --prime 251\n"
                << "t: --u-input/sha256 --kd-input/sha256 --t-input/sha256\n"
                << "la: --t-input/sha256 --la-input/sha256 --free-input/sha256\n"
                << "ures: --u-input/sha256 --la-input/sha256 --ures-input/sha256\n"
                << "All: --residual-output NEWBIN --output NEWJSON\n";
            std::exit(0);
        }
        require(seen.insert(key).second && i + 1 < argc, "repeated option or missing value");
        const std::string value = argv[++i];
        if (key == "--stage") a.stage = value;
        else if (key == "--partner-rows") a.rows = number(value);
        else if (key == "--a-cols") a.acols = number(value);
        else if (key == "--d-cols") a.dcols = number(value);
        else if (key == "--residual-cols") a.lcols = number(value);
        else if (key == "--prime") { require(number(value) == prime, "prime must be 251"); a.prime_seen = true; }
        else if (key == "--residual-output") a.residual = value;
        else if (key == "--output") a.output = value;
        else {
            bool found = false;
            for (const std::string name : {"u", "kd", "t", "la", "ures", "free"}) {
                if (key == "--" + name + "-input") { a.input[name].path = value; found = true; }
                if (key == "--" + name + "-sha256") { a.input[name].sha = value; found = true; }
            }
            require(found, "unknown option: " + key);
        }
    }
    require(a.prime_seen && a.rows && a.acols && a.dcols && a.lcols
            && a.rows <= INT32_MAX && a.acols <= INT32_MAX && a.dcols <= INT32_MAX
            && a.lcols <= INT32_MAX && a.dcols + a.lcols == a.acols
            && (a.stage == "t" || a.stage == "la" || a.stage == "ures"), "invalid two-kernel shape");
    const std::set<std::string> needed = a.stage == "t" ? std::set<std::string>{"u", "kd", "t"}
        : a.stage == "la" ? std::set<std::string>{"t", "la", "free"}
                          : std::set<std::string>{"u", "la", "ures"};
    require(a.input.size() == needed.size(), "wrong input set");
    std::set<std::string> occupied;
    for (const auto& name : needed) {
        auto& in = a.input[name];
        require(!in.path.empty() && in.sha.size() == 64
                && in.sha.find_first_not_of("0123456789abcdef") == std::string::npos, "invalid input hash/path");
        in.path = std::filesystem::weakly_canonical(std::filesystem::absolute(in.path)).string();
        require(occupied.insert(in.path).second, "aliased inputs");
    }
    for (auto* path : {&a.residual, &a.output}) {
        require(!path->empty() && !std::filesystem::exists(*path)
                && !std::filesystem::is_symlink(*path), "output must be fresh");
        *path = std::filesystem::weakly_canonical(std::filesystem::absolute(*path)).string();
        require(occupied.insert(*path).second, "aliased output");
        const auto parent = std::filesystem::path(*path).parent_path();
        const auto prefix = std::filesystem::path(*path).filename().string() + ".partial.";
        for (const auto& entry : std::filesystem::directory_iterator(parent))
            require(entry.path().filename().string().rfind(prefix, 0) != 0, "partial output exists");
    }
    return a;
}

std::pair<size_t, size_t> two_shape(const TwoArgument& a, const std::string& name) {
    if (name == "u") return {a.rows, a.acols};
    if (name == "kd") return {a.rows, a.dcols};
    if (name == "t") return {a.acols, a.dcols};
    if (name == "la") return {a.acols, a.lcols};
    if (name == "ures") return {a.rows, a.lcols};
    throw std::runtime_error("unknown dense input");
}

std::vector<double> canonical(const Mapping& map) {
    std::vector<double> result(map.length / 4);
    for (size_t i = 0; i < result.size(); ++i) result[i] = lift(map.at(i));
    peak();
    return result;
}

int two_run(const TwoArgument& a) {
    const uint16_t endian = 1;
    require(*reinterpret_cast<const unsigned char*>(&endian) == 1, "little endian required");
    const auto start = Clock::now();
    const bool is_t = a.stage == "t", is_la = a.stage == "la";
    const size_t inner = is_t ? a.rows : a.acols;
    const size_t product_rows = is_t ? a.acols : is_la ? a.dcols : a.rows;
    const size_t cols = is_t ? a.dcols : a.lcols;
    const size_t residual_rows = is_la ? a.dcols + a.lcols : product_rows;
    const uint64_t dot_bound = uint64_t(inner) * 62500;
    require(dot_bound < exact_limit, "dense dot bound reaches 2^53");
    std::map<std::string, uint64_t> plan;
    for (const auto& [name, in] : a.input) {
        if (name == "free") { plan["free_index_u32"] = bytes(a.lcols, 1, 4); continue; }
        const auto [r, c] = two_shape(a, name);
        plan[name + "_mapping"] = bytes(r, c, 4);
    }
    const std::string left_name = is_la ? "t" : "u", right_name = is_t ? "kd" : "la";
    for (const auto& name : {left_name, right_name}) {
        const auto [r, c] = two_shape(a, name);
        plan[name + "_canonical_double"] = bytes(r, c, 8);
    }
    plan["product_double"] = bytes(product_rows, cols, 8);
    uint64_t planned = reserve;
    for (const auto& [name, size] : plan) planned += size;
    require(planned < rss_cap, "planned memory reaches 8 GiB");

    std::map<std::string, std::unique_ptr<Mapping>> mapped;
    std::map<std::string, Encoding> encoding;
    for (const auto& [name, in] : a.input) {
        if (name == "free") continue;
        const auto [r, c] = two_shape(a, name);
        auto map = std::make_unique<Mapping>(in, bytes(r, c, 4));
        map->hash(in.sha); encoding[name] = validate(*map); mapped[name] = std::move(map);
    }
    std::vector<uint32_t> free_index;
    if (is_la) {
        const auto& in = a.input.at("free");
        file_hash(in, a.lcols * 4);
        std::ifstream stream(in.path, std::ios::binary);
        free_index.resize(a.lcols);
        stream.read(reinterpret_cast<char*>(free_index.data()), a.lcols * 4);
        require(bool(stream), "cannot read prescribed free rows");
        std::set<uint32_t> unique;
        for (auto row : free_index)
            require(row < a.acols && unique.insert(row).second, "free rows not distinct/in range");
    }
    auto left = canonical(*mapped.at(left_name)), right = canonical(*mapped.at(right_name));
    std::vector<double> product(product_rows * cols);
    cblas_dgemm(CblasRowMajor, is_t || is_la ? CblasTrans : CblasNoTrans, CblasNoTrans,
                int(product_rows), int(cols), int(inner), 1.0, left.data(),
                int(is_t ? a.acols : is_la ? a.dcols : a.acols),
                right.data(), int(cols), 0.0, product.data(), int(cols));
    peak();
    Residual residual(a.residual);
    const std::string saved_name = is_t ? "t" : "ures";
    for (size_t i = 0; i < product_rows; ++i) {
        for (size_t j = 0; j < cols; ++j) {
            const auto value = product[i * cols + j];
            require(std::isfinite(value) && value >= 0 && value <= dot_bound && value == std::trunc(value),
                    "product violates exact integer bound");
            residual.compare(i, j, mod(int64_t(value)),
                             is_la ? 0 : lift(mapped.at(saved_name)->at(i * cols + j)));
        }
        if ((i & 255) == 0) peak();
    }
    if (is_la) {
        const auto& la = *mapped.at("la");
        for (size_t i = 0; i < a.lcols; ++i)
            for (size_t j = 0; j < a.lcols; ++j)
                residual.compare(a.dcols + i, j, lift(la.at(size_t(free_index[i]) * a.lcols + j)), i == j);
        file_hash(a.input.at("free"), a.lcols * 4);
    }
    for (const auto& [name, map] : mapped) map->hash(a.input.at(name).sha);
    const auto residual_sha = residual.finish();
    require(residual.checked == uint64_t(residual_rows) * cols, "incomplete comparison");
    std::ostringstream out;
    out << std::setprecision(17) << "{\"status\":"
        << quote(residual.count ? "two_kernel_identity_mismatch" : "two_kernel_identity_verified")
        << ",\"stage\":" << quote(a.stage) << ",\"prime\":251,\"partner_rows\":" << a.rows
        << ",\"a_cols\":" << a.acols << ",\"d_cols\":" << a.dcols << ",\"residual_cols\":" << a.lcols
        << ",\"identity\":" << quote(is_t ? "U^T*K_D=T" : is_la ? "T^T*L_A=0; L_A[F,:]=I" : "U*L_A=U_res")
        << ",\"rank_computed\":false,\"all_entries_checked\":true,\"checked_entries\":" << residual.checked
        << ",\"nonzero_residual_count\":" << residual.count
        << ",\"all_expected_sha256_verified_before_and_after\":true,\"input\":{";
    bool comma = false;
    for (const auto& [name, in] : a.input) {
        if (comma) out << ','; comma = true;
        out << quote(name) << ":{\"path\":" << quote(in.path) << ",\"sha256\":" << quote(in.sha)
            << ",\"bytes\":" << (name == "free" ? a.lcols * 4 : mapped.at(name)->length) << '}';
    }
    out << "},\"encoding\":{"; comma = false;
    for (const auto& [name, e] : encoding) {
        if (comma) out << ','; comma = true;
        out << quote(name) << ":{\"minimum\":" << e.minimum << ",\"maximum\":" << e.maximum
            << ",\"checked_entries\":" << e.checked << ",\"noncanonical_entries\":" << e.noncanonical
            << ",\"finite_integral_verified\":true,\"absolute_integer_lift_limit\":" << exact_limit << '}';
    }
    out << "},\"arithmetic\":{\"dense_dot_integer_bound\":" << dot_bound
        << ",\"binary64_exact_limit\":" << exact_limit
        << ",\"method\":\"canonical nonnegative binary64 DGEMM, exact int64 cast then modulo251\"}"
        << ",\"free_coordinate_order_preserved\":" << (is_la ? "true" : "null")
        << ",\"free_coordinate_count\":" << (is_la ? a.lcols : 0)
        << ",\"residual\":{\"path\":" << quote(a.residual) << ",\"sha256\":" << quote(residual_sha)
        << ",\"bytes\":" << residual.count * 10 << ",\"nonzero_count\":" << residual.count
        << ",\"rows\":" << residual_rows << ",\"cols\":" << cols
        << ",\"format\":\"packed little-endian <IIH>; row,column,computed-minus-expected modulo251\""
        << ",\"la_coordinate_convention\":\"first d_cols rows are T^T*LA; next residual_cols rows are LA[F,:]-I\"}"
        << ",\"first_mismatch\":[";
    for (size_t i = 0; i < residual.first.size(); ++i) {
        if (i) out << ',';
        const auto& e = residual.first[i];
        out << "{\"row\":" << e.row << ",\"column\":" << e.column << ",\"expected\":" << e.expected
            << ",\"computed\":" << e.actual << ",\"residual\":" << e.residual << '}';
    }
    out << "],\"memory_plan\":{\"array\":{"; comma = false;
    for (const auto& [name, size] : plan) { if (comma) out << ','; comma = true; out << quote(name) << ':' << size; }
    out << "},\"reserve_bytes\":" << reserve << ",\"planned_peak_bytes\":" << planned
        << ",\"single_array_cap_bytes\":" << array_cap << ",\"resident_cap_bytes\":" << rss_cap << "}"
        << ",\"peak_resident_bytes\":" << peak()
        << ",\"wall_seconds\":" << std::chrono::duration<double>(Clock::now() - start).count() << "}\n";
    residual.file.publish();
    Fresh report(a.output); const auto result = out.str(); report.write(result.data(), result.size()); report.publish();
    return residual.count ? 2 : 0;
}
} // namespace

int main(int argc, char** argv) {
    try {
        for (int i = 1; i + 1 < argc; ++i)
            if (std::string(argv[i]) == "--stage"
                && (std::string(argv[i + 1]) == "u" || std::string(argv[i + 1]) == "z"
                    || std::string(argv[i + 1]) == "h2"))
                return frozen_saved_product_main(argc, argv);
        return two_run(two_parse(argc, argv));
    } catch (const std::exception& error) { std::cerr << error.what() << '\n'; return 1; }
}
