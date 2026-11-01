"""Uniform exact matched spectrum for the complete fixed body module M_{2,2}.

Only one parity is computed per invocation. Both n=2h and total spin T remain
indeterminates; auxiliary powers are handled by the bounded Laurent calculus.
"""

from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse
import json

import sympy as sp
from sympy.polys.polyconfig import setup
import first_depth_spectrum as auxiliary

n,T=auxiliary.n,auxiliary.T
setup("USE_HEU_GCD", False)

body_spin={"A":3,"B":2,"C":1,"D":1}
body_highest={
    "A":{(2,0,0,0):sp.S.One},
    "B":{(2,0,0,1):sp.S.One,(1,1,0,0):-sp.S.One},
    "C":{(2,0,0,2):sp.S.One,(1,1,0,1):-2*sp.S.One,
         (1,0,1,0):sp.S.One},
    "D":{(1,0,1,0):sp.S.One,(0,2,0,0):-sp.S.One},
}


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
            if r<2:
                auxiliary.add(result,(a,b,c,r+1),(2-r)*value)
        vector=result
    return vector


X,Y,Z=sp.symbols("X Y Z")
Q=Y**2-4*X*Z
potential=sp.Matrix([[4*Z**2,-2*Y*Z,Y**2],
                     [-2*Y*Z,(Y**2+4*X*Z)/2,-2*X*Y],
                     [Y**2,-2*X*Y,4*X**2]])*Q**2
potential_coefficients={
    (i,j):sp.Poly(potential[i,j],X,Y,Z).as_dict()
    for i in range(3) for j in range(3)
}


@lru_cache(None)
def body_pair(label_row,r,label_col,c,monomial):
    result=sp.S.Zero
    for (a,b,d,i),coefficient in body_descendant(label_row,r).items():
        for (e,f,g,j),value in body_descendant(label_col,c).items():
            exponents=(d+e+monomial[0],b+f+monomial[1],a+g+monomial[2])
            moment=potential_coefficients[2-i,j].get(exponents,0)
            result+=(coefficient*value*(-1)**(b+i)*moment
                     *sp.prod(factorial(x)for x in exponents))
    # <W(x²e²),y²x²e²>=2*(-4)**2*(2!)**2=128.
    return sp.factor(result/128)


rows=(("FF",1,(2,0,0)),("FH",-1,(1,1,0)),
      ("FE",-1,(1,0,1)),("HH",1,(0,2,0)),
      ("HE",1,(0,1,1)),("EE",1,(0,0,2)))


def basis(parity):
    result=[]
    offsets=range(-2,3,2)if parity=="odd"else range(-3,4,2)
    for offset in offsets:
        for label,L in body_spin.items():
            excess=offset+L
            if 0<=excess<=2*L:
                result.append((T+offset,label,excess))
    return tuple(result)


def gram_entry(row,col):
    Jr,lr,cr=row
    Jc,lc,cc=col
    Lr,Lc=body_spin[lr],body_spin[lc]
    result=sp.S.Zero
    for i in range(cr+1):
        for j in range(cc+1):
            coefficient=auxiliary.cg(Jr,Lr,cr,i)*auxiliary.cg(Jc,Lc,cc,j)
            if coefficient==0:
                continue
            for operator,sign,monomial in rows:
                bp=body_pair(lr,cr-i,lc,cc-j,monomial)
                if bp:
                    result+=coefficient*sign*bp*auxiliary.aux_pair(Jr,i,Jc,j,operator)
    value=sp.factor(sp.cancel(result))
    assert not value.has(sp.Float)
    return value


def factor_determinant(matrix,result,destination):
    factors=[]
    reduced=matrix.copy()
    for i in range(matrix.rows):
        denominator=sp.lcm([sp.denom(v)for v in matrix.row(i)])
        entries=[sp.cancel(v*denominator)for v in matrix.row(i)]
        common=sp.gcd_list(entries)
        factors.append(sp.factor(common/denominator))
        for j,value in enumerate(entries):
            reduced[i,j]=sp.cancel(value/common)
        print("denominator row",i,"cleared",flush=True)
    polynomial=sp.factor(reduced.det(method="domain-ge"))
    determinant=sp.factor(polynomial*sp.prod(factors))
    result['row_factors']=[str(v)for v in factors]
    result['reduced_determinant']=str(polynomial)
    result['determinant']=str(determinant)
    print("determinant",determinant,flush=True)
    Path(destination).write_text(json.dumps(result,indent=2)+'\n')
    return determinant


def calculate(parity,destination,matrix_only=False):
    vectors=basis(parity)
    print("basis",vectors,flush=True)
    matrix=sp.zeros(len(vectors))
    for i,row in enumerate(vectors):
        for j,col in enumerate(vectors):
            matrix[i,j]=gram_entry(row,col)
        print("row",i,"done",flush=True)
    result={"parity":parity,"body_depth":2,
            "basis":[[str(v)for v in b]for b in vectors],
            "row_normalization":"auxiliary highest norm N_J times body moment128",
            "matrix":[[str(v)for v in matrix.row(i)]for i in range(matrix.rows)]}
    Path(destination).write_text(json.dumps(result,indent=2)+'\n')
    if not matrix_only:
        factor_determinant(matrix,result,destination)
    return matrix,result


def boundaries(destination):
    base=Path(destination).parent
    matrices={}
    for parity in ('odd','even'):
        data=json.loads((base/f'second-depth-{parity}.json').read_text())
        matrices[parity]=sp.Matrix([[sp.sympify(v,locals={'n':n,'T':T})for v in row]
                                   for row in data['matrix']])
    ranges=(
        ('odd-low','odd',[3,4,5,6,7],sp.S.One),
        ('odd-high','odd',list(range(6)),n-1),
        ('odd-top','odd',[0,1],n+1),
        ('even-zero','even',[7,8,9],sp.S.Zero),
        ('even-low','even',list(range(1,10)),sp.Integer(2)),
        ('even-high','even',list(range(9)),n-2),
        ('even-top','even',list(range(5)),n),
        ('even-ceiling','even',[0],n+2),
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
