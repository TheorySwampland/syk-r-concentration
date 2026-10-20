// Exact symmetric physical pairing top(row wedge C wedge column).
// Derived from nonic-wall-star-stream.cpp and nonic-wall-D-stream.cpp without
// including or modifying either historical source. The wrapper hashes both.
// Basis records: little-endian <Q>; coefficient: <QH>; output: <IIH>.
// B/D require complete invariant coordinate-star blocks. Pair accepts a
// general explicit block and skips complementary masks outside the row basis.

#include <algorithm>
#include <array>
#include <cerrno>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <fcntl.h>
#include <unistd.h>

namespace {
uint64_t read64(const unsigned char* p) {
    uint64_t value = 0;
    for (unsigned i = 0; i < 8; ++i) value |= uint64_t(p[i]) << (8 * i);
    return value;
}
uint16_t read16(const unsigned char* p) {
    return uint16_t(p[0]) | (uint16_t(p[1]) << 8);
}
void put32(unsigned char* p, uint32_t value) {
    for (unsigned i = 0; i < 4; ++i) p[i] = (value >> (8 * i)) & 255;
}
void put16(unsigned char* p, uint16_t value) {
    p[0] = value & 255;
    p[1] = value >> 8;
}
unsigned number(const std::string& s) {
    if (s.empty() || s[0] == '-') throw std::runtime_error("expected unsigned integer");
    size_t end = 0;
    const auto value = std::stoull(s, &end);
    if (end != s.size() || value > UINT32_MAX)
        throw std::runtime_error("invalid unsigned integer: " + s);
    return static_cast<unsigned>(value);
}

struct Argument {
    std::string mode, row_basis, column_basis, coefficient, output;
    unsigned ambient = 35, source_degree = 12, coefficient_degree = 11;
    unsigned prime = 251, coordinate = 0;
};
Argument parse(int argc, char** argv) {
    Argument a;
    std::unordered_set<std::string> seen;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--mode B|D|pair --row-basis ROW_Q_LE --column-basis COLUMN_Q_LE\n"
                << "--coeff COEFFICIENT_QH_LE --output TRIPLET_IIH_LE\n"
                << "[--ambient 35 --source-degree 12 --coefficient-degree 11]\n"
                << "[--coordinate 0 --prime 251]\n"
                << "Require n=2p+q, positive even p, positive odd q, n<=64.\n"
                << "B rows contain coordinate, columns omit; D bases both omit and\n"
                << "have identical order. B/D require complement closure. Pair is\n"
                << "an arbitrary explicit block and requires no star partition.\n"
                << "Existing output is never overwritten. Summary JSON is stdout.\n";
            std::exit(0);
        }
        if (!seen.insert(key).second) throw std::runtime_error("repeated option: " + key);
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--mode") a.mode = value;
        else if (key == "--row-basis") a.row_basis = value;
        else if (key == "--column-basis") a.column_basis = value;
        else if (key == "--coeff") a.coefficient = value;
        else if (key == "--output") a.output = value;
        else if (key == "--ambient") a.ambient = number(value);
        else if (key == "--source-degree") a.source_degree = number(value);
        else if (key == "--coefficient-degree") a.coefficient_degree = number(value);
        else if (key == "--coordinate") a.coordinate = number(value);
        else if (key == "--prime") a.prime = number(value);
        else throw std::runtime_error("unknown option: " + key);
    }
    if (a.mode != "B" && a.mode != "D" && a.mode != "pair")
        throw std::runtime_error("mode must be B, D, or pair");
    if (a.row_basis.empty() || a.column_basis.empty() || a.coefficient.empty()
        || a.output.empty())
        throw std::runtime_error("row-basis, column-basis, coeff, and output are required");
    if (a.prime != 251) throw std::runtime_error("this constructor requires prime 251");
    if (!a.ambient || a.ambient > 64 || !a.source_degree || a.source_degree % 2
        || !a.coefficient_degree || !(a.coefficient_degree % 2)
        || uint64_t(2) * a.source_degree + a.coefficient_degree != a.ambient)
        throw std::runtime_error("require n=2p+q<=64 with positive even p and odd q");
    if (a.coordinate >= a.ambient) throw std::runtime_error("coordinate exceeds ambient");
    const auto output = std::filesystem::weakly_canonical(a.output);
    const auto coefficient = std::filesystem::weakly_canonical(a.coefficient);
    for (const auto& input : {a.row_basis, a.column_basis, a.coefficient})
        if (std::filesystem::weakly_canonical(input) == output)
            throw std::runtime_error("output path must differ from input paths");
    for (const auto& basis : {a.row_basis, a.column_basis})
        if (std::filesystem::weakly_canonical(basis) == coefficient)
            throw std::runtime_error("basis and coefficient paths must differ");
    if (std::filesystem::exists(std::filesystem::symlink_status(a.output)))
        throw std::runtime_error("refusing to overwrite output: " + a.output);
    return a;
}

