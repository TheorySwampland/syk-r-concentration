"""Uniform adjacent-spin and spin-three exclusion for the M_{1,4} cubic.

No physical parameter rank is sampled.  The resultant uses the centered
cubic/quadratic reduction and may be run after the coordinated heavy slot is idle.
"""

import argparse
import json
from pathlib import Path

import sympy as sp

H, B, z, d, T, n, u = sp.symbols("H B z d T n u")
F = B**3 - (7*H+12)*B**2 + (14*H**2+54*H+36)*B - 6*H**3 - 72*H**2 - 72*H


def finite_field_certificate(polynomial):
    for prime in sp.primerange(2, 150):
        reduced = sp.Poly(polynomial, T, modulus=prime)
        if reduced.is_zero:
            continue
        field = sp.Poly(T**prime-T,T,modulus=prime)
        remainder = reduced.rem(field)
        left,right,gcd = sp.gcdex(remainder,field)
        if gcd.degree() != 0:
            continue
        inverse = sp.invert(gcd.LC(),prime)
        left,right = left.mul_ground(inverse),right.mul_ground(inverse)
        assert (left*remainder+right*field).as_expr() == 1
        frobenius = field.rem(reduced)
        compact_left,compact_right,compact_gcd = sp.gcdex(reduced,frobenius)
        compact_inverse = sp.invert(compact_gcd.LC(),prime)
        compact_left = compact_left.mul_ground(compact_inverse)
        compact_right = compact_right.mul_ground(compact_inverse)
        assert (compact_left*reduced+compact_right*frobenius).as_expr() == 1
        return {
            "prime":int(prime),"reduced_factor":str(reduced.as_expr()),
            "field_remainder":str(remainder.as_expr()),
            "bezout_left":str(left.as_expr()),"bezout_right":str(right.as_expr()),
            "frobenius_remainder":str(frobenius.as_expr()),
            "compact_bezout_left":str(compact_left.as_expr()),
            "compact_bezout_right":str(compact_right.as_expr()),
        }
    return None


def compute(destination):
    residue = sp.rem(F.subs(B,z+d),d**2-4*z+3,d).expand()
    even,odd = residue.coeff(d,0),residue.coeff(d,1)
    assert sp.degree(residue,d) <= 1
    assert sp.expand(residue.subs({z:T*(T+3)+3,d:2*T+3})-F.subs(B,(T+2)*(T+3))) == 0
    assert sp.expand(residue.subs({z:T*(T+3)+3,d:-2*T-3})-F.subs(B,T*(T+1))) == 0
    result = {"cubic":str(F),"even_part":str(even),"odd_part":str(odd)}
    destination.write_text(json.dumps(result,indent=2)+"\n")
    centered = sp.factor(sp.resultant(even,odd,H))
    adjacent = sp.factor(-48*(2*T+3)**3*centered.subs(z,T*(T+3)+3))
    result["centered_resultant"] = str(centered)
    result["adjacent_resultant"] = str(adjacent)
    print("centered resultant",centered,flush=True)
    print("adjacent resultant",adjacent,flush=True)
    _,factors = sp.factor_list(adjacent,T)
    result["factor"] = []
    candidates = []
    for factor,multiplicity in factors:
        record = {"polynomial":str(factor),"multiplicity":int(multiplicity)}
        if sp.degree(factor,T)==1:
            root = sp.factor(-factor.subs(T,0)/factor.coeff(T,1))
            record["rational_root"] = str(root)
            physical = bool(root.is_Integer and root>=3 and root%2==1)
            record["positive_odd_candidate"] = physical
            if physical:
                candidates.append(int(root))
        else:
            coefficients = sp.Poly(factor.subs(T,u+3),u).all_coeffs()
            if all(c>=0 for c in coefficients) and coefficients[-1]>0:
                record["positive_shift_coefficients"] = [str(c)for c in coefficients]
            else:
                record["integer_root_exclusion"] = finite_field_certificate(factor)
        result["factor"].append(record)
    result["common_candidate"] = []
    for spin in candidates:
        common = sp.factor(sp.gcd(F.subs(B,spin*(spin+1)),F.subs(B,(spin+2)*(spin+3))))
        result["common_candidate"].append({"T":spin,"common_H_polynomial":str(common)})
    result["spin_three"] = str(sp.factor(F.subs(B,12)))
    result["spin_three_shift"] = str(sp.expand((-F.subs(B,12)/6).subs(H,u+20)))
    boundary_neighbor = sp.factor(F.subs({H:n*(n+2)/4,B:(n-3)*(n-2)}))
    result["boundary_neighbor_polynomial"] = str(boundary_neighbor)
    result["boundary_neighbor_mod_n_minus_24"] = str(sp.rem(boundary_neighbor,n-24,n))
    result["boundary_candidate_identity"] = str(sp.factor(F.subs({H:n*(n+2)/4,B:n*(n-1)})))
    destination.write_text(json.dumps(result,indent=2)+"\n")
    print("saved",destination,flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute",action="store_true")
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("first-depth-four-gap.json"))
    args = parser.parse_args()
    if args.compute:
        compute(args.output)
    else:
        print("Prepared only; use --compute after the coordinated slot is idle.")
