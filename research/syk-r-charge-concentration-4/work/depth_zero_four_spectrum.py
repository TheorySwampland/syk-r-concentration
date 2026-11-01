"""Complete symbolic matched spectrum on the body module M_{0,4}.

Both n and total spin T remain indeterminates. The actual body module is
Sym^3(old H) tensor Sym^1(new H), and the quadratic target reverses those
degrees. The bounded auxiliary calculation is reused read-only from the
first-depth spectrum implementation.
"""

from functools import lru_cache
from math import comb
from pathlib import Path
import argparse
import json

import sympy as sp

import first_depth_spectrum as aux

n, T = aux.n, aux.T


def add(result, key, value):
    result[key] = result.get(key, 0) + value


def clean(vector):
    return {key: sp.factor(value) for key, value in vector.items() if value != 0}


body_highest = {
    2: {(3, 0, 1, 0): sp.S.One},
    1: {(2, 1, 1, 0): sp.S.One, (3, 0, 0, 1): -sp.S.One},
}


@lru_cache(None)
def body_descendant(spin, power):
    vector = body_highest[spin]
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
        else:
            if e:
                add(result, (e-1, f, u, v+1), -e*value)
    return clean(result)


@lru_cache(None)
def body_pair(left_spin, left_lowering, right_spin, right_lowering, monomial):
    image = body_descendant(right_spin, right_lowering)
    for letter, count in zip(("x", "y", "z"), monomial):
        for _ in range(count):
            image = body_linear(image, letter)
    # Swap old and new factors to identify the full target with the source.
    image = {(u, v, e, f): value for (e, f, u, v), value in image.items()}
    result = 0
    for (e, f, u, v), value in body_descendant(left_spin, left_lowering).items():
        assert e+f == 3 and u+v == 1
        result += value*image.get((e, f, u, v), 0)/sp.Integer(comb(3, f))
    # <e^3u, J y^2(e^3u)> = 3/2 before this common normalization.
    return sp.factor(sp.Rational(2, 3)*result)


def gram_entry(row, col):
    Jr, Lr, cr = row
    Jc, Lc, cc = col
    result = 0
    for i in range(cr+1):
        for j in range(cc+1):
            coefficient = aux.cg(Jr, Lr, cr, i)*aux.cg(Jc, Lc, cc, j)
            for operator, sign, monomial in aux.rows:
                bp = body_pair(Lr, cr-i, Lc, cc-j, monomial)
                if bp:
                    result += coefficient*sign*bp*aux.aux_pair(Jr, i, Jc, j, operator)
    value = sp.factor(sp.cancel(result))
    assert not value.has(sp.Float)
    return value


def spectrum(parity, destination):
    if parity == "odd":
        basis = ((T-2, 2, 0), (T, 2, 2), (T+2, 2, 4), (T, 1, 1))
    else:
        basis = ((T-1, 2, 1), (T+1, 2, 3), (T-1, 1, 0), (T+1, 1, 2))
    matrix = sp.zeros(len(basis))
    for i, row in enumerate(basis):
        for j, col in enumerate(basis):
            matrix[i, j] = gram_entry(row, col)
        print("row", i, "done", flush=True)
    result = {
        "parity": parity,
        "basis": [[str(value) for value in row] for row in basis],
        "pairing": "source contravariant pairing after old-new target flip, times 2/3",
        "row_normalization": "auxiliary highest norm N_J removed",
        "matrix": [[str(value) for value in matrix.row(i)] for i in range(matrix.rows)],
    }
    Path(destination).write_text(json.dumps(result, indent=2)+"\n")
    determinant = sp.factor(matrix.det(method="domain-ge"))
    result["determinant"] = str(determinant)
    print("determinant", determinant, flush=True)
    Path(destination).write_text(json.dumps(result, indent=2)+"\n")
    return matrix, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parity", choices=("odd", "even"))
    parser.add_argument("destination")
    args = parser.parse_args()
    spectrum(args.parity, args.destination)
