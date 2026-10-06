"""Exact rational certificate for an unreachable conormal counterexample.

Run: uv run --with sympy python <this-file>
"""

from itertools import combinations
import json
from pathlib import Path

from sympy import Matrix


BASIS = {d: list(combinations(range(1, 10), d)) for d in range(10)}
POSITION = {d: {s: i for i, s in enumerate(b)} for d, b in BASIS.items()}
ALPHA = {(1, 2, 3): 1, (1, 4, 5): 1, (2, 6, 7): 1,
         (1, 8, 9): 1, (2, 8, 9): 1}


def wedge(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            if set(a).intersection(b):
                continue
            label = tuple(sorted(a + b))
            sign = (-1) ** sum(i > j for i in a for j in b)
            result[label] = result.get(label, 0) + sign * x * y
    return {s: c for s, c in result.items() if c}


def multiplication(alpha, degree):
    matrix = Matrix.zeros(len(BASIS[degree + 3]), len(BASIS[degree]))
    for j, s in enumerate(BASIS[degree]):
        for t, c in wedge(alpha, {s: 1}).items():
            matrix[POSITION[degree + 3][t], j] = c
    return matrix


def nullspace(degree):
    return [{s: c for s, c in zip(BASIS[degree], column) if c}
            for column in multiplication(ALPHA, degree).nullspace()]


def serialize(form):
    return {"".join(map(str, s)): str(c) for s, c in form.items()}


def span_matrix(forms):
    return Matrix([[form.get(s, 0) for form in forms] for s in BASIS[6]])


def main():
    r, l, t = (nullspace(d) for d in (2, 3, 4))
    ll = [wedge(a, b) for a, b in combinations(l, 2)]
    rt = [wedge(a, b) for a in r for b in t]
    ll_rank = span_matrix(ll).rank()
    q_matrix = span_matrix(ll + rt)
    _, selected = q_matrix.rref()
    q_rank = len(selected)
    assert (len(r), len(l), len(t), ll_rank, q_rank) == (1, 22, 91, 13, 21)
    assert r == [{(1, 2): 1}]
    assert all(not wedge(b, {(1, 2): 1}) for b in l)
    result = {"alpha": serialize(ALPHA), "field": "Q", "R_dimension": len(r),
              "L_dimension": len(l), "T_dimension": len(t), "L_square_dimension": ll_rank,
              "Q_dimension": q_rank, "R_basis": [serialize(b) for b in r],
              "L_basis": [serialize(b) for b in l],
              "Q_basis": [serialize((ll + rt)[j]) for j in selected],
              "every_B_in_L_annihilates_e12": True,
              "lower_regular_reachable": False}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
