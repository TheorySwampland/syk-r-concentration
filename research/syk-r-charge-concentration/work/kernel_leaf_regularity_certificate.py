"""Certify the extra lower-gap check for the leaf-regularity scope example.

Run: uv run --with sympy python <this-file>
The global cubic rank 80 is a reviewed upstream input, not re-audited here.
"""

from itertools import combinations
import json

from sympy import Matrix


C = {
    (1, 2, 3): 1,
    (4, 5, 6): 1,
    (1, 7, 8): 1,
    (2, 4, 9): 1,
    (3, 6, 7): 1,
    (2, 5, 8): 1,
    (1, 6, 9): 1,
    (3, 5, 9): 1,
}
B = {(1, 2, 5): -1, (2, 7, 9): -1, (5, 6, 7): 1}
ETA = {(2, 7): 1}
MINOR_ROWS = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
    17, 18, 21, 22, 23, 24, 27, 30, 31, 32, 33, 34, 35,
    41, 47, 51, 52, 53, 54, 69,
]


def product(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            if set(a).intersection(b):
                continue
            sign = (-1) ** sum(i > j for i in a for j in b)
            label = tuple(sorted(a + b))
            result[label] = result.get(label, 0) + sign * x * y
    return {label: value for label, value in result.items() if value}


def main():
    source = list(combinations(range(1, 10), 2))
    target = list(combinations(range(1, 10), 5))
    position = {label: i for i, label in enumerate(target)}
    matrix = Matrix.zeros(len(target), len(source))
    for j, label in enumerate(source):
        for image_label, value in product(C, {label: 1}).items():
            matrix[position[image_label], j] = value
    determinant = matrix[MINOR_ROWS, :].det()
    assert determinant == 2
    assert product(C, B) == {}
    assert product(B, ETA) == {}
    print(json.dumps({
        "degree_two_source_dimension": len(source),
        "minor_row_index_zero_based_lexicographic": MINOR_ROWS,
        "minor_determinant": int(determinant),
        "C_times_B_zero": True,
        "B_times_e27_zero": True,
        "upstream_global_degree_three_rank": 80,
        "global_degree_three_rank_recomputed": False,
    }, indent=2))


if __name__ == "__main__":
    main()
