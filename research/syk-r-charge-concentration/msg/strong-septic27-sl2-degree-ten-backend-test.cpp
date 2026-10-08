// Synthetic-only verification of artificial dense arrays and abstract sl2
// direct sums. No physical coefficient, exterior basis, exterior map, or rank
// is generated or loaded by this program.
#include "strong-septic27-sl2-degree-ten-backend.hpp"

#include <iomanip>
#include <iostream>
#include <string>
#include <string_view>
#include <utility>

#ifndef SEPTIC27_P10_BACKEND_BUILD_FLAGS
#define SEPTIC27_P10_BACKEND_BUILD_FLAGS "unspecified"
#endif

namespace gram_test {

static_assert(septic27_p10_backend::max_w == 165821);
static_assert(septic27_p10_backend::max_n == 4976);
static_assert(septic27_p10_backend::max_dot == 711848062598400ULL);

std::uint64_t state = 0x84bd37209fa065e1ULL;
std::uint64_t checksum = 14695981039346656037ULL;
std::size_t checked_entries = 0;
std::size_t checked_cases = 0;
std::size_t rejection_cases = 0;

std::uint64_t next_word() {
    state ^= state >> 12;
    state ^= state << 25;
    state ^= state >> 27;
    return state * 2685821657736338717ULL;
}

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

void hash_word(std::uint64_t value) {
    for (unsigned shift = 0; shift < 64; shift += 8) {
        checksum ^= (value >> shift) & 255ULL;
        checksum *= 1099511628211ULL;
    }
}

std::string json_string(std::string_view value) {
    constexpr char hex[] = "0123456789abcdef";
    std::string result = "\"";
    for (const char raw : value) {
        const auto c = static_cast<unsigned char>(raw);
        if (c == '"' || c == '\\') {
            result += '\\';
            result += static_cast<char>(c);
        } else if (c < 32) {
            result += "\\u00";
            result += hex[c >> 4];
            result += hex[c & 15];
        } else {
            result += static_cast<char>(c);
        }
    }
    result += '"';
    return result;
}

void test_shape(std::size_t w, std::size_t n, unsigned pattern) {
    std::vector<double> h(w * n), f(w * n);
    for (std::size_t t = 0; t < w * n; ++t) {
        if (pattern == 0) {
            h[t] = static_cast<double>(next_word() % 65521);
            f[t] = static_cast<double>(next_word() % 65521);
        } else if (pattern == 1) {
            h[t] = f[t] = 65520.0;
        } else if (pattern == 2) {
            h[t] = (t % 3 == 0) ? 65520.0 : 0.0;
            f[t] = (t % 5 == 0) ? 0.0 : 65520.0;
        } else if (pattern == 4) {
            h[t] = f[t] = static_cast<double>(next_word() % 65521);
        } else {
            h[t] = f[t] = 0.0;
        }
    }
    const auto original_h = h;
    const auto original_f = f;
    constexpr std::size_t guard = 16;
    constexpr double sentinel = -314159.0;
    std::vector<double> guarded(n * n + 2 * guard, sentinel);
    double* b = guarded.data() + guard;
    septic27_p10_backend::gram_exact(h.data(), pattern == 4 ? h.data() : f.data(), w, n, b);
    require(h == original_h && f == original_f, "Input mutation");
    for (std::size_t t = 0; t < guard; ++t) {
        require(guarded[t] == sentinel, "Output prefix overwrite");
        require(guarded[guard + n * n + t] == sentinel, "Output suffix overwrite");
    }
    // Independent complete uint64 scalar dot reference, not the FMA kernel.
    for (std::size_t a = 0; a < n; ++a) {
        for (std::size_t c = 0; c < n; ++c) {
            std::uint64_t exact = 0;
            for (std::size_t r = 0; r < w; ++r)
                exact += static_cast<std::uint64_t>(h[r * n + a]) *
                         static_cast<std::uint64_t>(f[r * n + c]);
            const double actual = b[a * n + c];
            require(std::isfinite(actual) && actual >= 0.0 &&
                    actual <= static_cast<double>(septic27_p10_backend::max_dot), "Output range");
            require(!std::signbit(actual), "Output is negative zero");
            require(actual == static_cast<double>(exact), "Binary64/integer mismatch");
            require(static_cast<std::uint64_t>(actual) == exact, "Integer conversion mismatch");
            require(static_cast<std::uint64_t>(actual) % 65521 == exact % 65521,
                    "Integer modular reduction mismatch");
            hash_word(exact);
            ++checked_entries;
        }
    }
    ++checked_cases;
}

template <class Function>
void rejects(Function function) {
    bool rejected = false;
    try { function(); }
    catch (const std::invalid_argument&) { rejected = true; }
    require(rejected, "Expected contract rejection missing");
    ++rejection_cases;
}

void test_rejection() {
    double good = 1.0;
    double output = 0.0;
    for (double bad : {-1.0, -0.0, 0.5, 65521.0,
                       std::numeric_limits<double>::infinity(),
                       std::numeric_limits<double>::quiet_NaN()}) {
        rejects([&] { septic27_p10_backend::gram_exact(&bad, &good, 1, 1, &output); });
        rejects([&] { septic27_p10_backend::gram_exact(&good, &bad, 1, 1, &output); });
    }
    rejects([&] { septic27_p10_backend::gram_exact(&good, &good, 165822, 1, &output); });
    rejects([&] { septic27_p10_backend::gram_exact(&good, &good, 1, 4977, &output); });
    rejects([&] { septic27_p10_backend::gram_exact(nullptr, &good, 1, 1, &output); });
    rejects([&] { septic27_p10_backend::gram_exact(&good, nullptr, 1, 1, &output); });
    rejects([&] { septic27_p10_backend::gram_exact(&good, &good, 1, 1, nullptr); });
    rejects([&] { septic27_p10_backend::gram_exact(&good, &good, 1, 1, &good); });
    const int saved_round = std::fegetround();
    require(std::fesetround(FE_DOWNWARD) == 0, "Cannot set synthetic rounding mode");
    rejects([&] { septic27_p10_backend::gram_exact(&good, &good, 1, 1, &output); });
    require(std::fesetround(saved_round) == 0, "Cannot restore rounding mode");
}


int run() {
    try {
        require(std::fesetround(FE_TONEAREST) == 0, "Cannot set round-to-nearest");
        septic27_p10_backend::gram_exact(nullptr, nullptr, 13, 0, nullptr);
        test_shape(0, 9, 0);
        for (const auto [w, n] : {
                 std::pair<std::size_t, std::size_t>{1, 1}, {2, 3}, {3, 4},
                 {7, 7}, {8, 8}, {9, 9}, {13, 15}, {31, 31},
                 {255, 17}, {256, 16}, {257, 19}, {511, 127},
                 {513, 128}, {259, 129}, {17, 259}, {257, 387}, {3, 513}})
            test_shape(w, n, 0);
        test_shape(257, 9, 2);
        test_shape(513, 17, 3);
        test_shape(257, 9, 4);
        // Artificial narrow arrays at the maximum contracted length.
        // This is not any physical full-bank shape and measures no throughput.
        test_shape(165821, 1, 1);
        test_shape(165821, 8, 1);
        test_shape(165821, 9, 0);
        test_rejection();
        std::cout << "{\n  \"status\": \"passed\",\n"
                  << "  \"scope\": \"synthetic arrays only; no physical degree-ten data or rank\",\n"
                  << "  \"backend\": " << json_string(septic27_p10_backend::backend_name()) << ",\n"
#if defined(__aarch64__)
                  << "  \"architecture\": \"aarch64\",\n"
#elif defined(__x86_64__)
                  << "  \"architecture\": \"x86_64\",\n"
#else
                  << "  \"architecture\": \"other\",\n"
#endif
#if defined(__clang__)
                  << "  \"compiler\": " << json_string("clang " __clang_version__) << ",\n"
#elif defined(__GNUC__)
                  << "  \"compiler\": " << json_string("gcc " __VERSION__) << ",\n"
#endif
                  << "  \"build_flags\": " << json_string(SEPTIC27_P10_BACKEND_BUILD_FLAGS) << ",\n"
                  << "  \"checked_case_count\": " << checked_cases << ",\n"
                  << "  \"checked_entry_count\": " << checked_entries << ",\n"
                  << "  \"contract_rejection_count\": " << rejection_cases << ",\n"
                  << "  \"max_dot_exact_integer\": " << septic27_p10_backend::max_dot << ",\n"
                  << "  \"packing_scratch_bytes\": " << septic27_p10_backend::packing_bytes << ",\n"
                  << "  \"worker_count\": " << septic27_p10_backend::worker_count() << ",\n"
                  << "  \"output_uint64_little_endian_fnv1a64\": \""
                  << std::hex << std::setw(16) << std::setfill('0') << checksum << "\"\n}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "Synthetic verification failed: " << error.what() << '\n';
        return 1;
    }
}

}  // namespace gram_test

