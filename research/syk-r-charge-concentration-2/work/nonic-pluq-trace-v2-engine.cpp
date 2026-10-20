// V2 bypasses compiled public PLUQ specializations via unique local recursion.
// Diagnostic-only recursive trace of the original float PLUQ algorithm.
// The installed/frozen sources are unchanged. No passing probe is a rank proof.
#include <fflas-ffpack/fflas/fflas.h>
namespace FFPACK {
template<class Field>
inline size_t _PLUQ(const Field&, FFLAS::FFLAS_DIAG, size_t, size_t,
                   typename Field::Element_ptr, size_t, size_t*, size_t*, size_t);
}
#define __FFLASFFPACK_ffpack_pluq_INL
#define main nonic_frozen_rank_unused_main
#include "nonic-wall-rank-engine.cpp"
#undef main
#undef __FFLASFFPACK_ffpack_pluq_INL

#include <cmath>
#include <filesystem>
#include <type_traits>

namespace NonicTrace {
constexpr uint64_t resident_cap = uint64_t(8) << 30;
constexpr uint64_t array_cap = uint64_t(3) << 30;
constexpr uint64_t probe_seed[2] = {
    UINT64_C(0x6a09e667f3bcc909), UINT64_C(0xbb67ae8584caa73b)
};

struct Options {
    size_t rows = 0, cols = 0;
    unsigned prime = 251;
    std::string input, input_hash, output, prefix, vector, vector_hash;
    std::string source_hash, overlay_hash, backend_hash, known_hash, rank_hash;
};

struct LocatedFailure {};

struct Artifact {
    std::string name, path, hash, format;
    size_t rows, cols;
    uint64_t bytes;
};

struct Frame {
    uint64_t id = 0, parent = 0, children = 0;
    size_t depth = 0, rows = 0, cols = 0, stride = 0, threshold = 0;
    size_t storage_offset = 0;
    FFLAS::FFLAS_DIAG diagonal;
    std::string path;
    std::vector<float> input;
    std::vector<uint16_t> probe[2], action[2];
};

struct Context {
    Options options;
    float* root = nullptr;
    uint64_t matrix_bytes = 0, active_bytes = 0, peak_snapshot_bytes = 0;
    uint64_t entered = 0, completed = 0, failed = 0, basecase = 0;
    uint64_t snapshotted_entries = 0, input_action_entries = 0;
    uint64_t factor_action_entries = 0;
    size_t maximum_depth = 0;
    bool known_vector_checked = false;
    std::vector<uint16_t> known_vector;
    std::vector<Frame*> stack;
    Clock::time_point started;
};

Context* context = nullptr;

uint64_t peak_resident() {
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    return usage.ru_maxrss;
}

void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error(message);
}

void memory_guard() {
    require(peak_resident() <= resident_cap, "trace exceeded measured eight-GiB resident cap");
}

uint16_t canonical(float value) {
    require(std::isfinite(value) && value == std::trunc(value)
            && std::abs(double(value)) <= 16777216.0,
            "trace encountered a nonintegral or unbounded float field element");
    const int64_t integer = static_cast<int64_t>(value);
    const int64_t remainder = integer % 251;
    return uint16_t(remainder < 0 ? remainder + 251 : remainder);
}

uint64_t splitmix(uint64_t value) {
    value += UINT64_C(0x9e3779b97f4a7c15);
    value = (value ^ (value >> 30)) * UINT64_C(0xbf58476d1ce4e5b9);
    value = (value ^ (value >> 27)) * UINT64_C(0x94d049bb133111eb);
    return value ^ (value >> 31);
}

std::vector<uint16_t> fixed_probe(size_t n, unsigned which) {
    std::vector<uint16_t> value(n);
    for (size_t i = 0; i < n; ++i) value[i] = splitmix(probe_seed[which] + i) % 251;
    if (n > 1 && std::all_of(value.begin() + 1, value.end(),
                            [&](uint16_t x) { return x == value[0]; }))
        value.back() = (value[0] + 1) % 251;
    return value;
}

