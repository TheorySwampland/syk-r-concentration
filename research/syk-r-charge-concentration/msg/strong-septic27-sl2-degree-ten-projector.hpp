#ifndef STRONG_SEPTIC27_SL2_DEGREE_TEN_PROJECTOR_HPP
#define STRONG_SEPTIC27_SL2_DEGREE_TEN_PROJECTOR_HPP

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <limits>
#include <stdexcept>
#include <utility>
#include <vector>

namespace septic27_p10_projector {

inline constexpr std::uint32_t P = 65521;
inline constexpr std::size_t BATCH = 16;

struct SmallRow {
    std::uint32_t index[10]{};
    std::uint8_t coefficient[10]{};
    std::uint8_t count{};
};
static_assert(sizeof(SmallRow) == 52, "SmallRow storage contract changed");

using Operator = std::vector<SmallRow>;

struct Projection {
    std::vector<std::uint32_t> values;
    // Actual sparse multiply-accumulates, including the final E H check.
    std::uint64_t updates = 0;
    // Entries in a_k*u_k and downward scalar combinations, including k=0.
    std::uint64_t scalar_updates = 0;
    // Peak owned heap payload: chain capacities and its vector metadata,
    // coefficient capacity, and both accumulator capacities. This excludes
    // allocator overhead, fixed-size stack objects, and supplied operators.
    std::size_t peak_workspace_bytes = 0;
};

namespace detail {

inline std::size_t checked_product(std::size_t a, std::size_t b) {
    if (b != 0 && a > std::numeric_limits<std::size_t>::max() / b) {
        throw std::overflow_error("projector workspace size overflow");
    }
    return a * b;
}

inline std::size_t checked_sum(std::size_t a, std::size_t b) {
    if (a > std::numeric_limits<std::size_t>::max() - b) {
        throw std::overflow_error("projector workspace size overflow");
    }
    return a + b;
}

inline void count_updates(std::uint64_t& counter, std::uint64_t count) {
    if (counter > std::numeric_limits<std::uint64_t>::max() - count) {
        throw std::overflow_error("projector update counter overflow");
    }
    counter += count;
}

inline std::uint32_t inverse(std::uint32_t value) {
    if (value == 0) throw std::invalid_argument("projector denominator is not a unit");
    std::uint32_t result = 1;
    for (std::uint32_t exponent = P - 2; exponent != 0; exponent >>= 1) {
        if (exponent & 1U) {
            result = static_cast<std::uint32_t>(std::uint64_t(result) * value % P);
        }
        value = static_cast<std::uint32_t>(std::uint64_t(value) * value % P);
    }
    return result;
}

inline void validate_operator(const Operator& op, std::size_t source_rows,
                              std::size_t destination_rows) {
    if (op.size() != destination_rows) {
        throw std::invalid_argument("projector operator row dimension mismatch");
    }
    for (const SmallRow& row : op) {
        if (row.count > 10) throw std::invalid_argument("projector row exceeds ten entries");
        for (std::size_t term = 0; term < row.count; ++term) {
            if (row.index[term] >= source_rows) {
                throw std::invalid_argument("projector operator index out of range");
            }
            if (row.coefficient[term] > 26) {
                throw std::invalid_argument("projector operator coefficient exceeds 26");
            }
        }
    }
}

// The caller validates op and canonical source residues before entering this
// inner loop. The largest uint32 sum is 10*26*(P-1) = 17,035,200.
inline void gather(const Operator& op, const std::vector<std::uint32_t>& source,
                   std::vector<std::uint32_t>& destination, std::size_t batch,
                   std::uint64_t& updates) {
    for (std::size_t row_index = 0; row_index < op.size(); ++row_index) {
        const SmallRow& row = op[row_index];
        for (std::size_t column = 0; column < batch; ++column) {
            std::uint32_t sum = 0;
            for (std::size_t term = 0; term < row.count; ++term) {
                sum += std::uint32_t(row.coefficient[term])
                    * source[std::size_t(row.index[term]) * batch + column];
            }
            destination[row_index * batch + column] = sum % P;
        }
        count_updates(updates, std::uint64_t(row.count) * batch);
    }
}

}  // namespace detail

// All arrays use absolute nonnegative weight indices. up[t] gathers E from
// weight t into t+1; down[t] gathers F from t+1 into t. At each weight the
// residue buffer is row-major, with `batch` consecutive candidate columns.
// The supplied operators must represent the required sl2 module; this routine
// checks dimensions and E H=0, but does not certify the commutation relations.
inline Projection project_batch(
    int j, int maxspin, const std::vector<std::size_t>& weights,
    const std::vector<Operator>& up, const std::vector<Operator>& down,
    std::vector<std::uint32_t> input, std::size_t batch) {
    if (j < 0 || maxspin < j) {
        throw std::invalid_argument("projector requires 0 <= j <= maxspin");
    }
    if (batch == 0 || batch > BATCH) {
        throw std::invalid_argument("projector batch must be in 1..16");
    }
    const std::size_t first = static_cast<std::size_t>(j);
    const std::size_t last = static_cast<std::size_t>(maxspin);
    if (weights.size() <= last
        || (first < last && (up.size() < last || down.size() < last))) {
        throw std::invalid_argument("projector weight/operator array is incomplete");
    }
    const std::size_t levels = last - first + 1;
    if (input.size() != detail::checked_product(weights[first], batch)) {
        throw std::invalid_argument("projector input dimension mismatch");
    }
    for (const std::uint32_t value : input) {
        if (value >= P) throw std::invalid_argument("projector input is not canonical modulo P");
    }
    std::size_t largest_entries = 0;
    for (std::size_t t = first; t <= last; ++t) {
        largest_entries = std::max(largest_entries,
                                  detail::checked_product(weights[t], batch));
        if (t < last) {
            detail::validate_operator(up[t], weights[t], weights[t + 1]);
            detail::validate_operator(down[t], weights[t + 1], weights[t]);
        }
    }

    std::vector<std::uint32_t> coefficient(levels, 1);
    for (std::size_t k = 1; k < levels; ++k) {
        const std::uint64_t factor = 2 * std::uint64_t(first) + k + 1;
        const auto denominator = static_cast<std::uint32_t>(
            (std::uint64_t(k) % P) * (factor % P) % P);
        coefficient[k] = static_cast<std::uint32_t>(
            std::uint64_t(P - coefficient[k - 1]) * detail::inverse(denominator) % P);
    }

    Projection result;
    std::vector<std::vector<std::uint32_t>> chain;
    chain.reserve(levels);
    chain.push_back(std::move(input));
    for (std::size_t k = 1; k < levels; ++k) {
        chain.emplace_back(detail::checked_product(weights[first + k], batch));
        detail::gather(up[first + k - 1], chain[k - 1], chain[k], batch, result.updates);
    }

    // Both buffers stay allocated during Horner descent. The final E H check
    // reuses the spare buffer, so it adds no third residue buffer.
    std::vector<std::uint32_t> accumulator(largest_entries);
    std::vector<std::uint32_t> spare(largest_entries);
    std::size_t bytes = detail::checked_product(chain.capacity(), sizeof(chain[0]));
    for (const auto& values : chain) {
        bytes = detail::checked_sum(bytes,
            detail::checked_product(values.capacity(), sizeof(std::uint32_t)));
    }
    for (const auto* values : {&coefficient, &accumulator, &spare}) {
        bytes = detail::checked_sum(bytes,
            detail::checked_product(values->capacity(), sizeof(std::uint32_t)));
    }
    result.peak_workspace_bytes = bytes;

    const std::size_t top = levels - 1;
    for (std::size_t entry = 0; entry < chain[top].size(); ++entry) {
        accumulator[entry] = static_cast<std::uint32_t>(
            std::uint64_t(coefficient[top]) * chain[top][entry] % P);
    }
    detail::count_updates(result.scalar_updates, chain[top].size());
    for (std::size_t k = top; k != 0; --k) {
        detail::gather(down[first + k - 1], accumulator, spare, batch, result.updates);
        for (std::size_t entry = 0; entry < chain[k - 1].size(); ++entry) {
            spare[entry] = static_cast<std::uint32_t>(
                (std::uint64_t(coefficient[k - 1]) * chain[k - 1][entry]
                 + spare[entry]) % P);
        }
        detail::count_updates(result.scalar_updates, chain[k - 1].size());
        accumulator.swap(spare);
    }
    if (first < last) {
        detail::gather(up[first], accumulator, spare, batch, result.updates);
        const std::size_t check_entries = detail::checked_product(weights[first + 1], batch);
        for (std::size_t entry = 0; entry < check_entries; ++entry) {
            if (spare[entry] != 0) throw std::runtime_error("projector E H check failed");
        }
    }
    accumulator.resize(chain[0].size());
    result.values = std::move(accumulator);
    return result;
}

}  // namespace septic27_p10_projector

#endif
