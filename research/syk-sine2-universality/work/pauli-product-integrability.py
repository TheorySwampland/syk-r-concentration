"""Verify the exact nine-Pauli determinant normal form.

Run:
    uv run --with sympy python <path-to-this-file>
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

a, b, c, d, p, q, r, u, v = sp.symbols("a b c d p q r u v")
coefficient = [p, a + p, q, b + q, c - r, r, u, d - u - v, v]
hamiltonian = sp.zeros(8)
for (flip, phase_word), value in zip(LABEL, coefficient):
    phase = sp.I ** ((flip & phase_word).bit_count())
    for column in range(8):
        hamiltonian[column ^ flip, column] += (
            value * phase * (-1) ** ((phase_word & column).bit_count())
        )

first = a * (a + 2 * p)
second = b * (b + 2 * q)
third = c * (c - 2 * r)
left = d**2 - 2 * d * (u + v) + 2 * u * (u + v)
middle = d**2 - 2 * d * (u + v) + 2 * u * v
right = d**2 - 2 * d * (u + v) + 2 * v * (u + v)
square_root = (
    first**2
    + second**2
    + third**2
    - 2 * (first * second + first * third + second * third)
    - 2 * (first * left + second * middle + third * right)
    + d * (d - 2 * u) * (d - 2 * v) * (d - 2 * u - 2 * v)
)
unit = -64 * (a + 2 * p) * (b + 2 * q) * (c - 2 * r) * (d - u - v) ** 2
determinant = hamiltonian.det(method="domain-ge")
assert sp.expand(determinant - square_root**2 - a * b * c * unit) == 0

base = {a: 0, b: 0, c: 0, d: 0, p: -2, q: -3, r: -3, u: 1, v: -4}
assert square_root.subs(base) == 0
assert sp.diff(square_root, d).subs(base) == -96
assert unit.subs(base) == -82944
assert hamiltonian.subs(base)[1:, 1:].det() == 331776
print("Exact nine-variable identity: det H = P^2 + abc R")
print("P_d(base) = -96; R(base) = -82944")
print("Complementary determinant = 331776")
print("Local analytic normal form: z^2 + alpha*b*c")
