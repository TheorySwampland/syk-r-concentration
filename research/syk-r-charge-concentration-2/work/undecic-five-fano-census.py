"""Exact character dimension census for the rank-fourteen five-Fano quotient."""

from __future__ import annotations

import json
import math
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path


LOCAL_ZERO = (1, 0, 0, 7, 7, 0, 0, 1)
LOCAL_NONZERO = (0, 1, 3, 4, 4, 3, 1, 0)
BLOCK_COUNT = 5
DEGREE = 11
SOURCE_DEGREE = 12
QUOTIENT_VECTOR = sum(1 << (3 * index) for index in range(BLOCK_COUNT))
DELETED_ZERO = (1, 0, 0, 4, 3, 0, 0)
DELETED_MATCHING = (0, 0, 3, 4, 0, 0, 1)
DELETED_OTHER = (0, 1, 2, 2, 2, 1, 0)


def multiply(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def character_polynomial(
    zero_count: int, block_count: int = BLOCK_COUNT
) -> tuple[int, ...]:
    result = (1,)
    for index in range(block_count):
        factor = LOCAL_ZERO if index < zero_count else LOCAL_NONZERO
        result = multiply(result, factor)
    return result


def star_dimension(character: list[int], block: int, coordinate: int) -> int:
    local_charge = character[block]
    if local_charge == 0:
        result = DELETED_MATCHING
    elif local_charge == coordinate:
        result = DELETED_ZERO
    else:
        result = DELETED_OTHER
    for index, charge in enumerate(character):
        if index != block:
            result = multiply(
                result, LOCAL_ZERO if charge == 0 else LOCAL_NONZERO
            )
    return result[SOURCE_DEGREE - 1]


def star_record(character: list[int], block: int, coordinate: int,
                dimension: int, partner: list[int] | None = None) -> dict:
    row = star_dimension(character, block, coordinate)
    if partner is not None:
        row += star_dimension(partner, block, coordinate)
    column = dimension - row
    byte_count = 4 * row * column
    return {
        "coordinate_block_zero_based": block,
        "coordinate_local_charge": coordinate,
        "coordinate_index_zero_based": 7 * block + coordinate - 1,
        "row_dimension": row,
        "column_dimension": column,
        "row_dimension_at_most_column": row <= column,
        "float32_bytes": byte_count,
        "float32_gib": byte_count / 2**30,
    }


def coefficient_pattern(local: tuple[int, ...]) -> list[dict]:
    result = []
    degree = [index for index, value in enumerate(local) if value]
    for pattern in combinations_with_replacement(degree, BLOCK_COUNT):
        if sum(pattern) != DEGREE:
            continue
        permutation_count = math.factorial(BLOCK_COUNT)
        for multiplicity in Counter(pattern).values():
            permutation_count //= math.factorial(multiplicity)
        local_dimension = math.prod(local[index] for index in pattern)
        result.append({
            "local_degree": pattern,
            "permutation_count": permutation_count,
            "fixed_order_dimension": local_dimension,
            "dimension": permutation_count * local_dimension,
        })
    return result


def main() -> None:
    polynomial = {
        zeros: character_polynomial(zeros)
        for zeros in range(BLOCK_COUNT + 1)
    }
    old_source_dimension = {
        zeros: values[SOURCE_DEGREE] for zeros, values in polynomial.items()
    }
    old_orbit = []
    for nonzero_count in range(BLOCK_COUNT + 1):
        zero_count = BLOCK_COUNT - nonzero_count
        character = [0] * zero_count + [1] * nonzero_count
        dimension = old_source_dimension[zero_count]
        category = []
        if zero_count:
            entry = star_record(character, 0, 1, dimension)
            entry.update(
                type="zero_character_block",
                coordinate_count=7 * zero_count,
            )
            category.append(entry)
        if nonzero_count:
            for coordinate, label, multiplicity in (
                (1, "nonzero_character_matching_coordinate", nonzero_count),
                (2, "nonzero_character_other_coordinate", 6 * nonzero_count),
            ):
                entry = star_record(
                    character, zero_count, coordinate, dimension
                )
                entry.update(type=label, coordinate_count=multiplicity)
                category.append(entry)
        eligible = [
            entry for entry in category if entry["row_dimension_at_most_column"]
        ]
        assert sum(entry["coordinate_count"] for entry in category) == 35
        record = {
            "nonzero_block_count": nonzero_count,
            "multiplicity": math.comb(5, nonzero_count) * 7**nonzero_count,
            "representative_old_character": character,
            "representative_encoded": sum(
                charge << (3 * index) for index, charge in enumerate(character)
            ),
            "source_dimension": dimension,
            "coordinate_star_category": category,
            "minimum_star": min(
                eligible, key=lambda entry: entry["float32_bytes"]
            ),
        }
        if zero_count:
            remaining = character_polynomial(
                zero_count - 1, block_count=BLOCK_COUNT - 1
            )
            isotropic_dimension = 7 * remaining[9] + remaining[5]
            record["single_zero_region_isotropic_source_dimension"] = (
                isotropic_dimension
            )
            record["single_zero_region_isotropic_raw_nullity_lower_bound"] = (
                max(0, 2 * isotropic_dimension - dimension)
            )
        else:
            record["single_zero_region_isotropic_source_dimension"] = None
            record["single_zero_region_isotropic_raw_nullity_lower_bound"] = 0
        old_orbit.append(record)
    orbit = []
    for other_count in range(BLOCK_COUNT + 1):
        remaining = BLOCK_COUNT - other_count
        for zero_count in range(remaining // 2 + 1):
            one_count = remaining - zero_count
            multinomial = math.factorial(BLOCK_COUNT) // (
                math.factorial(zero_count)
                * math.factorial(one_count)
                * math.factorial(other_count)
            )
            multiplicity = multinomial * 6**other_count
            if zero_count == one_count:
                multiplicity //= 2
            representative = (
                [0] * zero_count + [1] * one_count + [2] * other_count
            )
            partner = [charge ^ 1 for charge in representative]
            encoded = sum(
                charge << (3 * index)
                for index, charge in enumerate(representative)
            )
            left = old_source_dimension[zero_count]
            right = old_source_dimension[one_count]
            star_choice = [
                star_record(
                    representative, block, coordinate, left + right, partner
                )
                for block in range(5) for coordinate in range(1, 8)
            ]
            orbit.append(
                {
                    "type": [zero_count, one_count, other_count],
                    "multiplicity": multiplicity,
                    "representative_old_character": representative,
                    "partner_old_character": partner,
                    "representative_encoded": encoded,
                    "partner_encoded": encoded ^ QUOTIENT_VECTOR,
                    "old_source_dimensions": [left, right],
                    "old_nonzero_block_counts": [
                        5 - zero_count, 5 - one_count
                    ],
                    "merged_source_dimension": left + right,
                    "target_dimension": left + right,
                    "minimum_coordinate_star": min(
                        (
                            entry for entry in star_choice
                            if entry["row_dimension_at_most_column"]
                        ),
                        key=lambda entry: entry["float32_bytes"],
                    ),
                }
            )
    dimension_sum = sum(
        entry["multiplicity"] * entry["merged_source_dimension"]
        for entry in orbit
    )
    character_count = sum(entry["multiplicity"] for entry in orbit)
    expected_dimension = math.comb(35, SOURCE_DEGREE)
    assert len(orbit) == 12
    assert character_count == 2**14
    assert dimension_sum == expected_dimension
    largest = max(entry["merged_source_dimension"] for entry in orbit)
    zero_pattern = coefficient_pattern(LOCAL_ZERO)
    v_pattern = coefficient_pattern(LOCAL_NONZERO)
    assert sum(entry["dimension"] for entry in zero_pattern) == polynomial[5][DEGREE]
    assert sum(entry["dimension"] for entry in v_pattern) == polynomial[0][DEGREE]
    assert sum(
        entry["multiplicity"] * entry["source_dimension"]
        for entry in old_orbit
    ) == expected_dimension
    result = {
        "status": "exact integer polynomial convolution; no matrix or rank job",
        "dimension": 35,
        "coefficient_degree": DEGREE,
        "source_degree": SOURCE_DEGREE,
        "target_degree": SOURCE_DEGREE + DEGREE,
        "old_character_rank": 15,
        "quotient_character_rank": 14,
        "quotient_vector_blocks": [1] * BLOCK_COUNT,
        "quotient_vector_encoded": QUOTIENT_VECTOR,
        "local_zero_hilbert": LOCAL_ZERO,
        "local_nonzero_hilbert": LOCAL_NONZERO,
        "old_source_dimension_by_zero_count": old_source_dimension,
        "coefficient_dimension_old_zero": polynomial[5][DEGREE],
        "coefficient_dimension_old_v": polynomial[0][DEGREE],
        "coefficient_dimension_total": (
            polynomial[5][DEGREE] + polynomial[0][DEGREE]
        ),
        "coefficient_pattern_old_zero": zero_pattern,
        "coefficient_pattern_old_v": v_pattern,
        "old_orbit": old_orbit,
        "single_zero_region_isotropic_formula": (
            "U_k = 7*[t^9] A^(4-k) M^k + [t^5] A^(4-k) M^k, 0<=k<=4"
        ),
        "maximum_old_minimum_star_float32_bytes": max(
            entry["minimum_star"]["float32_bytes"] for entry in old_orbit
        ),
        "maximum_merged_minimum_star_float32_bytes": max(
            entry["minimum_coordinate_star"]["float32_bytes"] for entry in orbit
        ),
        "orbit_count": len(orbit),
        "character_count": character_count,
        "source_dimension_sum": dimension_sum,
        "expected_source_dimension": expected_dimension,
        "maximum_merged_source_dimension": largest,
        "maximum_orbit_type": [
            entry["type"]
            for entry in orbit
            if entry["merged_source_dimension"] == largest
        ],
        "orbit": orbit,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    summary = {
        key: value
        for key, value in result.items()
        if key not in {
            "orbit", "local_zero_hilbert", "local_nonzero_hilbert",
            "old_orbit", "coefficient_pattern_old_zero",
            "coefficient_pattern_old_v",
        }
    }
    print(json.dumps(summary, indent=2))
    print("orbit: type, multiplicity, old dimensions, merged dimension")
    for entry in orbit:
        print(
            entry["type"],
            entry["multiplicity"],
            entry["old_source_dimensions"],
            entry["merged_source_dimension"],
        )
    print("old star: nonzero blocks, dimension, minimum row/column, bytes")
    for entry in old_orbit:
        star = entry["minimum_star"]
        print(
            entry["nonzero_block_count"], entry["source_dimension"],
            [star["row_dimension"], star["column_dimension"]],
            star["float32_bytes"], star["float32_gib"],
        )


if __name__ == "__main__":
    main()
