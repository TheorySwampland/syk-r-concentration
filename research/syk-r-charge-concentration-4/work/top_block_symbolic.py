"""Symbolic highest-block Frobenius matrix; no physical instance sampling.

Run with ``uv run --with sympy python <file> <drop>``.  The depth ``s``
remains an indeterminate and the resonant auxiliary size is ``n=4*s+8``.
"""

from functools import lru_cache
from math import comb, factorial
import argparse
import json
from pathlib import Path

import sympy as sp

s = sp.Symbol("s", integer=True, positive=True)
n = 4 * s + 8


def falling(value, count):
    return sp.prod(value - i for i in range(count)) if count else sp.S.One


def rising(value, count):
    return sp.prod(value + i for i in range(count)) if count else sp.S.One


def add_term(result, key, value):
    if value != 0:
        result[key] = result.get(key, 0) + value


def clean(vector):
    result = {key: sp.factor(value) for key, value in vector.items() if value != 0}
    assert all(not value.has(sp.Float) for value in result.values())
    return result


def wedge(i, j):
    if i == j:
        return None, 0
    return ((i, j), 1) if i < j else ((j, i), -1)


def aux_highest(a):
    degree = 2 * a + 1
    return {
        (i, degree - i): (-1) ** i * comb(degree, i)
        for i in range(a + 1)
    }


def aux_lower(vector):
    result = {}
    for (i, j), value in vector.items():
        for ii, jj, factor in ((i + 1, j, n - i), (i, j + 1, n - j)):
            key, sign = wedge(ii, jj)
            if sign:
                add_term(result, key, value * factor * sign)
    return clean(result)


def body_highest(kind, j):
    # A key (a,b,c,r) denotes x**(s+a)*y**b*z**c*e**(2-r)*f**r.
    base = {
        "A": {(0, 0, 0, 0): 1},
        "B": {(0, 0, 0, 1): 1, (-1, 1, 0, 0): -1},
        "C": {(0, 0, 0, 2): 1, (-1, 1, 0, 1): -2,
              (-1, 0, 1, 0): 1},
    }[kind]
    result = {}
    # Delta**j * x**(-2*j) times the displayed base.
    for k in range(j + 1):
        delta = (-1) ** k * comb(j, k)
        for (a, b, c, r), value in base.items():
            add_term(result, (a - j - k, b + 2 * k, c + j - k, r),
                     delta * value)
    return clean(result)


def body_lower(vector):
    result = {}
    for (a, b, c, r), value in vector.items():
        add_term(result, (a - 1, b + 1, c, r), 2 * (s + a) * value)
        if b:
            add_term(result, (a, b - 1, c + 1, r), b * value)
        if r < 2:
            add_term(result, (a, b, c, r + 1), (2 - r) * value)
    return clean(result)


def iterate(operator, value, count):
    for _ in range(count):
        value = operator(value)
    return value


def highest_tensor(a, kind, j, excess):
    body_drop = 2 * j + {"A": 0, "B": 1, "C": 2}[kind]
    J = n - 2 * a - 1
    L = s + 1 - body_drop
    result = {}
    for i in range(excess + 1):
        coefficient = (
            (-1) ** i * comb(excess, i)
            * rising(2 * L - excess + 1, i) / falling(2 * J, i)
        )
        av = iterate(aux_lower, aux_highest(a), i)
        bv = iterate(body_lower, body_highest(kind, j), excess - i)
        for ak, ac in av.items():
            for bk, bc in bv.items():
                add_term(result, ak + bk, coefficient * ac * bc)
    return clean(result)


