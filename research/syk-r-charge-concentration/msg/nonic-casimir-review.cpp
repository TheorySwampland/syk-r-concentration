#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

// Independent ordinary row elimination; no external matrix library is used.
static constexpr std::uint32_t prime = 65521;

static std::uint32_t power(std::uint32_t value, std::uint32_t exponent) {
    std::uint32_t result = 1;
    while (exponent) {
        if (exponent & 1)
            result = std::uint64_t(result) * value % prime;
        value = std::uint64_t(value) * value % prime;
        exponent >>= 1;
    }
    return result;
}

static std::pair<std::size_t, std::uint32_t> eliminate(
    std::vector<std::uint32_t> matrix, std::size_t size, bool progress) {
    std::size_t rank = 0;
    std::uint32_t determinant = 1;
    for (std::size_t column = 0; column < size; ++column) {
        std::size_t selected = rank;
        while (selected < size && matrix[selected * size + column] == 0)
            ++selected;
        if (selected == size) continue;
        if (selected != rank) {
            for (std::size_t j = 0; j < size; ++j)
                std::swap(matrix[selected * size + j], matrix[rank * size + j]);
            determinant = determinant ? prime - determinant : 0;
        }
        const auto* pivot_row = matrix.data() + rank * size;
        const auto pivot = pivot_row[column];
        determinant = std::uint64_t(determinant) * pivot % prime;
        const auto inverse = power(pivot, prime - 2);
        if (std::uint64_t(pivot) * inverse % prime != 1)
            throw std::runtime_error("invalid pivot inverse");
        for (std::size_t i = rank + 1; i < size; ++i) {
            auto* row = matrix.data() + i * size;
            if (!row[column]) continue;
            const auto factor = std::uint64_t(row[column]) * inverse % prime;
            row[column] = 0;
            for (std::size_t j = column + 1; j < size; ++j) {
                const std::uint32_t product = factor * pivot_row[j] % prime;
                row[j] = row[j] >= product ? row[j] - product : row[j] + prime - product;
            }
        }
        ++rank;
        if (progress && (rank % 128 == 0 || rank == size))
            std::cerr << "Independent elimination pivot " << rank << '/' << size << '\n';
    }
    if (rank != size) determinant = 0;
    return {rank, determinant};
}

int main() {
    try {
        if (eliminate({0, 2, 3, 2, 0, 5, 3, 5, 0}, 3, false)
            != std::make_pair(std::size_t(3), std::uint32_t(60)))
            throw std::runtime_error("nonsingular hand check failed");
        if (eliminate({1, 2, 2, 4}, 2, false)
            != std::make_pair(std::size_t(1), std::uint32_t(0)))
            throw std::runtime_error("singular hand check failed");
        std::size_t size, entries;
        std::uint32_t supplied_prime;
        std::cin >> size >> supplied_prime >> entries;
        if (!std::cin || size == 0 || supplied_prime != prime)
            throw std::runtime_error("bad matrix header");
        std::vector<std::uint32_t> matrix(size * size, 0);
        for (std::size_t entry = 0; entry < entries; ++entry) {
            std::size_t i, j;
            std::uint32_t value;
            std::cin >> i >> j >> value;
            if (!std::cin || i >= j || j >= size || value == 0 || value >= prime
                || matrix[i * size + j] != 0)
                throw std::runtime_error("invalid or repeated upper-triangle entry");
            matrix[i * size + j] = matrix[j * size + i] = value;
        }
        std::string extra;
        if (std::cin >> extra) throw std::runtime_error("trailing matrix input");
        const auto answer = eliminate(std::move(matrix), size, true);
        std::cout << "{\"prime\":" << prime << ",\"dimension\":" << size
                  << ",\"rank\":" << answer.first << ",\"determinant\":" << answer.second
                  << ",\"hand_checks_passed\":true}\n";
    } catch (const std::exception& error) {
        std::cerr << "Independent determinant replay failed: " << error.what() << '\n';
        return 1;
    }
}
