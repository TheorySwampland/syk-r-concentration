"""Exact two-coordinate CD quotient on q=3i, a=i+2.

Run: uv run --with sympy python <this-file>
The parameter i remains indeterminate. The input is the frozen, actual
source-corrected interior symbol, not a finite physical matrix.
"""

import json
from pathlib import Path

import sympy as s


def exact(expr):
    return s.factor(s.cancel(expr))


root = Path(__file__).parent
record = json.loads((root / "interior-mixed-symbol.json").read_text())
q, a, i = s.symbols("q a i")


def specialize(rows):
    matrix = s.Matrix(
        [[s.sympify(value, locals={"q": q, "a": a}) for value in row]
         for row in rows]
    )
    return matrix.subs({q: 3 * i, a: i + 2}).applyfunc(exact)


old = specialize(record["old_matrix"])
old_quotient = specialize(record["old_quotient"])
symbol = specialize(record["second_symbol"])
cd = symbol[:, 2:4]
m, h = cd[:, 0], cd[:, 1]

d = (3 * i + 1) * (4 * i - 1)
e = 2 * i + 1
displayed_old_quotient = s.Matrix([
    [1, 0, (6*i-1)/d, 0, 12*i/d,
     (6*i**2+15*i+1)/(e*d), 0, 4/d],
    [0, 1, (6*i**2+5*i-2)/(2*d), 0, -(3*i+1)/d,
     -(6*i**2+23*i+5)/(4*e*d), 0, -2/d],
    [0, 0, 0, 1, (i+1)*(6*i-1)/d,
     (i+1)*(6*i**2+11*i-1)/(4*e*d), 0, 0],
    [0, 0, 0, 0, 0, 0, 1, (3*i**2+4*i-1)/d],
])
assert (old_quotient - displayed_old_quotient).applyfunc(exact) == s.zeros(4, 8)
assert (old_quotient * old).applyfunc(exact) == s.zeros(4, 4)

T = 135*i**5 + 468*i**4 + 312*i**3 + 28*i**2 - 17*i - 2
A = 2808*i**5 + 2088*i**4 + 432*i**3 - 37*i**2 - 34*i - 4
B = 2700*i**5 + 3024*i**4 + 1107*i**3 + 16*i**2 - 68*i - 8
P = (1170288*i**9 + 3895776*i**8 + 3812616*i**7 + 1558278*i**6
     + 179022*i**5 - 71121*i**4 - 24678*i**3 - 1285*i**2 + 336*i + 32)
S = (1020600*i**9 + 3523824*i**8 + 3691818*i**7 + 1613826*i**6
     + 201519*i**5 - 72620*i**4 - 25493*i**3 - 1302*i**2 + 340*i + 32)
Qminus = 12*i**2 - 3*i - 1
Qplus = 12*i**2 + 2*i - 1
K = 9*i*Qminus*Qplus

residual = s.Matrix([
    [2*K*T, 0, -K*A, P],
    [0, 4*K*T, K*B, -S],
])
assert (residual * cd).applyfunc(exact) == s.zeros(2, 2)
assert exact(residual[:, :2].det() - 8*K**2*T**2) == 0

expected_h2 = ((6*i+1)*T
               / (2*i*(i-1)*(i+1)**2*(i+2)*(2*i+1)**2*(3*i+1)))
expected_m3 = (81*i**2*Qminus*Qplus
               / (8*(i-1)*(i+1)**2*(i+2)*(2*i+1)*(3*i+1)*(6*i+1)))
assert exact(h[2] - expected_h2) == 0
assert h[3] == 0
assert exact(m[3] - expected_m3) == 0
assert exact(cd[[2, 3], :].det() + expected_h2*expected_m3) == 0

assert s.expand(T - (135*i**5 + 468*i**4 + 312*i**3
                      + (i-1)*(28*i+11) + 9)) == 0
assert s.expand(Qminus - ((i-1)*(12*i+9)+8)) == 0
assert s.expand(Qplus - ((i-1)*(12*i+14)+13)) == 0

composite = (residual * old_quotient).applyfunc(exact)
old_pivot = exact(old[[2, 4, 5, 7], :].det())
output = {
    "scope": "Exact specialization q=3i, a=i+2 with indeterminate i >= 3.",
    "raw_row_order": ["a0:i+2", "a1:i+1", "a1:i+2",
                      "bottom:i", "bottom:i+1", "bottom:i+2",
                      "odd:i+1", "odd:i+2"],
    "normalization": "All raw coordinates divided by G_(i-2).",
    "old_matrix": [[str(exact(z)) for z in row] for row in old.tolist()],
    "old_pivot_determinant": str(old_pivot),
    "old_quotient": [[str(exact(z)) for z in row]
                     for row in old_quotient.tolist()],
    "CD_middle": [str(z) for z in m],
    "CD_highest": [str(z) for z in h],
    "CD_pivot_determinant": str(exact(-expected_h2*expected_m3)),
    "polynomial": {name: str(value) for name, value in
                   [("T", T), ("A", A), ("B", B), ("P", P), ("S", S), ("K", K)]},
    "second_quotient": [[str(exact(z)) for z in row]
                        for row in residual.tolist()],
    "composite_quotient": [[str(z) for z in row] for row in composite.tolist()],
    "second_quotient_rank_minor": str(8*K**2*T**2),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print("Resonant old quotient and exact two-coordinate CD quotient verified symbolically.")
print("Both rank certificates are uniformly nonzero for every i >= 3.")