template<size_t Size, class Function>
void records(const std::string& path, Function fn) {
    std::ifstream input(path, std::ios::binary);
    if (!input) throw std::runtime_error("cannot open input: " + path);
    std::vector<unsigned char> buffer(Size * 65536);
    while (input) {
        input.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const size_t count = static_cast<size_t>(input.gcount());
        if (count % Size) throw std::runtime_error("partial input record: " + path);
        for (size_t offset = 0; offset < count; offset += Size)
            fn(buffer.data() + offset);
    }
    if (!input.eof()) throw std::runtime_error("failed reading input: " + path);
}

// Bit i holds the parity of the number of set bits strictly below i.
// The <<32 stage is essential for ambient coordinates 32 and above.
uint64_t lower_parity_mask(uint64_t mask) {
    mask ^= mask << 1;
    mask ^= mask << 2;
    mask ^= mask << 4;
    mask ^= mask << 8;
    mask ^= mask << 16;
    mask ^= mask << 32;
    return mask << 1;
}
unsigned wedge_parity(uint64_t left, uint64_t right) {
    return __builtin_parityll(left & lower_parity_mask(right));
}
struct Coefficient {
    uint64_t mask, lower_parity;
    uint16_t value;
};

// Publish via link, not rename: no existing path can be replaced, including a
// path created by a concurrent process after the initial existence check.
class Output {
    std::string final_, temporary_;
    int fd_ = -1;
    std::vector<unsigned char> buffer_;
    bool published_ = false;
public:
    explicit Output(const std::string& path) : final_(path) {
        std::string pattern = path + ".partial.XXXXXX";
        std::vector<char> name(pattern.begin(), pattern.end());
        name.push_back('\0');
        fd_ = mkstemp(name.data());
        if (fd_ < 0) throw std::runtime_error("cannot create temporary output: " + path);
        temporary_ = name.data();
        buffer_.reserve(655360);
    }
    ~Output() {
        if (fd_ >= 0) close(fd_);
        if (!temporary_.empty()) unlink(temporary_.c_str());
    }
    void flush() {
        size_t done = 0;
        while (done < buffer_.size()) {
            const ssize_t wrote = write(fd_, buffer_.data() + done, buffer_.size() - done);
            if (wrote < 0 && errno == EINTR) continue;
            if (wrote <= 0) throw std::runtime_error("output write failed: " + temporary_);
            done += static_cast<size_t>(wrote);
        }
        buffer_.clear();
    }
    void bytes(const unsigned char* p, size_t count) {
        buffer_.insert(buffer_.end(), p, p + count);
        if (buffer_.size() >= 655360) flush();
    }
    void publish() {
        if (published_) throw std::runtime_error("output already published");
        flush();
        if (fsync(fd_)) throw std::runtime_error("output sync failed: " + temporary_);
        const int result = close(fd_);
        fd_ = -1;
        if (result) throw std::runtime_error("output close failed: " + temporary_);
        if (link(temporary_.c_str(), final_.c_str()))
            throw std::runtime_error("cannot publish new output: " + final_ + ": "
                                     + std::strerror(errno));
        published_ = true;
        unlink(temporary_.c_str());
        temporary_.clear();
    }
};

