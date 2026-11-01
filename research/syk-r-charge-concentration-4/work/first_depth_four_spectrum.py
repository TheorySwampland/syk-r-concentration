"""Exact matched spectrum on the complete quotient module M_{1,4}.

The critical source and target both have dimension21. The nine-dimensional
source Cartan relation is retained through the actual matrix inverse form.
Both n=2h and total spin T remain indeterminates.
"""

from functools import lru_cache
from math import factorial,comb
from pathlib import Path
import argparse
import json

import sympy as sp
import first_depth_spectrum as auxiliary
from second_depth_spectrum import factor_determinant

n,T=auxiliary.n,auxiliary.T
body_spin={'A':3,'B':2,'C':2,'D':1,'E':0}
x,y,z,e,f=sp.symbols('x y z e f')
I=x*f**2-2*y*e*f+z*e**2
Delta=x*z-y**2
highest_polynomials={
    'A':x**2*e**3*f-x*y*e**4,
    'B':x*I*e**2,
    'C':Delta*e**4,
    'D':I*(x*e*f-y*e**2),
    'E':I**2,
}
body_highest={}
for label,polynomial in highest_polynomials.items():
    body_highest[label]={}
    for (a,b,c,er,fr),coefficient in sp.Poly(polynomial,x,y,z,e,f).terms():
        assert er+fr==4
        body_highest[label][a,b,c,fr]=coefficient


@lru_cache(None)
def body_descendant(label,power):
    vector=body_highest[label]
    for _ in range(power):
        result={}
        for (a,b,c,r),value in vector.items():
            if a:
                auxiliary.add(result,(a-1,b+1,c,r),2*a*value)
            if b:
                auxiliary.add(result,(a,b-1,c+1,r),b*value)
            if r<4:
                auxiliary.add(result,(a,b,c,r+1),(4-r)*value)
        vector=result
    return vector


X,Y,Z,alpha,beta=sp.symbols('X Y Z alpha beta')
Q=X*Z-Y**2/4
kernel=sp.Poly((Z-Y*(alpha+beta)/2+X*alpha*beta)**4,alpha,beta)
potential=sp.Matrix(5,5,lambda r,t:
    Q*kernel.coeff_monomial(alpha**r*beta**t)/(comb(4,r)*comb(4,t)))
potential_coefficients={
    (i,j):sp.Poly(potential[i,j],X,Y,Z).as_dict()
    for i in range(5)for j in range(5)
}


@lru_cache(None)
def body_pair(label_row,r,label_col,c,monomial):
    result=sp.S.Zero
    for (a,b,d,i),coefficient in body_descendant(label_row,r).items():
        for (e0,f0,g,j),value in body_descendant(label_col,c).items():
            exponents=(d+e0+monomial[0],b+f0+monomial[1],a+g+monomial[2])
            moment=potential_coefficients[4-i,j].get(exponents,0)
            result+=(coefficient*value*(-1)**(b+i)*moment
                     *sp.prod(factorial(k)for k in exponents))
    return sp.factor(result)


rows=(("FF",1,(2,0,0)),("FH",-1,(1,1,0)),
      ("FE",-1,(1,0,1)),("HH",1,(0,2,0)),
      ("HE",1,(0,1,1)),("EE",1,(0,0,2)))


def basis(parity):
    result=[]
    offsets=range(-2,3,2)if parity=='odd'else range(-3,4,2)
    for offset in offsets:
        for label,L in body_spin.items():
            excess=offset+L
            if 0<=excess<=2*L:
                result.append((T+offset,label,excess))
    return tuple(result)


def gram_entry(row,col):
    Jr,lr,cr=row
    Jc,lc,cc=col
    result=sp.S.Zero
    for i in range(cr+1):
        for j in range(cc+1):
            coefficient=(auxiliary.cg(Jr,body_spin[lr],cr,i)
                         *auxiliary.cg(Jc,body_spin[lc],cc,j))
            if coefficient==0:
                continue
            for operator,sign,monomial in rows:
                moment=body_pair(lr,cr-i,lc,cc-j,monomial)
                if moment:
                    result+=coefficient*sign*moment*auxiliary.aux_pair(Jr,i,Jc,j,operator)
    value=sp.factor(sp.cancel(result))
    assert not value.has(sp.Float)
    return value


def calculate(parity,destination,matrix_only=False):
    vectors=basis(parity)
    print('basis',vectors,flush=True)
    matrix=sp.zeros(len(vectors))
    for i,row in enumerate(vectors):
        for j,col in enumerate(vectors):
            matrix[i,j]=gram_entry(row,col)
        print('actual quotient row',i,'complete',flush=True)
    result={'module':'M_{1,4}','source_dimension':21,'parity':parity,
            'basis':[[str(v)for v in b]for b in vectors],
            'row_normalization':'auxiliary highest norm N_J; raw body potential Q Sym^4(adj)',
            'matrix':[[str(v)for v in matrix.row(i)]for i in range(matrix.rows)]}
    Path(destination).write_text(json.dumps(result,indent=2)+'\n')
    if not matrix_only:
        factor_determinant(matrix,result,destination)
    return matrix,result


def boundaries(destination):
    base=Path(destination).parent
    matrices={}
    for parity in ('odd','even'):
        data=json.loads((base/f'first-depth-four-{parity}.json').read_text())
        matrices[parity]=sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                                   for row in data['matrix']])
    ranges=(
        ('odd-low','odd',[4,5,6,7,8,9,10],sp.S.One),
        ('odd-high','odd',list(range(8)),n-1),
        ('even-zero','even',[8,9],sp.S.Zero),
        ('even-low','even',list(range(1,10)),sp.Integer(2)),
        ('even-high','even',list(range(9)),n-2),
    )
    result={}
    for label,parity,indices,point in ranges:
        def specialize(value):
            candidate=value.subs(T,point)
            if candidate.has(sp.nan,sp.zoo,sp.oo):
                candidate=sp.limit(value,T,point)
            return sp.factor(candidate)
        block=matrices[parity].extract(indices,indices).applyfunc(specialize)
        entry={'parity':parity,'indices':indices,'T':str(point),
               'matrix':[[str(v)for v in block.row(i)]for i in range(block.rows)]}
        print('boundary',label,'dimension',len(indices),flush=True)
        factor_determinant(block,entry,destination)
        result[label]=entry
        Path(destination).write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('parity',choices=('odd','even','boundary'))
    parser.add_argument('destination')
    parser.add_argument('--matrix-only',action='store_true')
    parser.add_argument('--determinant-only',action='store_true')
    args=parser.parse_args()
    if args.parity=='boundary':
        boundaries(args.destination)
    elif args.determinant_only:
        result=json.loads(Path(args.destination).read_text())
        matrix=sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                          for row in result['matrix']])
        factor_determinant(matrix,result,args.destination)
    else:
        calculate(args.parity,args.destination,args.matrix_only)
