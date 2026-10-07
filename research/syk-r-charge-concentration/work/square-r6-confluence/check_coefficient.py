"""Check the finite residue identities for the r=6 Laughlin square.

Run: uv run --with sympy python check_coefficient.py
No exterior matrix or rank computation is constructed.
"""

from math import comb, factorial

import sympy as sp


u, v, alpha, beta, exponent = sp.symbols("u v alpha beta exponent")
hafnian_coefficient = (1680, -120, 24, -12, 24)

# Compute the coefficient prescribed by equation (9), directly expanding the
# two inverse quadratic factors and the fifth power of 1+a+b.
virtual_hafnian = 0
for ell, coefficient in enumerate(hafnian_coefficient):
    a_degree, b_degree = 8 - 2 * ell, ell
    monomial_symmetric = 0
    for i in range(min(5, a_degree) + 1):
        for j in range(min(5 - i, b_degree) + 1):
            numerator = factorial(5) // factorial(i) // factorial(j) // factorial(5 - i - j)
            for p in range(a_degree - i + 1):
                for q in range(b_degree - j + 1):
                    h, k = a_degree - i - p, b_degree - j - q
                    left = (-1) ** (p + q) * comb(p + q, p) * u ** (p + 2 * q)
                    right = (-1) ** (h + k) * comb(h + k, h) * v ** (h + 2 * k)
                    monomial_symmetric += numerator * left * right
    virtual_hafnian += coefficient * monomial_symmetric

local_numerator = sp.Poly(
    sp.expand(((v - u) ** 2 * virtual_hafnian).subs({u: alpha, v: 1 + beta})),
    alpha,
    beta,
)
numerator_term = {powers: value for powers, value in local_numerator.terms() if max(powers) <= 4}
kernel = {}
for i in range(5):
    for j in range(5):
        kernel[i, j] = sum(
            value * comb(4 + i - p, i - p) * (-1) ** (j - q) * comb(4 + j - q, j - q)
            for (p, q), value in numerator_term.items()
            if p <= i and q <= j
        )

expected_kernel = (
    (24, -120, 360, -840, 1680),
    (120, -540, 1440, -2940, 5040),
    (360, -1440, 3360, -5880, 8400),
    (840, -2940, 5880, -8400, 8400),
    (1680, -5040, 8400, -8400, 0),
)
assert all(kernel[i, j] == expected_kernel[i][j] for i in range(5) for j in range(5))

normal_value = sum(
    kernel[4 - i, 4 - j]
    * (-1) ** i
    * sp.prod(exponent - h for h in range(i + j))
    / factorial(i)
    / factorial(j)
    for i in range(5)
    for j in range(5)
)
normal_factor = sp.prod(exponent - root for root in (0, 2, 4, 6, 11, 13, 15, 17)) / 24
assert sp.expand(normal_value - normal_factor) == 0

descendant_value = []
for j in range(4):
    ell = 8 - 2 * j
    descendant = (v - u) ** (2 * j) * sum(
        comb(14 - 2 * j, h) * comb(14 - 2 * j, ell - h) * u**h * v ** (ell - h)
        for h in range(ell + 1)
    )
    local_source = sp.Poly(sp.expand(descendant.subs({u: alpha, v: 1 + beta})), alpha, beta)
    value = sum(
        kernel[4 - h, 4 - i] * local_source.coeff_monomial(alpha**h * beta**i)
        for h in range(5)
        for i in range(5)
    )
    descendant_value.append(value)

assert descendant_value == [3027024, 1330560, 476280, 120960]
print("PASS: residue coefficient table, indicial polynomial, and four SL2 descendants")
print("Normal polynomial:", sp.factor(normal_value))
print("Descendant values:", descendant_value)
