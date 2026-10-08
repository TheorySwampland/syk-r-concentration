#ifndef P10_SEPTIC27_INDEPENDENT_ARITHMETIC_HPP
#define P10_SEPTIC27_INDEPENDENT_ARITHMETIC_HPP

#if defined(__FAST_MATH__) || \
    (defined(__FINITE_MATH_ONLY__) && __FINITE_MATH_ONLY__ > 0)
#error "The independent p10 audit requires compilation without fast-math."
#endif

#include <algorithm>
#include <array>
#include <cfenv>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <exception>
#include <limits>
#include <stdexcept>
#include <thread>
#include <vector>

#if defined(__aarch64__) || defined(_M_ARM64)
#include <arm_neon.h>
#define P10_AUDIT_HAS_NEON_F64 1
#else
#define P10_AUDIT_HAS_NEON_F64 0
#endif

namespace p10audit {

inline constexpr std::uint32_t P = 65521;

static_assert(std::numeric_limits<double>::is_iec559 &&
              std::numeric_limits<double>::radix == 2 &&
              std::numeric_limits<double>::digits == 53 &&
              std::numeric_limits<double>::max_exponent == 1024,
              "The Gram audit requires IEEE binary64 arithmetic.");

struct DetResult {
    bool nonsingular;
    std::uint32_t determinant;
    // At step k, exchange current rows k and pivot_rows[k]. Equal indices
    // mean no exchange. Pivots are the entries after that exchange and before
    // elimination. A singular result retains only the successful steps.
    std::vector<std::uint32_t> pivot_rows, pivots;
    // Number of scalar trailing entries actually updated; zero-leading rows
    // are skipped, and setting their pivot-column entry to zero is not counted.
    std::uint64_t trailing_updates;
};

namespace detail {

inline std::size_t checked_product(std::size_t a, std::size_t b) {
    if (b != 0 && a > std::numeric_limits<std::size_t>::max() / b) {
        throw std::length_error("p10 audit dimension product overflow");
    }
    return a * b;
}

inline std::uint32_t multiply(std::uint32_t a, std::uint32_t b) {
    return static_cast<std::uint32_t>(
        (static_cast<std::uint64_t>(a) * b) % P);
}

// P is prime. This routine is called only on a nonzero canonical residue.
inline std::uint32_t inverse_pow(std::uint32_t a) {
    std::uint32_t result = 1;
    std::uint32_t exponent = P - 2;
    while (exponent != 0) {
        if ((exponent & 1U) != 0) {
            result = multiply(result, a);
        }
        a = multiply(a, a);
        exponent >>= 1U;
    }
    return result;
}

inline constexpr std::size_t panel_rows = 4096;
inline constexpr std::size_t tile_size = 4;
inline constexpr std::uint64_t maximum_product =
    static_cast<std::uint64_t>(P - 1) * (P - 1);
static_assert(panel_rows * maximum_product < (std::uint64_t{1} << 44));
static_assert(std::uint64_t{165821} * maximum_product ==
              std::uint64_t{711848062598400});
static_assert(std::uint64_t{165821} * maximum_product <
              (std::uint64_t{1} << 50));

inline void require_canonical(const double* values, std::size_t count) {
    if (count != 0 && values == nullptr) {
        throw std::invalid_argument("p10 audit null Gram input");
    }
    for (std::size_t i = 0; i < count; ++i) {
        const double value = values[i];
        if (!std::isfinite(value) || std::signbit(value) || value < 0.0 ||
            value > static_cast<double>(P - 1) ||
            std::floor(value) != value) {
            throw std::invalid_argument(
                "p10 audit Gram input is not a canonical integer");
        }
    }
}

inline std::uint32_t panel_residue(double sum, std::size_t rows) {
    const std::uint64_t bound = rows * maximum_product;
    if (!std::isfinite(sum) || sum < 0.0 ||
        sum > static_cast<double>(bound)) {
        throw std::runtime_error("p10 audit Gram panel sum outside bound");
    }
    // The bound makes this conversion defined. The round trip checks that the
    // computed binary64 value is an integer before reducing it modulo P.
    const std::uint64_t integer = static_cast<std::uint64_t>(sum);
    if (static_cast<double>(integer) != sum) {
        throw std::runtime_error("p10 audit nonintegral Gram panel sum");
    }
    return static_cast<std::uint32_t>(integer % P);
}

inline void add_residue(std::uint32_t& target, std::uint32_t value) {
    const std::uint32_t sum = target + value;
    target = sum >= P ? sum - P : sum;
}

} // namespace detail

// Exact row-major forward elimination over F_P. The by-value argument is the
// private matrix copy. Row selection is always the first nonzero row at or
// below the current diagonal; there are no column swaps or backend calls.
inline DetResult determinant(std::vector<std::uint32_t> matrix,
                             std::size_t n) {
    if (matrix.size() != detail::checked_product(n, n)) {
        throw std::invalid_argument("p10 audit determinant shape mismatch");
    }
    if (n > std::numeric_limits<std::uint32_t>::max()) {
        throw std::length_error("p10 audit pivot row exceeds uint32 range");
    }
    for (const std::uint32_t entry : matrix) {
        if (entry >= P) {
            throw std::invalid_argument(
                "p10 audit determinant input is not canonical");
        }
    }

    DetResult result{true, 1, {}, {}, 0};
    result.pivot_rows.reserve(n);
    result.pivots.reserve(n);
    for (std::size_t k = 0; k < n; ++k) {
        std::size_t pivot_row = k;
        while (pivot_row < n && matrix[pivot_row * n + k] == 0) {
            ++pivot_row;
        }
        if (pivot_row == n) {
            result.nonsingular = false;
            result.determinant = 0;
            return result;
        }
        result.pivot_rows.push_back(static_cast<std::uint32_t>(pivot_row));
        if (pivot_row != k) {
            for (std::size_t j = 0; j < n; ++j) {
                std::swap(matrix[k * n + j], matrix[pivot_row * n + j]);
            }
            result.determinant = P - result.determinant;
        }
        const std::uint32_t pivot = matrix[k * n + k];
        result.pivots.push_back(pivot);
        result.determinant = detail::multiply(result.determinant, pivot);
        const std::uint32_t inverse = detail::inverse_pow(pivot);
        for (std::size_t i = k + 1; i < n; ++i) {
            const std::uint32_t leading = matrix[i * n + k];
            if (leading == 0) {
                continue;
            }
            const std::uint32_t factor = detail::multiply(leading, inverse);
            const std::size_t width = n - k - 1;
            if (width > std::numeric_limits<std::uint64_t>::max() -
                            result.trailing_updates) {
                throw std::overflow_error("p10 audit update count overflow");
            }
            result.trailing_updates += width;
            matrix[i * n + k] = 0;
            for (std::size_t j = k + 1; j < n; ++j) {
                const std::uint32_t product =
                    detail::multiply(factor, matrix[k * n + j]);
                std::uint32_t& entry = matrix[i * n + j];
                entry = entry >= product ? entry - product
                                         : entry + P - product;
            }
        }
    }
    return result;
}

// H and F are complete w-by-n column-major arrays of canonical binary64
// integers. B is overwritten with ALL n-by-n row-major entries of H^T F mod P.
// Every product is a nonnegative integer < 2^32. In each 4096-row panel every
// lane sum and final sum is < 2^44, hence every explicit FMA and final addition
// is exact in binary64. Panels are reduced and added in F_P. In particular the
// physical upper bound w <= 165821 also gives a full unreduced dot sum < 2^50;
// panel reduction does not depend on imposing that particular w bound.
// Build without fast-math (recommended: -fno-fast-math -ffp-contract=off).
// The caller sets FE_TONEAREST; every worker checks its own rounding mode.
// Up to four workers own disjoint 4-row output tile groups. Every entry keeps
// the original increasing panel order and the same even/odd lane FMA order.
// Inputs and B are shared without copies; all started workers join before an
// exception is rethrown. No BLAS or other matrix backend is used.
inline void gram(const double* H, const double* F, std::size_t w,
                 std::size_t n, std::vector<std::uint32_t>& B) {
    if (std::fegetround() != FE_TONEAREST) {
        throw std::invalid_argument("p10 audit requires FE_TONEAREST");
    }
    const std::size_t input_size = detail::checked_product(w, n);
    const std::size_t output_size = detail::checked_product(n, n);
    detail::require_canonical(H, input_size);
    detail::require_canonical(F, input_size);
    B.assign(output_size, 0);
    if (n == 0 || w == 0) {
        return;
    }

    const std::size_t tile_groups = n / detail::tile_size +
                                    static_cast<std::size_t>(n % detail::tile_size != 0);
    const std::size_t workers = std::min(std::size_t{4}, tile_groups);
    std::array<std::exception_ptr, 4> failure{};
    const auto run_worker = [&](std::size_t worker) noexcept {
        try {
            if (std::fegetround() != FE_TONEAREST) {
                throw std::invalid_argument("p10 audit worker requires FE_TONEAREST");
            }
            for (std::size_t begin = 0; begin < w;) {
                const std::size_t rows = std::min(detail::panel_rows, w - begin);
                const std::size_t paired_end = begin + rows - rows % 2;
                for (std::size_t i0 = worker * detail::tile_size; i0 < n;
                     i0 += workers * detail::tile_size) {
                    const std::size_t height = std::min(detail::tile_size, n - i0);
                    for (std::size_t j0 = 0; j0 < n;) {
                        const std::size_t width = std::min(detail::tile_size, n - j0);
#if P10_AUDIT_HAS_NEON_F64
                        float64x2_t accum[detail::tile_size][detail::tile_size];
                        for (std::size_t i = 0; i < height; ++i) {
                            for (std::size_t j = 0; j < width; ++j) {
                                accum[i][j] = vdupq_n_f64(0.0);
                            }
                        }
                        for (std::size_t k = begin; k < paired_end; k += 2) {
                            float64x2_t h[detail::tile_size], f[detail::tile_size];
                            for (std::size_t i = 0; i < height; ++i) {
                                h[i] = vld1q_f64(H + (i0 + i) * w + k);
                            }
                            for (std::size_t j = 0; j < width; ++j) {
                                f[j] = vld1q_f64(F + (j0 + j) * w + k);
                            }
                            for (std::size_t i = 0; i < height; ++i) {
                                for (std::size_t j = 0; j < width; ++j) {
                                    accum[i][j] = vfmaq_f64(accum[i][j], h[i], f[j]);
                                }
                            }
                        }
                        for (std::size_t i = 0; i < height; ++i) {
                            for (std::size_t j = 0; j < width; ++j) {
                                double sum = vaddvq_f64(accum[i][j]);
                                if ((rows & 1U) != 0) {
                                    sum = std::fma(H[(i0 + i) * w + paired_end],
                                                   F[(j0 + j) * w + paired_end], sum);
                                }
                                detail::add_residue(
                                    B[(i0 + i) * n + j0 + j],
                                    detail::panel_residue(sum, rows));
                            }
                        }
#else
                        // The same even/odd contracted-coordinate partition as the
                        // NEON lanes, with explicit scalar FMA on each independent dot.
                        double even[detail::tile_size][detail::tile_size] = {};
                        double odd[detail::tile_size][detail::tile_size] = {};
                        for (std::size_t k = begin; k < paired_end; k += 2) {
                            for (std::size_t i = 0; i < height; ++i) {
                                for (std::size_t j = 0; j < width; ++j) {
                                    even[i][j] = std::fma(H[(i0 + i) * w + k],
                                                          F[(j0 + j) * w + k],
                                                          even[i][j]);
                                    odd[i][j] = std::fma(H[(i0 + i) * w + k + 1],
                                                         F[(j0 + j) * w + k + 1],
                                                         odd[i][j]);
                                }
                            }
                        }
                        for (std::size_t i = 0; i < height; ++i) {
                            for (std::size_t j = 0; j < width; ++j) {
                                double sum = even[i][j] + odd[i][j];
                                if ((rows & 1U) != 0) {
                                    sum = std::fma(H[(i0 + i) * w + paired_end],
                                                   F[(j0 + j) * w + paired_end], sum);
                                }
                                detail::add_residue(
                                    B[(i0 + i) * n + j0 + j],
                                    detail::panel_residue(sum, rows));
                            }
                        }
#endif
                        j0 += width;
                    }
                }
                begin += rows;
            }
        } catch (...) {
            // Each slot has exactly one writer and is read only after joining.
            failure[worker] = std::current_exception();
        }
    };
    std::array<std::thread, 3> thread;
    std::size_t started = 0;
    try {
        for (std::size_t worker = 1; worker < workers; ++worker) {
            thread[started] = std::thread(run_worker, worker);
            ++started;
        }
    } catch (...) {
        for (std::size_t k = 0; k < started; ++k) {
            thread[k].join();
        }
        throw;
    }
    run_worker(0);
    for (std::size_t k = 0; k < started; ++k) {
        thread[k].join();
    }
    for (std::size_t worker = 0; worker < workers; ++worker) {
        if (failure[worker]) {
            std::rethrow_exception(failure[worker]);
        }
    }
}

} // namespace p10audit

#undef P10_AUDIT_HAS_NEON_F64
#endif // P10_SEPTIC27_INDEPENDENT_ARITHMETIC_HPP
