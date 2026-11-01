"""Actual even M_{2,2} axial determinant jet, with n and T indeterminate.

The matched matrix is read from its completed artifact. Only the new actual
Frobenius derivative is assembled. A polynomial dual-number Bareiss step
retains exact first-order information without rational-function swell.
"""

from pathlib import Path
import argparse
import json

import sympy as sp
from sympy.polys.rings import ring

import second_depth_spectrum as spectrum

n,T=spectrum.n,spectrum.T
base=Path(__file__).parent
destination=base/'second-depth-axial.json'


def dmul(a,b):
    return a[0]*b[0],a[0]*b[1]+a[1]*b[0]


def dsub(a,b):
    return a[0]-b[0],a[1]-b[1]


def dexquo(a,b):
    quotient=a[0].exquo(b[0])
    return quotient,(a[1]-quotient*b[1]).exquo(b[0])


def dual_bareiss(matrix,derivative):
    polynomial_ring,_,_=ring((n,T),sp.QQ)
    size=matrix.rows
    rows=[[(polynomial_ring.from_expr(matrix[i,j]),
            polynomial_ring.from_expr(derivative[i,j]))
           for j in range(size)]for i in range(size)]
    previous=(polynomial_ring.one,polynomial_ring.zero)
    sign=1
    for k in range(size-1):
        pivot=next(i for i in range(k,size)if rows[i][k][0])
        if pivot!=k:
            rows[k],rows[pivot]=rows[pivot],rows[k]
            sign=-sign
        value=rows[k][k]
        for i in range(k+1,size):
            for j in range(k+1,size):
                numerator=dsub(dmul(value,rows[i][j]),
                               dmul(rows[i][k],rows[k][j]))
                rows[i][j]=dexquo(numerator,previous)
            rows[i][k]=(polynomial_ring.zero,polynomial_ring.zero)
        previous=value
        print('dual polynomial pivot',k,'complete',flush=True)
    constant,linear=rows[-1][-1]
    return sign*constant.as_expr(),sign*linear.as_expr()


def clear_rows(matrix,derivative):
    reduced=matrix.copy()
    normal=derivative.copy()
    factors=[]
    for i in range(matrix.rows):
        values=list(matrix.row(i))+list(derivative.row(i))
        denominator=sp.lcm([sp.denom(v)for v in values])
        numerators=[sp.cancel(v*denominator)for v in values]
        common=sp.gcd_list(numerators)
        factors.append(sp.factor(common/denominator))
        for j in range(matrix.cols):
            reduced[i,j]=sp.cancel(numerators[j]/common)
            normal[i,j]=sp.cancel(numerators[matrix.cols+j]/common)
        print('common denominator row',i,'cleared',flush=True)
    return reduced,normal,factors


def run(jet_only=False,matrix_only=False):
    matched=json.loads((base/'second-depth-even.json').read_text())
    matrix=sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                      for row in matched['matrix']])
    if jet_only:
        result=json.loads(destination.read_text())
        derivative=sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                              for row in result['matrix']])
    else:
        spectrum.rows=(("FH",-1,(1,1,0)),("HH",2,(0,2,0)),("HE",1,(0,1,1)))
        vectors=spectrum.basis('even')
        derivative=sp.zeros(len(vectors))
        for i,row in enumerate(vectors):
            for j,col in enumerate(vectors):
                derivative[i,j]=spectrum.gram_entry(row,col)
            print('actual axial row',i,'complete',flush=True)
        result={'body_depth':2,'parity':'even','status':'matrix_complete',
                'matched_source':'second-depth-even.json',
                'basis':matched['basis'],
                'operator':'-xy FH + 2 y^2 HH + yz HE',
                'row_normalization':matched['row_normalization'],
                'matrix':[[str(v)for v in derivative.row(i)]for i in range(derivative.rows)]}
        destination.write_text(json.dumps(result,indent=2)+'\n')
    assert not matrix.has(sp.Float)and not derivative.has(sp.Float)
    if matrix_only:
        return result
    reduced,normal,factors=clear_rows(matrix,derivative)
    constant,linear=dual_bareiss(reduced,normal)
    constant=sp.factor(constant)
    linear=sp.factor(linear)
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
    H=n*(n+2)/4
    B=T*(T+1)
    resonance=sp.expand(3*B**4-(27*H+48)*B**3
                        +(84*H**2+250*H+156)*B**2
                        -(102*H**3+420*H**2+280*H+144)*B
                        +36*H**4+240*H**3+288*H**2-224*H)
    numerator,denominator=sp.fraction(variation)
    remainder=sp.factor(sp.rem(numerator,resonance,n))
    result.update({'status':'remainder_complete','resonance':str(resonance),
                   'numerator_remainder':str(remainder),'denominator':str(denominator)})
    N=sp.Symbol('N')
    prefactor=(18431251395379200000000*n**2*(n+2)**2*(n-2)*(n+4)
               *(T+1)*(T+2)**2*(2*T+3)**4*(2*T+5)*(2*T+7))
    core=sp.cancel(numerator/prefactor)
    assert sp.denom(core)==1
    core_N=sp.factor(sp.rem(core,n*n+2*n-N,n))
    assert not core_N.has(n)
    resonance_N=sp.factor(sp.rem(resonance,n*n+2*n-N,n))
    assert not resonance_N.has(n)
    remainder_N=sp.factor(sp.rem(core_N,resonance_N,N))
    result.update({'normal_nonzero_prefactor':str(prefactor/denominator),
                   'normal_core_N_T':str(core_N),
                   'resonance_N_T':str(resonance_N),
                   'normal_core_remainder_N_T':str(remainder_N)})
    destination.write_text(json.dumps(result,indent=2)+'\n')
    print('resonance remainder saved',flush=True)
    print('Casimir core degrees',sp.degree(core_N,N),sp.degree(core_N,T),flush=True)
    print('remainder degrees',sp.degree(remainder_N,N),sp.degree(remainder_N,T),flush=True)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--jet-only',action='store_true')
    parser.add_argument('--matrix-only',action='store_true')
    args=parser.parse_args()
    run(args.jet_only,args.matrix_only)
