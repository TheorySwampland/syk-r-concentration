#ifndef NONIC_PLUQ_OPERATOR_ARITHMETIC_HPP
#define NONIC_PLUQ_OPERATOR_ARITHMETIC_HPP

// Include after the native FFLAS declarations. This checker performs no native
// field arithmetic: every probe product and residual is an integer modulo 251.
// A passing two-probe action comparison is diagnostic evidence, not a complete
// verification of every output entry.
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace NonicOperator {

struct ArithmeticSnapshot {
    std::string name;
    std::size_t rows = 0, cols = 0, source_lda = 0;
    // Logical rows packed without padding, preserving the original float bytes.
    std::vector<float> raw;
};

struct ArithmeticProbe {
    std::vector<std::uint16_t> vector, expected, actual, residual;
    std::size_t nonzero_count = 0;
};

class ArithmeticState {
public:
    std::string operation;
    std::size_t m = 0, n = 0, k = 0;
    bool transpose_a = false, transpose_b = false;
    bool left = true, upper = false, unit = false;
    float alpha_raw = 0, beta_raw = 0;
    std::uint16_t alpha = 0, beta = 0;
    ArithmeticSnapshot a, b, c, after;
    std::array<ArithmeticProbe, 2> probes;
    bool checked = false, passed = false, valid = true;
    std::string error;

    static ArithmeticState prepare_gemm(
        FFLAS::FFLAS_TRANSPOSE ta, FFLAS::FFLAS_TRANSPOSE tb,
        std::size_t rows, std::size_t cols, std::size_t inner,
        float scale_a, const float* pa, std::size_t lda,
        const float* pb, std::size_t ldb,
        float scale_c, const float* pc, std::size_t ldc)
    {
        ArithmeticState s;
        s.operation = "fgemm";
        s.m = rows; s.n = cols; s.k = inner;
        s.transpose_a = ta != FFLAS::FflasNoTrans;
        s.transpose_b = tb != FFLAS::FflasNoTrans;
        s.alpha_raw = scale_a; s.beta_raw = scale_c;
        s.a = snapshot("A_before", pa, s.transpose_a ? inner : rows,
                       s.transpose_a ? rows : inner, lda);
        s.b = snapshot("B_before", pb, s.transpose_b ? cols : inner,
                       s.transpose_b ? inner : cols, ldb);
        s.c = snapshot("C_before", pc, rows, cols, ldc);
        s.initialize();
        if (s.valid) {
            for (auto& p : s.probes) {
                const auto bv = s.multiply(s.b, s.transpose_b, p.vector);
                auto abv = s.multiply(s.a, s.transpose_a, bv);
                const auto cv = s.multiply(s.c, false, p.vector);
                p.expected.resize(rows);
                for (std::size_t i = 0; i < rows; ++i)
                    p.expected[i] = (std::uint32_t(s.alpha) * abv[i]
                                   + std::uint32_t(s.beta) * cv[i]) % prime;
            }
        }
        return s;
    }

    template<class Field>
    static ArithmeticState prepare_gemm(
        const Field&, FFLAS::FFLAS_TRANSPOSE ta, FFLAS::FFLAS_TRANSPOSE tb,
        std::size_t rows, std::size_t cols, std::size_t inner,
        float scale_a, const float* pa, std::size_t lda,
        const float* pb, std::size_t ldb,
        float scale_c, const float* pc, std::size_t ldc)
    {
        return prepare_gemm(ta, tb, rows, cols, inner, scale_a, pa, lda,
                            pb, ldb, scale_c, pc, ldc);
    }

    static ArithmeticState prepare_trsm(
        FFLAS::FFLAS_SIDE side, FFLAS::FFLAS_UPLO uplo,
        FFLAS::FFLAS_TRANSPOSE trans, FFLAS::FFLAS_DIAG diag,
        std::size_t rows, std::size_t cols, float scale,
        const float* pa, std::size_t lda, const float* pb, std::size_t ldb)
    {
        ArithmeticState s;
        s.operation = "ftrsm"; s.m = rows; s.n = cols;
        s.left = side == FFLAS::FflasLeft;
        s.upper = uplo == FFLAS::FflasUpper;
        s.unit = diag == FFLAS::FflasUnit;
        s.transpose_a = trans != FFLAS::FflasNoTrans;
        s.k = s.left ? rows : cols;
        s.alpha_raw = scale;
        s.a = snapshot("A_before", pa, s.k, s.k, lda);
        s.b = snapshot("B_before", pb, rows, cols, ldb);
        s.initialize();
        if (s.valid) {
            for (auto& p : s.probes) {
                p.expected = s.multiply(s.b, false, p.vector);
                for (auto& value : p.expected)
                    value = std::uint32_t(s.alpha) * value % prime;
            }
        }
        return s;
    }

    template<class Field>
    static ArithmeticState prepare_trsm(
        const Field&, FFLAS::FFLAS_SIDE side, FFLAS::FFLAS_UPLO uplo,
        FFLAS::FFLAS_TRANSPOSE trans, FFLAS::FFLAS_DIAG diag,
        std::size_t rows, std::size_t cols, float scale,
        const float* pa, std::size_t lda, const float* pb, std::size_t ldb)
    {
        return prepare_trsm(side, uplo, trans, diag, rows, cols, scale,
                            pa, lda, pb, ldb);
    }

    bool check_after(const float* output, std::size_t ld)
    {
        // Save first, including nonintegral or nonfinite faulty native outputs.
        after = snapshot(operation == "fgemm" ? "C_after" : "B_after",
                         output, m, n, ld);
        checked = true;
        passed = false;
        validate(after);
        if (!valid) return false;
        bool all_zero = true;
        for (auto& p : probes) {
            if (operation == "fgemm") {
                p.actual = multiply(after, false, p.vector);
            } else if (left) {
                const auto xv = multiply(after, false, p.vector);
                p.actual = triangular_multiply(xv);
            } else {
                const auto av = triangular_multiply(p.vector);
                p.actual = multiply(after, false, av);
            }
            p.residual.resize(m);
            p.nonzero_count = 0;
            for (std::size_t i = 0; i < m; ++i) {
                p.residual[i] = (unsigned(p.actual[i]) + prime
                                - unsigned(p.expected[i])) % prime;
                if (p.residual[i] != 0) ++p.nonzero_count;
            }
            if (p.nonzero_count != 0) all_zero = false;
        }
        passed = all_zero;
        return passed;
    }

private:
    static constexpr unsigned prime = 251;

    static ArithmeticSnapshot snapshot(const std::string& name,
                                        const float* p, std::size_t rows,
                                        std::size_t cols, std::size_t ld)
    {
        if (cols != 0 && rows > std::numeric_limits<std::size_t>::max() / cols)
            throw std::overflow_error("Arithmetic snapshot size overflow");
        if (rows && cols && (!p || ld < cols))
            throw std::invalid_argument("Invalid arithmetic snapshot layout");
        ArithmeticSnapshot s;
        s.name = name; s.rows = rows; s.cols = cols; s.source_lda = ld;
        s.raw.resize(rows * cols);
        for (std::size_t i = 0; i < rows && cols; ++i)
            std::memcpy(s.raw.data() + i * cols, p + i * ld,
                        cols * sizeof(float));
        return s;
    }

    static bool representable(float value)
    {
        // Strict finite integral int32 range permits exact conversion and
        // integer reduction. float(INT32_MAX) itself rounds beyond the range.
        const double d = value;
        return std::isfinite(d) && std::trunc(d) == d
            && d >= std::numeric_limits<std::int32_t>::min()
            && d <= std::numeric_limits<std::int32_t>::max();
    }

    static std::uint16_t residue(float value)
    {
        const auto v = static_cast<std::int64_t>(value);
        const auto r = v % static_cast<std::int64_t>(prime);
        return static_cast<std::uint16_t>(r < 0 ? r + prime : r);
    }

    void validate(const ArithmeticSnapshot& s)
    {
        for (std::size_t i = 0; i < s.raw.size(); ++i) {
            if (!representable(s.raw[i])) {
                valid = false;
                if (error.empty())
                    error = s.name + " has a nonfinite, nonintegral, or "
                        "out-of-int32 entry at packed index " + std::to_string(i);
                return;
            }
        }
    }

    static std::uint64_t random_word(std::uint64_t& state)
    {
        state += UINT64_C(0x9e3779b97f4a7c15);
        std::uint64_t z = state;
        z = (z ^ (z >> 30)) * UINT64_C(0xbf58476d1ce4e5b9);
        z = (z ^ (z >> 27)) * UINT64_C(0x94d049bb133111eb);
        return z ^ (z >> 31);
    }

    void initialize()
    {
        validate(a); validate(b); validate(c);
        if (!representable(alpha_raw) || !representable(beta_raw)) {
            valid = false;
            if (error.empty()) error = "Invalid arithmetic scalar";
        }
        if (!valid) return;
        alpha = residue(alpha_raw); beta = residue(beta_raw);
        for (std::size_t h = 0; h < probes.size(); ++h) {
            auto& p = probes[h];
            p.vector.resize(n);
            std::uint64_t seed = h == 0 ? UINT64_C(0x6e6f6e69632d3031)
                                       : UINT64_C(0x6e6f6e69632d3032);
            for (auto& x : p.vector) x = random_word(seed) % prime;
            if (n) p.vector[0] = 1;
        }
    }

    static std::vector<std::uint16_t> multiply(
        const ArithmeticSnapshot& s, bool trans,
        const std::vector<std::uint16_t>& v)
    {
        const std::size_t rows = trans ? s.cols : s.rows;
        const std::size_t cols = trans ? s.rows : s.cols;
        if (v.size() != cols)
            throw std::logic_error("Arithmetic probe dimension mismatch");
        std::vector<std::uint16_t> out(rows, 0);
        for (std::size_t i = 0; i < rows; ++i) {
            std::uint64_t sum = 0;
            for (std::size_t j = 0; j < cols; ++j) {
                const auto pos = trans ? j * s.cols + i : i * s.cols + j;
                sum += std::uint64_t(residue(s.raw[pos])) * v[j];
                // At most 4096 products of 250^2 between reductions.
                if ((j & 4095) == 4095) sum %= prime;
            }
            out[i] = sum % prime;
        }
        return out;
    }

    std::vector<std::uint16_t> triangular_multiply(
        const std::vector<std::uint16_t>& v) const
    {
        if (v.size() != k)
            throw std::logic_error("Triangular arithmetic probe mismatch");
        std::vector<std::uint16_t> out(k, 0);
        for (std::size_t i = 0; i < k; ++i) {
            std::uint64_t sum = 0;
            for (std::size_t j = 0; j < k; ++j) {
                const std::size_t r = transpose_a ? j : i;
                const std::size_t ccol = transpose_a ? i : j;
                if ((upper && r <= ccol) || (!upper && r >= ccol)) {
                    const auto value = unit && r == ccol
                        ? std::uint16_t(1) : residue(a.raw[r * k + ccol]);
                    sum += std::uint64_t(value) * v[j];
                }
                if ((j & 4095) == 4095) sum %= prime;
            }
            out[i] = sum % prime;
        }
        return out;
    }
};

} // namespace NonicOperator
#endif
