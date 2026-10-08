// One fixed rational septic27 candidate and its degree-three incoming test.
// This program never constructs or tests the critical degree-ten pairing.
#include "strong-quintic25-sl2-degree-ten-shake.hpp"
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using u32 = std::uint32_t;
using u64 = std::uint64_t;
namespace fs = std::filesystem;
constexpr u32 prime = 65521;
constexpr u32 bad = UINT32_MAX;
constexpr const char* coefficient_seed =
    "syk-r-charge-concentration/strong-septic27/c7-invariant-v1";
constexpr const char* incoming_seed =
    "syk-r-charge-concentration/strong-septic27/d3-highest-v1";
static_assert(std::endian::native == std::endian::little);

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}
u32 inverse(u32 x) {
    require(x > 0 && x < prime, "Invalid modular inverse");
    u32 result = 1;
    for (u32 exponent = prime - 2; exponent; exponent >>= 1) {
        if (exponent & 1) result = u64(result) * x % prime;
        x = u64(x) * x % prime;
    }
    return result;
}
u32 reflected(u32 mask) {
    u32 result = 0;
    while (mask) {
        const u32 i = static_cast<u32>(std::countr_zero(mask));
        result |= 1u << (26 - i);
        mask &= mask - 1;
    }
    return result;
}
unsigned index_sum(u32 mask) {
    unsigned result = 0;
    while (mask) {
        result += static_cast<unsigned>(std::countr_zero(mask));
        mask &= mask - 1;
    }
    return result;
}
struct Entry { u32 index; u32 value; };
using Operator = std::vector<std::vector<Entry>>;

struct Basis {
    const unsigned degree;
    const unsigned top;
    std::vector<std::vector<u32>> mask;
    std::unordered_map<u32, u32> index;
    std::vector<Operator> up, down;
    explicit Basis(unsigned k) : degree(k), top(k * (27 - k) / 2),
        mask(top + 1), up(top), down(top) {
        enumerate(0, k, 0, 0);
        std::size_t size = 0;
        for (const auto& bank : mask) size += bank.size();
        index.reserve(size);
        for (const auto& bank : mask)
            for (u32 r = 0; r < bank.size(); ++r)
                require(index.emplace(bank[r], r).second, "Duplicate mask");
        for (unsigned j = 0; j < top; ++j) {
            up[j].resize(mask[j + 1].size());
            down[j].resize(mask[j].size());
            for (u32 r = 0; r < mask[j + 1].size(); ++r) {
                const u32 target = mask[j + 1][r];
                for (u32 bits = target; bits; bits &= bits - 1) {
                    const u32 i = static_cast<u32>(std::countr_zero(bits));
                    if (i == 26 || (target & (1u << (i + 1)))) continue;
                    const u32 source = target ^ (1u << i) ^ (1u << (i + 1));
                    up[j][r].push_back({index.at(source), i + 1});
                }
            }
            for (u32 r = 0; r < mask[j].size(); ++r) {
                const u32 target = mask[j][r];
                for (u32 bits = target; bits; bits &= bits - 1) {
                    const u32 i = static_cast<u32>(std::countr_zero(bits));
                    if (i == 0 || (target & (1u << (i - 1)))) continue;
                    const u32 source = target ^ (1u << i) ^ (1u << (i - 1));
                    down[j][r].push_back({index.at(source), 27 - i});
                }
            }
        }
    }
    void enumerate(unsigned next, unsigned left, unsigned sum, u32 chosen) {
        if (!left) {
            if (sum <= 13 * degree) mask[13 * degree - sum].push_back(chosen);
            return;
        }
        if (sum + left * (2 * next + left - 1) / 2 > 13 * degree) return;
        for (unsigned i = next; i + left <= 27; ++i)
            enumerate(i + 1, left - 1, sum + i, chosen | (1u << i));
    }
};