std::vector<size_t> decode(const size_t* raw, size_t n) {
    std::vector<size_t> order(n);
    std::iota(order.begin(), order.end(), 0);
    for (size_t i = 0; i < n; ++i) {
        require(raw[i] >= i && raw[i] < n, "invalid raw LAPACK permutation");
        std::swap(order[i], order[raw[i]]);
    }
    return order;
}

void fresh(const std::string& path) {
    require(!std::filesystem::exists(path), "refusing to overwrite: " + path);
}

template<class Range>
Artifact integer_artifact(const std::string& name, const std::string& path,
                          const Range& values, unsigned width) {
    fresh(path);
    Digest digest;
    std::ofstream output(path, std::ios::binary);
    require(bool(output), "cannot open artifact: " + path);
    for (auto value : values) {
        const uint64_t integer = value;
        require(integer <= UINT32_MAX && (width != 2 || integer <= UINT16_MAX),
                "integer artifact value out of range");
        unsigned char bytes[4] = {
            static_cast<unsigned char>(integer),
            static_cast<unsigned char>(integer >> 8),
            static_cast<unsigned char>(integer >> 16),
            static_cast<unsigned char>(integer >> 24),
        };
        output.write(reinterpret_cast<char*>(bytes), width);
        digest.update(bytes, width);
    }
    require(bool(output), "integer artifact write failed");
    output.close();
    return {name, path, digest.finish(), width == 2 ? "uint16-le" : "uint32-le",
            values.size(), 1, uint64_t(values.size()) * width};
}

Artifact float_artifact(const std::string& name, const std::string& path,
                        const float* values, size_t m, size_t n, size_t stride) {
    fresh(path);
    return {name, path, write_array(path, values, m, n, stride),
            "float32-le-row-major", m, n, uint64_t(m) * n * sizeof(float)};
}

void artifact_json(std::ostream& out, const Artifact& file) {
    out << "{\"path\":" << quoted(file.path) << ",\"sha256\":" << quoted(file.hash)
        << ",\"rows\":" << file.rows << ",\"cols\":" << file.cols
        << ",\"byte_count\":" << file.bytes << ",\"format\":" << quoted(file.format) << '}';
}

void common_json(std::ostream& out) {
    const auto& c = *context;
    out << ",\"prime\":251,\"storage\":\"float32\""
        << ",\"scalar_storage\":\"float32\",\"probe_count\":2"
        << ",\"entry_function\":\"FFPACK::_PLUQ_nonic_trace_v2\""
        << ",\"direct_unique_recursive_entry\":true"
        << ",\"recursive_overlay_active\":" << (c.entered > 0 ? "true" : "false")
        << ",\"root_rows\":" << c.options.rows << ",\"root_cols\":" << c.options.cols
        << ",\"input_path\":" << quoted(c.options.input)
        << ",\"input_sha256\":" << quoted(c.options.input_hash)
        << ",\"known_vector_path\":" << quoted(c.options.vector)
        << ",\"known_vector_sha256\":" << quoted(c.options.vector_hash)
        << ",\"known_vector_certificate_sha256\":" << quoted(c.options.known_hash)
        << ",\"historical_rank_certificate_sha256\":" << quoted(c.options.rank_hash)
        << ",\"root_known_vector_exact_input_annihilation_verified\":"
        << (c.known_vector_checked ? "true" : "false")
        << ",\"source_sha256\":{\"engine\":" << quoted(c.options.source_hash)
        << ",\"local_overlay\":" << quoted(c.options.overlay_hash)
        << ",\"frozen_backend\":" << quoted(c.options.backend_hash) << '}'
        << ",\"probe_count_per_call\":2"
        << ",\"probe_rule\":\"two fixed nonconstant splitmix64-mod251 column vectors; root probe zero is the previously verified physical null vector\""
        << ",\"probe_seed_uint64\":[" << probe_seed[0] << ',' << probe_seed[1] << ']'
        << ",\"passing_probes_are_not_factorization_or_rank_certificates\":true"
        << ",\"entered_call_count\":" << c.entered
        << ",\"completed_call_count\":" << c.completed
        << ",\"failed_call_count\":" << c.failed
        << ",\"basecase_call_count\":" << c.basecase
        << ",\"maximum_depth\":" << c.maximum_depth
        << ",\"cumulative_snapshotted_entries\":" << c.snapshotted_entries
        << ",\"input_action_scalar_products\":" << c.input_action_entries
        << ",\"factor_action_scalar_products\":" << c.factor_action_entries
        << ",\"active_snapshot_bytes_at_report\":" << c.active_bytes
        << ",\"maximum_active_snapshot_bytes\":" << c.peak_snapshot_bytes
        << ",\"root_matrix_bytes\":" << c.matrix_bytes
        << ",\"single_array_byte_cap\":" << array_cap
        << ",\"measured_resident_byte_cap\":" << resident_cap
        << ",\"peak_resident_bytes\":" << peak_resident()
        << ",\"elapsed_seconds\":"
        << std::chrono::duration<double>(Clock::now() - c.started).count();
}

