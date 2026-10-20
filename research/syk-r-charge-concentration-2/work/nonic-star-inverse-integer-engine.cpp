// Source-only adapter for star-inverse projection and saved-form comparison.
// The frozen dependency supplies encoding, SHA256, exclusive output, sparse
// aggregation, memory-plan, and exact signed-int64 arithmetic helpers.
// It is included unchanged; its original CLI entry point is not invoked.
// Dependency SHA256:
// cecf3f649be863beaa157b93297ad66177a920cb128fb1325e7c5630212ef996
#define main nonic_frozen_compatible_integer_main
#include "nonic-mixed-compatible-integer-engine.cpp"
#undef main

namespace star_inverse {
constexpr const char* dependency_hash =
    "cecf3f649be863beaa157b93297ad66177a920cb128fb1325e7c5630212ef996";
constexpr uint64_t parent_timeout_seconds = 300;

struct StarArgument {
    std::string stage, residual_output, output;
    size_t a_rows = 0, wall_rows = 0, width = 0;
    bool have_prime = false;
    Input g, kernel, u, computed, saved;
};

StarArgument parse_star(int argc, char** argv) {
    StarArgument a;
    std::set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--stage project|compare-form --prime 251 --width K\n"
                << "--residual-output NEW.bin --output NEW.json\n"
                << "project: --a-rows A --wall-rows N --g-input G --g-sha256 HASH\n"
                << " --kernel-input K.f32 --kernel-sha256 HASH\n"
                << " --u-input SAVEDU.f32 --u-sha256 HASH\n"
                << " G:A x N; kernel:A x K; saved U:N x K.\n"
                << "compare-form: --computed-input H2.f32 --computed-sha256 HASH\n"
                << " --saved-input SAVEDH2.f32 --saved-sha256 HASH\n"
                << " Both forms: K x K, with unchanged positive H2=U^T*Y convention.\n"
                << "Dense inputs: finite integral float32-le-row-major, abs<=2^53, mod251.\n"
                << "G/residual: raw little-endian <IIH>, zero-based physical coordinates.\n"
                << "Exit 0: complete arithmetic (consult passed); exit 1: operational failure.\n"
                << "Run under the parent's 300-second watchdog.\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("duplicate option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--stage") a.stage = value;
        else if (key == "--a-rows") a.a_rows = number(value);
        else if (key == "--wall-rows") a.wall_rows = number(value);
        else if (key == "--width") a.width = number(value);
        else if (key == "--prime") {
            if (number(value) != prime) throw std::runtime_error("prime must be 251");
            a.have_prime = true;
        } else if (key == "--g-input") a.g.path = value;
        else if (key == "--g-sha256") a.g.hash = expected_hash(value);
        else if (key == "--kernel-input") a.kernel.path = value;
        else if (key == "--kernel-sha256") a.kernel.hash = expected_hash(value);
        else if (key == "--u-input") a.u.path = value;
        else if (key == "--u-sha256") a.u.hash = expected_hash(value);
        else if (key == "--computed-input") a.computed.path = value;
        else if (key == "--computed-sha256") a.computed.hash = expected_hash(value);
        else if (key == "--saved-input") a.saved.path = value;
        else if (key == "--saved-sha256") a.saved.hash = expected_hash(value);
        else if (key == "--residual-output") a.residual_output = value;
        else if (key == "--output") a.output = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if ((a.stage != "project" && a.stage != "compare-form")
        || !a.have_prime || !a.width || a.width > INT32_MAX)
        throw std::runtime_error("invalid stage, prime, or width");
    const bool project_stage = a.stage == "project";
    if (project_stage && (!a.a_rows || !a.wall_rows
                         || a.a_rows > INT32_MAX || a.wall_rows > INT32_MAX))
        throw std::runtime_error("project requires positive bounded physical dimensions");
    if (!project_stage && (seen.count("--a-rows") || seen.count("--wall-rows")))
        throw std::runtime_error("physical G dimensions are only used by project");
    const std::vector<Input*> inputs = project_stage
        ? std::vector<Input*>{&a.g, &a.kernel, &a.u}
        : std::vector<Input*>{&a.computed, &a.saved};
    const std::vector<Input*> unused = project_stage
        ? std::vector<Input*>{&a.computed, &a.saved}
        : std::vector<Input*>{&a.g, &a.kernel, &a.u};
    for (const Input* input : unused)
        if (!input->path.empty() || !input->hash.empty())
            throw std::runtime_error("input supplied for the wrong stage");
    std::set<std::string> occupied;
    for (Input* input : inputs) {
        if (input->path.empty() || input->hash.empty())
            throw std::runtime_error("each input needs its path and expected SHA256");
        input->path = absolute_path(input->path);
        if (!occupied.insert(input->path).second)
            throw std::runtime_error("input paths must be distinct");
    }
    for (std::string* path : {&a.residual_output, &a.output}) {
        if (path->empty() || std::filesystem::exists(*path)
            || std::filesystem::is_symlink(*path))
            throw std::runtime_error("output paths must be fresh and nonempty");
        *path = absolute_path(*path);
        if (!occupied.insert(*path).second)
            throw std::runtime_error("each output must differ from every input and output");
    }
    return a;
}

void check_resources(Clock::time_point start) {
    checked_peak();
    if (std::chrono::duration<double>(Clock::now() - start).count()
        >= static_cast<double>(parent_timeout_seconds))
        throw std::runtime_error("elapsed time reaches the 300-second budget");
}

class FullResidual {
    FreshOutput file;
    std::vector<unsigned char> buffer;
    std::ostringstream sample;
public:
    uint64_t checked = 0, nonzero = 0;
    explicit FullResidual(const std::string& path) : file(path) {
        buffer.reserve(10 * 65536);
        sample << '[';
    }
    void append(uint32_t row, uint32_t col, uint16_t value) {
        ++checked;
        if (!value) return;
        if (nonzero < 16) {
            if (nonzero) sample << ',';
            sample << "{\"physical_row\":" << row << ",\"rhs_column\":" << col
                   << ",\"residue\":" << value << '}';
        }
        ++nonzero;
        const size_t old = buffer.size();
        buffer.resize(old + 10);
        put32(buffer.data() + old, row);
        put32(buffer.data() + old + 4, col);
        buffer[old + 8] = static_cast<unsigned char>(value);
        buffer[old + 9] = static_cast<unsigned char>(value >> 8);
        if (buffer.size() == 10 * 65536) flush();
    }
    void flush() {
        file.write(buffer.data(), buffer.size());
        buffer.clear();
    }
    void seal(uint64_t expected_entries) {
        flush();
        if (checked != expected_entries || file.bytes != 10 * nonzero)
            throw std::runtime_error("incomplete full residual enumeration");
        file.seal();
    }
    void publish() { file.publish(); }
    std::string json(const std::string& path, size_t rows, size_t cols) const {
        return output_json(path, file, rows, cols, true);
    }
    std::string sample_json() const { return sample.str() + ']'; }
};

std::string common(const StarArgument& a, const FullResidual& residual,
                   const MemoryPlan& plan, Clock::time_point start) {
    check_resources(start);
    std::ostringstream out;
    out << std::setprecision(17);
    out << "{\"schema\":\"nonic-star-inverse-integer-v1\",\"stage\":" << quote(a.stage)
        << ",\"status\":" << quote(residual.nonzero == 0 ? "complete_pass" : "complete_fail")
        << ",\"completed\":true,\"passed\":" << (residual.nonzero == 0 ? "true" : "false")
        << ",\"prime\":" << prime << ",\"width\":" << a.width
        << ",\"residual_entries_checked\":" << residual.checked
        << ",\"residual_nonzero_entries\":" << residual.nonzero
        << ",\"residual_zero_entries\":" << residual.checked - residual.nonzero
        << ",\"residual_complete\":true,\"residual_sample\":" << residual.sample_json()
        << ",\"rank_computed\":false,\"factorization_used\":false,\"fflas_ffpack_used\":false"
        << ",\"dgemm_calls\":0,\"sign_multiplier\":1"
        << ",\"coordinate_order\":\"zero_based_original_physical_source_order\""
        << ",\"form_convention\":\"positive U^T*Y; no sign adjustment\""
        << ",\"source_dependency_filename\":\"nonic-mixed-compatible-integer-engine.cpp\""
        << ",\"source_dependency_sha256\":" << quote(dependency_hash)
        << ",\"source_closure_verification_owner\":\"parent_build_wrapper\""
        << ",\"parent_timeout_seconds\":" << parent_timeout_seconds
        << ",\"memory_plan\":" << plan.json()
        << ",\"peak_rss_bytes\":" << checked_peak()
        << ",\"elapsed_seconds\":" << std::chrono::duration<double>(Clock::now() - start).count();
    return out.str();
}
void certificate(const StarArgument& a, const std::string& json) {
    FreshOutput out(a.output);
    out.write(json.data(), json.size());
    out.publish();
    std::cout << "{\"certificate\":" << quote(a.output)
              << ",\"certificate_sha256\":" << quote(out.hash) << "}\n";
}

void project_star(const StarArgument& a, Clock::time_point start) {
    const size_t m = a.a_rows, n = a.wall_rows, width = a.width;
    const uint64_t g_bytes = sparse_bytes(a.g);
    const uint64_t kernel_bytes = bytes_for(m, width, sizeof(float));
    const uint64_t u_bytes = bytes_for(n, width, sizeof(float));
    MemoryPlan plan;
    plan.account("kernel_mapping", m, width, 4);
    plan.account("saved_U_mapping", n, width, 4);
    plan.account("G_entry_capacity", g_bytes / 10, 1, sizeof(Entry));
    plan.account("G_row_degree", m, 1, 8);
    plan.account("G_col_degree", n, 1, 8);
    plan.account("kernel_canonical", m, width, 2);
    plan.account("projection_integer_accumulator", n, width, 8);
    plan.check();
    Mapping K(a.kernel, static_cast<size_t>(kernel_bytes)), U(a.u, static_cast<size_t>(u_bytes));
    K.verify_hash(a.kernel.hash);
    U.verify_hash(a.u.hash);
    K.validate("source kernel");
    U.validate("saved projection U");
    const Sparse G = read_sparse(a.g, m, n, g_bytes);
    const uint64_t bound = sparse_bound(G.max_col_degree, 250);
    check_resources(start);
    std::vector<uint16_t> canonical_kernel(m * width);
    for (size_t i = 0; i < canonical_kernel.size(); ++i) {
        canonical_kernel[i] = lift(K.at(i));
        if ((i + 1) % 1048576 == 0) check_resources(start);
    }
    std::vector<int64_t> accumulated(n * width, 0);
    uint64_t processed = 0;
    for (const Entry& e : G.entry) {
        int64_t* target = accumulated.data() + size_t(e.col) * width;
        const uint16_t* source = canonical_kernel.data() + size_t(e.row) * width;
        const int64_t coefficient = e.value;
        for (size_t col = 0; col < width; ++col)
            target[col] += coefficient * source[col];
        if (++processed % 65536 == 0) check_resources(start);
    }
    FullResidual residual(a.residual_output);
    uint64_t maximum = 0;
    for (size_t row = 0; row < n; ++row) {
        for (size_t col = 0; col < width; ++col) {
            const size_t i = row * width + col;
            const int64_t difference = accumulated[i] - lift(U.at(i));
            const uint64_t absolute = magnitude(difference);
            if (absolute > bound)
                throw std::runtime_error("projection residual exceeded signed-int64 bound");
            maximum = std::max(maximum, absolute);
            residual.append(static_cast<uint32_t>(row), static_cast<uint32_t>(col),
                            residue(difference));
        }
        if ((row + 1) % 256 == 0) check_resources(start);
    }
    residual.seal(uint64_t(n) * width);
    K.verify_hash(a.kernel.hash);
    U.verify_hash(a.u.hash);
    recheck(a.kernel, kernel_bytes);
    recheck(a.u, u_bytes);
    recheck(a.g, g_bytes);
    check_resources(start);
    residual.publish();
    std::ostringstream out;
    out << common(a, residual, plan, start)
        << ",\"a_rows\":" << m << ",\"wall_rows\":" << n
        << ",\"projection_identity\":\"G^T*K-saved_U mod 251\""
        << ",\"projection_entries_checked\":" << residual.checked
        << ",\"projection_verified\":" << (residual.nonzero == 0 ? "true" : "false")
        << ",\"right_kernel_used\":false"
        << ",\"arithmetic\":\"signed_int64_canonical_integer_accumulation\""
        << ",\"sparse_accumulation_bound_including_saved_U\":" << bound
        << ",\"maximum_sparse_absolute_including_saved_U\":" << maximum
        << ",\"g_statistics\":" << sparse_json(G)
        << ",\"inputs\":{\"g\":" << input_json(a.g, g_bytes, m, n, true)
        << ",\"kernel\":" << input_json(a.kernel, kernel_bytes, m, width, false)
        << ",\"saved_u\":" << input_json(a.u, u_bytes, n, width, false) << '}'
        << ",\"residual\":" << residual.json(a.residual_output, n, width) << "}\n";
    certificate(a, out.str());
}

void compare_form(const StarArgument& a, Clock::time_point start) {
    const size_t width = a.width;
    const uint64_t bytes = bytes_for(width, width, sizeof(float));
    MemoryPlan plan;
    plan.account("computed_form_mapping", width, width, 4);
    plan.account("saved_form_mapping", width, width, 4);
    plan.check();
    Mapping computed(a.computed, static_cast<size_t>(bytes));
    Mapping saved(a.saved, static_cast<size_t>(bytes));
    computed.verify_hash(a.computed.hash);
    saved.verify_hash(a.saved.hash);
    computed.validate("independently computed form");
    saved.validate("saved form");
    check_resources(start);
    FullResidual residual(a.residual_output);
    for (size_t row = 0; row < width; ++row) {
        for (size_t col = 0; col < width; ++col) {
            const size_t i = row * width + col;
            residual.append(static_cast<uint32_t>(row), static_cast<uint32_t>(col),
                residue(int64_t(lift(computed.at(i))) - lift(saved.at(i))));
        }
        if ((row + 1) % 256 == 0) check_resources(start);
    }
    residual.seal(uint64_t(width) * width);
    computed.verify_hash(a.computed.hash);
    saved.verify_hash(a.saved.hash);
    recheck(a.computed, bytes);
    recheck(a.saved, bytes);
    check_resources(start);
    residual.publish();
    std::ostringstream out;
    out << common(a, residual, plan, start)
        << ",\"comparison_identity\":\"computed_H2-saved_H2 mod 251\""
        << ",\"form_entries_checked\":" << residual.checked
        << ",\"form_equal\":" << (residual.nonzero == 0 ? "true" : "false")
        << ",\"arithmetic\":\"entrywise_signed_int64_normalized_residue_comparison\""
        << ",\"full_physical_solve_checked_here\":false"
        << ",\"computed_form_provenance_owner\":\"parent_wrapper_binds_frozen_verify_certificate\""
        << ",\"inputs\":{\"computed_h2\":" << input_json(a.computed, bytes, width, width, false)
        << ",\"saved_h2\":" << input_json(a.saved, bytes, width, width, false) << '}'
        << ",\"residual\":" << residual.json(a.residual_output, width, width) << "}\n";
    certificate(a, out.str());
}
} // namespace star_inverse

int main(int argc, char** argv) {
    try {
        const star_inverse::StarArgument a = star_inverse::parse_star(argc, argv);
        const uint16_t endian = 1;
        if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
            throw std::runtime_error("little-endian storage required");
        const auto start = Clock::now();
        if (a.stage == "project") star_inverse::project_star(a, start);
        else star_inverse::compare_form(a, start);
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "nonic-star-inverse-integer-engine: " << e.what() << '\n';
        return 1;
    }
}
