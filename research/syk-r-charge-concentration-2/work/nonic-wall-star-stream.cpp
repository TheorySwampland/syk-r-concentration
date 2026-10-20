// Sparse physical coordinate-star block, with exact exterior-algebra signs.
// Build: c++ -O3 -std=c++17 nonic-wall-star-stream.cpp -o /tmp/nonic-wall-star-stream
// Input basis: headerless little-endian uint32 masks of degree 11 in 31 coordinates.
// Input coefficient: headerless packed <IH> (uint32 mask, uint16 canonical value).
// Output matrix: headerless packed <IIH> (uint32 row, uint32 column, uint16 value).
// Output basis order is the stable partition of the input basis by the coordinate.

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <unistd.h>

namespace {
constexpr uint32_t all = UINT32_C(0x7fffffff);

uint32_t read32(const unsigned char* p) {
    return uint32_t(p[0]) | (uint32_t(p[1]) << 8)
        | (uint32_t(p[2]) << 16) | (uint32_t(p[3]) << 24);
}
uint16_t read16(const unsigned char* p) {
    return uint16_t(p[0]) | (uint16_t(p[1]) << 8);
}
void put32(unsigned char* p, uint32_t value) {
    for (unsigned j = 0; j < 4; ++j) p[j] = (value >> (8 * j)) & 255;
}
void put16(unsigned char* p, uint16_t value) {
    p[0] = value & 255;
    p[1] = value >> 8;
}
unsigned number(const std::string& s) {
    if (s.empty() || s[0] == '-') throw std::runtime_error("expected unsigned number");
    size_t end = 0;
    unsigned long value = std::stoul(s, &end);
    if (end != s.size() || value > UINT32_MAX)
        throw std::runtime_error("invalid unsigned number: " + s);
    return static_cast<unsigned>(value);
}
bool prime(unsigned p) {
    if (p < 3 || p > UINT16_MAX || !(p & 1)) return false;
    for (unsigned d = 3; d * d <= p; d += 2)
        if (p % d == 0) return false;
    return true;
}

struct Argument {
    std::string basis, row_basis, column_basis, coefficient, rows, columns, output;
    unsigned prime = 251, coordinate = 0;
};
Argument parse(int argc, char** argv) {
    Argument a;
    for (int i = 1; i < argc; ++i) {
        const std::string key = argv[i];
        if (key == "--help") {
            std::cout
                << "--basis BASIS_U32LE --coeff COEFF_U32_U16LE\n"
                << "--rows ROW_BASIS_U32LE --columns COLUMN_BASIS_U32LE\n"
                << "--output TRIPLET_U32_U32_U16LE [--prime 251] [--coordinate 0]\n"
                << "Alternatively replace --basis/--rows/--columns with\n"
                << "--row-basis EXISTING_ROW_U32LE --column-basis EXISTING_COLUMN_U32LE.\n"
                << "Existing output files are not overwritten. Summary JSON goes to stdout.\n";
            std::exit(0);
        }
        if (i + 1 == argc) throw std::runtime_error("missing value for " + key);
        const std::string value = argv[++i];
        if (key == "--basis") a.basis = value;
        else if (key == "--row-basis") a.row_basis = value;
        else if (key == "--column-basis") a.column_basis = value;
        else if (key == "--coeff") a.coefficient = value;
        else if (key == "--rows") a.rows = value;
        else if (key == "--columns") a.columns = value;
        else if (key == "--output") a.output = value;
        else if (key == "--prime") a.prime = number(value);
        else if (key == "--coordinate") a.coordinate = number(value);
        else throw std::runtime_error("unknown argument: " + key);
    }
    const bool combined = !a.basis.empty() && !a.rows.empty() && !a.columns.empty()
        && a.row_basis.empty() && a.column_basis.empty();
    const bool split = a.basis.empty() && a.rows.empty() && a.columns.empty()
        && !a.row_basis.empty() && !a.column_basis.empty();
    if ((!combined && !split) || a.coefficient.empty() || a.output.empty())
        throw std::runtime_error("use one complete basis mode, plus coeff and output");
    if (!prime(a.prime)) throw std::runtime_error("prime must be odd and fit uint16");
    if (a.coordinate >= 31) throw std::runtime_error("coordinate must be in [0,30]");
    std::unordered_set<std::string> paths;
    for (const auto& p : {a.basis, a.row_basis, a.column_basis, a.coefficient,
                          a.rows, a.columns, a.output}) {
        if (p.empty()) continue;
        const auto normalized = std::filesystem::weakly_canonical(p).string();
        if (!paths.insert(normalized).second)
            throw std::runtime_error("input and output paths must be distinct");
    }
    for (const auto& p : {a.rows, a.columns, a.output})
        if (!p.empty() && std::filesystem::exists(p))
            throw std::runtime_error("refusing to overwrite output: " + p);
    return a;
}

template<size_t Size, class Function>
void records(const std::string& path, Function fn) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("cannot open input: " + path);
    std::vector<unsigned char> buffer(Size * 65536);
    while (in) {
        in.read(reinterpret_cast<char*>(buffer.data()), buffer.size());
        const auto count = static_cast<size_t>(in.gcount());
        if (count % Size) throw std::runtime_error("partial input record: " + path);
        for (size_t offset = 0; offset < count; offset += Size) fn(buffer.data() + offset);
    }
    if (!in.eof()) throw std::runtime_error("failed reading input: " + path);
}

