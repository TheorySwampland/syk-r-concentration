"""Exact small coefficient census for five disjoint stable cubic blocks.

Run:
    uv run --no-project python <this file> --output <record.json>

Only Hilbert-polynomial arithmetic is used. No exterior matrix is allocated.
"""

import argparse
import hashlib
import json
from math import comb
from pathlib import Path


FREE = [1, 7, 21, 7, 1]
HOMOLOGY = [0, 0, 0, 27, 27]
LINEAR_IMAGE = [1, 6, 6, 1]
QUADRATIC_IMAGE_LOWER = [1, 2, 1]
CUBIC_IMAGE = [1, 1]


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def power(polynomial, exponent):
    result = [1]
    for _ in range(exponent):
        result = multiply(result, polynomial)
    return result


def coefficient(polynomial, degree):
    return polynomial[degree] if 0 <= degree < len(polynomial) else 0


def layer(degree, ideal_degree, homology_count):
    active = 5 - homology_count
    if ideal_degree > active:
        return 0
    polynomial = multiply(power(FREE, active), power(HOMOLOGY, homology_count))
    return (
        comb(5, homology_count)
        * comb(active, ideal_degree)
        * coefficient(polynomial, degree - 3 * ideal_degree)
    )


def subspace_dimension(degree, minimum_ideal=0, annihilator_power=None):
    result = 0
    for ideal_degree in range(6):
        for homology_count in range(6 - ideal_degree):
            lower_free_count = 5 - homology_count - ideal_degree
            if ideal_degree < minimum_ideal:
                continue
            if (
                annihilator_power is not None
                and lower_free_count >= annihilator_power
            ):
                continue
            result += layer(degree, ideal_degree, homology_count)
    return result


def image_coefficient(*polynomials):
    result = [1]
    for polynomial in polynomials:
        result = multiply(result, polynomial)
    return coefficient(result, 8)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    free_four = power(FREE, 4)
    free_five = power(FREE, 5)
    rank_three = {
        "3": image_coefficient(CUBIC_IMAGE, power(FREE, 3)),
        "2+1": image_coefficient(
            QUADRATIC_IMAGE_LOWER, LINEAR_IMAGE, power(FREE, 2)
        ),
        "1+1+1": image_coefficient(power(LINEAR_IMAGE, 3), FREE),
    }
    rank_two = {
        "2": image_coefficient(QUADRATIC_IMAGE_LOWER, power(FREE, 3)),
        "1+1": image_coefficient(power(LINEAR_IMAGE, 2), power(FREE, 2)),
    }
    third = subspace_dimension(12, minimum_ideal=3)
    annihilator_second = subspace_dimension(
        12, minimum_ideal=2, annihilator_power=2
    )
    intersection = subspace_dimension(
        12, minimum_ideal=3, annihilator_power=2
    )
    incidence_subspace = third + annihilator_second - intersection
    result = {
        "status": "exact coefficient census; no full wall rank claim",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "physical_dimension": 35,
        "coefficient_degree": 11,
        "source_degree": 12,
        "target_degree": 23,
        "local_free_hilbert": FREE,
        "local_homology_hilbert": HOMOLOGY,
        "degree_12_source_dimension": comb(35, 12),
        "degree_11_coefficient_ideal_dimension": subspace_dimension(
            11, minimum_ideal=1
        ),
        "degree_12_layer_by_homology_count": {
            str(p): {
                str(h): layer(12, p, h)
                for h in range(6 - p)
                if layer(12, p, h)
            }
            for p in range(5)
        },
        "degree_12_ideal_power_dimension": {
            str(p): subspace_dimension(12, minimum_ideal=p)
            for p in range(1, 6)
        },
        "degree_12_annihilator_power_dimension": {
            str(p): subspace_dimension(12, annihilator_power=p)
            for p in range(1, 6)
        },
        "T_equals_J3_plus_J2_intersect_AnnJ2": {
            "J3_dimension": third,
            "J2_intersect_AnnJ2_dimension": annihilator_second,
            "intersection_dimension": intersection,
            "T_dimension": incidence_subspace,
            "uniform_evaluation_rank_lower_bound": comb(20, 8),
            "projective_incidence_margin": comb(20, 8) - incidence_subspace + 1,
        },
        "one_homology_diagonal": {
            "degree_3": {
                "single_H_basis_source_dimension": 6 * free_four[3],
                "multiplication_rank_lower_bound_by_initial_pattern": rank_three,
                "uniform_multiplication_rank_lower_bound": min(rank_three.values()),
                "uniform_coefficient_evaluation_rank_lower_bound": (
                    2 * min(rank_three.values())
                ),
                "all_five_positions_and_27_H_basis_dimension": (
                    5 * 27 * 6 * free_four[3]
                ),
            },
            "degree_4": {
                "single_H_basis_source_dimension": 6 * free_four[2],
                "multiplication_rank_lower_bound_by_initial_pattern": rank_two,
                "uniform_multiplication_rank_lower_bound": min(rank_two.values()),
                "uniform_coefficient_evaluation_rank_lower_bound": (
                    2 * min(rank_two.values())
                ),
                "all_five_positions_and_27_H_basis_dimension": (
                    5 * 27 * 6 * free_four[2]
                ),
            },
        },
        "remaining_free_diagonal": {
            "source": "Lambda^2(C^5) tensor (F^tensor5)^6",
            "target": "Lambda^3(C^5) tensor (F^tensor5)^14",
            "source_multiplicity_dimension": free_five[6],
            "target_multiplicity_dimension": free_five[14],
            "row_count": 10 * free_five[14],
            "column_count": 10 * free_five[6],
            "rank_computed": False,
        },
        "ideal_annihilator_grid": [
            {
                "ideal_power": r,
                "annihilator_power": p,
                "source_dimension": subspace_dimension(
                    12, minimum_ideal=r, annihilator_power=p
                ),
                "target_dimension": subspace_dimension(
                    23, minimum_ideal=r + 1, annihilator_power=p - 1
                ),
            }
            for r in range(5)
            for p in range(1, 7)
        ],
    }
    assert sum(
        layer(12, p, h)
        for p in range(6)
        for h in range(6 - p)
    ) == comb(35, 12)
    assert incidence_subspace == 86465 < comb(20, 8)
    assert min(rank_three.values()) == 12330
    assert min(rank_two.values()) == 42990
    assert 2 * min(rank_three.values()) > 6 * free_four[3]
    assert 2 * min(rank_two.values()) > 6 * free_four[2]
    assert all(
        row["source_dimension"] <= row["target_dimension"]
        for row in result["ideal_annihilator_grid"]
    )
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "T_dimension": incidence_subspace,
        "T_evaluation_rank_lower_bound": comb(20, 8),
        "degree_three_multiplication_rank_lower_bound": min(rank_three.values()),
        "degree_two_multiplication_rank_lower_bound": min(rank_two.values()),
        "remaining_free_square_dimension": 10 * free_five[6],
        "matrix_allocated": False,
    }))


if __name__ == "__main__":
    main()
