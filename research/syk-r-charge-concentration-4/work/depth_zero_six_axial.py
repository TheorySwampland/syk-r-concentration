"""Actual M_{0,6} axial normal with both n and T left indeterminate.

The full body pairing and every stable highest multiplicity are retained.
Fraction-free dual-number elimination avoids rational-function gcd swell.
Run one parity at a time in the coordinated symbolic computation slot.
"""

import argparse
import json
from pathlib import Path

import sympy as sp
from sympy.polys.polyconfig import setup

import depth_zero_six_spectrum as spectrum

setup('USE_HEU_GCD', False)
n, T = spectrum.n, spectrum.T
BASE = Path(__file__).parent


def write_result(destination, result):
    destination.write_text(json.dumps(result, indent=2) + '\n')


def dual_bareiss(matrix, derivative):
    size = matrix.rows
    denominators = []
    ring = sp.QQ.poly_ring(n, T)
    rows = []
    for i in range(size):
        denominator = sp.lcm([sp.denom(sp.cancel(v))
                              for v in list(matrix.row(i)) + list(derivative.row(i))])
        denominators.append(denominator)
        rows.append([(ring.from_sympy(sp.cancel(matrix[i, j]*denominator)),
                      ring.from_sympy(sp.cancel(derivative[i, j]*denominator)))
                     for j in range(size)])
    previous = (ring.one, ring.zero)
    sign = 1
    for k in range(size-1):
        pivot_index = next(i for i in range(k, size) if rows[i][k][0])
        if pivot_index != k:
            rows[k], rows[pivot_index] = rows[pivot_index], rows[k]
            sign *= -1
        pivot = rows[k][k]
        for i in range(k+1, size):
            for j in range(k+1, size):
                a, b = rows[i][j], rows[i][k]
                c = rows[k][j]
                numerator0 = pivot[0]*a[0] - b[0]*c[0]
                numerator1 = pivot[0]*a[1] + pivot[1]*a[0] - b[0]*c[1] - b[1]*c[0]
                quotient0 = ring.exquo(numerator0, previous[0])
                quotient1 = ring.exquo(numerator1 - previous[1]*quotient0, previous[0])
                rows[i][j] = (quotient0, quotient1)
            rows[i][k] = (ring.zero, ring.zero)
        previous = pivot
        print('polynomial dual pivot', k, 'done', flush=True)
    denominator = sp.prod(denominators)
    return tuple(sp.factor(sp.cancel(sign*ring.to_sympy(value)/denominator))
                 for value in rows[-1][-1])


def run(parity):
    source = BASE / f'depth-zero-six-{parity}.json'
    destination = BASE / f'depth-zero-six-{parity}-axial.json'
    data = json.loads(source.read_text())
    symbols = {'n': n, 'T': T}
    matrix = sp.Matrix([[sp.sympify(v, locals=symbols) for v in row]
                        for row in data['matrix']])
    basis = spectrum.basis(parity)
    if destination.exists():
        result = json.loads(destination.read_text())
    else:
        result = {'parity': parity,
                  'basis': [[str(v) for v in row] for row in basis],
                  'deformation': 'Omega_epsilon=xF-(1+epsilon)yH-zE',
                  'pairing': data['pairing'],
                  'row_normalization': data['row_normalization'],
                  'axial_matrix': []}
    for i in range(len(result['axial_matrix']), len(basis)):
        row = [spectrum.gram_entry(basis[i], column, axial=True)
               for column in basis]
        result['axial_matrix'].append([str(v) for v in row])
        write_result(destination, result)
        print(parity, 'axial row', i, 'done', flush=True)
    derivative = sp.Matrix([[sp.sympify(v, locals=symbols) for v in row]
                            for row in result['axial_matrix']])
    determinant, variation = dual_bareiss(matrix, derivative)
    assert sp.cancel(determinant-sp.sympify(data['determinant'], locals=symbols)) == 0
    result['det_derivative'] = str(variation)
    result['determinant_recovered'] = str(determinant)
    H = n*(n+2)/4
    t = T*(T+1)
    resonance = sp.expand(t-2*H-6 if parity == 'odd'
                          else t**2-(4*H+14)*t+2*H**2+44*H+24)
    numerator, denominator = sp.fraction(variation)
    result['resonance'] = str(resonance)
    result['normal_numerator_remainder_n'] = str(sp.factor(sp.rem(numerator, resonance, n)))
    result['normal_denominator'] = str(denominator)
    write_result(destination, result)
    print(parity, 'determinant derivative', variation, flush=True)
    print(parity, 'normal numerator remainder', result['normal_numerator_remainder_n'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('parity', choices=('odd', 'even'))
    args = parser.parse_args()
    run(args.parity)
