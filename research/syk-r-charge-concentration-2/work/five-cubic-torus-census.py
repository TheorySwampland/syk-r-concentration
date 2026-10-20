"""Exact character census for five seven-dimensional stable-cubic blocks.

Run from the repository root with:
    uv run python research/syk-r-charge-concentration-2/work/five-cubic-torus-census.py

No large exterior multiplication matrices are built.  The only local exterior
algebra has seven generators; the full character calculation uses polynomial
convolution and the 56 compositions of five into four weight classes.
"""

from collections import defaultdict
from itertools import combinations
import json
from math import comb, factorial
from pathlib import Path


WEIGHTS = ((0, 0), (1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1))
CLASS_NAMES = ("zero", "short", "long", "double_short")


def mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def power(poly, exponent):
    result = [1]
    for _ in range(exponent):
        result = mul(result, poly)
    return result


def coefficient(poly, degree):
    return poly[degree] if 0 <= degree < len(poly) else 0


def local_character():
    result = defaultdict(lambda: [0] * 8)
    for degree in range(8):
        for subset in combinations(range(7), degree):
            weight = tuple(sum(WEIGHTS[i][j] for i in subset) for j in range(2))
            result[weight][degree] += 1
    return result


def wedge_sign(left, right):
    if left & right:
        return 0
    inversions = sum(
        (right & ((1 << i) - 1)).bit_count()
        for i in range(5) if left & (1 << i)
    )
    return -1 if inversions % 2 else 1


def alternating_certificate():
    # gamma = z1*z2*z3 + z1*z4*z5.
    gamma = (0b00111, 0b11001)
    matrix = []
    for i in range(5):
        row = []
        for j in range(5):
            value = 0
            for term in gamma:
                first = wedge_sign(1 << i, term)
                second = wedge_sign((1 << i) | term, 1 << j)
                if ((1 << i) | term | (1 << j)) == 31:
                    value += first * second
            row.append(value)
        matrix.append(row)
    if any(matrix[i][j] != -matrix[j][i] for i in range(5) for j in range(5)):
        raise ArithmeticError("Certificate is not alternating")
    # The lower four-dimensional block consists of two nonsingular 2x2 blocks.
    if matrix[1][2] * matrix[3][4] == 0:
        raise ArithmeticError("Certificate does not have rank four")
    return matrix


def main():
    by_polynomial = defaultdict(list)
    for weight, polynomial in local_character().items():
        by_polynomial[tuple(polynomial)].append(weight)
    local_classes = sorted(by_polynomial, key=lambda p: next(i for i, x in enumerate(p) if x))
    local = [
        {
            "name": name,
            "polynomial": list(poly),
            "multiplicity": len(by_polynomial[poly]),
            "weights": sorted(by_polynomial[poly]),
        }
        for name, poly in zip(CLASS_NAMES, local_classes)
    ]

    census = []
    total_source_dimension = 0
    active_weights = 0
    absent_weights = 0
    dimension_histogram = defaultdict(int)
    for n0 in range(6):
        for n1 in range(6 - n0):
            for n2 in range(6 - n0 - n1):
                counts = (n0, n1, n2, 5 - n0 - n1 - n2)
                polynomial = [1]
                number_of_weights = factorial(5)
                for count, entry in zip(counts, local):
                    polynomial = mul(polynomial, power(entry["polynomial"], count))
                    number_of_weights //= factorial(count)
                    number_of_weights *= entry["multiplicity"] ** count
                source = coefficient(polynomial, 12)
                target = coefficient(polynomial, 23)
                if source != target:
                    raise ArithmeticError("Unexpected character dimension mismatch")
                total_source_dimension += source * number_of_weights
                if source:
                    active_weights += number_of_weights
                else:
                    absent_weights += number_of_weights
                dimension_histogram[source] += number_of_weights
                census.append(
                    {
                        "class_counts": dict(zip(CLASS_NAMES, counts)),
                        "number_of_exact_weights": number_of_weights,
                        "source_dimension_per_weight": source,
                        "target_dimension_per_weight": target,
                        "total_source_dimension": source * number_of_weights,
                    }
                )

    zero = power(local[0]["polynomial"], 5)
    quotient_zero = power([1, 1, 3, 4, 4], 5)
    forced_sectors = [
        row for row in census
        if tuple(row["class_counts"][name] for name in CLASS_NAMES)
        in ((0, 0, 4, 1), (1, 0, 1, 3))
    ]
    forced_kernel = sum(row["number_of_exact_weights"] for row in forced_sectors)
    if total_source_dimension != comb(35, 12):
        raise ArithmeticError("Character dimensions do not sum to the exterior dimension")
    if active_weights + absent_weights != 19**5:
        raise ArithmeticError("Incorrect count of exact weights")

    result = {
        "local_generator_weights": WEIGHTS,
        "local_character_class": local,
        "summary": {
            "number_of_class_compositions": len(census),
            "number_of_exact_weights_all_degrees": 19**5,
            "number_of_active_weights_at_degree_12": active_weights,
            "number_of_absent_weights_at_degree_12": absent_weights,
            "source_dimension": total_source_dimension,
            "zero_weight_source_dimension": zero[12],
            "dimension_mismatch_lower_bound": 0,
            "degree_8_invariant_dimension": zero[8],
            "five_coefficient_parameter_dimension_before_relations": 5 * zero[8],
            "degree_11_invariant_dimension": zero[11],
            "degree_11_invariant_common_ideal_dimension": zero[11] - quotient_zero[11],
            "forced_odd_alternating_sector": forced_sectors,
            "forced_actual_endpoint_dimension": forced_kernel,
            "forced_raw_central_corank_if_C_times_V_injective": (
                forced_kernel + 35
            ),
        },
        "rank_four_alternating_certificate": alternating_certificate(),
        "source_dimension_histogram": dict(sorted(dimension_histogram.items())),
        "character_census": census,
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["summary"], indent=2))
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