// Bit i contains parity of the number of set bits strictly below i in mask.
uint32_t lower_parity_mask(uint32_t mask) {
    mask ^= mask << 1;
    mask ^= mask << 2;
    mask ^= mask << 4;
    mask ^= mask << 8;
    mask ^= mask << 16;
    return (mask << 1) & all;
}
unsigned wedge_parity(uint32_t left, uint32_t right) {
    return __builtin_parity(left & lower_parity_mask(right));
}

struct Coefficient { uint32_t mask, lower_parity; uint16_t value; };

class Output {
    std::string final_, temporary_;
    std::ofstream out_;
    std::vector<unsigned char> buffer_;
    bool published_ = false;
public:
    explicit Output(const std::string& path)
        : final_(path), temporary_(path + ".partial." + std::to_string(getpid())),
          out_(temporary_, std::ios::binary | std::ios::trunc) {
        if (!out_) throw std::runtime_error("cannot create output: " + temporary_);
        buffer_.reserve(655360);
    }
    ~Output() {
        if (!published_) {
            out_.close();
            std::remove(temporary_.c_str());
        }
    }
    void flush() {
        if (!buffer_.empty()) {
            out_.write(reinterpret_cast<const char*>(buffer_.data()), buffer_.size());
            if (!out_) throw std::runtime_error("output write failed: " + temporary_);
            buffer_.clear();
        }
    }
    void bytes(const unsigned char* p, size_t count) {
        buffer_.insert(buffer_.end(), p, p + count);
        if (buffer_.size() >= 655360) flush();
    }
    void publish() {
        flush();
        out_.close();
        if (!out_) throw std::runtime_error("output close failed: " + temporary_);
        if (std::rename(temporary_.c_str(), final_.c_str()))
            throw std::runtime_error("cannot publish output: " + final_);
        published_ = true;
    }
};

