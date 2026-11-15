"""Exact jet check for the nine-Pauli critical point.

Run: uv run --with sympy python <path-to-this-file>
"""

import sympy as sp


LABEL = [
    (6, 6),
    (6, 0),
    (5, 5),
    (5, 0),
    (3, 0),
    (3, 4),
    (4, 1),
    (4, 0),
    (4, 3),
]
COEFFICIENT = [-2, -2, -3, -3, 3, -3, 1, 3, -4]
DIMENSION = 8


def pauli(x: int, z: int) -> sp.Matrix:
    result = sp.zeros(DIMENSION)
    phase = sp.I ** ((x & z).bit_count())
    for column in range(DIMENSION):
        result[column ^ x, column] = phase * (-1) ** ((z & column).bit_count())
    return result


operator = [pauli(x, z) for x, z in LABEL]
identity = sp.eye(DIMENSION)
for matrix in operator:
    assert matrix == matrix.T
    assert matrix * matrix == identity
for first in operator:
    for second in operator:
        assert first * second == second * first or first * second == -second * first

h0 = sum(
    (coefficient * matrix for coefficient, matrix in zip(COEFFICIENT, operator)),
    sp.zeros(DIMENSION),
)
assert h0[:, 0] == sp.zeros(DIMENSION, 1)
assert h0.rank() == DIMENSION - 1
assert all(matrix[0, 0] == 0 for matrix in operator)

parameter = sp.symbols("x0:4")
# One perturbation coordinate per distinct bit-flip channel.
perturbation = sum(
    (value * operator[index] for value, index in zip(parameter, [1, 3, 4, 7])),
    sp.zeros(DIMENSION),
)
inverse = h0[1:, 1:].inv()
column = perturbation[1:, 0]
quadratic = sp.factor(-(column.T * inverse * column)[0])
cubic = sp.factor(
    (column.T * inverse * perturbation[1:, 1:] * inverse * column)[0]
)
x0, x1, x2, x3 = parameter
linear = x0 + 2 * x1 + 6 * x2 + 2 * x3
assert sp.expand(quadratic - linear**2 / 144) == 0
null_substitution = -x0 / 2 - x1 - 3 * x2
cubic_on_null = sp.factor(cubic.subs(x3, null_substitution))
assert cubic_on_null == -x0 * x1 * x2 / 4

print("simple zero: rank(H0) = 7")
print("all nine Pauli expectations at |000> vanish")
print("quadratic jet:", quadratic)
print("cubic jet on the quadratic nullspace:", cubic_on_null)
