#ifndef STRONG_SEPTIC27_SL2_DEGREE_TEN_BACKEND_HPP
#define STRONG_SEPTIC27_SL2_DEGREE_TEN_BACKEND_HPP

// Implementation only. This header does not generate or read physical data.
// Required build flags: -O3 -std=c++20 -fno-fast-math -ffp-contract=off.
// The explicit intrinsics/std::fma below remain fused with contraction disabled.
#if defined(__FAST_MATH__)
#error "The exact binary64 backend forbids fast-math."
#endif
#if defined(__FINITE_MATH_ONLY__) && __FINITE_MATH_ONLY__ > 0
#error "The exact binary64 backend requires ordinary IEEE floating semantics."
#endif

#include <algorithm>
#include <array>
#include <cfenv>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <limits>
#include <stdexcept>
#include <thread>
#include <vector>

#if defined(__aarch64__) && !defined(SEPTIC27_P10_BACKEND_FORCE_PORTABLE)
#include <arm_neon.h>
#define SEPTIC27_P10_BACKEND_HAS_NEON 1
#else
#define SEPTIC27_P10_BACKEND_HAS_NEON 0
#endif

namespace septic27_p10_backend {

inline constexpr std::size_t max_w = 165821;
inline constexpr std::size_t max_n = 4976;
inline constexpr std::uint64_t max_residue = 65520;
inline constexpr std::uint64_t max_dot =
    max_w * max_residue * max_residue;
inline constexpr std::size_t mr = 4;
inline constexpr std::size_t nr = 8;
inline constexpr std::size_t mc = 128;
inline constexpr std::size_t nc = 128;
inline constexpr std::size_t kc = 256;
inline constexpr std::size_t packing_bytes_per_worker = (mc + nc) * kc * sizeof(double);
inline constexpr std::size_t fixed_worker_count = 4;
inline constexpr std::size_t packing_bytes = fixed_worker_count * packing_bytes_per_worker;

static_assert(sizeof(double) == 8 && std::numeric_limits<double>::is_iec559 &&
              std::numeric_limits<double>::radix == 2 &&
              std::numeric_limits<double>::digits == 53);
static_assert(max_dot == 711848062598400ULL && max_dot < (1ULL << 50));
static_assert(mc % mr == 0 && nc % nr == 0);

inline constexpr const char* backend_name() noexcept {
#if SEPTIC27_P10_BACKEND_HAS_NEON
    return "aarch64-neon-vfmaq-f64-4x8";
#else
    return "portable-std-fma-binary64-4x8";
#endif
}

inline constexpr bool has_neon_backend() noexcept {
    return SEPTIC27_P10_BACKEND_HAS_NEON != 0;
}

inline constexpr std::size_t worker_count() noexcept { return fixed_worker_count; }

namespace detail {

inline bool overlaps(const void* a, std::size_t a_bytes,
                     const void* b, std::size_t b_bytes) noexcept {
    if (a_bytes == 0 || b_bytes == 0) return false;
    const auto x = reinterpret_cast<std::uintptr_t>(a);
    const auto y = reinterpret_cast<std::uintptr_t>(b);
    return x <= y ? y - x < a_bytes : x - y < b_bytes;
}

inline void check_residues(const double* data, std::size_t count) {
    for (std::size_t i = 0; i < count; ++i) {
        const double x = data[i];
        if (!(x >= 0.0 && x <= static_cast<double>(max_residue)) ||
            std::trunc(x) != x || std::signbit(x)) {
            throw std::invalid_argument("Gram input is not a canonical binary64 residue");
        }
    }
}

// Pack row-major source rows into contiguous groups of width mr or nr.
// Zero padding contributes zero products only; source values are not changed.
template <std::size_t Width>
inline void pack_panel(const double* source, std::size_t stride,
                       std::size_t rows, std::size_t columns, double* packed) {
    const std::size_t groups = (columns + Width - 1) / Width;
    for (std::size_t g = 0; g < groups; ++g) {
        const std::size_t start = g * Width;
        const std::size_t valid = std::min(Width, columns - start);
        double* target = packed + g * rows * Width;
        for (std::size_t r = 0; r < rows; ++r) {
            const double* input = source + r * stride + start;
            for (std::size_t c = 0; c < valid; ++c) target[c] = input[c];
            for (std::size_t c = valid; c < Width; ++c) target[c] = 0.0;
            target += Width;
        }
    }
}

// B is a full 4-by-8 tile, initially +0 or a previously accumulated
// nonnegative partial sum. Each lane executes one ordinary binary64 FMA
// per contracted row. No lane reduction, subtraction, or mixed precision.
inline void kernel_4x8(const double* h, const double* f, std::size_t rows,
                       double* b, std::size_t stride) {
#if SEPTIC27_P10_BACKEND_HAS_NEON
    float64x2_t c00 = vld1q_f64(b),              c01 = vld1q_f64(b + 2);
    float64x2_t c02 = vld1q_f64(b + 4),          c03 = vld1q_f64(b + 6);
    float64x2_t c10 = vld1q_f64(b + stride),     c11 = vld1q_f64(b + stride + 2);
    float64x2_t c12 = vld1q_f64(b + stride + 4), c13 = vld1q_f64(b + stride + 6);
    float64x2_t c20 = vld1q_f64(b + 2 * stride), c21 = vld1q_f64(b + 2 * stride + 2);
    float64x2_t c22 = vld1q_f64(b + 2 * stride + 4), c23 = vld1q_f64(b + 2 * stride + 6);
    float64x2_t c30 = vld1q_f64(b + 3 * stride), c31 = vld1q_f64(b + 3 * stride + 2);
    float64x2_t c32 = vld1q_f64(b + 3 * stride + 4), c33 = vld1q_f64(b + 3 * stride + 6);
    for (std::size_t r = 0; r < rows; ++r, h += mr, f += nr) {
        const float64x2_t f0 = vld1q_f64(f),     f1 = vld1q_f64(f + 2);
        const float64x2_t f2 = vld1q_f64(f + 4), f3 = vld1q_f64(f + 6);
        const float64x2_t h0 = vdupq_n_f64(h[0]), h1 = vdupq_n_f64(h[1]);
        const float64x2_t h2 = vdupq_n_f64(h[2]), h3 = vdupq_n_f64(h[3]);
        c00 = vfmaq_f64(c00, h0, f0); c01 = vfmaq_f64(c01, h0, f1);
        c02 = vfmaq_f64(c02, h0, f2); c03 = vfmaq_f64(c03, h0, f3);
        c10 = vfmaq_f64(c10, h1, f0); c11 = vfmaq_f64(c11, h1, f1);
        c12 = vfmaq_f64(c12, h1, f2); c13 = vfmaq_f64(c13, h1, f3);
        c20 = vfmaq_f64(c20, h2, f0); c21 = vfmaq_f64(c21, h2, f1);
        c22 = vfmaq_f64(c22, h2, f2); c23 = vfmaq_f64(c23, h2, f3);
        c30 = vfmaq_f64(c30, h3, f0); c31 = vfmaq_f64(c31, h3, f1);
        c32 = vfmaq_f64(c32, h3, f2); c33 = vfmaq_f64(c33, h3, f3);
    }
    vst1q_f64(b, c00);              vst1q_f64(b + 2, c01);
    vst1q_f64(b + 4, c02);          vst1q_f64(b + 6, c03);
    vst1q_f64(b + stride, c10);     vst1q_f64(b + stride + 2, c11);
    vst1q_f64(b + stride + 4, c12); vst1q_f64(b + stride + 6, c13);
    vst1q_f64(b + 2 * stride, c20);     vst1q_f64(b + 2 * stride + 2, c21);
    vst1q_f64(b + 2 * stride + 4, c22); vst1q_f64(b + 2 * stride + 6, c23);
    vst1q_f64(b + 3 * stride, c30);     vst1q_f64(b + 3 * stride + 2, c31);
    vst1q_f64(b + 3 * stride + 4, c32); vst1q_f64(b + 3 * stride + 6, c33);
#else
    for (std::size_t a = 0; a < mr; ++a) {
        for (std::size_t c = 0; c < nr; ++c) {
            double z = b[a * stride + c];
            for (std::size_t r = 0; r < rows; ++r)
                z = std::fma(h[r * mr + a], f[r * nr + c], z);
            b[a * stride + c] = z;
        }
    }
#endif
}

}  // namespace detail

// H and F are row-major w-by-n matrices of canonical double residues.
// B is a disjoint row-major n-by-n output (alpha=1, beta=0), and receives
// the complete unreduced integer H^T F. H and F may alias each other.
// The caller converts each output to int64 and reduces modulo 65521.
// Every positive partial sum is bounded by max_dot < 2^50, so every FMA
// is an exactly represented integer. This includes accumulation across
// contracted-row panels. Input checks are complete, not sampled.
// Four fixed workers own disjoint 128-row output tiles. Worker 0 uses the
// calling thread. Each worker follows contracted rows in increasing order,
// so scheduling does not change any dot product's accumulation order.
// Scratch is packing_bytes=2097152 bytes plus four 256-byte tail tiles,
// container/stack overhead, and three std::thread runtime stacks.
inline void gram_exact(const double* H, const double* F, std::size_t w,
                       std::size_t n, double* B) {
    if (w > max_w || n > max_n)
        throw std::invalid_argument("Gram shape exceeds the frozen binary64 contract");
    if (std::fegetround() != FE_TONEAREST)
        throw std::invalid_argument("Gram backend requires round-to-nearest");
    if (n == 0) return;
    if (B == nullptr || (w != 0 && (H == nullptr || F == nullptr)))
        throw std::invalid_argument("Gram received a null nonempty array");
    const std::size_t input_count = w * n;
    const std::size_t output_count = n * n;
    if (detail::overlaps(H, input_count * sizeof(double), B, output_count * sizeof(double)) ||
        detail::overlaps(F, input_count * sizeof(double), B, output_count * sizeof(double)))
        throw std::invalid_argument("Gram output must not alias an input");
    detail::check_residues(H, input_count);
    detail::check_residues(F, input_count);
    std::fill_n(B, output_count, 0.0);
    if (w == 0) return;

    std::array<std::vector<double>, fixed_worker_count> h_workspace;
    std::array<std::vector<double>, fixed_worker_count> f_workspace;
    for (std::size_t worker = 0; worker < fixed_worker_count; ++worker) {
        h_workspace[worker].resize(mc * kc);
        f_workspace[worker].resize(nc * kc);
    }
    const auto work = [&](std::size_t worker) noexcept {
      auto& packed_h = h_workspace[worker];
      auto& packed_f = f_workspace[worker];
      for (std::size_t j0 = 0; j0 < n; j0 += nc) {
        const std::size_t columns = std::min(nc, n - j0);
        for (std::size_t r0 = 0; r0 < w; r0 += kc) {
            const std::size_t rows = std::min(kc, w - r0);
            detail::pack_panel<nr>(F + r0 * n + j0, n, rows, columns, packed_f.data());
            for (std::size_t i0 = worker * mc; i0 < n; i0 += fixed_worker_count * mc) {
                const std::size_t height = std::min(mc, n - i0);
                detail::pack_panel<mr>(H + r0 * n + i0, n, rows, height, packed_h.data());
                for (std::size_t a = 0; a < height; a += mr) {
                    const double* h = packed_h.data() + (a / mr) * rows * mr;
                    for (std::size_t c = 0; c < columns; c += nr) {
                        const double* f = packed_f.data() + (c / nr) * rows * nr;
                        double* target = B + (i0 + a) * n + j0 + c;
                        const std::size_t valid_a = std::min(mr, height - a);
                        const std::size_t valid_c = std::min(nr, columns - c);
                        if (valid_a == mr && valid_c == nr) {
                            detail::kernel_4x8(h, f, rows, target, n);
                        } else {
                            alignas(64) double tail[mr * nr]{};
                            for (std::size_t u = 0; u < valid_a; ++u)
                                std::copy_n(target + u * n, valid_c, tail + u * nr);
                            detail::kernel_4x8(h, f, rows, tail, nr);
                            for (std::size_t u = 0; u < valid_a; ++u)
                                std::copy_n(tail + u * nr, valid_c, target + u * n);
                        }
                    }
                }
            }
        }
      }
    };
    std::array<std::thread, fixed_worker_count - 1> threads;
    try {
        for (std::size_t worker = 1; worker < fixed_worker_count; ++worker)
            threads[worker - 1] = std::thread(work, worker);
    } catch (...) {
        for (auto& thread : threads) if (thread.joinable()) thread.join();
        throw;
    }
    work(0);
    for (auto& thread : threads) thread.join();
}

}  // namespace septic27_p10_backend

#endif
