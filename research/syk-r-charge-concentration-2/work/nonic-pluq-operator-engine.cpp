// Fixed 8901 operator-level replay with original stride 17802.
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

namespace NonicOperator { void metadata(std::ostream&); }
namespace NonicOperatorTrace {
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
    std::string failed_input, failed_hash, arithmetic_hash, permutation_hash, trace_hash;
    std::string native_wrapper_hash;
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
        << ",\"entry_function\":\"FFPACK::_PLUQ_nonic_operator\""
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
        << ",\"recursive_factor_probe_rule\":\"splitmix64(seed+column_index) modulo251; if length>1 and constant, increment final entry modulo251\""
        << ",\"recursive_factor_probe_seed_uint64\":[" << probe_seed[0] << ',' << probe_seed[1] << ']'
        << ",\"arithmetic_probe_rule\":\"advance splitmix64 state once per column, reduce output modulo251, then set entry0 to1; same two vectors for every arithmetic operator of that width\""
        << ",\"arithmetic_probe_seed_uint64\":["
        << UINT64_C(0x6e6f6e69632d3031) << ',' << UINT64_C(0x6e6f6e69632d3032) << ']'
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
    NonicOperator::metadata(out);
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
    out << "{\"status\":\"exact_recursive_factor_failure_without_operator_failure\""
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
            frame.probe[probe] = fixed_probe(n, probe);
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

} // namespace NonicOperatorTrace

#include "nonic-pluq-operator-arithmetic.hpp"
#include "nonic-pluq-operator-permutation.hpp"
#include "nonic-pluq-operator-wrapper.hpp"
#include "nonic-pluq-operator-overlay/ffpack_pluq.inl"

namespace NonicOperatorTrace {
Options parse_operator(int argc,char** argv) {
    Options a;
    a.rows=8901;a.cols=8901;
    for(int i=1;i<argc;++i) {
        const std::string key=argv[i];
        require(i+1<argc,"missing option value: "+key);
        const std::string value=argv[++i];
        if(key=="--input")a.input=value;
        else if(key=="--input-sha256")a.input_hash=value;
        else if(key=="--failed-input")a.failed_input=value;
        else if(key=="--failed-input-sha256")a.failed_hash=value;
        else if(key=="--output")a.output=value;
        else if(key=="--artifact-prefix")a.prefix=value;
        else if(key=="--source-sha256")a.source_hash=value;
        else if(key=="--overlay-sha256")a.overlay_hash=value;
        else if(key=="--arithmetic-sha256")a.arithmetic_hash=value;
        else if(key=="--permutation-sha256")a.permutation_hash=value;
        else if(key=="--native-wrapper-sha256")a.native_wrapper_hash=value;
        else if(key=="--backend-sha256")a.backend_hash=value;
        else if(key=="--trace-certificate-sha256")a.trace_hash=value;
        else throw std::runtime_error("unknown operator option: "+key);
    }
    for(const auto& p:{a.input,a.failed_input,a.output,a.prefix})
        require(!p.empty(),"required path missing");
    for(const auto& h:{a.input_hash,a.failed_hash,a.source_hash,a.overlay_hash,
                      a.arithmetic_hash,a.permutation_hash,a.native_wrapper_hash,
                      a.backend_hash,a.trace_hash})
        require(h.size()==64,"required SHA256 missing");
    fresh(a.output);
    const auto parent=std::filesystem::path(a.prefix).parent_path();
    require(std::filesystem::is_directory(parent),"artifact directory missing");
    const auto prefix=std::filesystem::path(a.prefix).filename().string();
    for(const auto& e:std::filesystem::directory_iterator(parent))
        require(e.path().filename().string().rfind(prefix+"-",0)!=0,
                "artifact prefix already used");
    return a;
}
void load_fixed_input(const Options& a,const Givaro::ModularBalanced<float>& f,float* matrix) {
    constexpr size_t source_dim=17802,rows=8901;
    std::ifstream in(a.input,std::ios::binary);
    require(bool(in),"cannot open original sparse matrix");
    Digest digest;
    std::vector<unsigned char> buffer(10*65536);
    while(in) {
        in.read(reinterpret_cast<char*>(buffer.data()),buffer.size());
        const size_t got=in.gcount();
        require(got%10==0,"original sparse input has a truncated record");
        digest.update(buffer.data(),got);
        for(size_t k=0;k<got;k+=10) {
            const auto i=read32(buffer.data()+k),j=read32(buffer.data()+k+4);
            const auto value=read16(buffer.data()+k+8);
            require(i<source_dim&&j<source_dim&&value<251,"invalid sparse record");
            if(i<rows) {
                float entry;
                f.init(entry,value);
                f.addin(matrix[size_t(i)*source_dim+j],entry);
            }
        }
    }
    require(in.eof()&&!in.bad(),"original sparse input read failed");
    require(digest.finish()==a.input_hash,"original sparse SHA256 mismatch");
    std::ifstream saved(a.failed_input,std::ios::binary);
    require(bool(saved),"cannot open frozen failed input");
    Digest saved_digest,active_digest;
    std::vector<float> row(rows);
    for(size_t i=0;i<rows;++i) {
        require(bool(saved.read(reinterpret_cast<char*>(row.data()),rows*sizeof(float))),
                "short frozen failed input");
        saved_digest.update(row.data(),rows*sizeof(float));
        active_digest.update(matrix+i*source_dim,rows*sizeof(float));
        require(std::memcmp(row.data(),matrix+i*source_dim,rows*sizeof(float))==0,
                "active input differs bytewise from frozen failed input");
    }
    require(saved.peek()==std::char_traits<char>::eof()&&!saved.bad(),
            "frozen failed input trailing bytes or read error");
    require(saved_digest.finish()==a.failed_hash,"frozen failed input SHA256 mismatch");
    require(active_digest.finish()==a.failed_hash,"active input SHA256 mismatch");
}
} // namespace NonicOperatorTrace

