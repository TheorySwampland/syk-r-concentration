#include <cstdint>
#include <iostream>
#include <vector>

// Independent modular elimination for the independently reconstructed blocks.
// Input: prime, number of blocks; then weight, size, and row-major entries.
static std::int64_t mod_power(std::int64_t base, int exponent, int prime) {
    std::int64_t result = 1;
    while (exponent) {
        if (exponent & 1) result = result * base % prime;
        base = base * base % prime;
        exponent >>= 1;
    }
    return result;
}

int main() {
    int prime, count;
    if (!(std::cin >> prime >> count)) return 1;
    for (int block = 0; block < count; ++block) {
        int weight, size;
        if (!(std::cin >> weight >> size)) return 2;
        std::vector<std::vector<std::int64_t>> matrix(
            size, std::vector<std::int64_t>(size));
        for (auto& row : matrix)
            for (auto& value : row)
                if (!(std::cin >> value)) return 3;
        std::int64_t determinant = 1;
        int pivots = 0;
        for (int column = 0; column < size; ++column) {
            int pivot_row = column;
            while (pivot_row < size && matrix[pivot_row][column] == 0)
                ++pivot_row;
            if (pivot_row == size) {
                determinant = 0;
                break;
            }
            if (pivot_row != column) {
                std::swap(matrix[pivot_row], matrix[column]);
                determinant = (prime - determinant) % prime;
            }
            const auto pivot = matrix[column][column];
            determinant = determinant * pivot % prime;
            const auto inverse = mod_power(pivot, prime - 2, prime);
            for (int row = column + 1; row < size; ++row) {
                const auto factor = matrix[row][column] * inverse % prime;
                matrix[row][column] = 0;
                if (factor == 0) continue;
                for (int target = column + 1; target < size; ++target) {
                    auto value = (matrix[row][target]
                                  - factor * matrix[column][target]) % prime;
                    if (value < 0) value += prime;
                    matrix[row][target] = value;
                }
            }
            ++pivots;
        }
        std::cout << weight << ' ' << size << ' ' << determinant << ' '
                  << pivots << '\n';
    }
    return 0;
}