void save_failure(const Frame& frame, float* factor, size_t rank,
                  const size_t* raw_rows, const size_t* raw_columns,
                  const std::vector<size_t>& rows, const std::vector<size_t>& columns,
                  const std::vector<uint16_t> (&reconstructed)[2],
                  const std::vector<uint16_t> (&residual)[2]) {
    auto& c = *context;
    ++c.failed;
    std::ostringstream suffix;
    suffix << c.options.prefix << "-call" << std::setw(6) << std::setfill('0') << frame.id;
    const std::string stem = suffix.str();
    std::vector<Artifact> files;
    files.push_back(float_artifact("input", stem + "-input.f32", frame.input.data(),
                                   frame.rows, frame.cols, frame.cols));
    files.push_back(float_artifact("factor", stem + "-factor.f32", factor,
                                   frame.rows, frame.cols, frame.stride));
    files.push_back(integer_artifact("row_lapack", stem + "-row-lapack.u32",
                   std::vector<size_t>(raw_rows, raw_rows + frame.rows), 4));
    files.push_back(integer_artifact("column_lapack", stem + "-column-lapack.u32",
                   std::vector<size_t>(raw_columns, raw_columns + frame.cols), 4));
    files.push_back(integer_artifact("row_order", stem + "-row-order.u32", rows, 4));
    files.push_back(integer_artifact("column_order", stem + "-column-order.u32", columns, 4));
    for (unsigned probe = 0; probe < 2; ++probe) {
        const std::string id = std::to_string(probe);
        files.push_back(integer_artifact("probe" + id, stem + "-probe" + id + ".u16",
                                         frame.probe[probe], 2));
        files.push_back(integer_artifact("input_action" + id, stem + "-av" + id + ".u16",
                                         frame.action[probe], 2));
        files.push_back(integer_artifact("factor_action" + id, stem + "-pluqv" + id + ".u16",
                                         reconstructed[probe], 2));
        files.push_back(integer_artifact("residual" + id, stem + "-residual" + id + ".u16",
                                         residual[probe], 2));
    }
    memory_guard();
    std::ostringstream out;
    out << "{\"status\":\"exact_recursive_pluq_failure_located\""
        << ",\"diagnostic_scope\":\"minimal_observed_failing_call\""
        << ",\"first_failed_child_stops_ancestor_computation\":true"
        << ",\"call_id\":" << frame.id << ",\"parent_call_id\":";
    if (frame.depth) out << frame.parent;
    else out << "null";
    out << ",\"call_path\":" << quoted(frame.path) << ",\"depth\":" << frame.depth
        << ",\"rows\":" << frame.rows << ",\"cols\":" << frame.cols << ",\"rank\":" << rank
        << ",\"source_stride\":" << frame.stride << ",\"artifact_stride\":" << frame.cols
        << ",\"root_storage_offset_elements\":" << frame.storage_offset
        << ",\"basecase_threshold\":" << frame.threshold
        << ",\"diagonal_convention\":"
        << quoted(frame.diagonal == FFLAS::FflasNonUnit ? "unit L; stored U diagonal"
                                                        : "stored L diagonal; unit U")
        << ",\"residual_identity\":\"original_input*v - P_inverse*(L*(U*(Q*v))) mod251\""
        << ",\"probe_residual\":[";
    for (unsigned probe = 0; probe < 2; ++probe) {
        if (probe) out << ',';
        size_t nonzero = 0;
        for (auto value : residual[probe]) nonzero += value != 0;
        out << "{\"probe_index\":" << probe << ",\"exact_nonzero_count\":" << nonzero
            << ",\"first_nonzero\":[";
        size_t shown = 0;
        for (size_t i = 0; i < frame.rows && shown < 16; ++i) {
            if (!residual[probe][i]) continue;
            if (shown++) out << ',';
            out << "{\"local_input_row\":" << i << ",\"input_action\":"
                << frame.action[probe][i] << ",\"factor_action\":" << reconstructed[probe][i]
                << ",\"residual_mod_prime\":" << residual[probe][i] << '}';
        }
        out << "]}";
    }
    out << "],\"artifact\":{";
    for (size_t i = 0; i < files.size(); ++i) {
        if (i) out << ',';
        out << quoted(files[i].name) << ':';
        artifact_json(out, files[i]);
    }
    out << '}';
    common_json(out);
    out << "}\n";
    write_result(c.options.output, out.str());
}