#include "strong-septic27-sl2-degree-ten-projector.hpp"

#include <iostream>
#include <string>

namespace projector_test {

using septic27_p10_projector::Operator;
using septic27_p10_projector::P;
using septic27_p10_projector::SmallRow;
constexpr int top_spin = 13;
static_assert(10ULL * 26 * (P - 1) == 17035200ULL);
static_assert(17035200ULL < (1ULL << 25));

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
        auto& labels = module.label[std::size_t(t)];
        for (std::size_t id = 0; id < module.spin.size(); ++id) {
            if (module.spin[id] >= t) labels.push_back(id);
        }
        // Distinct row order at each weight exercises gather indices.
        if (t % 2 != 0) std::reverse(labels.begin(), labels.end());
        if (!labels.empty()) {
            std::rotate(labels.begin(), labels.begin() + static_cast<std::ptrdiff_t>(std::size_t(t) % labels.size()),
                        labels.end());
        }
        module.weights[std::size_t(t)] = labels.size();
    }
    for (int t = 0; t < top_spin; ++t) {
        for (const std::size_t id : module.label[std::size_t(t + 1)]) {
            SmallRow row;
            const auto found = std::find(module.label[std::size_t(t)].begin(), module.label[std::size_t(t)].end(), id);
            row.index[0] = static_cast<std::uint32_t>(found - module.label[std::size_t(t)].begin());
            row.coefficient[0] = static_cast<std::uint8_t>(module.spin[id] - t);
            row.count = 1;
            module.up[std::size_t(t)].push_back(row);
        }
        for (const std::size_t id : module.label[std::size_t(t)]) {
            SmallRow row;
            if (module.spin[id] > t) {
                const auto found = std::find(module.label[std::size_t(t + 1)].begin(),
                                             module.label[std::size_t(t + 1)].end(), id);
                row.index[0] = static_cast<std::uint32_t>(found - module.label[std::size_t(t + 1)].begin());
                row.coefficient[0] = static_cast<std::uint8_t>(module.spin[id] + t + 1);
                row.count = 1;
            }
            module.down[std::size_t(t)].push_back(row);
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
        for (std::size_t batch = 1; batch <= septic27_p10_projector::BATCH; ++batch) {
            const auto input = artificial_input(module.weights[std::size_t(j)], batch);
            // Independent representation-theoretic oracle: exactly the spin-j
            // summands survive, with unchanged coefficient in every column.
            auto expected = input;
            for (std::size_t row = 0; row < module.weights[std::size_t(j)]; ++row) {
                if (module.spin[module.label[std::size_t(j)][row]] != j) {
                    for (std::size_t column = 0; column < batch; ++column) {
                        expected[row * batch + column] = 0;
                    }
                }
            }
            const auto projected = septic27_p10_projector::project_batch(
                j, top_spin, module.weights, module.up, module.down, input, batch);
            require(projected.values == expected, "abstract highest-weight oracle mismatch");
            std::uint64_t scalar = 0, sparse = 0;
            std::size_t largest = 0;
            for (int t = j; t <= top_spin; ++t) {
                scalar += module.weights[std::size_t(t)] * batch;
                largest = std::max(largest, module.weights[std::size_t(t)] * batch);
                if (t > j) sparse += 2 * module.weights[std::size_t(t)] * batch;
            }
            if (j < top_spin) sparse += module.weights[std::size_t(j + 1)] * batch;
            require(projected.updates == sparse, "sparse update count mismatch");
            require(projected.scalar_updates == scalar, "scalar update count mismatch");
            const std::size_t levels = std::size_t(top_spin - j + 1);
            const std::size_t minimum_workspace = levels * sizeof(std::vector<std::uint32_t>)
                + sizeof(std::uint32_t) * (scalar + 2 * largest + levels);
            require(projected.peak_workspace_bytes >= minimum_workspace,
                    "projector omitted an owned workspace buffer");
            const auto twice = septic27_p10_projector::project_batch(
                j, top_spin, module.weights, module.up, module.down, projected.values, batch);
            require(twice.values == expected, "projector idempotence mismatch");
            calls += 2;
            if (j < top_spin) {
                // Independently form F z using module labels and scalar action.
                const auto z = artificial_input(module.weights[std::size_t(j + 1)], batch);
                std::vector<std::uint32_t> fz(module.weights[std::size_t(j)] * batch);
                for (std::size_t row = 0; row < module.weights[std::size_t(j)]; ++row) {
                    const auto id = module.label[std::size_t(j)][row];
                    if (module.spin[id] <= j) continue;
                    const auto found = std::find(module.label[std::size_t(j + 1)].begin(),
                                                 module.label[std::size_t(j + 1)].end(), id);
                    const std::size_t source = std::size_t(found - module.label[std::size_t(j + 1)].begin());
                    for (std::size_t column = 0; column < batch; ++column) {
                        fz[row * batch + column] = static_cast<std::uint32_t>(
                            std::uint64_t(module.spin[id] + j + 1)
                            * z[source * batch + column] % P);
                    }
                }
                const auto image = septic27_p10_projector::project_batch(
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
        return septic27_p10_projector::project_batch(j, maxspin, weights, up, down, values, batch);
    };
    rejects([&] { invoke(-1, top_spin, module.weights, module.up, module.down, input, 1); });
    rejects([&] { invoke(2, 1, module.weights, module.up, module.down, input, 1); });
    rejects([&] { invoke(0, top_spin, module.weights, module.up, module.down, input, 0); });
    rejects([&] { invoke(0, top_spin, module.weights, module.up, module.down, input, 17); });
    auto weights = module.weights;
    weights.pop_back();
    rejects([&] { invoke(0, top_spin, weights, module.up, module.down, input, 1); });
    auto up = module.up;
    up.pop_back();
    rejects([&] { invoke(0, top_spin, module.weights, up, module.down, input, 1); });
    auto down = module.down;
    down.pop_back();
    rejects([&] { invoke(0, top_spin, module.weights, module.up, down, input, 1); });
    auto values = input;
    values.pop_back();
    rejects([&] { invoke(0, top_spin, module.weights, module.up, module.down, values, 1); });
    values = input;
    values[0] = P;
    rejects([&] { invoke(0, top_spin, module.weights, module.up, module.down, values, 1); });
    up = module.up;
    up[0].pop_back();
    rejects([&] { invoke(0, top_spin, module.weights, up, module.down, input, 1); });
    up = module.up;
    up[0][0].count = 11;
    rejects([&] { invoke(0, top_spin, module.weights, up, module.down, input, 1); });
    up = module.up;
    up[0][0].coefficient[0] = 27;
    rejects([&] { invoke(0, top_spin, module.weights, up, module.down, input, 1); });
    up = module.up;
    up[0][0].index[0] = 100;
    rejects([&] { invoke(0, top_spin, module.weights, up, module.down, input, 1); });
    // An incorrect F must make the complete E H check fail.
    const auto short_module = direct_sum({1});
    down = short_module.down;
    down[0][0].coefficient[0] = 1;
    rejects([&] { invoke(0, top_spin, short_module.weights, short_module.up, down,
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
        op[0].coefficient[term] = 26;
    }
    const std::vector<std::uint32_t> source(10 * 16, P - 1);
    std::vector<std::uint32_t> destination(2 * 16, P - 1);
    std::uint64_t updates = 0;
    septic27_p10_projector::detail::validate_operator(op, 10, 2);
    septic27_p10_projector::detail::gather(op, source, destination, 16, updates);
    require(updates == 160, "gather boundary count mismatch");
    for (std::size_t column = 0; column < 16; ++column) {
        require(destination[column] == P - 260, "gather maximum sum mismatch");
        require(destination[16 + column] == 0, "empty gather row mismatch");
    }
}

std::size_t extended_weight_bound_test() {
    // The module is still a tiny abstract sum, with actual highest spin 13.
    // Appending zero weight spaces tests the proposed 85-level truncation,
    // including the denominator at j=84, without any physical exterior data.
    auto module = direct_sum({0, 1, 13});
    module.label.resize(86);
    module.weights.resize(86);
    module.up.resize(85);
    module.down.resize(85);
    module.down[13].resize(module.weights[13]);
    std::size_t calls = 0;
    for (int j : {0, 12, 13, 84, 85}) {
        for (std::size_t batch : {std::size_t(1), std::size_t(16)}) {
            const auto input = artificial_input(module.weights[std::size_t(j)], batch);
            auto expected = input;
            for (std::size_t row = 0; row < module.weights[std::size_t(j)]; ++row) {
                if (module.spin[module.label[std::size_t(j)][row]] != j) {
                    std::fill_n(expected.begin() + static_cast<std::ptrdiff_t>(row * batch),
                                batch, 0U);
                }
            }
            const auto projected = septic27_p10_projector::project_batch(
                j, 85, module.weights, module.up, module.down, input, batch);
            require(projected.values == expected, "extended weight-bound oracle mismatch");
            ++calls;
        }
    }
    return calls;
}


int run() {
    try {
        const std::vector<std::vector<int>> cases = {
            {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13},
            {0, 1, 1, 2, 2, 2, 3, 4, 4, 5, 5, 5, 6},
            {13}, {}, {0}, {1, 3, 5, 13}
        };
        std::size_t calls = 0;
        for (const auto& spin : cases) calls += test_module(direct_sum(spin));
        const std::size_t extended_calls = extended_weight_bound_test();
        gather_boundary_test();
        const std::size_t invalid = invalid_tests();
        std::cout << "{\"status\":\"passed_synthetic_only\",\"abstract_direct_sums\":"
                  << cases.size() << ",\"max_abstract_spin\":13,\"batch_min\":1,\"batch_max\":16"
                  << ",\"projection_calls\":" << calls << ",\"invalid_input_checks\":" << invalid
                  << ",\"extended_weight_bound\":85,\"extended_projection_calls\":" << extended_calls
                  << ",\"gather_maximum_sum\":17035200,\"small_row_bytes\":" << sizeof(SmallRow)
                  << ",\"physical_data_constructed\":false}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

}  // namespace projector_test

int main() {
    if (gram_test::run() != 0) return 1;
    std::cout << std::dec;
    if (projector_test::run() != 0) return 1;
    return 0;
}
