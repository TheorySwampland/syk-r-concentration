"""Uniform full scalar M_{3,0} spectrum; n and T remain symbolic.

The actual scalar target is paired by (Y**2-4*X*Z)**3. This reuses only
the bounded-offset auxiliary representation machinery from the earlier
M_{1,2} calculation; its body pairing is replaced completely.
"""

from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse
import json

import sympy as sp
import first_depth_spectrum as aux

n, T = aux.n, aux.T
X, Y, Z = sp.symbols("X Y Z")
potential = sp.Poly((Y**2 - 4*X*Z)**3, X, Y, Z).as_dict()
highest = {
    2: {(2, 0, 0): sp.S.One},
    0: {(1, 0, 1): sp.S.One, (0, 2, 0): -sp.S.One},
}


@lru_cache(None)
def descendant(L, power):
    vector = highest[L]
    for _ in range(power):
        result = {}
        for (a, b, c), value in vector.items():
            if a:
                aux.add(result, (a-1, b+1, c), 2*a*value)
            if b:
                aux.add(result, (a, b-1, c+1), b*value)
        vector = result
    return vector


@lru_cache(None)
def body_pair(Lrow, r, Lcol, c, monomial):
    result = 0
    for (a, b, d), coefficient in descendant(Lrow, r).items():
        for (e, f, g), value in descendant(Lcol, c).items():
            exponents = (d+e+monomial[0], b+f+monomial[1], a+g+monomial[2])
            moment = potential.get(exponents, 0)
            result += (coefficient*value*(-1)**b*moment
                       *sp.prod(factorial(x) for x in exponents))
    return sp.factor(result / 384)


def gram_entry(row, col, axial=False):
    Jr, Lr, cr = (sp.sympify(v) for v in row)
    Jc, Lc, cc = (sp.sympify(v) for v in col)
    result = 0
    rows = (("FH", -1, (1, 1, 0)),
            ("HH", 2, (0, 2, 0)),
            ("HE", 1, (0, 1, 1))) if axial else aux.rows
    for i in range(cr+1):
        for j in range(cc+1):
            coefficient = aux.cg(Jr, Lr, cr, i)*aux.cg(Jc, Lc, cc, j)
            for operator, sign, monomial in rows:
                bp = body_pair(Lr, cr-i, Lc, cc-j, monomial)
                if bp:
                    result += coefficient*sign*bp*aux.aux_pair(Jr, i, Jc, j, operator)
    return sp.factor(sp.cancel(result))


def basis(parity):
    if parity == "odd":
        return ((T-2, 2, 0), (T, 2, 2), (T+2, 2, 4), (T, 0, 0))
    return ((T-1, 2, 1), (T+1, 2, 3))


def matrix_on(rows, axial=False):
    matrix = sp.zeros(len(rows))
    for i, row in enumerate(rows):
        for j, col in enumerate(rows):
            matrix[i, j] = gram_entry(row, col, axial)
        print("row", i, "done", flush=True)
    return matrix


def run(parity, destination, axial=False):
    rows = basis(parity)
    matrix = matrix_on(rows)
    result = {
        "parity": parity,
        "basis": [[str(v) for v in row] for row in rows],
        "pairing": "(Y**2-4*X*Z)**3, normalized by 384; auxiliary row by N_J",
        "matrix": [[str(v) for v in matrix.row(i)] for i in range(matrix.rows)],
    }
    Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    result["determinant"] = str(sp.factor(matrix.det(method="domain-ge")))
    print("determinant", result["determinant"], flush=True)
    if axial:
        derivative = matrix_on(rows, True)
        result["axial_matrix"] = [[str(v) for v in derivative.row(i)] for i in range(matrix.rows)]
        scalar = sp.factor(sp.cancel(sp.trace(matrix.adjugate()*derivative)))
        result["axial_determinant_derivative"] = str(scalar)
        print("axial determinant derivative", scalar, flush=True)
    Path(destination).write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parity", choices=("odd", "even"))
    parser.add_argument("destination")
    parser.add_argument("--axial", action="store_true")
    args = parser.parse_args()
    run(args.parity, args.destination, args.axial)