template<class Field, class Operation>
size_t call(const Field&, FFLAS::FFLAS_DIAG diagonal, size_t m, size_t n,
            typename Field::Element_ptr matrix, size_t stride,
            size_t* raw_rows, size_t* raw_columns, size_t threshold,
            Operation operation) {
    if constexpr (!std::is_same<typename Field::Element, float>::value) {
        return operation();
    } else {
        if (!context) return operation();
        auto& c = *context;
        Frame frame;
        frame.id = c.entered++;
        frame.depth = c.stack.size();
        frame.path = "root";
        if (!c.stack.empty()) {
            auto& parent = *c.stack.back();
            frame.parent = parent.id;
            frame.path = parent.path + "." + std::to_string(++parent.children);
        }
        frame.rows = m; frame.cols = n; frame.stride = stride;
        frame.threshold = threshold; frame.diagonal = diagonal;
        frame.storage_offset = matrix - c.root;
        c.maximum_depth = std::max(c.maximum_depth, frame.depth);
        c.basecase += std::min(m, n) < threshold || std::max(m, n) <= 1;
        require(!m || n <= std::numeric_limits<size_t>::max() / m / sizeof(float),
                "snapshot size overflow");
        const uint64_t bytes = uint64_t(m) * n * sizeof(float);
        require(bytes <= array_cap && c.matrix_bytes + c.active_bytes + bytes <= resident_cap,
                "planned active snapshots exceed trace memory bound");
        frame.input.resize(m * n);
        for (size_t i = 0; i < m; ++i)
            std::copy_n(matrix + i * stride, n, frame.input.data() + i * n);
        c.active_bytes += bytes;
        c.peak_snapshot_bytes = std::max(c.peak_snapshot_bytes, c.active_bytes);
        c.snapshotted_entries += uint64_t(m) * n;
        for (unsigned probe = 0; probe < 2; ++probe) {
            frame.probe[probe] = frame.depth == 0 && probe == 0
                ? c.known_vector : fixed_probe(n, probe);
            frame.action[probe].assign(m, 0);
        }
        for (size_t i = 0; i < m; ++i) {
            uint64_t sum[2] = {0, 0};
            for (size_t j = 0; j < n; ++j) {
                const auto value = canonical(frame.input[i * n + j]);
                for (unsigned probe = 0; probe < 2; ++probe)
                    sum[probe] += uint64_t(value) * frame.probe[probe][j];
            }
            for (unsigned probe = 0; probe < 2; ++probe)
                frame.action[probe][i] = sum[probe] % 251;
        }
        c.input_action_entries += uint64_t(2) * m * n;
        if (frame.depth == 0) {
            require(std::all_of(frame.action[0].begin(), frame.action[0].end(),
                                [](uint16_t value) { return value == 0; }),
                    "previously verified root vector is not annihilated by this exact input");
            c.known_vector_checked = true;
        }
        c.stack.push_back(&frame);
        memory_guard();
        const size_t rank = operation();
        require(rank <= std::min(m, n), "PLUQ returned an invalid rank");
        const auto rows = decode(raw_rows, m), columns = decode(raw_columns, n);
        std::vector<uint16_t> reconstructed[2], residual[2], upper[2];
        for (unsigned probe = 0; probe < 2; ++probe) {
            upper[probe].assign(rank, 0);
            reconstructed[probe].assign(m, 0);
            residual[probe].assign(m, 0);
        }
        for (size_t i = 0; i < rank; ++i) {
            uint64_t sum[2] = {0, 0};
            for (size_t j = i; j < n; ++j) {
                const uint16_t value = i == j && diagonal == FFLAS::FflasUnit
                    ? 1 : canonical(matrix[i * stride + j]);
                for (unsigned probe = 0; probe < 2; ++probe)
                    sum[probe] += uint64_t(value) * frame.probe[probe][columns[j]];
            }
            for (unsigned probe = 0; probe < 2; ++probe) upper[probe][i] = sum[probe] % 251;
            c.factor_action_entries += uint64_t(2) * (n - i);
        }
        bool mismatch = false;
        for (size_t i = 0; i < m; ++i) {
            uint64_t sum[2] = {0, 0};
            const size_t length = std::min(i + 1, rank);
            for (size_t j = 0; j < length; ++j) {
                const uint16_t value = i == j && diagonal == FFLAS::FflasNonUnit
                    ? 1 : canonical(matrix[i * stride + j]);
                for (unsigned probe = 0; probe < 2; ++probe)
                    sum[probe] += uint64_t(value) * upper[probe][j];
            }
            for (unsigned probe = 0; probe < 2; ++probe) {
                reconstructed[probe][rows[i]] = sum[probe] % 251;
                residual[probe][rows[i]] = (251 + frame.action[probe][rows[i]]
                                                - reconstructed[probe][rows[i]]) % 251;
                mismatch |= residual[probe][rows[i]] != 0;
            }
            c.factor_action_entries += uint64_t(2) * length;
        }
        memory_guard();
        if (mismatch) {
            save_failure(frame, matrix, rank, raw_rows, raw_columns,
                         rows, columns, reconstructed, residual);
            throw LocatedFailure{};
        }
        ++c.completed;
        c.stack.pop_back();
        c.active_bytes -= bytes;
        return rank;
    }
}

