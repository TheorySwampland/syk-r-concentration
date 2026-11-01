"""Exact cofactor reductions for the complete scalar depth-three channel."""

from pathlib import Path
import json
import sympy as sp
import scalar_depth_three as channel

n, T = channel.n, channel.T
N, B, u = sp.symbols("N B u")
directory = Path(__file__).resolve().parent


def load(parity):
    value = json.loads((directory / f"scalar-depth-three-{parity}.json").read_text())
    return {key: sp.sympify(value[key], locals={"n": n, "T": T})
            for key in ("determinant", "axial_determinant_derivative")}


odd, even = load("odd"), load("even")
det_prefactor = 108864*(T+1)*(2*T+3)*(2*T+5)/(T*(2*T-1)*(2*T+1))
normal_prefactor = 435456*(2*T+5)/(T*(2*T-1)*(2*T+1))
P = sp.factor(sp.rem(sp.cancel(odd["determinant"]/det_prefactor), n*n+2*n-N, n))
R = sp.factor(sp.rem(sp.cancel(odd["axial_determinant_derivative"]/normal_prefactor),
                     n*n+2*n-N, n))
assert not P.has(n) and not R.has(n)
casimir = sp.factor(sp.rem(P, T*T+T-B, T))
assert not casimir.has(T)
resultant = sp.factor(sp.resultant(P, R, N))
factor14 = next(f for f, _ in sp.factor_list(resultant)[1] if sp.degree(f, T) == 14)
positive = sp.Poly(factor14.subs(T, u+3), u)
assert all(coefficient > 0 for coefficient in positive.all_coeffs())

even_normal = even["axial_determinant_derivative"]
numerator, denominator = sp.fraction(even_normal)
diagonal = sp.factor(even_normal.subs(n, 2*T))
pell = sp.factor(sp.rem(numerator, n*n+2*n+4-2*T*(T+1), n))
spin3 = sp.factor(P.subs(T, 3))

result = {
    "P": str(P), "P_Casimir": str(casimir), "R": str(R),
    "odd_det_prefactor": str(det_prefactor),
    "odd_normal_prefactor": str(normal_prefactor),
    "resultantN": str(resultant),
    "factor14": str(factor14),
    "factor14_at_T_equals_u_plus_3": str(positive.as_expr()),
    "even_diagonal_normal": str(diagonal),
    "even_pell_numerator_remainder": str(pell),
    "even_normal_denominator": str(denominator),
    "spin3_det_polynomial": str(spin3),
}
(directory / "scalar-depth-three-normal-resultant.json").write_text(
    json.dumps(result, indent=2) + "\n")
print("Odd normal resultant:", resultant)
print("All shifted degree-fourteen coefficients are strictly positive.")
print("Even diagonal normal:", diagonal)
print("Even Pell numerator:", pell)