int main(int argc,char** argv) {
    try {
        namespace Trace=NonicOperatorTrace;
        Trace::Context state;
        state.options=Trace::parse_operator(argc,argv);
        state.started=Clock::now();
        state.matrix_bytes=uint64_t(8901)*17802*sizeof(float);
        Givaro::ModularBalanced<float> field(251);
        auto deleter=[](float* p){FFLAS::fflas_delete(p);};
        std::unique_ptr<float,decltype(deleter)> matrix(
            FFLAS::fflas_new(field,size_t(8901)*17802),deleter);
        std::fill_n(matrix.get(),size_t(8901)*17802,field.zero);
        Trace::load_fixed_input(state.options,field,matrix.get());
        state.root=matrix.get();Trace::context=&state;
        std::vector<size_t> p(8901),q(8901);
        try {
            const size_t rank=FFPACK::_PLUQ_nonic_operator(field,FFLAS::FflasNonUnit,
                8901,8901,matrix.get(),17802,p.data(),q.data(),__FFLASFFPACK_PLUQ_THRESHOLD);
            Trace::require(NonicOperator::events.size()==30,
                           "incomplete root operator coverage");
            std::ostringstream out;
            out<<"{\"status\":\"fixed_probe_operator_trace_completed_no_failure\""
               <<",\"diagnostic_scope\":\"fixed_probe_observation_only\""
               <<",\"reported_rank_not_certified\":"<<rank;
            Trace::common_json(out);out<<"}\n";
            write_result(state.options.output,out.str());
        } catch(const NonicOperator::OperatorFailure&) {
            std::cerr<<"operator diagnostic stopped at first exact failure\n";
        } catch(const Trace::LocatedFailure&) {
            std::cerr<<"factor diagnostic stopped at first exact failure\n";
        }
        Trace::context=nullptr;
        return 0;
    } catch(const std::exception& e) {
        std::cerr<<"nonic-pluq-operator-engine: "<<e.what()<<'\n';
        return 2;
    }
}