Options parse(int argc, char** argv) {
    Options a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        require(i + 1 < argc, "missing option value: " + key);
        const std::string value = argv[++i];
        if (key == "--rows") a.rows = number(value);
        else if (key == "--cols") a.cols = number(value);
        else if (key == "--prime") a.prime = number(value);
        else if (key == "--input") a.input = value;
        else if (key == "--input-sha256") a.input_hash = value;
        else if (key == "--output") a.output = value;
        else if (key == "--artifact-prefix") a.prefix = value;
        else if (key == "--known-vector") a.vector = value;
        else if (key == "--known-vector-sha256") a.vector_hash = value;
        else if (key == "--source-sha256") a.source_hash = value;
        else if (key == "--overlay-sha256") a.overlay_hash = value;
        else if (key == "--backend-sha256") a.backend_hash = value;
        else if (key == "--known-vector-certificate-sha256") a.known_hash = value;
        else if (key == "--rank-certificate-sha256") a.rank_hash = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    require(a.rows && a.rows == a.cols && a.rows <= UINT32_MAX && a.prime == 251,
            "require a positive square matrix at prime251");
    require(a.cols <= array_cap / sizeof(float) / a.rows, "root matrix exceeds three-GiB cap");
    for (const auto& path : {a.input, a.output, a.prefix, a.vector})
        require(!path.empty(), "required path missing");
    for (const auto& hash : {a.input_hash, a.vector_hash, a.source_hash,
                            a.overlay_hash, a.backend_hash})
        require(hash.size() == 64, "required SHA256 missing");
    for (const auto& hash : {a.known_hash, a.rank_hash})
        require(hash.empty() || hash.size() == 64, "invalid provenance SHA256");
    fresh(a.output);
    const auto parent = std::filesystem::path(a.prefix).parent_path();
    require(std::filesystem::is_directory(parent), "artifact parent directory does not exist");
    const auto prefix_name = std::filesystem::path(a.prefix).filename().string();
    for (const auto& entry : std::filesystem::directory_iterator(parent))
        require(entry.path().filename().string().rfind(prefix_name + "-call", 0) != 0,
                "existing artifacts use this trace prefix");
    return a;
}

