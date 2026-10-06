#include "strong-quintic25-sl2-degree-ten-projector.hpp"

#include <iostream>
#include <string>

namespace {

using p10_projector::Operator;
using p10_projector::P;
using p10_projector::SmallRow;
constexpr int top_spin = 6;

struct AbstractModule {
    std::vector<int> spin;
    std::vector<std::vector<std::size_t>> label;
    std::vector<std::size_t> weights;
    std::vector<Operator> up, down;
};

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

AbstractModule direct_sum(std::vector<int> spin) {
    AbstractModule module;
    module.spin = std::move(spin);
    module.label.resize(top_spin + 1);
    module.weights.resize(top_spin + 1);
    module.up.resize(top_spin);
    module.down.resize(top_spin);
    for (int t = 0; t <= top_spin; ++t) {
        auto& labels = module.label[t];
        for (std::size_t id = 0; id < module.spin.size(); ++id) {
            if (module.spin[id] >= t) labels.push_back(id);
        }
        // Distinct row order at each weight exercises gather indices.
        if (t % 2 != 0) std::reverse(labels.begin(), labels.end());
        if (!labels.empty()) {
            std::rotate(labels.begin(), labels.begin() + (std::size_t(t) % labels.size()),
                        labels.end());
        }
        module.weights[t] = labels.size();
    }
    for (int t = 0; t < top_spin; ++t) {
        for (const std::size_t id : module.label[t + 1]) {
            SmallRow row;
            const auto found = std::find(module.label[t].begin(), module.label[t].end(), id);
            row.index[0] = static_cast<std::uint32_t>(found - module.label[t].begin());
            row.coefficient[0] = static_cast<std::uint8_t>(module.spin[id] - t);
            row.count = 1;
            module.up[t].push_back(row);
        }
        for (const std::size_t id : module.label[t]) {
            SmallRow row;
            if (module.spin[id] > t) {
                const auto found = std::find(module.label[t + 1].begin(),
                                             module.label[t + 1].end(), id);
                row.index[0] = static_cast<std::uint32_t>(found - module.label[t + 1].begin());
                row.coefficient[0] = static_cast<std::uint8_t>(module.spin[id] + t + 1);
                row.count = 1;
            }
            module.down[t].push_back(row);
        }
    }
    return module;
}

std::vector<std::uint32_t> artificial_input(std::size_t rows, std::size_t batch) {
    std::vector<std::uint32_t> input(rows * batch);
    std::uint64_t state = 0xabcdef0123456789ULL;
    for (std::size_t i = 0; i < input.size(); ++i) {
        state ^= state << 13;
        state ^= state >> 7;
        state ^= state << 17;
        input[i] = i % 5 == 0 ? P - 1 : i % 5 == 1 ? 0
            : i % 5 == 2 ? 1 : static_cast<std::uint32_t>(state % P);
    }
    return input;
}

std::size_t test_module(const AbstractModule& module) {
    std::size_t calls = 0;
    for (int j = 0; j <= top_spin; ++j) {
        for (std::size_t batch = 1; batch <= p10_projector::BATCH; ++batch) {
            const auto input = artificial_input(module.weights[j], batch);
            // Independent representation-theoretic oracle: exactly the spin-j
            // summands survive, with unchanged coefficient in every column.
            auto expected = input;
            for (std::size_t row = 0; row < module.weights[j]; ++row) {
                if (module.spin[module.label[j][row]] != j) {
                    for (std::size_t column = 0; column < batch; ++column) {
                        expected[row * batch + column] = 0;
                    }
                }
            }
            const auto projected = p10_projector::project_batch(
                j, top_spin, module.weights, module.up, module.down, input, batch);
            require(projected.values == expected, "abstract highest-weight oracle mismatch");
            std::uint64_t scalar = 0, sparse = 0;
            std::size_t largest = 0;
            for (int t = j; t <= top_spin; ++t) {
                scalar += module.weights[t] * batch;
                largest = std::max(largest, module.weights[t] * batch);
                if (t > j) sparse += 2 * module.weights[t] * batch;
            }
            if (j < top_spin) sparse += module.weights[j + 1] * batch;
            require(projected.updates == sparse, "sparse update count mismatch");
            require(projected.scalar_updates == scalar, "scalar update count mismatch");
            const std::size_t levels = std::size_t(top_spin - j + 1);
            const std::size_t minimum_workspace = levels * sizeof(std::vector<std::uint32_t>)
                + sizeof(std::uint32_t) * (scalar + 2 * largest + levels);
            require(projected.peak_workspace_bytes >= minimum_workspace,
                    "projector omitted an owned workspace buffer");
            const auto twice = p10_projector::project_batch(
                j, top_spin, module.weights, module.up, module.down, projected.values, batch);
            require(twice.values == expected, "projector idempotence mismatch");
            calls += 2;
            if (j < top_spin) {
                // Independently form F z using module labels and scalar action.
                const auto z = artificial_input(module.weights[j + 1], batch);
                std::vector<std::uint32_t> fz(module.weights[j] * batch);
                for (std::size_t row = 0; row < module.weights[j]; ++row) {
                    const auto id = module.label[j][row];
                    if (module.spin[id] <= j) continue;
                    const auto found = std::find(module.label[j + 1].begin(),
                                                 module.label[j + 1].end(), id);
                    const std::size_t source = std::size_t(found - module.label[j + 1].begin());
                    for (std::size_t column = 0; column < batch; ++column) {
                        fz[row * batch + column] = static_cast<std::uint32_t>(
                            std::uint64_t(module.spin[id] + j + 1)
                            * z[source * batch + column] % P);
                    }
                }
                const auto image = p10_projector::project_batch(
                    j, top_spin, module.weights, module.up, module.down, std::move(fz), batch);
                require(std::all_of(image.values.begin(), image.values.end(),
                                    [](std::uint32_t value) { return value == 0; }),
                        "projector does not annihilate F image");
                ++calls;
            }
        }
    }
    return calls;
}

template<class Function>
void must_throw(Function function) {
    bool threw = false;
    try { function(); }
    catch (const std::exception&) { threw = true; }
    require(threw, "invalid projector input did not throw");
}

std::size_t invalid_tests() {
    const auto module = direct_sum({0, 1, 2, 3, 4, 5, 6});
    const auto input = artificial_input(module.weights[0], 1);
    std::size_t count = 0;
    auto rejects = [&](auto test) { must_throw(test); ++count; };
    auto invoke = [&](int j, int maxspin, const auto& weights, const auto& up,
                      const auto& down, const auto& values, std::size_t batch) {
        return p10_projector::project_batch(j, maxspin, weights, up, down, values, batch);
    };
    rejects([&] { invoke(-1, 6, module.weights, module.up, module.down, input, 1); });
    rejects([&] { invoke(2, 1, module.weights, module.up, module.down, input, 1); });
    rejects([&] { invoke(0, 6, module.weights, module.up, module.down, input, 0); });
    rejects([&] { invoke(0, 6, module.weights, module.up, module.down, input, 17); });
    auto weights = module.weights;
    weights.pop_back();
    rejects([&] { invoke(0, 6, weights, module.up, module.down, input, 1); });
    auto up = module.up;
    up.pop_back();
    rejects([&] { invoke(0, 6, module.weights, up, module.down, input, 1); });
    auto down = module.down;
    down.pop_back();
    rejects([&] { invoke(0, 6, module.weights, module.up, down, input, 1); });
    auto values = input;
    values.pop_back();
    rejects([&] { invoke(0, 6, module.weights, module.up, module.down, values, 1); });
    values = input;
    values[0] = P;
    rejects([&] { invoke(0, 6, module.weights, module.up, module.down, values, 1); });
    up = module.up;
    up[0].pop_back();
    rejects([&] { invoke(0, 6, module.weights, up, module.down, input, 1); });
    up = module.up;
    up[0][0].count = 11;
    rejects([&] { invoke(0, 6, module.weights, up, module.down, input, 1); });
    up = module.up;
    up[0][0].coefficient[0] = 25;
    rejects([&] { invoke(0, 6, module.weights, up, module.down, input, 1); });
    up = module.up;
    up[0][0].index[0] = 100;
    rejects([&] { invoke(0, 6, module.weights, up, module.down, input, 1); });
    // An incorrect F must make the complete E H check fail.
    const auto short_module = direct_sum({1});
    down = short_module.down;
    down[0][0].coefficient[0] = 1;
    rejects([&] { invoke(0, 6, short_module.weights, short_module.up, down,
                         std::vector<std::uint32_t>{1}, 1); });
    // Choose j=(P-3)/2: k=1 has denominator P-1, while k=2 has
    // denominator 2*P and must be rejected before any chain is evaluated.
    constexpr int large_j = (int(P) - 3) / 2;
    std::vector<std::size_t> empty_weights(std::size_t(large_j + 3));
    std::vector<Operator> empty_operator(std::size_t(large_j + 2));
    rejects([&] { invoke(large_j, large_j + 2, empty_weights, empty_operator,
                         empty_operator, std::vector<std::uint32_t>{}, 1); });
    weights = {std::numeric_limits<std::size_t>::max()};
    rejects([&] { invoke(0, 0, weights, std::vector<Operator>{}, std::vector<Operator>{},
                         std::vector<std::uint32_t>{}, 16); });
    return count;
}

void gather_boundary_test() {
    Operator op(2);
    op[0].count = 10;
    for (std::uint32_t term = 0; term < 10; ++term) {
        op[0].index[term] = term;
        op[0].coefficient[term] = 24;
    }
    const std::vector<std::uint32_t> source(10 * 16, P - 1);
    std::vector<std::uint32_t> destination(2 * 16, P - 1);
    std::uint64_t updates = 0;
    p10_projector::detail::validate_operator(op, 10, 2);
    p10_projector::detail::gather(op, source, destination, 16, updates);
    require(updates == 160, "gather boundary count mismatch");
    for (std::size_t column = 0; column < 16; ++column) {
        require(destination[column] == P - 240, "gather maximum sum mismatch");
        require(destination[16 + column] == 0, "empty gather row mismatch");
    }
}

}  // namespace

int main() {
    try {
        const std::vector<std::vector<int>> cases = {
            {0, 1, 2, 3, 4, 5, 6},
            {0, 1, 1, 2, 2, 2, 3, 4, 4, 5, 5, 5, 6},
            {6}, {}, {0}, {1, 3, 5}
        };
        std::size_t calls = 0;
        for (const auto& spin : cases) calls += test_module(direct_sum(spin));
        gather_boundary_test();
        const std::size_t invalid = invalid_tests();
        std::cout << "{\"status\":\"passed_synthetic_only\",\"abstract_direct_sums\":"
                  << cases.size() << ",\"max_abstract_spin\":6,\"batch_min\":1,\"batch_max\":16"
                  << ",\"projection_calls\":" << calls << ",\"invalid_input_checks\":" << invalid
                  << ",\"gather_maximum_sum\":15724800,\"small_row_bytes\":" << sizeof(SmallRow)
                  << ",\"physical_data_constructed\":false}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
