"""Exact common-kernel character count for the best four-charge family.

Local charge-filtered complement signatures count the fixed common kernel.
Its character dimensions are then paired by every inequivalent extra charge.
These are not dimensions of the kernel of a single physical coefficient.
"""

from __future__ import annotations

import argparse
import json
import math
import resource
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path


FULL = tuple(range(1, 8))
PARTIAL = (3, 4, 5, 6, 7)
A = (1, 1, 1, 1, 0)
B = (0, 0, 0, 0, 3)
H2 = ((0,) * 5, A, B, (1, 1, 1, 1, 3))
DEGREE_MASK = (1 << 10) - 1


def xor(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(left, right))


def encode(value: tuple[int, ...]) -> int:
    return sum(entry << (3 * index) for index, entry in enumerate(value))


def decode(value: int) -> tuple[int, ...]:
    return tuple((value >> (3 * index)) & 7 for index in range(5))


H2_ENCODED = tuple(encode(value) for value in H2)


def canonical(value: int) -> int:
    return min(value ^ shift for shift in H2_ENCODED)


def charge(mask: int, labels: tuple[int, ...]) -> int:
    value = 0
    for index, label in enumerate(labels):
        if mask >> index & 1:
            value ^= label
    return value


@lru_cache(None)
def local_signature(labels: tuple[int, ...], complement_charge: int,
                    target: tuple[int, int]) -> tuple[tuple[tuple[int, int, int], int], ...]:
    result = Counter()
    for mask in range(1 << len(labels)):
        if charge(mask, labels) != complement_charge:
            continue
        bits = [0, 0]
        subset = mask
        while True:
            value = charge(subset, labels)
            for index, wanted in enumerate(target):
                if value == wanted:
                    bits[index] |= 1 << subset.bit_count()
            if not subset:
                break
            subset = (subset - 1) & mask
        result[(mask.bit_count(), *bits)] += 1
    return tuple(result.items())


@lru_cache(None)
def convolution(left: int, right: int) -> int:
    value = 0
    while right:
        bit = right & -right
        value |= left << (bit.bit_length() - 1)
        right ^= bit
    return value & DEGREE_MASK


@lru_cache(None)
def old_common_dimension(source_character: tuple[int, ...]) -> int:
    current = Counter({(0, 1, 1): 1})
    for block in range(4):
        following = Counter()
        local = local_signature(FULL, source_character[block], (0, 1))
        remaining_capacity = (3 - block) * 7 + 5
        for (degree, zero, one), count in current.items():
            for (local_degree, local_zero, local_one), multiplicity in local:
                total = degree + local_degree
                if total > 21 or total + remaining_capacity < 21:
                    continue
                following[
                    total, convolution(zero, local_zero), convolution(one, local_one)
                ] += count * multiplicity
        current = following
    # The partial top charge is 3; the allowed local coefficient charges are
    # independently 0 or 3 for either full-block branch.
    partial = local_signature(PARTIAL, source_character[4] ^ 3, (0, 3))
    bad = 0
    for (degree, zero, one), count in current.items():
        for (local_degree, local_zero, local_three), multiplicity in partial:
            if degree + local_degree != 21:
                continue
            available = convolution(zero | one, local_zero | local_three)
            if not (available >> 9 & 1):
                bad += count * multiplicity
    return bad


@lru_cache(None)
def local_polynomial(labels: tuple[int, ...], character: int) -> tuple[int, ...]:
    value = [0] * (len(labels) + 1)
    for mask in range(1 << len(labels)):
        if charge(mask, labels) == character:
            value[mask.bit_count()] += 1
    return tuple(value)