std::vector<uint16_t> read_vector(const Options& a) {
    std::ifstream input(a.vector, std::ios::binary);
    require(bool(input), "cannot open known vector");
    Digest digest;
    std::vector<uint16_t> vector(a.cols);
    size_t nonzero = 0;
    for (size_t i = 0; i < a.cols; ++i) {
        unsigned char bytes[2];
        require(bool(input.read(reinterpret_cast<char*>(bytes), 2)), "short known vector");
        digest.update(bytes, 2);
        vector[i] = read16(bytes);
        require(vector[i] < 251, "noncanonical known vector");
        nonzero += vector[i] != 0;
    }
    require(input.peek() == std::char_traits<char>::eof() && !input.bad(),
            "known vector has trailing data or read error");
    require(digest.finish() == a.vector_hash, "known vector SHA256 mismatch");
    require(nonzero > 0, "known vector is zero");
    return vector;
}
} // namespace NonicTrace

#include "nonic-pluq-trace-v2-overlay/ffpack_pluq.inl"

int main(int argc, char** argv) {
    try {
        NonicTrace::Context state;
        state.options = NonicTrace::parse(argc, argv);
        state.started = Clock::now();
        state.matrix_bytes = uint64_t(state.options.rows) * state.options.cols * sizeof(float);
        state.known_vector = NonicTrace::read_vector(state.options);
        Givaro::ModularBalanced<float> field(251);
        const size_t cells = state.options.rows * state.options.cols;
        auto deleter = [](float* data) { FFLAS::fflas_delete(data); };
        std::unique_ptr<float, decltype(deleter)> matrix(FFLAS::fflas_new(field, cells), deleter);
        std::fill_n(matrix.get(), cells, field.zero);
        Argument input;
        input.rows = state.options.rows; input.cols = state.options.cols; input.prime = 251;
        input.input = state.options.input; input.format = "triplet-u32-u32-u16";
        const auto information = read_matrix(input, field, matrix.get());
        NonicTrace::require(information.sha256 == state.options.input_hash,
                            "original sparse input SHA256 mismatch");
        state.root = matrix.get();
        NonicTrace::context = &state;
        std::vector<size_t> rows(state.options.rows), columns(state.options.cols);
        try {
            const size_t rank = FFPACK::_PLUQ_nonic_trace_v2(field, FFLAS::FflasNonUnit,
                state.options.rows, state.options.cols, matrix.get(), state.options.cols,
                rows.data(), columns.data(), __FFLASFFPACK_PLUQ_THRESHOLD);
            NonicTrace::require(state.entered > 0, "fatal trace entry bypass: no recursive call entered");
            std::ostringstream out;
            out << "{\"status\":\"fixed_probe_trace_completed_no_failure\""
                << ",\"diagnostic_scope\":\"fixed_probe_observation_only\""
                << ",\"reported_rank_not_certified\":" << rank;
            NonicTrace::common_json(out);
            out << "}\n";
            write_result(state.options.output, out.str());
        } catch (const NonicTrace::LocatedFailure&) {
            NonicTrace::require(state.entered > 0 && state.failed == 1,
                                "fatal invalid trace failure counters");
            std::cerr << "recursive diagnostic stopped at first exact failing probe action\n";
        }
        NonicTrace::context = nullptr;
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "nonic-pluq-trace-engine: " << error.what() << '\n';
        return 2;
    }
}
