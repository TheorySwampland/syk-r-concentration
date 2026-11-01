"""Actual odd M_{1,4} Frobenius determinant jet.

This script reuses the completed matched matrix and preserves its actual
quotient, source order, and auxiliary row metric. Run only when the shared
expensive symbolic slot is available.
"""

from pathlib import Path
import argparse
import json

import sympy as sp
import first_depth_four_spectrum as spectrum
from second_depth_axial import clear_rows,dual_bareiss

n,T=spectrum.n,spectrum.T
base=Path(__file__).parent
destination=base/'first-depth-four-axial.json'


def load_matrix(data):
    return sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                      for row in data['matrix']])


def run(jet_only=False,matrix_only=False):
    matched=json.loads((base/'first-depth-four-odd.json').read_text())
    matrix=load_matrix(matched)
    if jet_only:
        result=json.loads(destination.read_text())
        derivative=load_matrix(result)
    else:
        spectrum.rows=(("FH",-1,(1,1,0)),("HH",2,(0,2,0)),("HE",1,(0,1,1)))
        vectors=spectrum.basis('odd')
        derivative=sp.zeros(len(vectors))
        for i,row in enumerate(vectors):
            for j,col in enumerate(vectors):
                derivative[i,j]=spectrum.gram_entry(row,col)
            print('actual quotient axial row',i,'complete',flush=True)
        result={'module':'M_{1,4}','parity':'odd','status':'matrix_complete',
                'matched_source':'first-depth-four-odd.json','basis':matched['basis'],
                'operator':'-xy FH + 2 y^2 HH + yz HE',
                'row_normalization':matched['row_normalization'],
                'matrix':[[str(v)for v in derivative.row(i)]for i in range(derivative.rows)]}
        destination.write_text(json.dumps(result,indent=2)+'\n')
    assert not matrix.has(sp.Float)and not derivative.has(sp.Float)
    if matrix_only:
        return result
    reduced,normal,factors=clear_rows(matrix,derivative)
    constant,linear=dual_bareiss(reduced,normal)
    constant,linear=sp.factor(constant),sp.factor(linear)
    factor=sp.prod(factors)
    known=sp.sympify(matched['determinant'],locals={'n':n,'T':T})
    field=sp.QQ.frac_field(n,T)
    assert field.from_sympy(constant*factor)==field.from_sympy(known)
    variation=sp.factor(linear*factor)
    result.update({'status':'jet_complete','row_factors':[str(v)for v in factors],
                   'reduced_det_derivative':str(linear),
                   'det_derivative':str(variation)})
    destination.write_text(json.dumps(result,indent=2)+'\n')
    print('actual determinant derivative saved',flush=True)
    numerator,denominator=sp.fraction(variation)
    content,factorization=sp.factor_list(numerator)
    core=sp.prod(f**power for f,power in factorization if f.has(n)and f.has(T))
    prefactor=sp.factor(numerator/core/denominator)
    N=sp.Symbol('N')
    core_N=sp.factor(sp.rem(core,n*n+2*n-N,n))
    assert not core_N.has(n)
    H=N/4
    B=T*(T+1)
    resonance=sp.expand(B**3-(7*H+12)*B**2+(14*H**2+54*H+36)*B
                        -6*H**3-72*H**2-72*H)
    remainder=sp.factor(sp.rem(core_N,resonance,N))
    result.update({'status':'core_complete','normal_prefactor':str(prefactor),
                   'normal_core_N_T':str(core_N),'resonance_N_T':str(resonance),
                   'normal_core_remainder_N_T':str(remainder),
                   'numerator_factorization':[[str(f),int(power)]for f,power in factorization]})
    destination.write_text(json.dumps(result,indent=2)+'\n')
    print('normal prefactor',prefactor,flush=True)
    print('normal core degrees',sp.degree(core_N,N),sp.degree(core_N,T),flush=True)
    print('normal remainder degrees',sp.degree(remainder,N),sp.degree(remainder,T),flush=True)
    return result


def boundary():
    result=json.loads(destination.read_text())
    derivative=load_matrix(result)
    matched=json.loads((base/'first-depth-four-boundary.json').read_text())['odd-high']
    matrix=load_matrix(matched)
    indices=matched['indices']
    derivative=derivative.extract(indices,indices).applyfunc(
        lambda value:sp.factor(sp.limit(value,T,n-1)))
    reduced,normal,factors=clear_rows(matrix,derivative)
    constant,linear=dual_bareiss(reduced,normal)
    factor=sp.prod(factors)
    field=sp.QQ.frac_field(n)
    known=sp.sympify(matched['determinant'],locals={'n':n})
    assert field.from_sympy(constant*factor)==field.from_sympy(known)
    variation=sp.factor(linear*factor)
    value=sp.factor(variation.subs(n,24))
    result['boundary']={'T':'n-1','indices':indices,
                        'matrix':[[str(v)for v in derivative.row(i)]for i in range(derivative.rows)],
                        'det_derivative':str(variation),'forced_n24_value':str(value)}
    destination.write_text(json.dumps(result,indent=2)+'\n')
    print('uniform boundary determinant derivative',variation,flush=True)
    print('forced boundary value',value,flush=True)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--jet-only',action='store_true')
    parser.add_argument('--matrix-only',action='store_true')
    parser.add_argument('--boundary-only',action='store_true')
    args=parser.parse_args()
    if args.boundary_only:
        boundary()
    else:
        run(args.jet_only,args.matrix_only)
