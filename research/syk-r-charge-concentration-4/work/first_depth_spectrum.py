"""Uniform matched spin spectrum on the fixed body module M_{1,2}.

The symbols n=2h and T remain indeterminates. Auxiliary polynomial powers
delta**(n-J) are never expanded; only a bounded Laurent offset is manipulated.
"""

from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import argparse
import json

import sympy as sp

n, T = sp.symbols("n T", integer=True, positive=True)


def fall(x, count):
    return sp.prod(x-i for i in range(count)) if count else sp.S.One


def rise(x, count):
    return sp.prod(x+i for i in range(count)) if count else sp.S.One


def tidy(vector):
    result = {}
    for key, value in vector.items():
        value = sp.factor(value)
        if value != 0:
            assert not value.has(sp.Float)
            result[key] = value
    return result


def add(result, key, value):
    result[key] = result.get(key, 0) + value


def plus(*vectors):
    result = {}
    for vector in vectors:
        for key, value in vector.items():
            add(result, key, value)
    return tidy(result)


def scale(vector, coefficient):
    return {key: coefficient*value for key,value in vector.items()}


def multiply(vector, polynomial):
    result = {}
    for (a,b),value in vector.items():
        for (c,d),coefficient in polynomial.items():
            add(result,(a+c,b+d),value*coefficient)
    return tidy(result)


def derivative(vector, variable, k):
    result = {}
    for (a,b),value in vector.items():
        if variable == 0:
            if a:
                add(result,(a-1,b),a*value)
        else:
            add(result,(a,b-1),(k+b)*value)
    return tidy(result)


def individual(vector, operator, slot, J):
    # tau=t1+t2, delta=t2-t1; basis tau**a delta**(n-J+b).
    k=n-J
    sign=-1 if slot==1 else 1
    derivative_i=plus(derivative(vector,0,k),
                      scale(derivative(vector,1,k),sign))
    if operator=="E":
        return derivative_i
    linear={(1,0):1,(0,1):sign}
    if operator=="H":
        return plus(scale(vector,n),scale(multiply(derivative_i,linear),-1))
    square={(2,0):1,(1,1):2*sign,(0,2):1}
    return plus(scale(multiply(vector,linear),n/2),
                scale(multiply(derivative_i,square),-sp.Rational(1,4)))


def lower_aux(vector,J):
    result={}
    for (a,b),value in vector.items():
        add(result,(a+1,b),(J-b-sp.Rational(a,2))*value)
        if a:
            add(result,(a-1,b+2),-sp.Rational(a,2)*value)
    return tidy(result)


@lru_cache(None)
def descendant(J,power,offset=0):
    vector={(0,offset):sp.S.One}
    for _ in range(power):
        vector=lower_aux(vector,J)
    return vector


operators={
    "FF":(("F","F"),),
    "FH":(("F","H"),("H","F")),
    "FE":(("F","E"),("E","F")),
    "HH":(("H","H"),),
    "HE":(("H","E"),("E","H")),
    "EE":(("E","E"),),
}
weight={"FF":-2,"FH":-1,"FE":0,"HH":0,"HE":1,"EE":2}


@lru_cache(None)
def response(J,power,operator):
    original=descendant(J,power)
    image=plus(*(individual(individual(original,b,2,J),a,1,J)
                 for a,b in operators[operator]))
    degree=power-weight[operator]
    coefficients={}
    residual=dict(image)
    for offset in (-2,0,2):
        lowering=degree-offset
        if lowering<0:
            continue
        target=descendant(J,lowering,offset)
        key=(lowering,offset)
        leading=target[key]
        coefficient=sp.factor(residual.get(key,0)/leading)
        coefficients[offset]=coefficient
        residual=plus(residual,scale(target,-coefficient))
    assert not residual, (J,power,operator,residual)
    return coefficients


@lru_cache(None)
def aux_pair(Jrow,i,Jcol,j,operator):
    offset=sp.simplify(Jcol-Jrow)
    if offset not in (-2,0,2):
        return sp.S.Zero
    if sp.simplify(Jrow-i-(Jcol-j+weight[operator]))!=0:
        return sp.S.Zero
    coefficient=response(Jcol,j,operator).get(int(offset),0)
    return sp.factor(coefficient*factorial(i)*fall(2*Jrow,i))


