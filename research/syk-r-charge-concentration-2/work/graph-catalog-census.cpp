#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

// Complete exterior character counts for graphs supplied as:
// atlas_index vertex_count edge_count, followed by the edge list.
// No matrix rank or nonvanishing is inferred from a dimension count.
using Count = std::uint64_t;

int main() {
    int label, vertices, edge_count;
    while (std::cin >> label >> vertices >> edge_count) {
        if (vertices != 7 || edge_count != 16) return 2;
        std::vector<std::pair<int, int>> edges(edge_count);
        std::vector<int> degrees(vertices, 0);
        for (auto& [a, b] : edges) {
            std::cin >> a >> b;
            if (a < 0 || b <= a || b >= vertices) return 3;
            ++degrees[a];
            ++degrees[b];
        }
        // Omitting a largest-degree vertex reduces the exact state box.
        std::vector<int> order(vertices);
        std::iota(order.begin(), order.end(), 0);
        std::stable_sort(order.begin(), order.end(),
                         [&](int a, int b) { return degrees[a] < degrees[b]; });
        std::vector<int> position(vertices);
        for (int i = 0; i < vertices; ++i) position[order[i]] = i;
        std::array<int, 6> bound{}, stride{};
        int states = 1;
        for (int i = 5; i >= 0; --i) {
            bound[i] = degrees[order[i]];
            stride[i] = states;
            states *= 2 * bound[i] + 1;
        }
        int zero = 0;
        for (int i = 0; i < 6; ++i) zero += bound[i] * stride[i];
        std::vector<std::array<int, 6>> coordinate(states);
        for (int index = 0; index < states; ++index) {
            for (int i = 0; i < 6; ++i)
                coordinate[index][i] = index / stride[i] % (2 * bound[i] + 1) - bound[i];
        }
        constexpr int maximum_degree = 12;
        std::vector<Count> dp((maximum_degree + 1) * states);
        dp[zero] = 1;
        int processed = 0;
        for (auto [a, b] : edges) {
            for (int sign : {1, -1}) {
                std::array<int, 6> shift{};
                if (position[a] < 6) shift[position[a]] = sign;
                if (position[b] < 6) shift[position[b]] = -sign;
                int offset = 0;
                for (int i = 0; i < 6; ++i) offset += shift[i] * stride[i];
                std::vector<int> destination(states, -1);
                for (int index = 0; index < states; ++index) {
                    bool valid = true;
                    for (int i = 0; i < 6; ++i)
                        valid &= std::abs(coordinate[index][i] + shift[i]) <= bound[i];
                    if (valid) destination[index] = index + offset;
                }
                for (int degree = std::min(maximum_degree, processed + 1);
                     degree >= 1; --degree) {
                    Count* target = dp.data() + degree * states;
                    const Count* source = dp.data() + (degree - 1) * states;
                    for (int index = 0; index < states; ++index) {
                        if (!source[index]) continue;
                        if (destination[index] < 0) return 4;
                        target[destination[index]] += source[index];
                    }
                }
                ++processed;
            }
        }
        const Count* y = dp.data() + 9 * states;
        const Count* z = dp.data() + 10 * states;
        const Count* x = dp.data() + 11 * states;
        const Count* a = dp.data() + 12 * states;
        Count sum_y = 0, sum_z = 0, sum_x = 0, sum_a = 0;
        Count deficit = 0, endpoint_expression = 0, maximum_z = 0;
        int deficit_characters = 0;
        for (int index = 0; index < states; ++index) {
            sum_y += y[index]; sum_z += z[index];
            sum_x += x[index]; sum_a += a[index];
            maximum_z = std::max(maximum_z, z[index]);
            if (z[index] > x[index]) {
                deficit += z[index] - x[index];
                ++deficit_characters;
            }
            if (x[index] + y[index] > z[index] + a[index])
                endpoint_expression += x[index] + y[index] - z[index] - a[index];
        }
        if (sum_y != 28048800 || sum_z != 64512240 ||
            sum_x != 129024480 || sum_a != 225792840) return 5;
        std::cout << "{\"atlas_index\":" << label
                  << ",\"states\":" << states
                  << ",\"critical_positive_deficit\":" << deficit
                  << ",\"critical_deficit_characters\":" << deficit_characters
                  << ",\"endpoint_positive_expression\":" << endpoint_expression
                  << ",\"zero_X\":" << x[zero]
                  << ",\"zero_Z\":" << z[zero]
                  << ",\"maximum_Z\":" << maximum_z
                  << ",\"degree_totals\":[" << sum_y << "," << sum_z << ","
                  << sum_x << "," << sum_a << "]}\n" << std::flush;
    }
}
