"""Symbolic principal-minor certificate for the low-depth representation boundary.

The Gram matrix is first retained over Q(s). Each determinant below is a
rational-function identity before its indicated representation boundary is
taken. No physical exterior matrix is assembled or sampled.
"""

import argparse
import json
from pathlib import Path

import sympy as sp


def run(source, destination):
    s = sp.Symbol("s", integer=True, positive=True)
    data = json.loads(Path(source).read_text())
    matrix = sp.Matrix([[sp.sympify(value, locals={"s": s}) for value in row]
                        for row in data["matrix"]])
    assert not matrix.has(sp.Float)
    retained = {
        1: [0, 7, 9, 10, 11],
        2: [0, 1, 3, 5, 7, 8, 9, 10, 11],
        3: [i for i in range(12) if i != 2],
    }
    result = {"source": source, "normalization": "2*(-4)**s*(s!)**2",
              "boundary": {}}
    for depth, indices in retained.items():
        block = matrix.extract(indices, indices)
        factors = []
        reduced = block.copy()
        for i in range(block.rows):
            denominator = sp.lcm([sp.denom(v) for v in block.row(i)])
            numerators = [sp.cancel(v * denominator) for v in block.row(i)]
            common = sp.gcd_list(numerators)
            factors.append(sp.factor(common / denominator))
            for j, numerator in enumerate(numerators):
                reduced[i, j] = sp.cancel(numerator / common)
        polynomial = sp.factor(reduced.det(method="domain-ge"))
        determinant = sp.factor(polynomial * sp.prod(factors))
        boundary_value = sp.limit(determinant, s, depth)
        entry = {"indices": indices,
                 "basis": [data["basis"][i] for i in indices],
                 "row_factors": [str(v) for v in factors],
                 "reduced_determinant": str(polynomial),
                 "determinant": str(determinant),
                 "boundary_value": str(boundary_value)}
        assert boundary_value.is_finite and boundary_value != 0
        result["boundary"][str(depth)] = entry
        print("representation boundary", depth, "dimension", len(indices), flush=True)
        print("symbolic determinant", determinant, flush=True)
        print("boundary value", boundary_value, flush=True)
        Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("destination")
    args = parser.parse_args()
    run(args.source, args.destination)
