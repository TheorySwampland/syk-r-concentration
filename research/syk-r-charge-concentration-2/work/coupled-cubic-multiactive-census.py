"""Small coefficient counts for the actual multi-active cubic reduction."""

import argparse
import itertools
import json
import math
from functools import reduce
from pathlib import Path


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def power_one_plus(exponent):
    return [math.comb(exponent, degree) for degree in range(exponent + 1)]


def product(*polynomial):
    return reduce(multiply, polynomial, [1])


def coefficient(polynomial, degree):
    return polynomial[degree] if degree < len(polynomial) else 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    rank = {
        7: [1, 7, 21, 7, 1],
        9: [1, 9, 36, 80, 36, 9, 1],
        10: [1, 10, 45, 119, 119, 45, 10, 1],
    }
    compression = {
        7: [1, 6, 6, 1],
        9: [1, 8, 24, 24, 8, 1],
        10: [1, 9, 35, 0, 35, 9, 1],
    }
    pure = {}
    mixed = {}
    for n in [7, 9, 10]:
        other = [rank[m] for m in [7, 9, 10] if m != n]
        pure[str(n)] = coefficient(
            product(power_one_plus(n - 6), *other), 8
        )
        mixed[str(n)] = coefficient(
            product(power_one_plus(17 - n), rank[n]), 8
        )
    nonsimple_pair = power_one_plus(10)
    for degree, value in enumerate(power_one_plus(8)):
        nonsimple_pair[degree + 1] += 2 * value
    mixed["7"] = coefficient(product(nonsimple_pair, rank[7]), 8)
    trilinear = coefficient(product(*compression.values()), 8)
    uniform = min(*pure.values(), *mixed.values(), trilinear)
    rest_degree_three = coefficient(product(*rank.values()), 3)
    assert uniform == 8613
    assert rest_degree_three == 2567
    assert uniform > 3 * rest_degree_three

    dimensions = [7, 9, 9, 10]
    free = [rank[n] for n in dimensions]
    image = [[0] * 3 + polynomial for polynomial in free]
    homology = [
        [
            math.comb(n, degree)
            - coefficient(free_i, degree)
            - coefficient(image_i, degree)
            for degree in range(n + 1)
        ]
        for n, free_i, image_i in zip(dimensions, free, image)
    ]
    ideal_dimensions = {}
    for order in [2, 3, 4]:
        total = [0] * 36
        for state in itertools.product("FIH", repeat=4):
            if state.count("I") < order:
                continue
            current = product(
                *[
                    {"F": free, "I": image, "H": homology}[state[i]][i]
                    for i in range(4)
                ]
            )
            total = [a + b for a, b in zip(total, current)]
        ideal_dimensions[str(order)] = {
            "degree_12": total[12],
            "degree_23": total[23],
        }
    assert ideal_dimensions["2"]["degree_12"] == 9010001
    assert ideal_dimensions["3"]["degree_23"] == 532661476
    assert ideal_dimensions["4"]["degree_23"] == 78344714

    output = {
        "status": "exact coefficient arithmetic; no physical wall matrix",
        "three_block_dimension": [7, 9, 10],
        "local_rank_polynomial": rank,
        "coefficient_extraction_polynomial": compression,
        "pure_degree_3_rank_bound": pure,
        "degree_2_plus_1_bound_by_constant_block": mixed,
        "trilinear_rank_bound": trilinear,
        "uniform_degree_3_rank_bound": uniform,
        "three_multiplier_source_dimension": 3 * rest_degree_three,
        "ideal_dimension": ideal_dimensions,
        "leading_target_dimension": 532661476 - 78344714,
        "one_cohomology_layer_removed": 597348,
        "actual_second_layer_rank_bound": 623380,
        "actual_second_layer_kernel_bound": 8386621,
        "unresolved_free_source_dimension": 8386416,
    }
    argument.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