def multiply(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    value = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            value[i + j] += a * b
    return tuple(value)


@lru_cache(None)
def old_polynomial(character: tuple[int, ...]) -> tuple[int, ...]:
    value = (1,)
    for block, entry in enumerate(character):
        value = multiply(value, local_polynomial(FULL if block < 4 else PARTIAL, entry))
    return value


def orbit_key(character: tuple[int, ...]) -> tuple[int, int, int, int]:
    zero = character[:4].count(0)
    one = character[:4].count(1)
    other = 4 - zero - one
    last = character[4]
    partial = 0 if last in (0, 3) else 1 if last in (1, 2) else 4
    return min(zero, one), max(zero, one), other, partial


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    start = time.perf_counter()
    orbit = []
    by_key = {}
    for other in range(5):
        for zero in range((4 - other) // 2 + 1):
            one = 4 - other - zero
            full_multiplicity = math.factorial(4) // (
                math.factorial(zero) * math.factorial(one) * math.factorial(other)
            )
            full_multiplicity *= 6**other
            if zero == one:
                full_multiplicity //= 2
            for partial, partial_multiplicity in ((0, 1), (1, 1), (4, 2)):
                representative = (0,) * zero + (1,) * one + (2,) * other + (partial,)
                members = tuple(xor(representative, shift) for shift in H2)
                old_common = [old_common_dimension(member) for member in members]
                common = sum(old_common)
                wall = sum(old_polynomial(member)[12] for member in members)
                incoming = sum(old_polynomial(member)[3] for member in members)
                row = {
                    "key": [zero, one, other, partial],
                    "representative": representative,
                    "representative_encoded": encode(representative),
                    "canonical_encoded": canonical(encode(representative)),
                    "multiplicity": full_multiplicity * partial_multiplicity,
                    "old_common_kernel_dimension": old_common,
                    "common_kernel_dimension": common,
                    "wall_dimension": wall,
                    "incoming_dimension": incoming,
                    "cohomology_lower_bound_from_common_kernel": max(0, common - incoming),
                }
                orbit.append(row)
                by_key[tuple(row["key"])] = row
    assert len(orbit) == 27
    assert sum(row["multiplicity"] for row in orbit) == 8192
    assert sum(row["multiplicity"] * row["common_kernel_dimension"] for row in orbit) == 78624
    assert sum(row["multiplicity"] * row["wall_dimension"] for row in orbit) == math.comb(33, 12)
    assert sum(row["multiplicity"] * row["incoming_dimension"] for row in orbit) == math.comb(33, 3)
    character_kernel = {}
    for entries in product(range(8), repeat=5):
        value = encode(entries)
        key = canonical(value)
        if value != key:
            continue
        character_kernel[key] = by_key[orbit_key(entries)]["common_kernel_dimension"]
    assert len(character_kernel) == 8192
    assert sum(character_kernel.values()) == 78624
    direction = []
    for row in orbit:
        w = row["representative"]
        shift = encode(w)
        if canonical(shift) == 0:
            continue
        pair_histogram = Counter()
        largest_sum = []
        largest_product = []
        all_pairs = []
        for left, left_dimension in character_kernel.items():
            right = canonical(left ^ shift)
            if left >= right:
                continue
            right_dimension = character_kernel[right]
            pair_histogram[tuple(sorted((left_dimension, right_dimension)))] += 1
            all_pairs.append(
                {
                    "left_character_encoded": left,
                    "right_character_encoded": right,
                    "left_character": decode(left),
                    "right_character": decode(right),
                    "left_common_kernel_dimension": left_dimension,
                    "right_common_kernel_dimension": right_dimension,
                    "sum": left_dimension + right_dimension,
                    "product": left_dimension * right_dimension,
                }
            )
        assert len(all_pairs) == 4096
        assert sum(pair["sum"] for pair in all_pairs) == 78624
        largest_sum = sorted(all_pairs, key=lambda pair: (pair["sum"], pair["product"]), reverse=True)[:5]
        largest_product = sorted(all_pairs, key=lambda pair: (pair["product"], pair["sum"]), reverse=True)[:5]
        direction.append(
            {
                "w": w,
                "w_encoded": shift,
                "normalizer_orbit_multiplicity": row["multiplicity"],
                "maximum_paired_common_kernel_sum": largest_sum[0]["sum"],
                "maximum_common_kernel_rectangle_entries": largest_product[0]["product"],
                "maximum_common_kernel_rectangle_float32_bytes": 4 * largest_product[0]["product"],
                "top_pair_by_sum": largest_sum,
                "top_pair_by_product": largest_product,
                "pair_dimension_histogram": [
                    {"dimension": list(key), "multiplicity": count}
                    for key, count in sorted(pair_histogram.items())
                ],
            }
        )
    assert len(direction) == 26
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    if elapsed >= 30 or peak >= 256 * 1024 * 1024:
        raise RuntimeError("Authorized lightweight resource bound exceeded")
    result = {
        "status": "exact common-kernel character and pairing census; no physical rank",
        "q": 9,
        "n": 33,
        "p": 12,
        "h2": H2,
        "normalizer_orbit_count": 27,
        "quotient_character_count": 8192,
        "common_kernel_total": 78624,
        "maximum_single_common_kernel_dimension": max(character_kernel.values()),
        "nonzero_common_kernel_character_count": sum(value > 0 for value in character_kernel.values()),
        "nonzero_common_kernel_orbit_count": sum(row["common_kernel_dimension"] > 0 for row in orbit),
        "characterwise_cohomology_lower_bound": sum(
            row["multiplicity"] * row["cohomology_lower_bound_from_common_kernel"] for row in orbit
        ),
        "maximum_old_wall_dimension": max(row["wall_dimension"] for row in orbit),
        "old_character_orbit": orbit,
        "extra_direction": direction,
        "scope": (
            "K_common is the intersection of kernels over the whole old coefficient "
            "space, not the full kernel of any actual old coefficient. Pair dimensions "
            "and rectangle bytes refer only to these fixed common subspaces and do "
            "not certify rank, invertibility, first-order sufficiency, or physical "
            "factorization resource use."
        ),
        "elapsed_seconds": elapsed,
        "peak_resident_bytes": peak,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "normalizer_orbit_count", "common_kernel_total",
        "maximum_single_common_kernel_dimension", "nonzero_common_kernel_character_count",
        "nonzero_common_kernel_orbit_count", "characterwise_cohomology_lower_bound",
        "maximum_old_wall_dimension", "elapsed_seconds", "peak_resident_bytes",
    )}, indent=2))


if __name__ == "__main__":
    main()
