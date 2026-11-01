"""Exact axial determinant derivative over the rational-function field Q(n,T)."""

import json
from pathlib import Path
import sympy as sp

import first_depth_spectrum as spectrum

n,T=spectrum.n,spectrum.T
base=Path(__file__).parent


def dual_add(a,b):
    return a[0]+b[0],a[1]+b[1]


def dual_mul(a,b):
    return a[0]*b[0],a[0]*b[1]+a[1]*b[0]


def dual_neg(a):
    return -a[0],-a[1]


def dual_inv(a):
    return 1/a[0],-a[1]/a[0]**2


def dual_determinant(matrix,derivative,field):
    size=matrix.rows
    rows=[[(field.from_sympy(matrix[i,j]),field.from_sympy(derivative[i,j]))
           for j in range(size)]for i in range(size)]
    result=(field.one,field.zero)
    for k in range(size):
        pivot=next(i for i in range(k,size)if rows[i][k][0])
        if pivot!=k:
            rows[k],rows[pivot]=rows[pivot],rows[k]
            result=dual_neg(result)
        value=rows[k][k]
        result=dual_mul(result,value)
        inverse=dual_inv(value)
        for i in range(k+1,size):
            multiplier=dual_mul(rows[i][k],inverse)
            for j in range(k+1,size):
                rows[i][j]=dual_add(rows[i][j],dual_neg(dual_mul(multiplier,rows[k][j])))
            rows[i][k]=(field.zero,field.zero)
        print("dual pivot",k,"done",flush=True)
    return result


def run():
    data=json.loads((base/'first-depth-odd.json').read_text())
    matrix=sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                      for row in data['matrix']])
    basis=((T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1),(T,0,0))
    spectrum.rows=(("FH",-1,(1,1,0)),("HH",2,(0,2,0)),("HE",1,(0,1,1)))
    derivative=sp.Matrix([[spectrum.gram_entry(row,col)for col in basis]for row in basis])
    result={'matrix':[[str(v)for v in derivative.row(i)]for i in range(5)]}
    destination=base/'first-depth-axial.json'
    destination.write_text(json.dumps(result,indent=2)+'\n')
    print("axial matrix saved",flush=True)
    field=sp.QQ.frac_field(n,T)
    determinant,variation=dual_determinant(matrix,derivative,field)
    variation=sp.factor(field.to_sympy(variation))
    result['det_derivative']=str(variation)
    print("det derivative",variation,flush=True)
    for label,relation in (("first",n**2+2*n-2*T*(T+1)),
                           ("second",3*n**2+6*n+24-4*T*(T+1))):
        numerator,denominator=sp.fraction(variation)
        remainder=sp.factor(sp.rem(numerator,relation,n))
        result[label]={'relation':str(relation),'numerator_remainder':str(remainder),
                       'denominator':str(denominator)}
        print(label,"numerator remainder",remainder,flush=True)
    destination.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    run()
