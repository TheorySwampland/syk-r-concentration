"""Complete symbolic matched body M_{0,6}; n and T stay indeterminate.

The source is Sym^4(old doublet) tensor Sym^2(new doublet), not the
unreduced S_2 tensor V_6 presentation. Heavy determinants are opt-in.
"""

from functools import lru_cache
from math import comb
from pathlib import Path
import argparse
import json

import sympy as sp
from sympy.polys.matrices import DomainMatrix
import first_depth_spectrum as aux

n, T = aux.n, aux.T


def add(result, key, value):
    result[key] = result.get(key, 0) + value


def clean(vector):
    return {key: sp.factor(value) for key, value in vector.items() if value != 0}


def highest(spin):
    # (ev-fu)^(3-L) e^(L+1) u^(L-1).
    d = 3-spin
    return {(spin+1+d-i, i, spin-1+i, d-i): sp.Integer((-1)**i*comb(d, i))
            for i in range(d+1)}


@lru_cache(None)
def body_descendant(spin, power):
    vector = highest(spin)
    for _ in range(power):
        result = {}
        for (e, f, u, v), value in vector.items():
            if e:
                add(result, (e-1, f+1, u, v), e*value)
            if u:
                add(result, (e, f, u-1, v+1), u*value)
        vector = clean(result)
    return vector


def body_linear(vector, letter):
    result = {}
    for (e, f, u, v), value in vector.items():
        if letter == "x":
            if f:
                add(result, (e, f-1, u+1, v), f*value)
        elif letter == "y":
            if f:
                add(result, (e, f-1, u, v+1), sp.Rational(f, 2)*value)
            if e:
                add(result, (e-1, f, u+1, v), -sp.Rational(e, 2)*value)
        elif e:
            add(result, (e-1, f, u, v+1), -e*value)
    return clean(result)


@lru_cache(None)
def body_pair(left_spin, left_lowering, right_spin, right_lowering, monomial):
    image = body_descendant(right_spin, right_lowering)
    for letter, count in zip(("x", "y", "z"), monomial):
        for _ in range(count):
            image = body_linear(image, letter)
    image = {(u, v, e, f): value for (e, f, u, v), value in image.items()}
    result = 0
    for (e, f, u, v), value in body_descendant(left_spin, left_lowering).items():
        assert e+f == 4 and u+v == 2
        result += value*image.get((e, f, u, v), 0)/sp.Integer(comb(4, f)*comb(2, v))
    # The unnormalized y^2 moment of e^4u^2 is 3.
    return sp.factor(result/3)


def gram_entry(row, col, axial=False):
    Jr, Lr, cr = (sp.sympify(v) for v in row)
    Jc, Lc, cc = (sp.sympify(v) for v in col)
    rows = (("FH", -1, (1, 1, 0)),
            ("HH", 2, (0, 2, 0)),
            ("HE", 1, (0, 1, 1))) if axial else aux.rows
    result = 0
    for i in range(cr+1):
        for j in range(cc+1):
            coefficient = aux.cg(Jr, Lr, cr, i)*aux.cg(Jc, Lc, cc, j)
            if not coefficient:
                continue
            for operator, sign, monomial in rows:
                bp = body_pair(Lr, cr-i, Lc, cc-j, monomial)
                if bp:
                    result += coefficient*sign*bp*aux.aux_pair(Jr, i, Jc, j, operator)
    value = sp.factor(sp.cancel(result))
    assert not value.has(sp.Float)
    return value


def basis(parity):
    if parity == "odd":
        return ((T-2, 3, 1), (T, 3, 3), (T+2, 3, 5),
                (T-2, 2, 0), (T, 2, 2), (T+2, 2, 4), (T, 1, 1))
    return ((T-3, 3, 0), (T-1, 3, 2), (T+1, 3, 4), (T+3, 3, 6),
            (T-1, 2, 1), (T+1, 2, 3), (T-1, 1, 0), (T+1, 1, 2))


def matrix_on(rows, axial=False):
    matrix = sp.zeros(len(rows))
    for i, row in enumerate(rows):
        for j, col in enumerate(rows):
            matrix[i, j] = gram_entry(row, col, axial)
        print("row", i, "done", flush=True)
    return matrix


def exact_determinant(matrix):
    """Clear row denominators before fraction-free polynomial elimination."""
    scaled = matrix.copy()
    denominators = []
    for i in range(matrix.rows):
        denominator = sp.lcm([sp.denom(sp.cancel(v)) for v in matrix.row(i)])
        denominators.append(denominator)
        for j in range(matrix.cols):
            scaled[i, j] = sp.cancel(matrix[i, j]*denominator)
    ring = sp.QQ.poly_ring(n, T)
    polynomial = DomainMatrix.from_Matrix(scaled).convert_to(ring).det()
    return sp.factor(sp.cancel(ring.to_sympy(polynomial)/sp.prod(denominators)))


def spectrum(parity, destination, determinant=False, axial=False):
    rows = basis(parity)
    matrix = matrix_on(rows)
    result = {
        "parity": parity,
        "basis": [[str(v) for v in row] for row in rows],
        "pairing": "complete old-new target flip and source contravariant metric, divided by 3",
        "row_normalization": "auxiliary highest norm N_J removed",
        "matrix": [[str(v) for v in matrix.row(i)] for i in range(matrix.rows)],
    }
    Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    if determinant:
        result["determinant"] = str(exact_determinant(matrix))
        print("determinant", result["determinant"], flush=True)
        Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    if axial:
        derivative = matrix_on(rows, True)
        result["axial_matrix"] = [[str(v) for v in derivative.row(i)] for i in range(matrix.rows)]
        Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    return matrix, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parity", choices=("odd", "even"))
    parser.add_argument("destination")
    parser.add_argument("--determinant", action="store_true")
    parser.add_argument("--axial", action="store_true")
    args = parser.parse_args()
    spectrum(args.parity, args.destination, args.determinant, args.axial)
