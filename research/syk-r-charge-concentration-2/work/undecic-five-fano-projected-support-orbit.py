"""Count projected support orbits; no edge, flow, or rank construction."""

from __future__ import annotations

import json
import math
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path


WORK = Path(__file__).resolve().parent
SOURCE_DEGREE = 12
BLOCK_COUNT = 5


def multiset_polynomial(orbit: list[dict], count: int) -> tuple[list[int], list[int]]:
    """Count multisets and their underlying monomials by total degree."""
    projected = [0] * (SOURCE_DEGREE + 1)
    physical = [0] * (SOURCE_DEGREE + 1)
    for choice in combinations_with_replacement(range(len(orbit)), count):
        degree = sum(orbit[index]["degree"] for index in choice)
        if degree > SOURCE_DEGREE:
            continue
        projected[degree] += 1
        size = math.factorial(count)
        for multiplicity in Counter(choice).values():
            size //= math.factorial(multiplicity)
        size *= math.prod(orbit[index]["size"] for index in choice)
        physical[degree] += size
    return projected, physical


def coefficient(factor: list[list[int]]) -> int:
    product = [1] + [0] * SOURCE_DEGREE
    for polynomial in factor:
        next_product = [0] * (SOURCE_DEGREE + 1)
        for left_degree, left in enumerate(product):
            for right_degree, right in enumerate(polynomial):
                if left_degree + right_degree <= SOURCE_DEGREE:
                    next_product[left_degree + right_degree] += left * right
        product = next_product
    return product[SOURCE_DEGREE]


def main() -> None:
    local_path = WORK / "undecic-five-fano-local-support-orbit.json"
    local = json.loads(local_path.read_text())
    fiber = {entry["category"]: entry for entry in local["fiber"]}
    polynomial = {
        (category, count): multiset_polynomial(entry["orbit"], count)
        for category, entry in fiber.items()
        for count in range(BLOCK_COUNT + 1)
    }
    census = json.loads((WORK / "undecic-five-fano-census.json").read_text())
    expected = {tuple(entry["type"]): entry for entry in census["orbit"]}
    coarse = json.loads((WORK / "undecic-five-fano-support-hall.json").read_text())
    region_count = {
        tuple(entry["pattern_n0_n1_nO"]): entry["permutation_cell_count"]
        for entry in coarse["case"]
    }
    case = []
    for other_count in range(BLOCK_COUNT + 1):
        remaining = BLOCK_COUNT - other_count
        for zero_count in range(remaining // 2 + 1):
            one_count = remaining - zero_count
            pattern = (zero_count, one_count, other_count)
            half = []
            for mate, category in enumerate(
                (("zero", "one", "other"), ("one", "zero", "other_mate"))
            ):
                factor = [
                    polynomial[(name, count)]
                    for name, count in zip(category, pattern, strict=True)
                ]
                orbit_count = coefficient([item[0] for item in factor])
                monomial_count = coefficient([item[1] for item in factor])
                assert monomial_count == expected[pattern]["old_source_dimensions"][mate]
                half.append({
                    "mate_bit": mate,
                    "local_character_by_region": [value ^ mate for value in (0, 1, 2)],
                    "projected_orbit_count": orbit_count,
                    "monomial_count": monomial_count,
                })
            case.append({
                "type": list(pattern),
                "half": half,
                "merged_projected_orbit_count": sum(
                    item["projected_orbit_count"] for item in half
                ),
                "merged_monomial_count": sum(item["monomial_count"] for item in half),
                "existing_region_degree_cell_count": region_count[pattern],
            })
    result = {
        "scope": "Projected monomial-support orbit counts only; no adjacency, flow, or rank.",
        "n": 35,
        "coefficient_degree": 11,
        "source_degree": SOURCE_DEGREE,
        "quotient_vector_blocks": [1] * BLOCK_COUNT,
        "local_action": (
            "GL(3,2) fixing 1 in 0/1 regions; fixing 1 and 2 in O regions."
        ),
        "block_action": "Independent arbitrary block permutations within each 0/1/O region.",
        "half_action": "The two old-character halves are counted separately; no global swap.",
        "local_orbit_source": local_path.name,
        "local_orbit_count_by_degree": {
            category: entry["orbit_count_by_degree"]
            for category, entry in fiber.items()
        },
        "case_count": len(case),
        "maximum_merged_projected_orbit_count": max(
            entry["merged_projected_orbit_count"] for entry in case
        ),
        "total_merged_projected_orbit_count_across_representatives": sum(
            entry["merged_projected_orbit_count"] for entry in case
        ),
        "case": case,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print("type | chi orbit | mate orbit | merged orbit | region-degree cell")
    for entry in case:
        print(
            "".join(map(str, entry["type"])),
            *(item["projected_orbit_count"] for item in entry["half"]),
            entry["merged_projected_orbit_count"],
            entry["existing_region_degree_cell_count"],
            sep=" | ",
        )
    print(f"maximum merged orbit count: {result['maximum_merged_projected_orbit_count']}")
    print(f"saved: {output.name}")


if __name__ == "__main__":
    main()