int run(const Argument& a) {
    const auto start = std::chrono::steady_clock::now();
    const uint32_t coordinate = UINT32_C(1) << a.coordinate;
    std::vector<uint32_t> rows, columns;
    std::unordered_set<uint32_t> seen_basis;
    auto add_basis = [&](const unsigned char* record, int expected) {
        const uint32_t mask = read32(record);
        if ((mask & ~all) || __builtin_popcount(mask) != 11)
            throw std::runtime_error("basis mask is not a degree-11 subset of [0,30]");
        if (!seen_basis.insert(mask).second) throw std::runtime_error("duplicate basis mask");
        if (expected >= 0 && bool(mask & coordinate) != bool(expected))
            throw std::runtime_error("mask belongs to the wrong coordinate partition");
        ((mask & coordinate) ? rows : columns).push_back(mask);
    };
    if (!a.basis.empty())
        records<4>(a.basis, [&](const unsigned char* p) { add_basis(p, -1); });
    else {
        records<4>(a.row_basis, [&](const unsigned char* p) { add_basis(p, 1); });
        records<4>(a.column_basis, [&](const unsigned char* p) { add_basis(p, 0); });
    }
    if (rows.empty() || columns.empty()) throw std::runtime_error("empty star partition");
    if (rows.size() > UINT32_MAX || columns.size() > UINT32_MAX)
        throw std::runtime_error("basis dimension exceeds uint32");
    std::unordered_map<uint32_t, uint32_t> row_index;
    row_index.reserve(rows.size() * 2);
    for (size_t i = 0; i < rows.size(); ++i) row_index.emplace(rows[i], uint32_t(i));
    std::vector<Coefficient> coefficient;
    std::unordered_set<uint32_t> seen_coefficient;
    uint64_t coefficient_count = 0, coordinate_term_count = 0, zero_count = 0;
    records<6>(a.coefficient, [&](const unsigned char* record) {
        const uint32_t mask = read32(record);
        const uint16_t value = read16(record + 4);
        if ((mask & ~all) || __builtin_popcount(mask) != 9)
            throw std::runtime_error("coefficient mask is not a degree-9 subset of [0,30]");
        if (!seen_coefficient.insert(mask).second)
            throw std::runtime_error("duplicate coefficient mask");
        if (value >= a.prime) throw std::runtime_error("coefficient is not canonical");
        ++coefficient_count;
        if (mask & coordinate) { ++coordinate_term_count; return; }
        if (!value) { ++zero_count; return; }
        coefficient.push_back({mask, lower_parity_mask(mask), value});
    });
    if (!coefficient_count) throw std::runtime_error("empty coefficient input");

    Output matrix(a.output);
    std::unique_ptr<Output> row_output, column_output;
    if (!a.basis.empty()) {
        row_output = std::make_unique<Output>(a.rows);
        column_output = std::make_unique<Output>(a.columns);
    }
    uint64_t nonzero = 0;
    std::array<unsigned char, 10> record{};
    for (size_t j = 0; j < columns.size(); ++j) {
        const uint32_t u = columns[j];
        // top(w wedge c wedge u): first merge w,c; then merge their union with u.
        const unsigned tail_sign = wedge_parity(all ^ u, u);
        for (const auto& c : coefficient) {
            if (u & c.mask) continue;
            const uint32_t w = all ^ u ^ c.mask;
            const auto found = row_index.find(w);
            if (found == row_index.end())
                throw std::runtime_error("basis/coefficient closure failed at source mask "
                                         + std::to_string(u) + ", coefficient mask "
                                         + std::to_string(c.mask));
            const unsigned sign = __builtin_parity(w & c.lower_parity) ^ tail_sign;
            const uint16_t value = sign ? a.prime - c.value : c.value;
            put32(record.data(), found->second);
            put32(record.data() + 4, uint32_t(j));
            put16(record.data() + 8, value);
            matrix.bytes(record.data(), record.size());
            ++nonzero;
        }
    }
    if (row_output) {
        for (uint32_t mask : rows) {
            put32(record.data(), mask);
            row_output->bytes(record.data(), 4);
        }
        for (uint32_t mask : columns) {
            put32(record.data(), mask);
            column_output->bytes(record.data(), 4);
        }
    }
    // Input uniqueness implies output uniqueness: c = all xor u xor w.
    matrix.publish();
    if (row_output) {
        row_output->publish();
        column_output->publish();
    }
    const double seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - start).count();
    std::cout << "{\"status\":\"exact physical cross-block generated\","
              << "\"ambient_dimension\":31,\"basis_degree\":11,\"coefficient_degree\":9,"
              << "\"prime\":" << a.prime << ",\"coordinate\":" << a.coordinate
              << ",\"rows\":" << rows.size() << ",\"columns\":" << columns.size()
              << ",\"coefficient_records\":" << coefficient_count
              << ",\"coefficient_coordinate_present\":" << coordinate_term_count
              << ",\"coefficient_zero_without_coordinate\":" << zero_count
              << ",\"coefficient_used\":" << coefficient.size()
              << ",\"nonzero_records\":" << nonzero
              << ",\"matrix_bytes\":" << nonzero * 10
              << ",\"seconds\":" << seconds
              << ",\"pairing\":\"top(row wedge coefficient wedge column)\","
              << "\"basis_order\":\"input order within each coordinate partition\","
              << "\"record_format\":\"little-endian packed <IIH>\"}\n";
    return 0;
}
} // namespace

int main(int argc, char** argv) {
    try { return run(parse(argc, argv)); }
    catch (const std::exception& error) {
        std::cerr << "nonic-wall-star-stream: " << error.what() << '\n';
        return 1;
    }
}
