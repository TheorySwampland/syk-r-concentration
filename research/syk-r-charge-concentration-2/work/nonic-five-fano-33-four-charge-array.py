"""Integer wall and coordinate-star counts for one four-charge family.

Input is a quotient-character orbit census.  No physical basis or matrix is
created.  Reported array sizes describe one raw float32 cross array only.
"""

from __future__ import annotations

import argparse
import json
import math
import resource
import sys
import time
from functools import lru_cache
from pathlib import Path


FULL = tuple(range(1, 8))
PARTIAL = (3, 4, 5, 6, 7)
V = (1, 1, 1, 1, 3)
TAU = (0, 0, 0, 0, 3)


def xor(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(left, right))


@lru_cache(None)
def local(labels: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    value = [[0] * (len(labels) + 1) for _ in range(8)]
    for mask in range(1 << len(labels)):
        charge = 0
        for index, label in enumerate(labels):
            if mask >> index & 1:
                charge ^= label
        value[charge][mask.bit_count()] += 1
    return tuple(tuple(row) for row in value)


def multiply(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    value = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            value[i + j] += a * b
    return tuple(value)


@lru_cache(None)
def full_product(blocks: int, zeros: int) -> tuple[int, ...]:
    value = (1,)
    for index in range(blocks):
        value = multiply(value, local(FULL)[0 if index < zeros else 1])
    return value


@lru_cache(None)
def old_polynomial(zeros: int, last: int) -> tuple[int, ...]:
    return multiply(full_product(4, zeros), local(PARTIAL)[last])


def old_dimension(character: tuple[int, ...], degree: int) -> int:
    return old_polynomial(character[:4].count(0), character[4])[degree]


@lru_cache(None)
def full_star(zeros: int, last: int, category: int, degree: int) -> int:
    # By a Fano coordinate change put the selected coordinate at label 1.
    # category 0: source charge 0; 1: charge 1; 2: another nonzero charge.
    residual_target = {0: 1, 1: 0, 2: 3}[category]
    deleted = local(tuple(range(2, 8)))[residual_target]
    value = multiply(multiply(full_product(3, zeros), deleted), local(PARTIAL)[last])
    return value[degree - 1]


@lru_cache(None)
def partial_star(zeros: int, last: int, coordinate: int, degree: int) -> int:
    deleted = local(tuple(label for label in PARTIAL if label != coordinate))
    value = multiply(full_product(4, zeros), deleted[last ^ coordinate])
    return value[degree - 1]


def star(character: tuple[int, ...], block: int, coordinate: int, degree: int) -> int:
    if block == 4:
        return partial_star(character[:4].count(0), character[4], coordinate, degree)
    charge = character[block]
    category = 0 if charge == 0 else 1 if charge == coordinate else 2
    zeros = sum(value == 0 for index, value in enumerate(character[:4]) if index != block)
    return full_star(zeros, character[4], category, degree)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--orbit", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    start = time.perf_counter()
    source = json.loads(args.orbit.read_text())
    w = tuple(source["w"])
    span = ((0,) * 5, V, w, xor(V, w))
    assert len(set(span)) == 4
    coefficient = [
        {"old_character": xor(TAU, value), "dimension": old_dimension(xor(TAU, value), 9)}
        for value in span
    ]
    coordinate = [(block, label) for block in range(4) for label in FULL]
    coordinate += [(4, label) for label in PARTIAL]
    rows = []
    for item in source["orbit"]:
        representative = tuple(item["representative"])
        members = tuple(xor(representative, value) for value in span)
        incoming_members = tuple(xor(member, TAU) for member in members)
        dimension = sum(old_dimension(member, 12) for member in members)
        target = sum(old_dimension(member, 21) for member in incoming_members)
        incoming = sum(old_dimension(member, 3) for member in incoming_members)
        assert dimension == target
        choices = []
        for block, label in coordinate:
            row = sum(star(member, block, label, 12) for member in members)
            column = dimension - row
            incoming_star = sum(star(member, block, label, 3) for member in incoming_members)
            choices.append(
                {
                    "coordinate_block": block,
                    "coordinate_local_label": label,
                    "row_dimension": row,
                    "column_dimension": column,
                    "raw_float32_cross_bytes": 4 * row * column,
                    "incoming_source_containing_coordinate": incoming_star,
                    "isotropic_dimension_defect": max(0, 2 * row - dimension),
                }
            )
        assert sum(choice["row_dimension"] for choice in choices) == 12 * dimension
        assert sum(choice["incoming_source_containing_coordinate"] for choice in choices) == 3 * incoming
        minimum = min(choices, key=lambda choice: choice["raw_float32_cross_bytes"])
        rows.append(
            {
                "representative": representative,
                "multiplicity": item["multiplicity"],
                "old_wall_dimension": [old_dimension(member, 12) for member in members],
                "wall_dimension": dimension,
                "incoming_dimension": incoming,
                "minimum_coordinate_star": minimum,
                "coordinate_star": choices,
            }
        )
    assert sum(row["multiplicity"] for row in rows) == 8192
    assert sum(row["multiplicity"] * row["wall_dimension"] for row in rows) == math.comb(33, 12)
    assert sum(row["multiplicity"] * row["incoming_dimension"] for row in rows) == math.comb(33, 3)
    largest_array = max(rows, key=lambda row: row["minimum_coordinate_star"]["raw_float32_cross_bytes"])
    largest_wall = max(rows, key=lambda row: row["wall_dimension"])
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    if elapsed >= 30 or peak >= 256 * 1024 * 1024:
        raise RuntimeError("Authorized lightweight resource bound exceeded")
    result = {
        "status": "exact integer layout count; no physical matrix or rank",
        "source_orbit_census": str(args.orbit),
        "w": w,
        "span": span,
        "coefficient": coefficient,
        "coefficient_dimension": sum(item["dimension"] for item in coefficient),
        "orbit_count": len(rows),
        "quotient_character_count": 8192,
        "wall_dimension_sum": math.comb(33, 12),
        "incoming_dimension_sum": math.comb(33, 3),
        "maximum_wall_dimension": largest_wall["wall_dimension"],
        "maximum_wall_representative": largest_wall["representative"],
        "maximum_minimum_cross_bytes": largest_array["minimum_coordinate_star"]["raw_float32_cross_bytes"],
        "maximum_minimum_cross_gib": largest_array["minimum_coordinate_star"]["raw_float32_cross_bytes"] / 2**30,
        "maximum_minimum_cross_representative": largest_array["representative"],
        "maximum_minimum_cross_choice": largest_array["minimum_coordinate_star"],
        "total_orbit_representative_wall_dimension": sum(row["wall_dimension"] for row in rows),
        "orbit": rows,
        "scope": (
            "Storage of one physical raw float32 B array only; excludes factors, "
            "Schur arrays, sparse data, and workspace. An incoming vector containing "
            "the star coordinate maps into the isotropic row space, so its image "
            "must be handled before expecting a full-row-rank cross block."
        ),
        "elapsed_seconds": elapsed,
        "peak_resident_bytes": peak,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "w", "coefficient_dimension", "orbit_count", "maximum_wall_dimension",
        "maximum_minimum_cross_bytes", "maximum_minimum_cross_gib",
        "total_orbit_representative_wall_dimension", "elapsed_seconds", "peak_resident_bytes",
    )}, indent=2))


if __name__ == "__main__":
    main()
