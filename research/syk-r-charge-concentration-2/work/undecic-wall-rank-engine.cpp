// Exact in-place FFPACK rank and ordered pivot-minor certificate.
// Build/run with undecic-wall-rank-engine.py; no matrix copy is retained.
// Copied from nonic-wall-rank-engine.cpp, SHA256:
// a636de0de438e201b12bc4be7905e4affa1d5ebdad2d58d409ddc7a1e86f1d07
// This configuration admits only prime 251 with balanced float32 storage.
// The wrapper enforces the 8-GiB sampled RSS and 300-second stage budgets.
// Input triplet-u32-u32-u16 is a headerless stream of little-endian <IIH>.
// Duplicate triplets are added in the field. Dense-u16 is row-major little-endian.
// Text-triplet uses zero-based row, column, signed integer value.

#include <fflas-ffpack/fflas-ffpack.h>
#include <givaro/modular-balanced.h>
#include <CommonCrypto/CommonDigest.h>
#include <sys/resource.h>
#include <unistd.h>

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <memory>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr uint64_t matrix_hard_limit = uint64_t(3) << 30;
constexpr uint64_t process_peak_hard_limit = uint64_t(8) << 30;
using Clock = std::chrono::steady_clock;

std::string quoted(const std::string& value) {
    std::ostringstream out;
    out << '"';
    for (unsigned char c : value) {
        if (c == '"' || c == '\\') out << '\\' << c;
        else if (c == '\n') out << "\\n";
        else if (c == '\r') out << "\\r";
        else if (c == '\t') out << "\\t";
        else if (c < 32)
            out << "\\u" << std::hex << std::setw(4) << std::setfill('0') << int(c)
                << std::dec;
        else out << c;
    }
    return out.str() + '"';
}

uint64_t number(const std::string& value) {
    if (value.empty() || value[0] == '-') throw std::runtime_error("expected unsigned integer");
    size_t end = 0;
    uint64_t result = std::stoull(value, &end);
    if (end != value.size()) throw std::runtime_error("invalid unsigned integer: " + value);
    return result;
}

void write_result(const std::string& path, const std::string& contents) {
    std::string temporary = path + ".partial." + std::to_string(getpid());
    {
        std::ofstream stream(temporary, std::ios::binary | std::ios::trunc);
        if (!stream || !(stream << contents))
            throw std::runtime_error("cannot write output: " + temporary);
    }
    if (std::rename(temporary.c_str(), path.c_str()))
        throw std::runtime_error("cannot publish output: " + path);
}

struct Argument {
    size_t rows = 0, cols = 0;
    unsigned prime = 0;
    uint64_t max_matrix_bytes = matrix_hard_limit;
    std::string input, output, format = "triplet-u32-u32-u16";
    std::string factor_output, kernel_output, expected_factor_digest;
    size_t factor_rank = std::numeric_limits<size_t>::max();
    std::map<std::string, std::string> metadata;
    bool plan_only = false, solve_factor = false;
};