std::vector<u32> gather(const Operator& op, const std::vector<u32>& source) {
    std::vector<u32> result(op.size());
    for (std::size_t r = 0; r < op.size(); ++r) {
        u64 sum = 0;
        for (const auto& term : op[r]) {
            require(term.index < source.size(), "Operator source out of range");
            sum += u64(term.value) * source[term.index];
        }
        result[r] = sum % prime;
    }
    return result;
}
bool zero(const std::vector<u32>& vector) {
    return std::all_of(vector.begin(), vector.end(), [](u32 v) { return v == 0; });
}
std::vector<u32> project(const Basis& basis, unsigned j, std::vector<u32> input) {
    require(j <= basis.top && input.size() == basis.mask[j].size(), "Projection shape");
    const unsigned length = basis.top - j + 1;
    std::vector<u32> coefficient(length, 1);
    std::vector<std::vector<u32>> chain;
    chain.push_back(std::move(input));
    for (unsigned k = 1; k < length; ++k) {
        const u32 denominator = k * (2 * j + k + 1);
        require(denominator < prime, "Projection denominator bound");
        coefficient[k] = u64(prime - coefficient[k - 1]) * inverse(denominator) % prime;
        chain.push_back(gather(basis.up[j + k - 1], chain.back()));
    }
    std::vector<u32> result = chain.back();
    for (auto& value : result) value = u64(value) * coefficient.back() % prime;
    for (unsigned k = length - 1; k > 0; --k) {
        result = gather(basis.down[j + k - 1], result);
        for (std::size_t r = 0; r < result.size(); ++r)
            result[r] = (result[r] + u64(coefficient[k - 1]) * chain[k - 1][r]) % prime;
    }
    if (j < basis.top) require(zero(gather(basis.up[j], result)), "Projected E equation failed");
    return result;
}
std::vector<u32> seed_vector(const std::string& seed, std::size_t length,
                            bool has_index = false, u32 j = 0, u32 a = 0) {
    std::vector<std::uint8_t> input(seed.begin(), seed.end());
    input.push_back(0);
    if (has_index) for (u32 value : {j, a})
        for (unsigned b = 0; b < 4; ++b) input.push_back((value >> (8 * b)) & 255);
    const auto bytes = p10_shake::shake256(input, 2 * length);
    std::vector<u32> result(length);
    for (std::size_t r = 0; r < length; ++r)
        result[r] = (u32(bytes[2 * r]) | (u32(bytes[2 * r + 1]) << 8)) % prime;
    return result;
}
std::ofstream new_file(const fs::path& path, bool binary = false) {
    require(!fs::exists(path), "Artifact already exists");
    std::ofstream out(path, std::ios::out | (binary ? std::ios::binary : std::ios::openmode(0)));
    require(bool(out), "Cannot open artifact");
    out.exceptions(std::ios::badbit | std::ios::failbit);
    return out;
}
void write_vector(const fs::path& path, const std::vector<u32>& vector) {
    auto out = new_file(path, true);
    out.write(reinterpret_cast<const char*>(vector.data()), static_cast<std::streamsize>(4 * vector.size()));
}
u32 determinant(std::vector<u32> matrix, std::size_t n) {
    u32 result = 1;
    for (std::size_t k = 0; k < n; ++k) {
        std::size_t pivot = k;
        while (pivot < n && matrix[pivot * n + k] == 0) ++pivot;
        if (pivot == n) return 0;
        if (pivot != k) {
            for (std::size_t c = k; c < n; ++c)
                std::swap(matrix[pivot * n + c], matrix[k * n + c]);
            result = prime - result;
        }
        const u32 diagonal = matrix[k * n + k];
        result = u64(result) * diagonal % prime;
        const u32 inv = inverse(diagonal);
        for (std::size_t r = k + 1; r < n; ++r) {
            const u32 factor = u64(matrix[r * n + k]) * inv % prime;
            for (std::size_t c = k; c < n; ++c) {
                const u32 subtract = u64(factor) * matrix[k * n + c] % prime;
                auto& entry = matrix[r * n + c];
                entry = entry >= subtract ? entry - subtract : entry + prime - subtract;
            }
        }
    }
    return result;
}
struct Target {
    std::vector<std::vector<u32>> mask = std::vector<std::vector<u32>>(37);
    std::vector<u32> index = std::vector<u32>(1u << 27, bad);
    Target() {
        enumerate(0, 10, 0, 0);
        for (const auto& bank : mask)
            for (u32 r = 0; r < bank.size(); ++r) index[bank[r]] = r;
        require(mask[0].size() == 165821, "Degree-ten central weight count");
    }
    void enumerate(unsigned next, unsigned left, unsigned sum, u32 chosen) {
        if (!left) {
            if (94 <= sum && sum <= 130) mask[130 - sum].push_back(chosen);
            return;
        }
        if (sum + left * (2 * next + left - 1) / 2 > 130) return;
        for (unsigned i = next; i + left <= 27; ++i)
            enumerate(i + 1, left - 1, sum + i, chosen | (1u << i));
    }
};

