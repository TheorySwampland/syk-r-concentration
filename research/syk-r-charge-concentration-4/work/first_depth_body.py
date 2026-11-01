"""Exact body multiplication on M_{1,2}; no physical parameter instances.

The source is the complete nine-dimensional S_1 tensor V_2.  All target
relations are retained by the actual Frobenius inverse form.  The six
quadratic maps are normalized by the genuine isomorphism y^2.
Run with: uv run --with sympy python <file>
"""

import json
from pathlib import Path

import sympy as sp

X, Y, Z = sp.symbols("X Y Z")
variables = (X, Y, Z)
quadratic = X * Z - Y**2 / 4
potential = quadratic * sp.Matrix(
    [
        [Z**2, -Y * Z / 2, Y**2 / 4],
        [-Y * Z / 2, (X * Z + Y**2 / 4) / 2, -X * Y / 2],
        [Y**2 / 4, -X * Y / 2, X**2],
    ]
)
basis = [(coordinate, generator) for coordinate in range(3) for generator in range(3)]
labels = [
    f"{coordinate} {generator}"
    for coordinate in ("x", "y", "z")
    for generator in ("e2", "ef", "f2")
]


def pairing(row, column, monomial):
    coordinate, generator = basis[row]
    other_coordinate, other_generator = basis[column]
    exponent = [0, 0, 0]
    exponent[2 - coordinate] += 1
    exponent[other_coordinate] += 1
    exponent = [entry + shift for entry, shift in zip(exponent, monomial)]
    sign = (-1) ** ((coordinate == 1) + generator)
    polynomial = sp.Poly(potential[2 - generator, other_generator], *variables)
    return (
        sign
        * polynomial.coeff_monomial(tuple(exponent))
        * sp.prod(sp.factorial(entry) for entry in exponent)
    )


monomials = {
    "xx": (2, 0, 0),
    "xy": (1, 1, 0),
    "xz": (1, 0, 1),
    "yy": (0, 2, 0),
    "yz": (0, 1, 1),
    "zz": (0, 0, 2),
}
gram = {
    name: sp.Matrix(9, 9, lambda i, j: pairing(i, j, monomial))
    for name, monomial in monomials.items()
}
reference = gram["yy"]
assert reference.det() == -sp.Rational(729, 8192)
inverse = reference.inv()
data = {
    "basis": labels,
    "normalization": "quadratic map divided by the actual y^2 isomorphism",
    "gram_y2": [[str(value) for value in reference.row(i)] for i in range(9)],
    "gram_y2_determinant": str(reference.det()),
    "map": {},
}
for name in monomials:
    matrix = inverse * gram[name]
    assert all(not entry.has(sp.Float) for entry in matrix)
    data["map"][name] = [
        [str(value) for value in matrix.row(i)] for i in range(9)
    ]
    print(name, "nonzero entries", sum(entry != 0 for entry in matrix))

destination = Path(__file__).with_name("first-depth-body.json")
destination.write_text(json.dumps(data, indent=2) + "\n")
print("saved", destination)
