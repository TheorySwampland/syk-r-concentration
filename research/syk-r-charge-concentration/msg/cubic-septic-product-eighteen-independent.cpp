// Independent exact modular elimination and integer incoming-kernel check.
// All binary input words are signed little-endian 32-bit integers.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
constexpr std::uint32_t prime = 65521;

std::int32_t read_word() {
    unsigned char bytes[4];
    if (!std::cin.read(reinterpret_cast<char *>(bytes), 4)) {
        throw std::runtime_error("truncated input");
    }
    const std::uint32_t value = static_cast<std::uint32_t>(bytes[0])
        | (static_cast<std::uint32_t>(bytes[1]) << 8)
        | (static_cast<std::uint32_t>(bytes[2]) << 16)
        | (static_cast<std::uint32_t>(bytes[3]) << 24);
    return static_cast<std::int32_t>(value);
}

std::vector<std::int32_t> read_array(std::size_t size) {
    std::vector<std::int32_t> result(size);
    for (auto &value : result) value = read_word();
    return result;
}

std::uint32_t residue(std::int64_t value) {
    value %= prime;
    return static_cast<std::uint32_t>(value < 0 ? value + prime : value);
}

std::uint32_t multiply(std::uint32_t a, std::uint32_t b) {
    // (65521 - 1)^2 < 2^32, so this unsigned product never overflows.
    return (a * b) % prime;
}

std::uint32_t power(std::uint32_t a, std::uint32_t exponent) {
    std::uint32_t result = 1;
    while (exponent) {
        if (exponent & 1U) result = multiply(result, a);
        a = multiply(a, a);
        exponent >>= 1;
    }
    return result;
}
} // namespace

int main() {
    try {
        const auto magic = read_word();
        const auto n_word = read_word();
        const auto m_word = read_word();
        const auto input_prime = read_word();
        if (magic != 180043 || n_word < 0 || m_word < 0
            || input_prime != static_cast<std::int32_t>(prime)) {
            throw std::runtime_error("invalid input header");
        }
        const std::size_t n = static_cast<std::size_t>(n_word);
        const std::size_t m = static_cast<std::size_t>(m_word);
        const auto matrix = read_array(n * n);
        const auto border = read_array(n * m);
        const auto omitted = read_array(m * m);
        const auto incoming_kept = read_array(n * m);
        const auto incoming_omitted = read_array(m * m);
        if (std::cin.peek() != std::char_traits<char>::eof()) {
            throw std::runtime_error("unexpected trailing data");
        }
        for (std::size_t i = 0; i < n; ++i) {
            for (std::size_t j = 0; j < n; ++j) {
                if (matrix[i * n + j] != matrix[j * n + i]) {
                    throw std::runtime_error("minor is not integer symmetric");
                }
            }
        }
        // Verify every component of B K = 0 over Z using the complete block
        // decomposition of B, while storing only the specified principal minor.
        std::uint64_t kernel_equations = 0;
        for (std::size_t column = 0; column < m; ++column) {
            std::vector<std::pair<std::size_t, std::int32_t>> kept_terms;
            std::vector<std::pair<std::size_t, std::int32_t>> omitted_terms;
            for (std::size_t j = 0; j < n; ++j) {
                if (incoming_kept[j * m + column]) {
                    kept_terms.emplace_back(j, incoming_kept[j * m + column]);
                }
            }
            for (std::size_t j = 0; j < m; ++j) {
                if (incoming_omitted[j * m + column]) {
                    omitted_terms.emplace_back(j, incoming_omitted[j * m + column]);
                }
            }
            for (std::size_t i = 0; i < n; ++i) {
                std::int64_t total = 0;
                for (const auto &[j, value] : kept_terms) {
                    total += static_cast<std::int64_t>(matrix[i * n + j]) * value;
                }
                for (const auto &[j, value] : omitted_terms) {
                    total += static_cast<std::int64_t>(border[i * m + j]) * value;
                }
                if (total != 0) throw std::runtime_error("integer kernel check failed");
                ++kernel_equations;
            }
            for (std::size_t i = 0; i < m; ++i) {
                std::int64_t total = 0;
                for (const auto &[j, value] : kept_terms) {
                    total += static_cast<std::int64_t>(border[j * m + i]) * value;
                }
                for (const auto &[j, value] : omitted_terms) {
                    total += static_cast<std::int64_t>(omitted[i * m + j]) * value;
                }
                if (total != 0) throw std::runtime_error("omitted integer kernel check failed");
                ++kernel_equations;
            }
        }
        std::vector<std::uint32_t> a;
        a.reserve(matrix.size());
        for (const auto value : matrix) a.push_back(residue(value));
        std::uint32_t determinant = 1;
        std::size_t pivots = 0;
        std::size_t swaps = 0;
        for (std::size_t k = 0; k < n; ++k) {
            std::size_t pivot = k;
            while (pivot < n && a[pivot * n + k] == 0) ++pivot;
            if (pivot == n) {
                determinant = 0;
                break;
            }
            if (pivot != k) {
                for (std::size_t j = k; j < n; ++j) {
                    std::swap(a[k * n + j], a[pivot * n + j]);
                }
                determinant = determinant ? prime - determinant : 0;
                ++swaps;
            }
            const auto value = a[k * n + k];
            determinant = multiply(determinant, value);
            const auto inverse = power(value, prime - 2);
            const auto *pivot_row = a.data() + k * n;
            for (std::size_t i = k + 1; i < n; ++i) {
                auto *row = a.data() + i * n;
                if (row[k] == 0) continue;
                const auto factor = multiply(row[k], inverse);
                row[k] = 0;
                for (std::size_t j = k + 1; j < n; ++j) {
                    const std::uint32_t correction = (factor * pivot_row[j]) % prime;
                    const std::uint32_t updated = row[j] + prime - correction;
                    row[j] = updated >= prime ? updated - prime : updated;
                }
            }
            ++pivots;
        }
        std::cout << "{\"determinant\":" << determinant
                  << ",\"pivots\":" << pivots
                  << ",\"row_swaps\":" << swaps
                  << ",\"integer_kernel_equations\":" << kernel_equations
                  << ",\"integer_symmetric_checked\":true}\n";
        return 0;
    } catch (const std::exception &error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
