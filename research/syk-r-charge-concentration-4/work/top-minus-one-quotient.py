"""Exact full-Cartan-quotient block one spin below the top resonance.

The depth s remains an indeterminate and n=4*s+8. No physical instance
is sampled. Run with uv run --with sympy python <file>.
"""

from functools import lru_cache
from math import factorial
from pathlib import Path
import importlib.util
import json
import argparse

import sympy as sp

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("top_symbolic", HERE / "top_block_symbolic.py")
top = importlib.util.module_from_spec(spec)
spec.loader.exec_module(top)
s = top.s
n = top.n
boundary = None
# Keep empty products symbolic before Python's division is evaluated.
top.falling = lambda value, count: sp.Mul(*(value-i for i in range(count)))
top.rising = lambda value, count: sp.Mul(*(value+i for i in range(count)))


def body_basis(degree_offset, index):
    """x**(s+a)*y**b*z**c*e**(2-r)*f**r, in one complete weight."""
    result = []
    if index < 0:
        return result
    for r in range(3):
        for c in range(index // 2 + 1):
            b = index - 2*c - r
            if b >= 0 and (boundary is None or s+degree_offset-b-c >= 0):
                result.append((degree_offset-b-c, b, c, r))
    return result


def relation(index, multiplier):
    result = {}
    if index < 0:
        return result
    da, db, dc = multiplier
    for r in range(3):
        for c in range(index // 2 + 1):
            b = index-2*c-r
            if b < 0:
                continue
            coefficient = (
                sp.binomial(2, r) * 2**b * top.falling(s+1, b+c)
                / (factorial(b)*factorial(c))
            )
            key = (1-b-c+da, b+db, c+dc, r)
            if coefficient != 0:
                result[key] = coefficient
    return result


@lru_cache(None)
def quotient(index):
    """Inverse of [Delta*source | xR,yR,zR] in the full target weight."""
    source = body_basis(0, index)
    target = body_basis(2, index+2)
    positions = {key: i for i, key in enumerate(target)}
    matrix = sp.zeros(len(target), len(source)+3)
    for j, (a,b,c,r) in enumerate(source):
        matrix[positions[(a+1,b,c+1,r)], j] += 1
        matrix[positions[(a,b+2,c,r)], j] -= 1
    for j, (shift, multiplier) in enumerate(((0,(1,0,0)),(1,(0,1,0)),(2,(0,0,1)))):
        for key, value in relation(index+2-shift, multiplier).items():
            matrix[positions[key], len(source)+j] += value
    if not source:
        if matrix.rank() != len(target):
            raise ArithmeticError("Upper target weight has an unretained relation")
        return source, target, sp.zeros(0,len(target)), sp.S.One
    determinant = sp.factor(matrix.det(method="domain-ge"))
    if determinant == 0:
        raise ArithmeticError("Full Delta/Cartan matrix is singular")
    inverse = matrix.inv(method="DM")[:len(source), :]
    inverse = inverse.applyfunc(sp.factor)
    print("body quotient", index, "size", matrix.rows, "det", determinant, flush=True)
    return source, target, inverse, determinant


def weight_basis(level):
    result = []
    for auxiliary_degree in range(1, level+1):
        index = level-auxiliary_degree
        for i in range((auxiliary_degree+1)//2):
            j = auxiliary_degree-i
            if i >= j:
                continue
            for key in body_basis(0, index):
                result.append((i,j)+key)
    return result


def reduce_image(vector, level):
    grouped = {}
    for key, coefficient in vector.items():
        grouped.setdefault(key[:2], {})[key[2:]] = coefficient
    result = {}
    for ij, body in grouped.items():
        index = level-sum(ij)
        source, target, reduction, _ = quotient(index)
        coordinates = sp.Matrix([body.get(key, 0) for key in target])
        reduced = reduction*coordinates
        for key, coefficient in zip(source, reduced):
            coefficient = sp.factor(coefficient)
            if coefficient != 0:
                result[ij+key] = coefficient
    return result


def calculate(short_depth=None):
    global s, n, boundary
    if short_depth is not None:
        boundary = short_depth
        s = sp.Integer(short_depth)
        n = sp.Symbol("n", integer=True, positive=True)
        top.s, top.n = s, n
    drop = 3
    level = drop+1
    vectors = top.basis(drop)
    if boundary == 1:
        allowed = {"a0_A0_c3", "a0_B0_c2", "a1_A0_c1", "a1_B0_c0"}
        vectors = [(label,vector) for label,vector in vectors if label in allowed]
    elif boundary == 2:
        vectors = [(label,vector) for label,vector in vectors if label != "a0_B1_c0"]
    if any(sp.sympify(value).has(sp.Float) for _,vector in vectors for value in vector.values()):
        raise ArithmeticError("Inexact highest coefficient")
    ambient = weight_basis(level)
    positions = {key: i for i,key in enumerate(ambient)}
    highest = sp.zeros(len(ambient), len(vectors))
    for j, (_, vector) in enumerate(vectors):
        for key, coefficient in vector.items():
            highest[positions[key], j] += coefficient
    rows = highest.T.rref()[1]
    if len(rows) != len(vectors):
        raise ArithmeticError("Highest source basis is dependent")
    coordinate_inverse = highest[list(rows), :].inv(method="DM")
    matrix = sp.zeros(len(vectors))
    for j, (label, vector) in enumerate(vectors):
        image = reduce_image(top.compound(vector), level)
        full = sp.Matrix([image.get(key,0) for key in ambient])
        coordinates = coordinate_inverse*full[list(rows), :]
        for i,value in enumerate(coordinates):
            matrix[i,j] = sp.factor(value)
        defect = highest*matrix[:,j]-full
        if any(sp.cancel(value) != 0 for value in defect):
            raise ArithmeticError("Normalized image left its full highest block")
        print("column", j, label, "done", flush=True)
    row_factors = []
    if any(value.has(sp.Float) for value in matrix):
        raise ArithmeticError("Inexact quotient coefficient")
    reduced = matrix.copy()
    for i in range(matrix.rows):
        denominator = sp.lcm([sp.denom(value) for value in matrix.row(i)])
        entries = [sp.cancel(value*denominator) for value in matrix.row(i)]
        common = sp.gcd_list(entries)
        row_factors.append(sp.factor(common/denominator))
        for j,value in enumerate(entries):
            reduced[i,j] = sp.cancel(value/common)
    print("row factors", row_factors, flush=True)
    determinant = sp.factor(reduced.det(method="domain-ge"))
    total = sp.factor(determinant*sp.prod(row_factors))
    print("reduced determinant", determinant, flush=True)
    print("determinant", total, flush=True)
    output = {
        "depth": "s (indeterminate)" if boundary is None else str(boundary),
        "auxiliary_degree": "n=4*s+8" if boundary is None else "n (indeterminate)",
        "total_spin": "n+s-3=T-1",
        "body_validity": "s>=3" if boundary is None else f"s={boundary}; n symbolic",
        "basis": [label for label,_ in vectors],
        "matrix": [[str(value) for value in matrix.row(i)] for i in range(matrix.rows)],
        "row_factors": [str(value) for value in row_factors],
        "reduced_matrix": [[str(value) for value in reduced.row(i)] for i in range(reduced.rows)],
        "reduced_determinant": str(determinant), "determinant": str(total),
    }
    suffix = "" if boundary is None else f"-boundary-{boundary}"
    (HERE / f"top-minus-one-quotient{suffix}.json").write_text(json.dumps(output, indent=2)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--boundary", type=int, choices=(1,2))
    arguments = parser.parse_args()
    calculate(arguments.boundary)