Argument parse(int argc, char** argv) {
    Argument a;
    bool have_rows = false, have_cols = false;
    const std::map<std::string, std::string> metadata_flag = {
        {"--seed", "coefficient_seed"},
        {"--source-sha256", "constructor_sha256"},
        {"--coefficient-sha256", "coefficient_sha256"},
        {"--row-basis-sha256", "row_basis_sha256"},
        {"--column-basis-sha256", "column_basis_sha256"},
        {"--engine-sha256", "engine_source_sha256"},
        {"--wrapper-sha256", "wrapper_sha256"},
        {"--origin-engine-sha256", "origin_engine_source_sha256"},
        {"--origin-wrapper-sha256", "origin_wrapper_sha256"},
        {"--factor-certificate-sha256", "factor_certificate_sha256"},
    };
    for (int i = 1; i < argc; ++i) {
        std::string key = argv[i];
        if (key == "--plan-only") { a.plan_only = true; continue; }
        if (key == "--solve-factor") { a.solve_factor = true; continue; }
        if (key == "--help") {
            std::cout
                << "Required: --rows M --cols N --prime 251 --input PATH --output JSON\n"
                << "Optional: --format triplet-u32-u32-u16|dense-u16|text-triplet\n"
                << "          --max-matrix-bytes BYTES (at most 3221225472) --plan-only\n"
                << "          --factor-output RAW (retain the in-place PLUQ array)\n"
                << "Solve:    --solve-factor --input RAW --factor-rank R --factor-sha256 H\n"
                << "          --kernel-output RAW (writes X=U11^-1 U12; use the Python wrapper)\n"
                << "Metadata: --seed S --source-sha256 H --coefficient-sha256 H\n"
                << "          --row-basis-sha256 H --column-basis-sha256 H --engine-sha256 H\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        std::string value = argv[++i];
        if (key == "--rows") { a.rows = number(value); have_rows = true; }
        else if (key == "--cols") { a.cols = number(value); have_cols = true; }
        else if (key == "--prime") {
            uint64_t prime = number(value);
            if (prime != 251)
                throw std::runtime_error("the undecic engine supports only prime 251");
            a.prime = static_cast<unsigned>(prime);
        }
        else if (key == "--input") a.input = value;
        else if (key == "--output") a.output = value;
        else if (key == "--format") a.format = value;
        else if (key == "--factor-output") a.factor_output = value;
        else if (key == "--kernel-output") a.kernel_output = value;
        else if (key == "--factor-sha256") a.expected_factor_digest = value;
        else if (key == "--factor-rank") a.factor_rank = number(value);
        else if (key == "--max-matrix-bytes") a.max_matrix_bytes = number(value);
        else if (metadata_flag.count(key)) a.metadata[metadata_flag.at(key)] = value;
        else throw std::runtime_error("unknown option: " + key);
    }
    if (!have_rows || !have_cols || a.output.empty() || (!a.plan_only && a.input.empty()))
        throw std::runtime_error("rows, cols, input, and output are required");
    if (a.prime != 251)
        throw std::runtime_error("the undecic engine requires prime 251 (float32)");
    if (a.rows > UINT32_MAX || a.cols > UINT32_MAX)
        throw std::runtime_error("dimensions exceed triplet index range");
    if (!a.max_matrix_bytes || a.max_matrix_bytes > matrix_hard_limit)
        throw std::runtime_error("matrix cap must be positive and at most 3 GiB");
    if (a.format != "triplet-u32-u32-u16" && a.format != "dense-u16"
        && a.format != "text-triplet")
        throw std::runtime_error("unknown input format");
    if (a.solve_factor && (a.kernel_output.empty() || a.expected_factor_digest.size() != 64
        || a.factor_rank > std::min(a.rows, a.cols) || !a.factor_output.empty()))
        throw std::runtime_error("factor solve needs kernel output, rank, and SHA256; no factor overwrite");
    if (!a.solve_factor && (!a.kernel_output.empty() || !a.expected_factor_digest.empty()))
        throw std::runtime_error("kernel output and factor hash require solve mode");
    if (a.input == a.factor_output || a.output == a.factor_output
        || a.input == a.kernel_output || a.output == a.kernel_output)
        throw std::runtime_error("input, certificate, factor, and kernel output must be distinct");
    return a;
}

class Digest {
    CC_SHA256_CTX state;
public:
    Digest() { CC_SHA256_Init(&state); }
    void update(const void* data, size_t count) {
        const auto* cursor = static_cast<const unsigned char*>(data);
        while (count) {
            size_t piece = std::min(count, size_t(UINT32_MAX));
            CC_SHA256_Update(&state, cursor, static_cast<CC_LONG>(piece));
            cursor += piece;
            count -= piece;
        }
    }
    std::string finish() {
        unsigned char result[CC_SHA256_DIGEST_LENGTH];
        CC_SHA256_Final(result, &state);
        std::ostringstream out;
        for (unsigned char c : result)
            out << std::hex << std::setw(2) << std::setfill('0') << unsigned(c);
        return out.str();
    }
};

uint16_t read16(const unsigned char* b) { return uint16_t(b[0]) | (uint16_t(b[1]) << 8); }
uint32_t read32(const unsigned char* b) {
    return uint32_t(b[0]) | (uint32_t(b[1]) << 8)
        | (uint32_t(b[2]) << 16) | (uint32_t(b[3]) << 24);
}

struct InputInfo { uint64_t records = 0, nonzero = 0; std::string sha256; };

template<class Element>
std::string write_array(const std::string& path, const Element* A,
                        size_t rows, size_t cols, size_t stride) {
    static_assert(std::numeric_limits<Element>::is_iec559, "IEEE754 storage required");
    const uint16_t endian = 1;
    if (*reinterpret_cast<const unsigned char*>(&endian) != 1)
        throw std::runtime_error("raw factor storage requires a little-endian machine");
    const std::string temporary = path + ".partial." + std::to_string(getpid());
    Digest digest;
    try {
        std::ofstream out(temporary, std::ios::binary | std::ios::trunc);
        if (!out) throw std::runtime_error("cannot open raw output: " + temporary);
        for (size_t row = 0; row < rows; ++row) {
            const Element* start = A + row * stride;
            size_t count = cols * sizeof(Element);
            out.write(reinterpret_cast<const char*>(start), count);
            if (!out) throw std::runtime_error("raw output write failed");
            digest.update(start, count);
        }
        out.close();
        if (!out) throw std::runtime_error("raw output close failed");
        // link publishes a new file atomically and fails if path already exists.
        // Large retained artifacts are never overwritten by this configuration.
        if (::link(temporary.c_str(), path.c_str()))
            throw std::runtime_error("cannot publish new raw output: " + path);
        if (::unlink(temporary.c_str()))
            throw std::runtime_error("cannot remove published temporary link: " + temporary);
    } catch (...) {
        std::remove(temporary.c_str());
        throw;
    }
    return digest.finish();
}

template<class Element>
std::string read_factor(const Argument& a, Element* A) {
    std::ifstream in(a.input, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open factor input");
    Digest digest;
    size_t remaining = a.rows * a.cols * sizeof(Element);
    auto* next = reinterpret_cast<unsigned char*>(A);
    while (remaining) {
        size_t count = std::min(remaining, size_t(8) << 20);
        in.read(reinterpret_cast<char*>(next), count);
        if (static_cast<size_t>(in.gcount()) != count)
            throw std::runtime_error("factor array has wrong byte length");
        digest.update(next, count);
        next += count;
        remaining -= count;
    }
    if (in.peek() != std::char_traits<char>::eof())
        throw std::runtime_error("factor array has trailing bytes");
    std::string actual = digest.finish();
    if (actual != a.expected_factor_digest)
        throw std::runtime_error("factor SHA256 mismatch");
    return actual;
}

void metadata_json(std::ostream& out, const Argument& a) {
    out << '{';
    bool first = true;
    for (const auto& [key, value] : a.metadata) {
        if (!first) out << ',';
        first = false;
        out << quoted(key) << ':' << quoted(value);
    }
    out << '}';
}

template<class Field>
InputInfo read_matrix(const Argument& a, const Field& F, typename Field::Element* A) {
    std::ifstream in(a.input, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open input: " + a.input);
    Digest digest;
    InputInfo info;
    if (a.format == "text-triplet") {
        std::string line;
        while (std::getline(in, line)) {
            digest.update(line.data(), line.size());
            if (!in.eof()) digest.update("\n", 1);
            if (line.empty() || line[0] == '#') continue;
            std::istringstream record(line);
            uint64_t row, col;
            int64_t value;
            std::string extra;
            if (!(record >> row >> col >> value) || (record >> extra))
                throw std::runtime_error("malformed text triplet");
            if (row >= a.rows || col >= a.cols)
                throw std::runtime_error("triplet index out of range");
            typename Field::Element entry;
            F.init(entry, value);
            F.addin(A[row * a.cols + col], entry);
            ++info.records;
        }
    } else {
        const size_t record_size = a.format == "dense-u16" ? 2 : 10;
        std::vector<unsigned char> buffer(record_size * 65536);
        size_t dense_index = 0;
        while (in) {
            in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
            size_t count = static_cast<size_t>(in.gcount());
            digest.update(buffer.data(), count);
            if (count % record_size)
                throw std::runtime_error("input ends with a partial binary record");
            for (size_t offset = 0; offset < count; offset += record_size) {
                const unsigned char* record = buffer.data() + offset;
                unsigned value = read16(record + record_size - 2);
                if (value >= a.prime)
                    throw std::runtime_error("binary value is not a canonical field residue");
                typename Field::Element entry;
                F.init(entry, uint32_t(value));
                if (record_size == 2) {
                    if (dense_index >= a.rows * a.cols)
                        throw std::runtime_error("too many dense entries");
                    A[dense_index++] = entry;
                } else {
                    size_t row = read32(record), col = read32(record + 4);
                    if (row >= a.rows || col >= a.cols)
                        throw std::runtime_error("triplet index out of range");
                    F.addin(A[row * a.cols + col], entry);
                }
                ++info.records;
            }
        }
        if (record_size == 2 && dense_index != a.rows * a.cols)
            throw std::runtime_error("too few dense entries");
    }
    if (in.bad()) throw std::runtime_error("input read failed");
    info.sha256 = digest.finish();
    for (size_t i = 0; i < a.rows * a.cols; ++i)
        if (!F.isZero(A[i])) ++info.nonzero;
    return info;
}

template<class Range>
void array_json(std::ostream& out, const Range& values,
                size_t limit = std::numeric_limits<size_t>::max()) {
    out << '[';
    bool first = true;
    size_t count = 0;
    for (auto value : values) {
        if (count++ == limit) break;
        if (!first) out << ',';
        first = false;
        out << value;
    }
    out << ']';
}

template<class Field>
void solve_factor(const Argument& a, const Field& F, typename Field::Element* A,
                  const Clock::time_point& start, uint64_t matrix_bytes) {
    using Element = typename Field::Element;
    const size_t rank = a.factor_rank, free = a.cols - rank;
    std::string factor_digest = read_factor(a, A);
    auto loaded = Clock::now();
    for (size_t i = 0; i < rank; ++i)
        if (F.isZero(A[i * a.cols + i]))
            throw std::runtime_error("factor has a zero pivot");
    // U11 and U12 are disjoint strided submatrices of the same array.
    // The full factor buffer is reloaded privately; its on-disk file is unchanged.
    if (rank && free)
        FFLAS::ftrsm(F, FFLAS::FflasLeft, FFLAS::FflasUpper,
                    FFLAS::FflasNoTrans, FFLAS::FflasNonUnit,
                    rank, free, F.one, A, a.cols, A + rank, a.cols);
    auto solved = Clock::now();
    std::string kernel_digest = write_array(a.kernel_output, A + rank,
                                            rank, free, a.cols);
    auto written = Clock::now();
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    std::ostringstream out;
    out << std::setprecision(10)
        << "{\"status\":\"exact_pivot_solve\",\"method\":\"FFLAS_ftrsm_in_place\""
        << ",\"rows\":" << a.rows << ",\"cols\":" << a.cols << ",\"prime\":" << a.prime
        << ",\"rank\":" << rank << ",\"kernel_dimension\":" << free
        << ",\"matrix_bytes\":" << matrix_bytes << ",\"matrix_byte_cap\":" << a.max_matrix_bytes
        << ",\"factor_input\":" << quoted(a.input) << ",\"factor_sha256\":" << quoted(factor_digest)
        << ",\"kernel_coefficient\":{\"path\":" << quoted(a.kernel_output)
        << ",\"rows\":" << rank << ",\"cols\":" << free
        << ",\"byte_count\":" << rank * free * sizeof(Element)
        << ",\"format\":" << quoted(sizeof(Element) == 4 ? "float32-le-row-major" : "float64-le-row-major")
        << ",\"sha256\":" << quoted(kernel_digest)
        << ",\"meaning\":\"X=U11^-1 U12; kernel basis in factor column order is [-X;I]\"}"
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"solve_seconds\":" << std::chrono::duration<double>(solved - loaded).count()
        << ",\"write_seconds\":" << std::chrono::duration<double>(written - solved).count()
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss << ",\"metadata\":";
    metadata_json(out, a);
    out << "}\n";
    write_result(a.output, out.str());
    std::cerr << "exact pivot solve " << rank << 'x' << free << ", "
              << std::chrono::duration<double>(solved - loaded).count() << " s\n";
}

template<class Field>
uint64_t residue(const Argument& a, const Field& F, const typename Field::Element& x) {
    int64_t value;
    F.convert(value, x);
    return uint64_t((value % a.prime + a.prime) % a.prime);
}

template<class Field>
void run(const Argument& a) {
    using Element = typename Field::Element;
    if (a.cols && a.rows > std::numeric_limits<size_t>::max() / a.cols / sizeof(Element))
        throw std::runtime_error("matrix size overflow");
    size_t cells = a.rows * a.cols;
    uint64_t bytes = cells * sizeof(Element);
    if (bytes > a.max_matrix_bytes)
        throw std::runtime_error("matrix entry array exceeds the configured byte cap");
    Field F(a.prime);
    std::ostringstream out;
    if (a.plan_only) {
        out << "{\"status\":\"allocation_plan_only\",\"rows\":" << a.rows
            << ",\"cols\":" << a.cols << ",\"prime\":" << a.prime
            << ",\"entry_bytes\":" << sizeof(Element) << ",\"matrix_bytes\":" << bytes
            << ",\"matrix_byte_cap\":" << a.max_matrix_bytes
            << ",\"workspace_not_included\":true}\n";
        write_result(a.output, out.str());
        return;
    }
    auto start = Clock::now();
    auto deleter = [](Element* data) { FFLAS::fflas_delete(data); };
    std::unique_ptr<Element, decltype(deleter)> data(
        FFLAS::fflas_new(F, std::max(size_t(1), cells)), deleter);
    Element* A = data.get();
    if (a.solve_factor) {
        solve_factor(a, F, A, start, bytes);
        return;
    }
    std::fill(A, A + cells, F.zero);
    InputInfo input = read_matrix(a, F, A);
    auto loaded = Clock::now();
    std::vector<size_t> P(a.rows), Q(a.cols);
    std::iota(P.begin(), P.end(), 0);
    std::iota(Q.begin(), Q.end(), 0);
    // Exact, deterministic elimination. No random rank estimate is used.
    size_t rank = cells ? FFPACK::PLUQ(
        F, FFLAS::FflasNonUnit, a.rows, a.cols, A, a.cols, P.data(), Q.data()) : 0;
    auto ranked = Clock::now();
    std::vector<size_t> row_order(a.rows), col_order(a.cols);
    FFPACK::LAPACKPerm2MathPerm(row_order.data(), P.data(), a.rows);
    FFPACK::LAPACKPerm2MathPerm(col_order.data(), Q.data(), a.cols);
    std::vector<uint64_t> diagonal(rank);
    Element determinant = F.one;
    for (size_t i = 0; i < rank; ++i) {
        if (F.isZero(A[i * a.cols + i]))
            throw std::runtime_error("zero reported pivot");
        F.mulin(determinant, A[i * a.cols + i]);
        diagonal[i] = residue(a, F, A[i * a.cols + i]);
    }
    std::string factor_digest;
    auto factor_start = Clock::now();
    if (!a.factor_output.empty())
        factor_digest = write_array(a.factor_output, A, a.rows, a.cols, a.cols);
    auto factor_end = Clock::now();
    rusage usage{};
    getrusage(RUSAGE_SELF, &usage);
    out << std::setprecision(10)
        << "{\"status\":\"exact_rank_and_ordered_minor\",\"method\":\"FFPACK_PLUQ_in_place\""
        << ",\"rows\":" << a.rows << ",\"cols\":" << a.cols << ",\"prime\":" << a.prime
        << ",\"rank\":" << rank << ",\"nullity\":" << a.cols - rank
        << ",\"field_storage\":" << quoted(sizeof(Element) == 4 ? "float" : "double")
        << ",\"matrix_bytes\":" << bytes << ",\"matrix_byte_cap\":" << a.max_matrix_bytes
        << ",\"input_format\":" << quoted(a.format) << ",\"input_path\":" << quoted(a.input)
        << ",\"input_sha256\":" << quoted(input.sha256)
        << ",\"input_record_count\":" << input.records << ",\"matrix_nonzero_count\":" << input.nonzero
        << ",\"duplicate_triplet_rule\":\"addition_mod_prime\""
        << ",\"load_seconds\":" << std::chrono::duration<double>(loaded - start).count()
        << ",\"rank_seconds\":" << std::chrono::duration<double>(ranked - loaded).count()
        << ",\"peak_resident_bytes\":" << usage.ru_maxrss << ",\"metadata\":";
    metadata_json(out, a);
    out << ",\"minor\":{\"size\":" << rank
        << ",\"index_base\":0,\"order\":\"factorization_order_not_sorted\""
        << ",\"row_index\":";
    array_json(out, row_order, rank);
    out << ",\"column_index\":";
    array_json(out, col_order, rank);
    out << ",\"determinant_mod_prime\":" << residue(a, F, determinant)
        << ",\"upper_diagonal_mod_prime\":";
    array_json(out, diagonal);
    out << ",\"identity\":\"A[row_index,column_index]=L11*U11; L11 is unit lower triangular\"}";
    if (!a.factor_output.empty()) {
        out << ",\"factorization\":{\"path\":" << quoted(a.factor_output)
            << ",\"sha256\":" << quoted(factor_digest)
            << ",\"format\":" << quoted(sizeof(Element) == 4 ? "float32-le-row-major" : "float64-le-row-major")
            << ",\"rows\":" << a.rows << ",\"cols\":" << a.cols << ",\"byte_count\":" << bytes
            << ",\"diagonal_convention\":\"unit L; stored U diagonal\""
            << ",\"row_order\":";
        array_json(out, row_order);
        out << ",\"column_order\":";
        array_json(out, col_order);
        out << ",\"write_seconds\":" << std::chrono::duration<double>(factor_end - factor_start).count()
            << '}';
    }
    out << "}\n";
    write_result(a.output, out.str());
    std::cerr << "rank " << rank << '/' << std::min(a.rows, a.cols)
              << ", " << std::chrono::duration<double>(ranked - loaded).count()
              << " s, peak RSS " << usage.ru_maxrss << " bytes\n";
}
} // namespace

int main(int argc, char** argv) {
    try {
        Argument a = parse(argc, argv);
        run<Givaro::ModularBalanced<float>>(a);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "undecic-wall-rank-engine: " << error.what() << '\n';
        return 2;
    }
}
