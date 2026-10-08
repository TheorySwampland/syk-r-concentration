// Synthetic arithmetic validation only: no physical coefficient, tuple,
// operator, bank, kernel, image, or certificate is read or constructed.
#include "strong-septic27-sl2-degree-ten-independent-arithmetic.hpp"

#include <array>
#include <cstdlib>
#include <iostream>
#include <new>
#include <numeric>
#include <string>

namespace synthetic_allocation {
// Only the calling thread injects failure. Worker allocations use the normal
// allocator. Setting this after B.reserve isolates launch-time allocation.
thread_local long budget = -1;
}

void* operator new(std::size_t size) {
    if (synthetic_allocation::budget == 0) {
        synthetic_allocation::budget = -1;
        throw std::bad_alloc();
    }
    if (synthetic_allocation::budget > 0) {
        --synthetic_allocation::budget;
    }
    if (void* result = std::malloc(size == 0 ? 1 : size)) {
        return result;
    }
    throw std::bad_alloc();
}

void operator delete(void* pointer) noexcept {
    std::free(pointer);
}

void* operator new[](std::size_t size) {
    return ::operator new(size);
}

void operator delete[](void* pointer) noexcept {
    ::operator delete(pointer);
}

namespace {

using U32 = std::uint32_t;
using U64 = std::uint64_t;
constexpr U32 p = p10audit::P;
std::size_t assertion_count = 0;
std::size_t gram_case_count = 0;
std::size_t determinant_case_count = 0;
std::size_t launch_failure_case_count = 0;

void require(bool condition, const char* label) {
    ++assertion_count;
    if (!condition) {
        throw std::runtime_error(label);
    }
}

template<class Exception, class Function>
void rejects(Function function, const char* label) {
    bool rejected = false;
    try {
        function();
    } catch (const Exception&) {
        rejected = true;
    }
    require(rejected, label);
}

std::vector<U32> reference_gram(const std::vector<double>& h,
                              const std::vector<double>& f,
                              std::size_t w, std::size_t n) {
    std::vector<U32> result(n * n);
    for (std::size_t i = 0; i < n; ++i) {
        for (std::size_t j = 0; j < n; ++j) {
            U64 sum = 0;
            for (std::size_t k = 0; k < w; ++k) {
                sum += static_cast<U64>(h[i * w + k]) *
                       static_cast<U64>(f[j * w + k]);
            }
            result[i * n + j] = static_cast<U32>(sum % p);
        }
    }
    return result;
}

void check_gram(const std::vector<double>& h, const std::vector<double>& f,
                std::size_t w, std::size_t n) {
    std::vector<U32> actual{42, 42, 42};
    p10audit::gram(h.data(), f.data(), w, n, actual);
    require(actual == reference_gram(h, f, w, n), "full Gram mismatch");
    ++gram_case_count;
}

// Leibniz expansion is independent of elimination and uses integer modular
// products only. The tested order never exceeds six.
U32 reference_determinant(const std::vector<U32>& matrix, std::size_t n) {
    std::vector<std::size_t> permutation(n);
    std::iota(permutation.begin(), permutation.end(), 0);
    U32 result = 0;
    do {
        U32 product = 1;
        unsigned parity = 0;
        for (std::size_t i = 0; i < n; ++i) {
            product = static_cast<U32>(
                (static_cast<U64>(product) * matrix[i * n + permutation[i]]) % p);
            for (std::size_t j = 0; j < i; ++j) {
                parity ^= static_cast<unsigned>(permutation[j] > permutation[i]);
            }
        }
        result = parity != 0 ? (result + p - product) % p
                             : (result + product) % p;
    } while (std::next_permutation(permutation.begin(), permutation.end()));
    return result;
}

void check_determinant(const std::vector<U32>& matrix, std::size_t n) {
    const auto actual = p10audit::determinant(matrix, n);
    const U32 expected = reference_determinant(matrix, n);
    require(actual.determinant == expected, "determinant mismatch");
    require(actual.nonsingular == (expected != 0), "nonsingularity mismatch");
    require(actual.pivots.size() == actual.pivot_rows.size(), "pivot shape");
    require(!actual.nonsingular || actual.pivots.size() == n, "pivot coverage");
    U32 product = 1;
    for (std::size_t k = 0; k < actual.pivots.size(); ++k) {
        require(actual.pivot_rows[k] >= k && actual.pivot_rows[k] < n,
                "pivot row range");
        require(actual.pivots[k] > 0 && actual.pivots[k] < p,
                "pivot value range");
        product = static_cast<U32>((static_cast<U64>(product) * actual.pivots[k]) % p);
        if (actual.pivot_rows[k] != k) {
            product = p - product;
        }
    }
    require(!actual.nonsingular || product == expected, "pivot determinant product");
    ++determinant_case_count;
}

void check_bound() {
    constexpr U64 product = U64{65520} * 65520;
    static_assert(product == U64{4292870400});
    static_assert(U64{4096} * product == U64{17583597158400});
    static_assert(U64{4096} * product < (U64{1} << 44));
    static_assert(U64{165821} * product == U64{711848062598400});
    static_assert(U64{165821} * product < (U64{1} << 50));
    static_assert(U64{1768} * product == U64{7589794867200});
    static_assert(U64{1768} * product < (U64{1} << 43));
    static_assert(U64{4976} * 4976 == U64{24760576});
    static_assert(U64{4976} * 4975 * 9951 / 6 == U64{41057162600});
    U64 sparse_sum = 0;
    for (std::size_t i = 0; i < 1768; ++i) {
        sparse_sum += U64{65520} * 65520;
    }
    require(sparse_sum == U64{7589794867200}, "synthetic sparse sum bound");
    require(sparse_sum % p == 1768, "synthetic sparse modular sum");
}

void check_gram_case() {
    check_gram({1, 2, 3, 4}, {5, 6, 7, 8}, 2, 2);
    std::vector<U32> gram;
    const std::vector<double> h{1, 2, 3, 4}, f{5, 6, 7, 8};
    p10audit::gram(h.data(), f.data(), 2, 2, gram);
    require(gram == std::vector<U32>{17, 23, 39, 53}, "nonsymmetric layout");

    for (const std::size_t w : std::array<std::size_t, 9>{0, 1, 2, 3, 4095, 4096, 4097, 8192, 8193}) {
        for (const std::size_t n : std::array<std::size_t, 8>{0, 1, 3, 4, 5, 7, 17, 25}) {
            std::vector<double> left(w * n), right(w * n);
            for (std::size_t i = 0; i < w * n; ++i) {
                // Deterministic synthetic constants, unrelated to a physical seed.
                left[i] = static_cast<double>((U64{i} * 37 + 65520) % p);
                right[i] = static_cast<double>((U64{i} * 211 + 1234) % p);
            }
            check_gram(left, right, w, n);
        }
    }
    // The maximal accepted contraction length uses tiny one-column arrays.
    // No physical bank is constructed.
    const std::vector<double> maximum(165821, 65520.0);
    check_gram(maximum, maximum, maximum.size(), 1);
    p10audit::gram(maximum.data(), maximum.data(), maximum.size(), 1, gram);
    require(gram == std::vector<U32>{static_cast<U32>(165821 % p)},
            "maximum positive contraction");
    const std::vector<double> panel(4096, 65520.0);
    check_gram(panel, panel, panel.size(), 1);
}

void check_determinant_case() {
    check_determinant({}, 0);
    check_determinant({0}, 1);
    check_determinant({65520}, 1);
    const std::vector<U32> swapped{0, 1, 0, 1, 1, 0, 0, 0, 3};
    check_determinant(swapped, 3);
    const auto swap = p10audit::determinant(swapped, 3);
    require(swap.determinant == p - 3, "row swap determinant sign");
    require(swap.pivot_rows == std::vector<U32>{1, 1, 2}, "first row selection");
    require(swap.pivots == std::vector<U32>{1, 1, 3}, "unnormalized pivots");
    require(swap.trailing_updates == 0, "zero-leading row skip");
    const std::vector<U32> elimination{0, 2, 3, 4, 5, 6, 7, 8, 10};
    check_determinant(elimination, 3);
    const auto eliminated = p10audit::determinant(elimination, 3);
    require(eliminated.determinant == p - 5, "nonzero elimination determinant");
    require(eliminated.pivot_rows == std::vector<U32>{1, 1, 2}, "elimination pivot row");
    require(eliminated.pivots == std::vector<U32>{4, 2, 24571}, "elimination pivot value");
    require(eliminated.trailing_updates == 3, "nonzero elimination update count");
    const std::vector<U32> singular{0, 1, 2, 2, 3, 4, 4, 5, 6};
    check_determinant(singular, 3);
    const auto zero = p10audit::determinant(singular, 3);
    require(zero.pivot_rows == std::vector<U32>{1, 1}, "singular pivot prefix");
    require(zero.pivots == std::vector<U32>{2, 1}, "singular raw pivots");
    require(zero.trailing_updates == 3, "scalar trailing update count");
    const auto early = p10audit::determinant({0, 1, 0, 0}, 2);
    require(!early.nonsingular && early.determinant == 0 &&
                early.pivots.empty() && early.pivot_rows.empty(),
            "first zero column singularity");
    for (std::size_t n = 1; n <= 6; ++n) {
        for (std::size_t trial = 0; trial < 16; ++trial) {
            std::vector<U32> matrix(n * n);
            U64 state = 17 + 123 * trial + n;
            for (U32& value : matrix) {
                state = (state * 48271) % 2147483647;
                value = static_cast<U32>(state % p);
            }
            if (n > 1 && trial % 4 == 0) {
                std::copy_n(matrix.begin(), n, matrix.begin() + static_cast<std::ptrdiff_t>(n));
            }
            check_determinant(matrix, n);
        }
    }
}

void check_rejection() {
    const double valid = 1.0;
    std::vector<U32> output;
    const std::array<double, 7> bad{
        -1.0, -0.0, 0.5, static_cast<double>(p),
        std::numeric_limits<double>::infinity(),
        -std::numeric_limits<double>::infinity(),
        std::numeric_limits<double>::quiet_NaN()};
    for (const double invalid : bad) {
        rejects<std::invalid_argument>([&] {
            p10audit::gram(&invalid, &valid, 1, 1, output);
        }, "invalid left Gram input accepted");
        rejects<std::invalid_argument>([&] {
            p10audit::gram(&valid, &invalid, 1, 1, output);
        }, "invalid right Gram input accepted");
    }
    rejects<std::invalid_argument>([&] {
        p10audit::gram(nullptr, &valid, 1, 1, output);
    }, "null Gram input accepted");
    rejects<std::length_error>([&] {
        p10audit::gram(&valid, &valid, std::numeric_limits<std::size_t>::max(), 2, output);
    }, "Gram dimension overflow accepted");
    rejects<std::invalid_argument>([] {
        (void)p10audit::determinant({1}, 2);
    }, "determinant shape accepted");
    rejects<std::invalid_argument>([] {
        (void)p10audit::determinant({p}, 1);
    }, "noncanonical determinant accepted");
    rejects<std::length_error>([] {
        (void)p10audit::determinant({}, std::numeric_limits<std::size_t>::max());
    }, "determinant dimension overflow accepted");
    rejects<std::runtime_error>([] {
        (void)p10audit::detail::panel_residue(0.5, 1);
    }, "nonintegral panel accepted");
    rejects<std::runtime_error>([] {
        (void)p10audit::detail::panel_residue(4292870401.0, 1);
    }, "out-of-bound panel accepted");
    require(std::fesetround(FE_DOWNWARD) == 0, "set downward rounding");
    rejects<std::invalid_argument>([&] {
        p10audit::gram(&valid, &valid, 1, 1, output);
    }, "non-nearest rounding accepted");
    require(std::fesetround(FE_TONEAREST) == 0, "restore nearest rounding");
}

void check_launch_failure() {
    constexpr std::size_t w = 17, n = 25;
    const std::vector<double> input(w * n, 1.0);
    std::vector<U32> output;
    output.reserve(n * n);
    std::size_t successful_cases = 0;
    for (long allowed_allocations = 0; allowed_allocations < 16; ++allowed_allocations) {
        synthetic_allocation::budget = allowed_allocations;
        bool failed = false;
        try {
            p10audit::gram(input.data(), input.data(), w, n, output);
        } catch (const std::bad_alloc&) {
            failed = true;
        } catch (...) {
            synthetic_allocation::budget = -1;
            throw;
        }
        synthetic_allocation::budget = -1;
        if (failed) {
            ++launch_failure_case_count;
        } else {
            ++successful_cases;
            require(output == std::vector<U32>(n * n, static_cast<U32>(w)),
                    "launch allocation sweep changed Gram");
        }
        // A fresh complete call after each injected failure exercises reuse.
        p10audit::gram(input.data(), input.data(), w, n, output);
        require(output == std::vector<U32>(n * n, static_cast<U32>(w)),
                "post-failure Gram mismatch");
    }
    require(launch_failure_case_count > 0, "launch allocation failure not exercised");
    require(successful_cases > 0, "launch allocation sweep never completed");
}

} // namespace

int main() {
    try {
        require(std::fesetround(FE_TONEAREST) == 0, "set nearest rounding");
        check_bound();
        check_gram_case();
        check_determinant_case();
        check_rejection();
        check_launch_failure();
        std::cout << "{\"status\":\"pass\",\"scope\":\"synthetic arithmetic only\","
#if defined(__aarch64__) || defined(_M_ARM64)
                  << "\"backend\":\"ordinary binary64 NEON FMA\","
#else
                  << "\"backend\":\"ordinary binary64 scalar FMA\","
#endif
                  << "\"gram_case_count\":" << gram_case_count
                  << ",\"determinant_case_count\":" << determinant_case_count
                  << ",\"launch_failure_case_count\":" << launch_failure_case_count
                  << ",\"assertion_count\":" << assertion_count << "}\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "Synthetic arithmetic validation failed: " << error.what() << '\n';
        return 1;
    }
}
