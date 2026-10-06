#include <cstdint>
#include <iostream>
#include <vector>

// Independent exact modular elimination. No author implementation is imported.
static std::int64_t power(std::int64_t value, int exponent, int prime) {
    std::int64_t result = 1;
    for (; exponent; exponent >>= 1) {
        if (exponent & 1) result = result * value % prime;
        value = value * value % prime;
    }
    return result;
}

int main() {
    int prime, blocks;
    if (!(std::cin >> prime >> blocks)) return 1;
    for (int block = 0; block < blocks; ++block) {
        int length, weight, size;
        if (!(std::cin >> length >> weight >> size)) return 2;
        std::vector<std::vector<std::int64_t>> matrix(size,
                                                    std::vector<std::int64_t>(size));
        for (auto& row : matrix)
            for (auto& entry : row)
                if (!(std::cin >> entry)) return 3;
        std::int64_t determinant = 1;
        int pivots = 0;
        for (int column = 0; column < size; ++column) {
            int selected = column;
            while (selected < size && !matrix[selected][column]) ++selected;
            if (selected == size) {
                determinant = 0;
                break;
            }
            if (selected != column) {
                std::swap(matrix[selected], matrix[column]);
                determinant = (prime - determinant) % prime;
            }
            determinant = determinant * matrix[column][column] % prime;
            const auto inverse = power(matrix[column][column], prime - 2, prime);
            for (int row = column + 1; row < size; ++row) {
                const auto factor = matrix[row][column] * inverse % prime;
                matrix[row][column] = 0;
                if (!factor) continue;
                for (int next = column + 1; next < size; ++next) {
                    auto value = (matrix[row][next]
                                  - factor * matrix[column][next]) % prime;
                    matrix[row][next] = value < 0 ? value + prime : value;
                }
            }
            ++pivots;
        }
        std::cout << length << ' ' << weight << ' ' << size << ' '
                  << determinant << ' ' << pivots << '\n';
    }
}
