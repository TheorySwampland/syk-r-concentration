"""Exact separation test for adjacent stable M_{2,2} kernel spins.

Both H=h(h+1) and T remain indeterminates during elimination.  This is a
fixed-degree polynomial calculation, not a physical-parameter rank search.
Run only after the coordinated normal-matrix process is idle:
    uv run --with sympy --with python-flint python <file> --compute
"""

import argparse
import json
from math import isqrt
from pathlib import Path
import time

import sympy as sp

H, B, z, d, T = sp.symbols("H B z d T")
R = (
    3 * B**4
    - (27 * H + 48) * B**3
    + (84 * H**2 + 250 * H + 156) * B**2
    - (102 * H**3 + 420 * H**2 + 280 * H + 144) * B
    + 36 * H**4 + 240 * H**3 + 288 * H**2 - 224 * H
)


def rootless_certificate(polynomial):
    """Return a small finite-field Bezout certificate excluding integer roots."""
    for prime in list(sp.primerange(2, 150)):
        reduced = sp.Poly(polynomial, T, modulus=prime)
        if reduced.is_zero:
            continue
        frobenius = sp.Poly(T**prime - T, T, modulus=prime).rem(reduced)
        bezout_left, bezout_right, gcd = sp.gcdex(reduced, frobenius)
        if gcd.degree() != 0:
            continue
        constant = gcd.LC()
        bezout_left = bezout_left.mul_ground(sp.invert(constant, prime))
        bezout_right = bezout_right.mul_ground(sp.invert(constant, prime))
        assert (bezout_left * reduced + bezout_right * frobenius).as_expr() == 1
        field_polynomial = sp.Poly(T**prime - T, T, modulus=prime)
        field_remainder = reduced.rem(field_polynomial)
        field_left, field_right, field_gcd = sp.gcdex(field_remainder, field_polynomial)
        field_inverse = sp.invert(field_gcd.LC(), prime)
        field_left = field_left.mul_ground(field_inverse)
        field_right = field_right.mul_ground(field_inverse)
        assert (field_left * field_remainder + field_right * field_polynomial).as_expr() == 1
        return {
            "prime": int(prime),
            "reduced_factor": str(reduced.as_expr()),
            "frobenius_remainder": str(frobenius.as_expr()),
            "bezout_left": str(bezout_left.as_expr()),
            "bezout_right": str(bezout_right.as_expr()),
            "field_remainder": str(field_remainder.as_expr()),
            "field_bezout_left": str(field_left.as_expr()),
            "field_bezout_right": str(field_right.as_expr()),
        }
    return None


def compute(destination):
    started = time.monotonic()
    remainder = sp.rem(R.subs(B, z + d), d**2 - 4*z + 3, d).expand()
    even = remainder.coeff(d, 0)
    odd = remainder.coeff(d, 1)
    assert sp.degree(remainder, d) <= 1
    assert sp.expand(
        remainder.subs(d, 2*T+3).subs(z, T*(T+3)+3)
        - R.subs(B, (T+2)*(T+3))
    ) == 0
    assert sp.expand(
        remainder.subs(d, -2*T-3).subs(z, T*(T+3)+3)
        - R.subs(B, T*(T+1))
    ) == 0
    result = {
        "quartic": str(R),
        "center": "z=T*(T+3)+3",
        "square_difference": "d**2=4*z-3",
        "even_part": str(even),
        "odd_part": str(odd),
    }
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print("centered setup saved", flush=True)

    centered_resultant = sp.factor(sp.resultant(even, odd, H))
    print("centered resultant", centered_resultant, flush=True)
    adjacent_resultant = sp.factor(
        576 * (2*T+3)**4 * centered_resultant.subs(z, T*(T+3)+3)
    )
    result["centered_resultant"] = str(centered_resultant)
    result["adjacent_resultant"] = str(adjacent_resultant)
    print("adjacent resultant", adjacent_resultant, flush=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")

    content, factors = sp.factor_list(adjacent_resultant, T)
    result["content"] = str(content)
    result["factor"] = []
    candidates = []
    for factor, multiplicity in factors:
        degree = sp.degree(factor, T)
        record = {"polynomial": str(factor), "multiplicity": int(multiplicity)}
        if degree == 1:
            root = sp.factor(-factor.subs(T, 0) / factor.coeff(T, 1))
            record["rational_root"] = str(root)
            admissible = bool(root.is_Integer and root >= 4 and root % 2 == 0)
            record["positive_even_candidate"] = admissible
            if admissible:
                candidates.append(int(root))
        else:
            record["integer_root_exclusion"] = rootless_certificate(factor)
            shift_coefficients = sp.Poly(factor.subs(T, T+4), T).all_coeffs()
            if all(value >= 0 for value in shift_coefficients) and any(
                value > 0 for value in shift_coefficients
            ):
                record["positive_at_T_ge_4"] = [str(value) for value in shift_coefficients]
        result["factor"].append(record)

    result["forced_candidate"] = []
    for spin in candidates:
        common = sp.factor(sp.gcd(
            R.subs(B, spin*(spin+1)),
            R.subs(B, (spin+2)*(spin+3)),
        ))
        record = {"T": spin, "common_H_polynomial": str(common)}
        if sp.degree(common, H) == 1:
            value = sp.factor(-common.subs(H, 0) / common.coeff(H, 1))
            record["H"] = str(value)
            if value.is_Integer and value >= 0:
                discriminant = 1 + 4*int(value)
                square = isqrt(discriminant)
                if square*square == discriminant and square % 2 == 1:
                    h = (square-1)//2
                    record["h"] = h
                    record["both_in_physical_stable_range"] = (
                        h >= 4 and spin >= 4 and spin+2 <= 2*h-4
                    )
                else:
                    record["triangular_H"] = False
        result["forced_candidate"].append(record)
    result["elapsed_seconds"] = time.monotonic() - started
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print("saved", destination, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("second-depth-gap.json"))
    args = parser.parse_args()
    if args.compute:
        compute(args.output)
    else:
        print("Prepared only. Use --compute after the coordinated normal process is idle.")