int run(const Argument& a) {
    const auto started = std::chrono::steady_clock::now();
    const uint64_t all = a.ambient == 64 ? UINT64_MAX : (UINT64_C(1) << a.ambient) - 1;
    const uint64_t coordinate = UINT64_C(1) << a.coordinate;
    auto read_basis = [&](const std::string& path, bool row) {
        std::vector<uint64_t> result;
        std::unordered_set<uint64_t> seen;
        records<8>(path, [&](const unsigned char* record) {
            const uint64_t mask = read64(record);
            if ((mask & ~all) || __builtin_popcountll(mask) != int(a.source_degree))
                throw std::runtime_error("basis mask has invalid degree or ambient support");
            if (!seen.insert(mask).second) throw std::runtime_error("duplicate basis mask");
            if (a.mode != "pair") {
                const bool expected = a.mode == "B" && row;
                if (bool(mask & coordinate) != expected)
                    throw std::runtime_error("basis mask belongs to wrong coordinate partition");
            }
            if (result.size() == UINT32_MAX) throw std::runtime_error("basis exceeds uint32");
            result.push_back(mask);
        });
        if (result.empty()) throw std::runtime_error("empty basis");
        return result;
    };
    const auto rows = read_basis(a.row_basis, true);
    const auto columns = read_basis(a.column_basis, false);
    if (a.mode == "D" && rows != columns)
        throw std::runtime_error("D requires identical row and column basis order");
    std::unordered_map<uint64_t, uint32_t> row_index;
    row_index.reserve(rows.size() * 2);
    for (size_t i = 0; i < rows.size(); ++i) row_index.emplace(rows[i], uint32_t(i));

    std::vector<Coefficient> coefficient;
    std::unordered_set<uint64_t> seen_coefficient;
    uint64_t coefficient_count = 0, coordinate_filtered = 0, selected_zero = 0;
    records<10>(a.coefficient, [&](const unsigned char* record) {
        const uint64_t mask = read64(record);
        const uint16_t value = read16(record + 8);
        if ((mask & ~all) || __builtin_popcountll(mask) != int(a.coefficient_degree))
            throw std::runtime_error("coefficient mask has invalid degree or ambient support");
        if (!seen_coefficient.insert(mask).second)
            throw std::runtime_error("duplicate coefficient mask");
        if (value >= a.prime) throw std::runtime_error("coefficient is not canonical");
        ++coefficient_count;
        if ((a.mode == "B" && (mask & coordinate))
            || (a.mode == "D" && !(mask & coordinate))) {
            ++coordinate_filtered;
            return;
        }
        if (!value) { ++selected_zero; return; }
        coefficient.push_back({mask, lower_parity_mask(mask), value});
    });
    if (!coefficient_count) throw std::runtime_error("empty coefficient input");

    Output matrix(a.output);
    std::array<unsigned char, 10> record{};
    std::vector<uint32_t> degree(rows.size(), 0);
    uint64_t nonzero = 0, outside_row_basis = 0;
    for (size_t j = 0; j < columns.size(); ++j) {
        const uint64_t u = columns[j];
        const unsigned tail_sign = wedge_parity(all ^ u, u);
        for (const auto& c : coefficient) {
            if (u & c.mask) continue;
            const uint64_t w = all ^ u ^ c.mask;
            const auto found = row_index.find(w);
            if (found == row_index.end()) {
                if (a.mode == "pair") { ++outside_row_basis; continue; }
                throw std::runtime_error("basis/coefficient closure failed at column mask "
                                         + std::to_string(u) + ", coefficient mask "
                                         + std::to_string(c.mask));
            }
            // top(w wedge c wedge u): merge w,c, then their union with u.
            const unsigned sign = __builtin_parityll(w & c.lower_parity) ^ tail_sign;
            put32(record.data(), found->second);
            put32(record.data() + 4, uint32_t(j));
            put16(record.data() + 8, sign ? a.prime - c.value : c.value);
            matrix.bytes(record.data(), record.size());
            ++degree[found->second];
            ++nonzero;
        }
    }
    // Each (row,column) determines exactly one coefficient mask. Input
    // uniqueness therefore guarantees output uniqueness without accumulation.
    matrix.publish();
    const auto degree_range = std::minmax_element(degree.begin(), degree.end());
    const double seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - started).count();
    std::cout << "{\"status\":\"exact physical pairing generated\",\"mode\":\"" << a.mode
              << "\",\"ambient_dimension\":" << a.ambient
              << ",\"basis_degree\":" << a.source_degree
              << ",\"source_degree\":" << a.source_degree
              << ",\"coefficient_degree\":" << a.coefficient_degree
              << ",\"prime\":" << a.prime << ",\"coordinate\":" << a.coordinate
              << ",\"rows\":" << rows.size() << ",\"columns\":" << columns.size()
              << ",\"coefficient_records\":" << coefficient_count
              << ",\"coefficient_coordinate_filtered\":" << coordinate_filtered
              << ",\"coefficient_selected_zero\":" << selected_zero
              << ",\"coefficient_used\":" << coefficient.size()
              << ",\"outside_row_basis\":" << outside_row_basis
              << ",\"nonzero_records\":" << nonzero
              << ",\"minimum_row_degree\":" << *degree_range.first
              << ",\"maximum_row_degree\":" << *degree_range.second
              << ",\"matrix_bytes\":" << nonzero * 10 << ",\"seconds\":" << seconds
              << ",\"pairing\":\"top(row wedge coefficient wedge column)\""
              << ",\"symmetry\":\"symmetric (source degree even)\""
              << ",\"both_symmetric_entries_emitted\":" << (rows == columns ? "true" : "false")
              << ",\"basis_order\":\"literal input order\""
              << ",\"basis_record_format\":\"little-endian packed <Q>\""
              << ",\"coefficient_record_format\":\"little-endian packed <QH>\""
              << ",\"record_format\":\"little-endian packed <IIH>\"}\n";
    return 0;
}
} // namespace

int main(int argc, char** argv) {
    try { return run(parse(argc, argv)); }
    catch (const std::exception& error) {
        std::cerr << "undecic-wall-stream: " << error.what() << '\n';
        return 1;
    }
}
