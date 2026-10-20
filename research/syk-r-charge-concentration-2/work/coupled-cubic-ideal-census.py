"""Exact dimension census for disjoint cubic-generator wall ideals.

Run with:
    uv run research/syk-r-charge-concentration-2/work/coupled-cubic-ideal-census.py

No physical coefficient matrix is built. The bounds use elementary monomial
minors, square-zero incidence, alternating parity, and the published cubic
nine-variable rank bound of 80.
"""

import json
from math import comb
from pathlib import Path


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def kernel_lower_bound(n, degree):
    if degree > n:
        return 0
    source = binomial(n, degree)
    target = binomial(n, degree + 3)
    incoming_minor = binomial(n - 3, degree - 3)
    outgoing_minor = binomial(n - 3, degree + 3)
    answer = max(0, source - target, incoming_minor,
                 source - target + outgoing_minor)
    if n == 2 * degree + 3 and degree % 2:
        answer += (source - answer) % 2
    if n == 9 and degree == 3:
        answer = max(answer, 4)
    return answer


def kernel_polynomial(n):
    return [kernel_lower_bound(n, d) for d in range(13)]


def truncated_product(left, right):
    return [sum(left[i] * right[d - i] for i in range(d + 1))
            for d in range(13)]


def partition(total, length, minimum=3):
    if length == 0:
        if total == 0:
            yield ()
        return
    for first in range(minimum, total // length + 1):
        for rest in partition(total - first, length - 1, first):
            yield (first,) + rest


def common_kernel_bound(block):
    product = [1] + [0] * 12
    for n in block:
        product = truncated_product(product, kernel_polynomial(n))
    return product[12]


def main():
    record = {
        "parameters": {"dimension": 35, "coefficient_degree": 11,
                       "source_degree": 12, "raw_corank_target": 595},
        "method": "elementary local kernel lower bound plus tensor intersection",
        "cubic_nine_external_input":
            "Lundqvist–Nicklasson, arXiv:1803.03563v1, Proposition 4.4",
        "census": [],
    }
    for count in range(1, 5):
        rows = [{"block": list(block),
                 "forced_common_kernel": common_kernel_bound(block)}
                for block in partition(35, count)]
        rows.sort(key=lambda row: (row["forced_common_kernel"], row["block"]))
        record["census"].append({
            "block_count": count,
            "partition_count": len(rows),
            "minimum": rows[0],
            "compatible_with_595": [
                row for row in rows if row["forced_common_kernel"] <= 595
            ],
            "smallest_twelve": rows[:12],
        })
    record["compatible_four_block"] = {
        "block": [7, 9, 9, 10],
        "exact_generic_degree_three_local_kernel": [28, 4, 4, 1],
        "common_kernel": 448,
        "incoming_dimension_on_nonempty_open": 35,
        "disjoint_forced_radical": 483,
        "remaining_quotient_nullity_target": 112,
    }
    local_free_prefix = [[1, 7, 21, 7], [1, 9, 36, 80],
                         [1, 9, 36, 80], [1, 10, 45, 119]]
    product = [1] + [0] * 12
    for row in local_free_prefix:
        product = truncated_product(product, row + [0] * 9)
    local_degree_three_homology = [27, 3, 3, 0]
    forced_top = 1 + sum(local_degree_three_homology)
    record["third_ideal_power"] = {
        "local_free_rank_prefix": local_free_prefix,
        "local_degree_three_homology": local_degree_three_homology,
        "degree_three_free_tensor": product[3],
        "degree_twelve_dimension": 4 * product[3] + forced_top,
        "common_annihilator_intersection": forced_top,
        "reduced_dimension": 4 * product[3],
        "uniform_coefficient_action_rank": binomial(20, 8),
        "projective_source_dimension": 4 * product[3] - 1,
        "strict_incidence_inequality":
            binomial(20, 8) > 4 * product[3] - 1,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