int main(int argc, char** argv) {
    try {
        require(argc == 3 && std::string(argv[1]) == "--construct-fixed-candidate",
                "Usage: program --construct-fixed-candidate <new-directory>");
        const fs::path directory(argv[2]);
        require(!fs::exists(directory), "Output directory already exists");
        require(fs::create_directories(directory), "Cannot create output directory");
        std::cout << "Constructing one fixed invariant coefficient" << std::endl;
        std::vector<Entry> nonzero;
        std::size_t coefficient_count = 0;
        {
            const Basis basis(7);
            require(basis.top == 70 && basis.mask[0].size() == 19138,
                    "Septic character count differs");
            require(basis.mask[0].size() - basis.mask[1].size() == 35,
                    "Septic invariant dimension differs");
            const auto coefficient = project(basis, 0, seed_vector(coefficient_seed, basis.mask[0].size()));
            require(!zero(coefficient), "Fixed invariant projection is zero");
            std::unordered_map<u32, u32> lower;
            for (u32 r = 0; r < coefficient.size(); ++r) {
                const u32 mask = basis.mask[0][r];
                require(coefficient[basis.index.at(reflected(mask))] == coefficient[r],
                        "Septic Weyl invariance failed");
                for (u32 bits = mask; bits; bits &= bits - 1) {
                    const u32 i = static_cast<u32>(std::countr_zero(bits));
                    if (i == 26 || (mask & (1u << (i + 1)))) continue;
                    const u32 destination = mask ^ (1u << i) ^ (1u << (i + 1));
                    auto& entry = lower[destination];
                    entry = (entry + u64(26 - i) * coefficient[r]) % prime;
                }
                if (coefficient[r]) nonzero.push_back({mask, coefficient[r]});
            }
            for (const auto& term : lower) require(term.second == 0, "Septic F equation failed");
            coefficient_count = coefficient.size();
            auto out = new_file(directory / "coefficient.txt");
            out << "SEPTIC27_FIXED_INVARIANT_V1 " << prime << ' ' << coefficient.size() << '\n';
            for (u32 r = 0; r < coefficient.size(); ++r)
                out << basis.mask[0][r] << ' ' << coefficient[r] << '\n';
            write_vector(directory / "coefficient.u32le", coefficient);
        }
        std::cout << "Coefficient invariant; testing only the incoming degree-three map" << std::endl;
        const Basis source(3);
        const Target target;
        require(source.top == 36 && source.mask[0].size() == 85, "Incoming character count");
        u64 full_rank = 0, highest_count = 0, nonzero_determinants = 0;
        auto record = new_file(directory / "incoming.jsonl");
        for (unsigned j = 0; j <= source.top; ++j) {
            const std::size_t w = source.mask[j].size();
            const std::size_t next = j == source.top ? 0 : source.mask[j + 1].size();
            require(w >= next, "Incoming character is not unimodal");
            const std::size_t n = w - next;
            if (!n) continue;
            std::vector<u32> highest(w * n), image(target.mask[j].size() * n);
            for (u32 a = 0; a < n; ++a) {
                const auto column = project(source, j, seed_vector(incoming_seed, w, true, j, a));
                for (std::size_t r = 0; r < w; ++r) highest[r * n + a] = column[r];
            }
            for (std::size_t r = 0; r < w; ++r) {
                const u32 input = source.mask[j][r];
                for (const auto& term : nonzero) {
                    if (input & term.index) continue;
                    const u32 output = input | term.index;
                    require(index_sum(output) == 130 - j, "Incoming target weight differs");
                    const u32 row = target.index[output];
                    require(row < target.mask[j].size() && target.mask[j][row] == output,
                            "Incoming target index missing");
                    unsigned parity = 0;
                    for (u32 bits = term.index; bits; bits &= bits - 1)
                        parity ^= std::popcount(input & ((1u << std::countr_zero(bits)) - 1)) & 1;
                    const u32 value = parity ? prime - term.value : term.value;
                    for (std::size_t a = 0; a < n; ++a) {
                        auto& entry = image[row * n + a];
                        entry = (entry + u64(value) * highest[r * n + a]) % prime;
                    }
                }
            }
            std::vector<u32> gram(n * n);
            for (std::size_t a = 0; a < n; ++a) for (std::size_t b = a; b < n; ++b) {
                u64 sum = 0;
                for (std::size_t r = 0; r < target.mask[j].size(); ++r)
                    sum += u64(image[r * n + a]) * image[r * n + b];
                gram[a * n + b] = gram[b * n + a] = sum % prime;
            }
            const u32 det = determinant(gram, n);
            const auto prefix = "spin-" + std::to_string(j);
            write_vector(directory / (prefix + "-source-mask.u32le"), source.mask[j]);
            write_vector(directory / (prefix + "-highest-rowmajor.u32le"), highest);
            write_vector(directory / (prefix + "-image-Gram.u32le"), gram);
            record << "{\"spin\":" << j << ",\"source_weight\":" << w
                   << ",\"source_multiplicity\":" << n << ",\"target_weight\":"
                   << target.mask[j].size() << ",\"determinant\":" << det << "}\n";
            record.flush();
            std::cout << "Incoming spin " << j << ", multiplicity " << n << ", determinant " << det << std::endl;
            if (det) { full_rank += (2 * j + 1) * n; ++nonzero_determinants; }
            highest_count += n;
        }
        require(highest_count == 85, "Incoming highest total differs");
        auto summary = new_file(directory / "summary.json");
        summary << "{\"prime\":" << prime << ",\"coefficient_coordinates\":" << coefficient_count
                << ",\"coefficient_nonzero_mod_prime\":" << nonzero.size()
                << ",\"incoming_highest_count\":" << highest_count
                << ",\"nonzero_incoming_determinants\":" << nonzero_determinants
                << ",\"certified_incoming_rank_lower_bound\":" << full_rank
                << ",\"required_incoming_rank\":2925,\"critical_degree_ten_tested\":false}\n";
        summary.close();
        require(full_rank == 2925, "Fixed incoming candidate did not certify injection");
        std::cout << "PASS: one fixed invariant and incoming injection only; degree ten remains untested" << std::endl;
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
