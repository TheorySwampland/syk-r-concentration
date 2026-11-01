"""Exact physical nonvanishing certificates for the saved M_{1,4} normal.

Run only after the actual determinant jet is complete.  No physical spin or
auxiliary-dimension instance is enumerated.
"""

from pathlib import Path
import json

import sympy as sp
from sympy.polys.polyconfig import setup

setup('USE_HEU_GCD', False)
N, T, u = sp.symbols('N T u')
base = Path(__file__).parent
source = base / 'first-depth-four-axial.json'
destination = base / 'first-depth-four-normal-resultant.json'


def primitive(value):
    content, polynomial = sp.Poly(value, N, T, domain=sp.QQ).primitive()
    return content, polynomial.as_expr()


def certificate(factor):
    polynomial = sp.Poly(factor, T)
    if polynomial.LC() < 0:
        factor = -factor
    shifted = sp.Poly(sp.expand(factor.subs(T, u + 5)), u)
    if all(coefficient >= 0 for coefficient in shifted.all_coeffs()) and shifted.TC() > 0:
        return {'method': 'positive_shift', 'shift': 5,
                'shifted_polynomial': str(shifted.as_expr())}
    for prime in sp.primerange(2, 503):
        reduced = sp.Poly(factor, T, modulus=prime)
        if reduced.is_zero:
            continue
        all_residues = sp.Poly(T**prime - T, T, modulus=prime)
        if sp.gcd(reduced, all_residues).degree() != 0:
            continue
        left, right, gcd = sp.gcdex(reduced, all_residues)
        inverse = sp.invert(gcd.LC(), prime)
        left = left.mul_ground(inverse)
        right = right.mul_ground(inverse)
        assert left * reduced + right * all_residues == sp.Poly(1, T, modulus=prime)
        return {'method': 'modular_bezout', 'prime': int(prime),
                'factor_mod_prime': str(reduced.as_expr()),
                'bezout_factor': str(left.as_expr()),
                'bezout_all_residues': str(right.as_expr())}
    return {'method': 'unresolved', 'shifted_polynomial': str(shifted.as_expr())}


def run():
    data = json.loads(source.read_text())
    resonance = sp.sympify(data['resonance_N_T'], locals={'N': N, 'T': T})
    normal = sp.sympify(data['normal_core_remainder_N_T'], locals={'N': N, 'T': T})
    rcontent, R = primitive(resonance)
    scontent, S = primitive(normal)
    result = {'resonance_primitive': str(R), 'normal_remainder_primitive': str(S),
              'resonance_content': str(rcontent), 'normal_content': str(scontent)}
    resultant = sp.factor(sp.resultant(R, S, N))
    result['resultant_N'] = str(resultant)
    result['status'] = 'resultant_complete'
    destination.write_text(json.dumps(result, indent=2) + '\n')
    print('resultant', resultant, flush=True)
    factors = []
    for factor, multiplicity in sp.factor_list(resultant, T)[1]:
        entry = {'factor': str(factor), 'multiplicity': int(multiplicity),
                 'degree': int(sp.degree(factor, T))}
        if entry['degree'] == 1:
            root = sp.solve(factor, T)[0]
            entry['root'] = str(root)
            entry['physical_odd_root'] = bool(root.is_integer and root >= 5 and root % 2 == 1)
            if entry['physical_odd_root']:
                entry['resonance_normal_gcd_N'] = str(sp.factor(sp.gcd(R.subs(T, root), S.subs(T, root))))
        else:
            entry['certificate'] = certificate(factor)
        factors.append(entry)
        print('factor', entry['degree'], 'certificate', entry.get('certificate', entry.get('root')), flush=True)
        if entry.get('physical_odd_root'):
            print('physical root gcd_N', entry['resonance_normal_gcd_N'], flush=True)
    result['factors'] = factors
    result['status'] = 'certificate_complete'
    destination.write_text(json.dumps(result, indent=2) + '\n')
    return result


if __name__ == '__main__':
    run()
