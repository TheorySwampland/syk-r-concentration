"""Bounded exact character census for the partial five-Fano nonic family.

Only local subsets, integer polynomials, and 33 quotient orbit types are used.
No physical exterior basis or multiplication matrix is constructed.
"""

from __future__ import annotations

import argparse
import json
import math
import resource
import time
from collections import Counter
from itertools import product
from pathlib import Path


FULL_LABEL = tuple(range(1, 8))
PARTIAL_LABEL = (3, 4, 5, 6, 7)
TOP_CHARGE = 3 << 12
QUOTIENT_VECTOR = sum(1 << (3 * index) for index in range(4)) + TOP_CHARGE


def local_polynomial(label: tuple[int, ...]) -> list[tuple[int, ...]]:
    result = [[0] * (len(label) + 1) for _ in range(8)]
    for mask in range(1 << len(label)):
        charge = 0
        for index, value in enumerate(label):
            if mask >> index & 1:
                charge ^= value
        result[charge][mask.bit_count()] += 1
    return [tuple(entry) for entry in result]


def multiply(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def encoded(character: list[int]) -> int:
    return sum(value << (3 * index) for index, value in enumerate(character))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    start = time.perf_counter()
    full = local_polynomial(FULL_LABEL)
    partial = local_polynomial(PARTIAL_LABEL)
    first_four = {}
    for zero_count in range(5):
        value = (1,)
        for index in range(4):
            value = multiply(value, full[0 if index < zero_count else 1])
        first_four[zero_count] = value

    old_dimension = {
        (zeros, last): multiply(first_four[zeros], partial[last])
        for zeros in range(5) for last in range(8)
    }
    coefficient = []
    for w, kind in ((3, "top_charge"), (1, "deleted_label"), (4, "outside_deleted_plane")):
        left = old_dimension[4, 3][9]
        right = old_dimension[0, 3 ^ w][9]
        coefficient.append(
            {
                "last_quotient_component": w,
                "type": kind,
                "coefficient_tau": left,
                "coefficient_tau_plus_v": right,
                "coefficient_dimension": left + right,
                "partial_volume_common_kernel_lower_bound": (
                    0 if w == 3 else math.comb(28, 7)
                ),
            }
        )

    orbit = []
    # Choosing partial character 0 represents all 0/3 paired orbits.
    # The other two partial orbits are stable under addition by 3.
    for category, last, size in (("zero_top_pair", 0, 1), ("deleted_pair", 1, 2),
                                 ("outside_plane", 4, 4)):
        for zeros in range(5):
            for ones in range(5 - zeros):
                others = 4 - zeros - ones
                if category != "zero_top_pair" and zeros > ones:
                    continue
                count = math.factorial(4) // (
                    math.factorial(zeros) * math.factorial(ones) * math.factorial(others)
                )
                count *= 6**others * size
                if category != "zero_top_pair" and zeros == ones:
                    count //= 2
                character = [0] * zeros + [1] * ones + [2] * others + [last]
                partner = [value ^ 1 for value in character[:4]] + [last ^ 3]
                left = old_dimension[zeros, last]
                right = old_dimension[ones, last ^ 3]
                # Incoming source charge differs from the wall charge by tau.
                incoming_left = old_dimension[zeros, last ^ 3][3]
                incoming_right = old_dimension[ones, last][3]
                middle = left[12] + right[12]
                target = (
                    old_dimension[zeros, last ^ 3][21]
                    + old_dimension[ones, last][21]
                )
                incoming = incoming_left + incoming_right
                assert middle == target
                orbit.append(
                    {
                        "full_block_type": [zeros, ones, others],
                        "partial_type": category,
                        "multiplicity": count,
                        "representative": character,
                        "partner": partner,
                        "representative_encoded": encoded(character),
                        "partner_encoded": encoded(partner),
                        "old_wall_dimension": [left[12], right[12]],
                        "wall_dimension": middle,
                        "target_dimension": target,
                        "old_incoming_dimension": [incoming_left, incoming_right],
                        "incoming_dimension": incoming,
                        "dimension_only_incoming_defect": max(0, incoming - middle),
                    }
                )
    assert len(orbit) == 33
    assert sum(row["multiplicity"] for row in orbit) == 2**14
    assert sum(row["multiplicity"] * row["wall_dimension"] for row in orbit) == math.comb(33, 12)
    assert sum(row["multiplicity"] * row["incoming_dimension"] for row in orbit) == math.comb(33, 3)

    # Independent full character summation uses 8^5 tiny polynomial lookups,
    # not exterior supports. It also checks the middle source/target identity.
    dimensions = Counter()
    incoming_distribution = Counter()
    seen = set()
    for character_tuple in product(range(8), repeat=5):
        character = list(character_tuple)
        key = encoded(character)
        partner_key = key ^ QUOTIENT_VECTOR
        canonical = min(key, partner_key)
        if canonical in seen:
            continue
        seen.add(canonical)
        zero_count = character[:4].count(0)
        one_count = character[:4].count(1)
        last = character[-1]
        dim = old_dimension[zero_count, last][12] + old_dimension[one_count, last ^ 3][12]
        incoming = old_dimension[zero_count, last ^ 3][3] + old_dimension[one_count, last][3]
        dimensions[dim] += 1
        incoming_distribution[incoming] += 1
    assert dimensions == Counter(
        {dim: sum(row["multiplicity"] for row in orbit if row["wall_dimension"] == dim)
         for dim in dimensions}
    )
    assert incoming_distribution == Counter(
        {dim: sum(row["multiplicity"] for row in orbit if row["incoming_dimension"] == dim)
         for dim in incoming_distribution}
    )

    result = {
        "status": "exact bounded combinatorial census; no physical rank claim",
        "dimension": 33,
        "coefficient_degree": 9,
        "wall_degree": 12,
        "partial_labels": PARTIAL_LABEL,
        "deleted_labels": [1, 2],
        "top_character_encoded": TOP_CHARGE,
        "selected_quotient_vector_encoded": QUOTIENT_VECTOR,
        "partial_local_hilbert": partial,
        "coefficient_choice": coefficient,
        "orbit_count": len(orbit),
        "quotient_character_count": len(seen),
        "wall_dimension_sum": math.comb(33, 12),
        "incoming_dimension_sum": math.comb(33, 3),
        "minimum_wall_dimension": min(dimensions),
        "maximum_wall_dimension": max(dimensions),
        "wall_dimension_distribution": sorted(dimensions.items()),
        "incoming_dimension_distribution": sorted(incoming_distribution.items()),
        "dimension_only_incoming_defect": sum(
            row["multiplicity"] * row["dimension_only_incoming_defect"] for row in orbit
        ),
        "wall_pairing_symmetry": "symmetric; no alternating parity obstruction",
        "orbit": orbit,
        "elapsed_seconds": time.perf_counter() - start,
        "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "coefficient_choice", "orbit_count", "minimum_wall_dimension",
        "maximum_wall_dimension", "wall_dimension_sum", "incoming_dimension_sum",
        "incoming_dimension_distribution", "elapsed_seconds", "peak_rss_bytes",
    )}, indent=2))


if __name__ == "__main__":
    main()