body_highest={
    2:{(1,0,0,0):sp.S.One},
    1:{(1,0,0,1):sp.S.One,(0,1,0,0):-sp.S.One},
    0:{(1,0,0,2):sp.S.One,(0,1,0,1):-2*sp.S.One,
       (0,0,1,0):sp.S.One},
}


@lru_cache(None)
def body_descendant(L,power):
    vector=body_highest[L]
    for _ in range(power):
        result={}
        for (a,b,c,r),value in vector.items():
            if a:
                add(result,(a-1,b+1,c,r),2*a*value)
            if b:
                add(result,(a,b-1,c+1,r),b*value)
            if r<2:
                add(result,(a,b,c,r+1),(2-r)*value)
        vector=result
    return vector


X,Y,Z=sp.symbols("X Y Z")
Q=Y**2-4*X*Z
potential=sp.Matrix([[4*Z**2,-2*Y*Z,Y**2],
                     [-2*Y*Z,(Y**2+4*X*Z)/2,-2*X*Y],
                     [Y**2,-2*X*Y,4*X**2]])*Q
potential_coefficients={
    (i,j):sp.Poly(potential[i,j],X,Y,Z).as_dict()
    for i in range(3) for j in range(3)
}


@lru_cache(None)
def body_pair(Lrow,r,Lcol,c,monomial):
    result=0
    for (a,b,d,i),coefficient in body_descendant(Lrow,r).items():
        for (e,f,g,j),value in body_descendant(Lcol,c).items():
            exponents=(d+e+monomial[0],b+f+monomial[1],a+g+monomial[2])
            moment=potential_coefficients[2-i,j].get(exponents,0)
            result += (coefficient*value*(-1)**(b+i)*moment
                       *sp.prod(factorial(x) for x in exponents))
    # The common fixed-depth moment <W(xe²),y²xe²> is -8.
    return sp.factor(result/(-8))


def cg(J,L,c,i):
    return (-1)**i*comb(c,i)*rise(2*L-c+1,i)/fall(2*J,i)


rows=(("FF",1,(2,0,0)),("FH",-1,(1,1,0)),
      ("FE",-1,(1,0,1)),("HH",1,(0,2,0)),
      ("HE",1,(0,1,1)),("EE",1,(0,0,2)))


def gram_entry(row,col):
    Jr,Lr,cr=row
    Jc,Lc,cc=col
    result=0
    for i in range(cr+1):
        for j in range(cc+1):
            coefficient=cg(Jr,Lr,cr,i)*cg(Jc,Lc,cc,j)
            if coefficient==0:
                continue
            for operator,sign,monomial in rows:
                bp=body_pair(Lr,cr-i,Lc,cc-j,monomial)
                if bp:
                    result += coefficient*sign*bp*aux_pair(Jr,i,Jc,j,operator)
    value=sp.factor(sp.cancel(result))
    assert not value.has(sp.Float)
    return value


def spectrum(parity,destination):
    if parity=="odd":
        basis=((T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1),(T,0,0))
    else:
        basis=((T-1,2,1),(T+1,2,3),(T-1,1,0),(T+1,1,2))
    matrix=sp.zeros(len(basis))
    for i,row in enumerate(basis):
        for j,col in enumerate(basis):
            matrix[i,j]=gram_entry(row,col)
        print("row",i,"done",flush=True)
    result={"parity":parity,"basis":[[str(v) for v in b] for b in basis],
            "row_normalization":"auxiliary highest norm N_J times -8 body moment",
            "matrix":[[str(v) for v in matrix.row(i)] for i in range(matrix.rows)]}
    Path(destination).write_text(json.dumps(result,indent=2)+"\n")
    determinant=sp.factor(matrix.det(method="domain-ge"))
    result["determinant"]=str(determinant)
    print("determinant",determinant,flush=True)
    Path(destination).write_text(json.dumps(result,indent=2)+"\n")
    return matrix,result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("parity",choices=("odd","even"))
    parser.add_argument("destination")
    args=parser.parse_args()
    spectrum(args.parity,args.destination)