def basis(drop):
    result = []
    for a in range(drop // 2 + 1):
        for kind, offset in (("A", 0), ("B", 1), ("C", 2)):
            for j in range((drop - 2 * a - offset) // 2 + 1):
                excess = drop - 2 * a - 2 * j - offset
                result.append((f"a{a}_{kind}{j}_c{excess}",
                               highest_tensor(a, kind, j, excess)))
    return result


def one_op(op, i):
    if op == "H":
        return i, n - 2 * i
    if op == "F":
        return i + 1, n - i
    return i - 1, i


def compound(vector):
    result = {}
    rows = (
        (1, (2, 0, 0), (("F", "F"),)),
        (-1, (1, 1, 0), (("F", "H"), ("H", "F"))),
        (-1, (1, 0, 1), (("F", "E"), ("E", "F"))),
        (1, (0, 2, 0), (("H", "H"),)),
        (1, (0, 1, 1), (("H", "E"), ("E", "H"))),
        (1, (0, 0, 2), (("E", "E"),)),
    )
    for (i, j, a, b, c, r), value in vector.items():
        for sign, (da, db, dc), pairs in rows:
            for op, oq in pairs:
                ii, ci = one_op(op, i)
                jj, cj = one_op(oq, j)
                key, orientation = wedge(ii, jj)
                if orientation and ci != 0 and cj != 0:
                    add_term(result, key + (a + da, b + db, c + dc, r),
                             sign * orientation * ci * cj * value)
    return clean(result)


# Matrix potential (Y**2-4*X*Z)**s times the listed quadratic entries.
potential = {
    (0, 0): ((4, (0, 0, 2)),),
    (0, 1): ((-2, (0, 1, 1)),),
    (0, 2): ((1, (0, 2, 0)),),
    (1, 1): ((sp.Rational(1, 2), (0, 2, 0)), (2, (1, 0, 1))),
    (1, 2): ((-2, (1, 1, 0)),),
    (2, 2): ((4, (2, 0, 0)),),
}


def factorial_ratio(offset):
    if offset >= 0:
        return rising(s + 1, offset)
    return 1 / falling(s, -offset)


@lru_cache(None)
def body_pair(left, right):
    a, b, c, r = left
    d, e, f, t = right
    # Weyl acts by x<->z, y->-y, e->f, f->-e.
    ax, by, az = c + d, b + e, a + f
    result = 0
    for coefficient, (dx, dy, dz) in potential[tuple(sorted((2-r, t)))]:
        if (by-dy) % 2 or by-dy < 0:
            continue
        k = (by-dy)//2
        if ax-dx != -k or az-dz != -k:
            continue
        result += (
            coefficient * falling(s, k) / factorial(k)
            * sp.Rational(-1, 4)**k * factorial(by)
            * factorial_ratio(ax) * factorial_ratio(az) / 2
        )
    # Normalize by 2*(-4)**s*(s!)**2 throughout.
    return sp.factor((-1)**(b+r) * result)


@lru_cache(None)
def aux_norm(i, j):
    return factorial(i) * factorial(j) / (falling(n, i) * falling(n, j))


def gram_pair(left, right):
    result = 0
    buckets = {}
    for key, coefficient in right.items():
        buckets.setdefault(key[:2], []).append((key[2:], coefficient))
    for key, coefficient in left.items():
        ij, bk = key[:2], key[2:]
        for ck, value in buckets.get(ij, []):
            result += coefficient * value * aux_norm(*ij) * body_pair(bk, ck)
    return sp.factor(sp.cancel(result))


def calculate(drop, destination=None, determinant=True):
    vectors = basis(drop)
    print("basis", [label for label, _ in vectors], flush=True)
    images = [compound(vector) for _, vector in vectors]
    matrix = sp.zeros(len(vectors))
    for i, (_, vector) in enumerate(vectors):
        for j in range(i, len(vectors)):
            matrix[i, j] = gram_pair(vector, images[j])
            assert not matrix[i, j].has(sp.Float)
            matrix[j, i] = matrix[i, j]
        print("row", i, "done", flush=True)
    data = {"drop": drop, "basis": [label for label, _ in vectors],
            "matrix": [[str(value) for value in matrix.row(i)]
                       for i in range(matrix.rows)]}
    if destination:
        Path(destination).write_text(json.dumps(data, indent=2) + "\n")
    if determinant:
        factors = []
        reduced = matrix.copy()
        for i in range(matrix.rows):
            denominator = sp.lcm([sp.denom(value) for value in matrix.row(i)])
            entries = [sp.cancel(value * denominator) for value in matrix.row(i)]
            common = sp.gcd_list(entries)
            factors.append(sp.factor(common / denominator))
            for j, value in enumerate(entries):
                reduced[i, j] = sp.cancel(value / common)
        print("row factors", factors, flush=True)
        print("reduced degrees", [[sp.degree(v, s) for v in reduced.row(i)]
                                  for i in range(reduced.rows)], flush=True)
        det = sp.factor(reduced.det(method="domain-ge"))
        data["row_factors"] = [str(value) for value in factors]
        data["reduced_determinant"] = str(det)
        data["determinant"] = str(sp.factor(det * sp.prod(factors)))
        print("reduced determinant", det, flush=True)
        print("determinant", data["determinant"], flush=True)
        if destination:
            Path(destination).write_text(json.dumps(data, indent=2) + "\n")
    return matrix, data


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("drop", type=int)
    parser.add_argument("--output")
    parser.add_argument("--matrix-only", action="store_true")
    arguments = parser.parse_args()
    calculate(arguments.drop, arguments.output, not arguments.matrix_only)
