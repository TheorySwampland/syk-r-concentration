"""Exact small endpoint matrices for selected five-block torus sectors.

Within each block, bits 0,...,6 denote (z,x,xbar,y,ybar,w,wbar).
Global bit 7*i+j denotes local coordinate j in zero-based block i.
An ideal certificate entry [[i, b_mask], coefficient] denotes
coefficient * a_i wedge b_mask, with the mask monomial written in increasing
global bit order. Matrix rows and columns use the recorded target and source
mask lists, respectively.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
import random


WEIGHTS = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
# This all-positive five-term cubic is diagonally equivalent to the main
# normal form z*x*xbar + z*y*ybar - z*w*wbar + x*y*wbar + xbar*ybar*w:
# apply z -> -z, xbar -> -xbar, and ybar -> -ybar in every block.
# The change preserves torus weights and carries every recorded ideal
# certificate to that normal form, changing only coefficient/basis signs.
PHI = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 6), (2, 4, 5)]
CHARGE = {"Z": (0, 0), "S": (1, 0), "L": (2, 1), "D": (2, 0)}


def wedge_sign(a, b):
    inversions = 0
    while a:
        low = a & -a
        inversions += (b & (low - 1)).bit_count()
        a -= low
    return -1 if inversions % 2 else 1


def local_basis(charge):
    return [
        mask
        for mask in range(128)
        if tuple(sum(WEIGHTS[i][j] for i in range(7) if mask >> i & 1) for j in range(2))
        == charge
    ]


def global_basis(types, degree):
    choices = [local_basis(CHARGE[t]) for t in types]
    return [
        sum(mask << (7 * i) for i, mask in enumerate(masks))
        for masks in product(*choices)
        if sum(mask.bit_count() for mask in masks) == degree
    ]


def rank(matrix, prime=1000003):
    a = [[x % prime for x in row] for row in matrix]
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inv = pow(a[row][col], -1, prime)
        a[row] = [x * inv % prime for x in a[row]]
        for i in range(row + 1, len(a)):
            factor = a[i][col]
            if factor:
                a[i] = [(x - factor * y) % prime for x, y in zip(a[i], a[row])]
        row += 1
    return row


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    result = Fraction(1)
    for col in range(len(a)):
        pivot = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            result = -result
        result *= a[col][col]
        for i in range(col + 1, len(a)):
            factor = a[i][col] / a[col][col]
            for j in range(col + 1, len(a)):
                a[i][j] -= factor * a[col][j]
            a[i][col] = 0
    assert result.denominator == 1
    return result.numerator


def analyze(types):
    source = global_basis(types, 12)
    target = global_basis(types, 23)
    n = len(source)
    assert len(target) == n
    full = defaultdict(lambda: defaultdict(int))
    ideal = defaultdict(lambda: defaultdict(int))
    phi_masks = [[sum(1 << (7 * i + j) for j in term) for term in PHI] for i in range(5)]
    for row, t in enumerate(target):
        for col, s in enumerate(source):
            if s & t != s:
                continue
            c = t ^ s
            sign = wedge_sign(c, s)
            full[c][row, col] += sign
            for i, terms in enumerate(phi_masks):
                for a in terms:
                    if a & c == a:
                        b = c ^ a
                        ideal[i, b][row, col] += sign * wedge_sign(a, b)
    result = {"type": types, "dimension": n, "source": source, "target": target}
    rng = random.Random(739)
    for name, generators in [("full", full), ("ideal", ideal)]:
        def make_matrix(coeff):
            matrix = [[0] * n for _ in range(n)]
            for key, entries in generators.items():
                for (row, col), value in entries.items():
                    matrix[row][col] += coeff.get(key, 0) * value
            return matrix

        ranks = []
        best = None
        for trial in range(20):
            coeff = {key: rng.randint(-2, 2) for key in generators}
            matrix = make_matrix(coeff)
            ranks.append(rank(matrix))
            if best is None or ranks[-1] > best["rank"]:
                best = {
                    "rank": ranks[-1],
                    "determinant": determinant(matrix),
                    "matrix": matrix,
                    "coefficient": [[key, value] for key, value in coeff.items() if value],
                }
        if best["rank"] == n:
            coeff = dict(best["coefficient"])
            for key in list(coeff):
                old = coeff.pop(key)
                if rank(make_matrix(coeff)) < n:
                    coeff[key] = old
            for key in coeff:
                old = coeff[key]
                coeff[key] = 1
                if rank(make_matrix(coeff)) < n:
                    coeff[key] = old
            matrix = make_matrix(coeff)
            best = {
                "rank": n,
                "determinant": determinant(matrix),
                "matrix": matrix,
                "coefficient": [[key, value] for key, value in coeff.items() if value],
            }
        result[name] = {
            "generator_count": len(generators),
            "sample_ranks": ranks,
            "best": best,
        }
    return result


if __name__ == "__main__":
    result = [analyze(types) for types in ["SLLDD", "SSDDD", "ZLDDD", "LLLLD"]]
    print(json.dumps(result, indent=2))
