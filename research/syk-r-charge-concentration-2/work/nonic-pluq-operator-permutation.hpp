#ifndef NONIC_PLUQ_OPERATOR_PERMUTATION_HPP
#define NONIC_PLUQ_OPERATOR_PERMUTATION_HPP

#include <algorithm>
#include <cstddef>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace NonicOperator {

using Order = std::vector<std::size_t>;

// Every returned order uses order[destination] = source. This header has no
// dependency on FFLAS, FFPACK, Givaro, or a numerical backend.
namespace detail {

inline Order identity_order(std::size_t count)
{
    Order order(count);
    std::iota(order.begin(), order.end(), std::size_t{0});
    return order;
}

inline void require(bool condition, const char* message)
{
    if (!condition) {
        throw std::invalid_argument(message);
    }
}

inline void append_range(Order& order, std::size_t begin, std::size_t end)
{
    for (std::size_t index = begin; index < end; ++index) {
        order.push_back(index);
    }
}

} // namespace detail

// The booleans mean left = (side == FflasLeft) and
// transpose = (trans == FflasTrans). Do not pass raw enum values.
// count is the full permutation dimension, not applyP's orthogonal extent M.
// Only P[ibeg:iend] is read; each pivot is relative to the full dimension.
inline Order apply_order(bool left, bool transpose, std::size_t count,
                         std::size_t ibeg, std::size_t iend,
                         const std::size_t* pivots)
{
    detail::require(ibeg <= iend && iend <= count,
                    "apply_order: invalid pivot interval");
    detail::require(ibeg == iend || pivots != nullptr,
                    "apply_order: null pivot array");
    for (std::size_t index = ibeg; index < iend; ++index) {
        detail::require(pivots[index] < count,
                        "apply_order: pivot outside permutation dimension");
    }

    Order order = detail::identity_order(count);
    if (left != transpose) {
        for (std::size_t index = ibeg; index < iend; ++index) {
            std::swap(order[index], order[pivots[index]]);
        }
    } else {
        for (std::size_t index = iend; index > ibeg;) {
            --index;
            std::swap(order[index], order[pivots[index]]);
        }
    }
    return order;
}

inline Order math_from_lapack(const std::size_t* pivots, std::size_t n)
{
    return apply_order(true, false, n, 0, n, pivots);
}

// P1 has n LAPACK pivot entries; P2 has n-r entries. The result is the
// source-index map for P1 followed by the embedded tail permutation P2.
inline Order compose_llm(const std::size_t* first,
                         const std::size_t* second,
                         std::size_t r, std::size_t n)
{
    detail::require(r <= n, "compose_llm: prefix exceeds dimension");
    detail::require(r == n || second != nullptr,
                    "compose_llm: null tail pivot array");
    Order order = math_from_lapack(first, n);
    for (std::size_t index = 0; index < n - r; ++index) {
        detail::require(second[index] < n - r,
                        "compose_llm: tail pivot outside tail dimension");
        std::swap(order[r + index], order[r + second[index]]);
    }
    return order;
}

// Convert a bijective source-index map to canonical forward-swap pivots.
// The position table keeps the conversion linear in n.
inline Order lapack_from_math(const std::size_t* math, std::size_t n)
{
    detail::require(n == 0 || math != nullptr,
                    "lapack_from_math: null source-index map");
    std::vector<unsigned char> seen(n, 0);
    for (std::size_t index = 0; index < n; ++index) {
        detail::require(math[index] < n,
                        "lapack_from_math: source index outside dimension");
        detail::require(seen[math[index]] == 0,
                        "lapack_from_math: repeated source index");
        seen[math[index]] = 1;
    }

    Order current = detail::identity_order(n);
    Order position = current;
    Order pivots(n);
    for (std::size_t index = 0; index < n; ++index) {
        const std::size_t selected = position[math[index]];
        pivots[index] = selected;
        const std::size_t displaced = current[index];
        std::swap(current[index], current[selected]);
        position[math[index]] = index;
        position[displaced] = selected;
    }
    return pivots;
}

inline Order lapack_from_math(const Order& math)
{
    return lapack_from_math(math.data(), math.size());
}

inline Order math_from_lapack(const Order& pivots)
{
    return math_from_lapack(pivots.data(), pivots.size());
}

// S rotates the unused upper rows behind the occupied lower rows:
// [upper occupied | upper unused | lower occupied | lower unused]
// -> [upper occupied | lower occupied | upper unused | lower unused].
inline Order order_s(std::size_t n, std::size_t split,
                     std::size_t r1, std::size_t r2,
                     std::size_t r3, std::size_t r4)
{
    detail::require(split <= n, "order_s: split exceeds dimension");
    detail::require(r1 <= split && r2 <= split - r1,
                    "order_s: upper ranks exceed upper dimension");
    detail::require(r3 <= n - split && r4 <= n - split - r3,
                    "order_s: lower ranks exceed lower dimension");

    const std::size_t upper_end = r1 + r2;
    const std::size_t lower_end = split + r3 + r4;
    Order order;
    order.reserve(n);
    detail::append_range(order, 0, upper_end);
    detail::append_range(order, split, lower_end);
    detail::append_range(order, upper_end, split);
    detail::append_range(order, lower_end, n);
    return order;
}

// T interleaves the occupied portions of the left and right columns:
// [r1 | r3 | left unused | r2 | r4 | right unused]
// -> [r1 | r2 | r3 | r4 | left unused | right unused].
inline Order order_t(std::size_t n, std::size_t split,
                     std::size_t r1, std::size_t r2,
                     std::size_t r3, std::size_t r4)
{
    detail::require(split <= n, "order_t: split exceeds dimension");
    detail::require(r1 <= split && r3 <= split - r1,
                    "order_t: left ranks exceed left dimension");
    detail::require(r2 <= n - split && r4 <= n - split - r2,
                    "order_t: right ranks exceed right dimension");

    const std::size_t left_end = r1 + r3;
    const std::size_t right_middle = split + r2;
    const std::size_t right_end = right_middle + r4;
    Order order;
    order.reserve(n);
    detail::append_range(order, 0, r1);
    detail::append_range(order, split, right_middle);
    detail::append_range(order, r1, left_end);
    detail::append_range(order, right_middle, right_end);
    detail::append_range(order, left_end, split);
    detail::append_range(order, right_end, n);
    return order;
}

} // namespace NonicOperator

#endif // NONIC_PLUQ_OPERATOR_PERMUTATION_HPP
