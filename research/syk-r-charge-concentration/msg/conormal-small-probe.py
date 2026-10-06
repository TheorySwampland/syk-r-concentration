"""Bounded diagnostic of L^2 + RT for actual nine-variable cubics.

Run with uv run --with numpy python <this-file>.
Finite-field output is exploratory, unless separately promoted to a rational proof.
"""

from itertools import combinations
import json
from pathlib import Path

import numpy as np


PRIME = 1009
BASIS = {degree: [sum(1 << i for i in s) for s in combinations(range(9), degree)]
         for degree in range(10)}
INDEX = {degree: {s: i for i, s in enumerate(b)} for degree, b in BASIS.items()}


def sign(left, right):
    return -1 if sum((right & ((1 << i) - 1)).bit_count()
                     for i in range(9) if left & (1 << i)) % 2 else 1


def kernel(matrix):
    matrix = matrix.copy() % PRIME
    rows, columns = matrix.shape
    pivot = []
    for column in range(columns):
        hits = np.flatnonzero(matrix[len(pivot):, column])
        if not len(hits):
            continue
        row = len(pivot)
        selected = row + hits[0]
        matrix[[row, selected]] = matrix[[selected, row]]
        matrix[row] = matrix[row] * pow(int(matrix[row, column]), -1, PRIME) % PRIME
        coefficient = matrix[:, column].copy()
        coefficient[row] = 0
        matrix = (matrix - coefficient[:, None] * matrix[row]) % PRIME
        pivot.append(column)
        if len(pivot) == rows:
            break
    free = [column for column in range(columns) if column not in pivot]
    basis = np.zeros((columns, len(free)), dtype=np.int64)
    basis[free, np.arange(len(free))] = 1
    if pivot:
        basis[pivot] = -matrix[:len(pivot), free] % PRIME
    return basis


def wedge_matrix(alpha, degree):
    matrix = np.zeros((len(BASIS[degree + 3]), len(BASIS[degree])), dtype=np.int64)
    for column, right in enumerate(BASIS[degree]):
        for left, coefficient in alpha.items():
            if not left & right:
                matrix[INDEX[degree + 3][left | right], column] += coefficient * sign(left, right)
    return matrix


def sparse_basis(matrix, degree):
    return [{BASIS[degree][i]: int(column[i]) for i in np.flatnonzero(column)}
            for column in matrix.T]


def wedge(left, right):
    result = np.zeros(84, dtype=np.int64)
    for a, x in left.items():
        for b, y in right.items():
            if not a & b:
                result[INDEX[6][a | b]] += sign(a, b) * x * y
    return result % PRIME


def inspect(alpha):
    spaces = {degree: sparse_basis(kernel(wedge_matrix(alpha, degree)), degree)
              for degree in (2, 3, 4)}
    reduced = {}

    def insert(vector):
        for pivot, basis_vector in reduced.items():
            vector = (vector - vector[pivot] * basis_vector) % PRIME
        hits = np.flatnonzero(vector)
        if len(hits):
            pivot = int(hits[0])
            reduced[pivot] = vector * pow(int(vector[pivot]), -1, PRIME) % PRIME

    for i, left in enumerate(spaces[3]):
        for right in spaces[3][i + 1:]:
            insert(wedge(left, right))
    middle = len(reduced)
    for left in spaces[2]:
        for right in spaces[4]:
            insert(wedge(left, right))
    return {"R": len(spaces[2]), "L": len(spaces[3]), "T": len(spaces[4]),
            "L_square": middle, "Q": len(reduced), "margin": len(reduced) - len(spaces[3])}


def mask(label):
    return sum(1 << (int(i) - 1) for i in label)


def candidate():
    yield "decomposable", {mask("123"): 1}
    yield "two-volume", {mask("123"): 1, mask("456"): 1}
    yield "three-volume", {mask("123"): 1, mask("456"): 1, mask("789"): 1}
    yield "reachable-leaf-bad", {mask("125"): -1, mask("279"): -1, mask("567"): 1}
    rng = np.random.default_rng(20261006)
    pools = {
        "meet-two": [s for s in BASIS[3] if s & 3],
        "six-variable": [s for s in BASIS[3] if s < 64],
        "seven-variable": [s for s in BASIS[3] if s < 128],
        "eight-variable": [s for s in BASIS[3] if s < 256],
    }
    for name, pool in pools.items():
        for count in (2, 3, 4, 6, 9, 15, len(pool)):
            for sample in range(3):
                support = rng.choice(pool, min(count, len(pool)), replace=False)
                alpha = {int(s): int(c) for s, c in zip(support, rng.choice((-2, -1, 1, 2), len(support)))}
                yield f"{name}-{count}-{sample}", alpha


def main():
    result = []
    for name, alpha in candidate():
        row = {"name": name, **inspect(alpha), "alpha": {str(k): v for k, v in alpha.items()}}
        result.append(row)
        print(json.dumps({k: v for k, v in row.items() if k != "alpha"}), flush=True)
    Path(__file__).with_suffix(".json").write_text(json.dumps({"prime": PRIME, "case": result}, indent=2) + "\n")


if __name__ == "__main__":
    main()
