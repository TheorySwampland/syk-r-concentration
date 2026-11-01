"""Exact scalar highest block at total-spin deficit four; d stays symbolic."""

from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import argparse
import json
import sympy as sp

d = sp.Symbol("d", integer=True, positive=True)
n = sp.Symbol("n", integer=True, positive=True)
body_boundary = None


def fall(x,k): return sp.Mul(*(x-i for i in range(k)))
def rise(x,k): return sp.Mul(*(x+i for i in range(k)))
def add(v,key,value):
    if value != 0: v[key] = v.get(key,0)+value
def clean(v): return {key:sp.factor(value) for key,value in v.items() if value != 0}
def wedge(i,j):
    if i == j: return None,0
    return ((i,j),1) if i<j else ((j,i),-1)


def ahigh(a):
    k=2*a+1
    return {(i,k-i):sp.Integer((-1)**i*comb(k,i)) for i in range(a+1)}


def alower(v):
    out={}
    for (i,j),value in v.items():
        for ii,jj,factor in ((i+1,j,n-i),(i,j+1,n-j)):
            key,sign=wedge(ii,jj)
            if sign: add(out,key,sign*factor*value)
    return clean(out)


def bhigh(j):
    return {(-j-k,2*k,j-k):sp.Integer((-1)**k*comb(j,k)) for k in range(j+1)}


def blower(v):
    out={}
    for (a,b,c),value in v.items():
        add(out,(a-1,b+1,c),2*(d+a)*value)
        if b: add(out,(a,b-1,c+1),b*value)
    return clean(out)


def iterate(op,v,k):
    for _ in range(k): v=op(v)
    return v


def highest(a,j,c):
    J=n-2*a-1; L=d-2*j; out={}
    for i in range(c+1):
        factor=(-1)**i*comb(c,i)*rise(2*L-c+1,i)/fall(2*J,i)
        for ak,av in iterate(alower,ahigh(a),i).items():
            for bk,bv in iterate(blower,bhigh(j),c-i).items():
                add(out,ak+bk,factor*av*bv)
    return clean(out)


def op(code,i):
    if code=="E": return i-1,sp.Integer(i)
    if code=="H": return i,n-2*i
    return i+1,n-i


def compound(v):
    out={}
    rows=((1,(2,0,0),(("F","F"),)),
          (-1,(1,1,0),(("F","H"),("H","F"))),
          (-1,(1,0,1),(("F","E"),("E","F"))),
          (1,(0,2,0),(("H","H"),)),
          (1,(0,1,1),(("H","E"),("E","H"))),
          (1,(0,0,2),(("E","E"),)))
    for (i,j,a,b,c),value in v.items():
        for sign,(da,db,dc),pairs in rows:
            for p,q in pairs:
                ii,vi=op(p,i); jj,vj=op(q,j); key,orientation=wedge(ii,jj)
                if orientation and vi != 0 and vj != 0:
                    add(out,key+(a+da,b+db,c+dc),sign*orientation*vi*vj*value)
    return clean(out)


def bbasis(offset,index):
    if index<0:return []
    return [(offset-b-c,b,c) for c in range(index//2+1) for b in [index-2*c]
            if body_boundary is None or d+offset-b-c>=0]


@lru_cache(None)
def quotient(index):
    source=bbasis(0,index); target=bbasis(2,index+2)
    pos={key:i for i,key in enumerate(target)}
    M=sp.zeros(len(target),len(source)+1)
    for j,(a,b,c) in enumerate(source):
        M[pos[(a+1,b,c+1)],j]+=1
        M[pos[(a,b+2,c)],j]-=1
    for key in target:
        a,b,c=key
        M[pos[key],-1]=2**b*fall(d+2,b+c)/(factorial(b)*factorial(c))
    if not source:
        assert M.rank()==len(target)
        return source,target,sp.zeros(0,len(target))
    return source,target,M.inv(method="DM")[:len(source),:].applyfunc(sp.factor)


def reduce_image(v,level):
    out={}; grouped={}
    for key,value in v.items():grouped.setdefault(key[:2],{})[key[2:]]=value
    for ij,bv in grouped.items():
        source,target,Q=quotient(level-sum(ij))
        image=Q*sp.Matrix([bv.get(key,0) for key in target])
        for key,value in zip(source,image):
            value=sp.factor(value)
            if value!=0:out[ij+key]=value
    return out


def calculate(spin_degree=None, drop=4, body_degree=None):
    global n,d,body_boundary
    if spin_degree is not None:n=sp.Integer(spin_degree)
    if body_degree is not None:
        body_boundary=body_degree;d=sp.Integer(body_degree)
    specs=[(a,j,drop-2*a-2*j) for a in range(drop//2+1)
           for j in range((drop-2*a)//2+1)]
    if body_boundary is not None:
        specs=[(a,j,c) for a,j,c in specs if 2*j<=d and c<=2*(d-2*j)]
    vectors=[highest(*spec) for spec in specs]
    ambient=[]
    level=drop+1
    for degree in range(1,level+1):
        for i in range((degree+1)//2):
            jj=degree-i
            if i<jj:
                ambient.extend((i,jj)+key for key in bbasis(0,level-degree))
    pos={key:i for i,key in enumerate(ambient)}
    H=sp.zeros(len(ambient),len(vectors))
    for j,v in enumerate(vectors):
        for key,value in v.items():H[pos[key],j]=value
    rows=H.T.rref()[1]; inv=H[list(rows),:].inv(method="DM")
    M=sp.zeros(len(vectors))
    for j,v in enumerate(vectors):
        img=reduce_image(compound(v),level)
        col=sp.Matrix([img.get(key,0) for key in ambient])
        coords=inv*col[list(rows),:]
        M[:,j]=coords.applyfunc(sp.factor)
        assert all(sp.cancel(v)==0 for v in H*M[:,j]-col)
        print("column",j,specs[j],"done",flush=True)
    assert not any(value.has(sp.Float) for value in M)
    factors=[];R=M.copy()
    for i in range(M.rows):
        denominator=sp.lcm([sp.denom(v) for v in M.row(i)])
        entries=[sp.cancel(v*denominator) for v in M.row(i)]
        common=sp.gcd_list(entries); factors.append(sp.factor(common/denominator))
        for j,v in enumerate(entries):R[i,j]=sp.cancel(v/common)
    det=sp.factor(R.det(method="domain-ge"))
    full=sp.factor(det*sp.prod(factors))
    print("row factors",factors,flush=True)
    print("reduced determinant",det,flush=True)
    print("determinant",full,flush=True)
    artifact={"n":str(n),"d":"indeterminate" if body_boundary is None else str(d),
              "drop":drop,"basis":specs,
              "matrix":[[str(v) for v in M.row(i)] for i in range(M.rows)],
              "row_factors":[str(v) for v in factors],
              "reduced_determinant":str(det),"determinant":str(full)}
    suffix="symbolic" if spin_degree is None else str(spin_degree)
    if drop!=4:suffix+=f"-drop-{drop}"
    if body_boundary is not None:suffix+=f"-body-{body_boundary}"
    Path(__file__).with_name(f"scalar-four-deficit-{suffix}.json").write_text(json.dumps(artifact,indent=2)+"\n")


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--spin-degree",type=int)
    parser.add_argument("--drop",type=int,choices=(3,4),default=4)
    parser.add_argument("--body-degree",type=int,choices=(3,))
    args=parser.parse_args();calculate(args.spin_degree,args.drop,args.body_degree)
