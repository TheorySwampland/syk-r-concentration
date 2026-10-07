"""Exact first-order certificate for one original-algebra deformation.

Run: uv run python research/syk-r-charge-concentration/msg/original-hankel-cubic-lift.py
No external dependency and no node sampling are used.
"""

from itertools import combinations
import json
from math import prod


PRIME = 32003
SOURCE = list(combinations(range(1, 9), 2))
TARGET = list(combinations(range(1, 9), 5))


def multiply(left, right):
    columns = list(zip(*right))
    return [
        [sum(x * y for x, y in zip(row, column)) % PRIME for column in columns]
        for row in left
    ]


def reduce(matrix):
    """Canonical Gauss-Jordan reduction, retaining the row transformation."""
    result = [row[:] for row in matrix]
    size = len(result)
    transform = [[int(i == j) for j in range(size)] for i in range(size)]
    determinant = 1
    pivot = []
    rank = 0
    for column in range(len(result[0])):
        found = next(
            (i for i in range(rank, size) if result[i][column]), None
        )
        if found is None:
            continue
        if found != rank:
            result[rank], result[found] = result[found], result[rank]
            transform[rank], transform[found] = transform[found], transform[rank]
            determinant = -determinant % PRIME
        inverse = pow(result[rank][column], -1, PRIME)
        determinant = determinant * inverse % PRIME
        result[rank] = [x * inverse % PRIME for x in result[rank]]
        transform[rank] = [x * inverse % PRIME for x in transform[rank]]
        for i in range(size):
            if i == rank:
                continue
            value = result[i][column]
            if value:
                result[i] = [
                    (x - value * y) % PRIME
                    for x, y in zip(result[i], result[rank])
                ]
                transform[i] = [
                    (x - value * y) % PRIME
                    for x, y in zip(transform[i], transform[rank])
                ]
        pivot.append(column)
        rank += 1
        if rank == size:
            break
    return result, transform, pivot, determinant


constant = [[0] * 56 for _ in TARGET]
derivative = [[0] * 56 for _ in TARGET]
for row, target in enumerate(TARGET):
    target_set = set(target)
    for column, source in enumerate(SOURCE):
        if not set(source) <= target_set:
            continue
        remainder = sorted(target_set - set(source))
        constant[row][column] = 6  # Coefficient in L^3.
        constant[row][28 + column] = (
            prod((j - i) ** 2 for i, j in combinations(remainder, 2)) % PRIME
        )
        if 8 in remainder:
            i, j = remainder[:2]
            derivative[row][28 + column] = (
                2 * (j - i) ** 2 * (8 - i) * (8 - j) * (16 - i - j)
            ) % PRIME

rref, row_transform, pivot, determinant_row_transform = reduce(constant)
assert pivot == list(range(52))
free = list(range(52, 56))

right_kernel = [
    [
        (-rref[i][column] if i < 52 else int(i == column)) % PRIME
        for column in free
    ]
    for i in range(56)
]
left_kernel = row_transform[52:]
assert multiply(constant, right_kernel) == [[0] * 4 for _ in range(56)]
assert multiply(left_kernel, constant) == [[0] * 56 for _ in range(4)]

induced = multiply(multiply(left_kernel, derivative), right_kernel)
expected = [
    [2990, 30233, 20385, 31939],
    [23816, 24678, 31599, 20956],
    [248, 30992, 11650, 16127],
    [27187, 19456, 3438, 12829],
]
assert induced == expected
_, _, induced_pivot, induced_inverse_determinant = reduce(induced)
assert induced_pivot == list(range(4))
determinant_induced = pow(induced_inverse_determinant, -1, PRIME)
assert determinant_induced == 8184
assert determinant_row_transform == 2594

# The source shear [I_52, right_kernel] has determinant one.
leading_coefficient = (
    determinant_induced * pow(determinant_row_transform, -1, PRIME)
) % PRIME
assert leading_coefficient == 22235

print(
    json.dumps(
        {
            "deformation": "t_i=i for i<=7; t_8=8+epsilon",
            "prime": PRIME,
            "constant_rank": len(pivot),
            "pivot_column": pivot,
            "induced_first_order_matrix": induced,
            "induced_determinant": determinant_induced,
            "row_transform_determinant": determinant_row_transform,
            "source_shear_determinant": 1,
            "original_determinant_epsilon4_coefficient": leading_coefficient,
        },
        indent=2,
    )
)
