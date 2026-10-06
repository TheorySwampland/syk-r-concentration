"""One exact small calibration of the unrestricted three-block first-order map."""

from itertools import combinations
from random import Random
import json


def mask(support):
    return sum(1 << i for i in support)


def wedge_sign(left, right):
    parity = sum((right & ((1 << i) - 1)).bit_count() for i in range(11) if left >> i & 1)
    return -1 if parity % 2 else 1


def rank_mod(matrix, prime):
    rows = [row[:] for row in matrix]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][col], -1, prime)
        rows[rank] = [(entry * inverse) % prime for entry in rows[rank]]
        for i in range(rank + 1, len(rows)):
            if rows[i][col]:
                factor = rows[i][col]
                rows[i] = [(a - factor * b) % prime for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


q, n, p, prime, seed = 3, 11, 4, 1009, 20261006
blocks = [mask(range(0, 3)), mask(range(3, 6)), mask(range(6, 9))]
vertices = [
    mask(support)
    for support in combinations(range(n), p)
    if all(1 <= (mask(support) & block).bit_count() <= q - 1 for block in blocks)
]
random = Random(seed)
coefficient = {
    mask(support): random.randrange(prime)
    for support in combinations(range(n), q)
}
full = (1 << n) - 1
matrix = []
for left in vertices:
    row = []
    for right in vertices:
        if left & right:
            row.append(0)
            continue
        color = full ^ (left | right)
        sign = wedge_sign(left, color) * wedge_sign(left | color, right)
        row.append(sign * coefficient[color] % prime)
    matrix.append(row)

assert len(vertices) == 135
assert all(matrix[i][j] == matrix[j][i] for i in range(135) for j in range(135))
result = {
    "scope": "One small calibration; no unrestricted all-q conclusion",
    "q": q,
    "n": n,
    "p": p,
    "prime": prime,
    "seed": seed,
    "dimension": len(vertices),
    "rank": rank_mod(matrix, prime),
    "matrix_convention": "[e_I wedge F wedge e_J]_top; identical color uses identical coefficient",
}
print(json.dumps(result, indent=2))
