"""Finite-field rank witness for the mixed cubic/quintic product in dimension 16."""

from sage.all import GF, matrix
from itertools import combinations
from pathlib import Path
from random import Random
from time import monotonic
import argparse
import json

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--output",
    type=Path,
    default=Path(__file__).with_suffix(".json"),
    help="Coefficient and rank record.",
)
args = parser.parse_args()

N=16
P=32003
rng=Random(20261020)
F=GF(P)
full=(1<<N)-1

def masks(k):
    return [sum(1<<i for i in c) for c in combinations(range(N),k)]
def sign(a,b):
    s=0
    while a:
        bit=a&-a
        s^=(b&(bit-1)).bit_count()&1
        a-=bit
    return 1-2*s
T=monotonic()
basis={k:masks(k) for k in [1,3,4,5,8]}
B={m:rng.randrange(P) for m in basis[3]}
C={m:rng.randrange(P) for m in basis[5]}
D={m:0 for m in basis[8]}
for b,bv in B.items():
    remaining=[i for i in range(N) if not b>>i&1]
    for ctuple in combinations(remaining,5):
        c=sum(1<<i for i in ctuple)
        d=b|c
        D[d]=(D[d]+sign(b,c)*bv*C[c])%P
print(json.dumps({'event':'product_built','seconds':monotonic()-T}),flush=True)
A=basis[4]
index={a:i for i,a in enumerate(A)}
M=matrix(F,len(A),len(A))
for ia,a in enumerate(A):
    remaining=[i for i in range(N) if not a>>i&1]
    for bt in combinations(remaining,4):
        b=sum(1<<i for i in bt)
        ib=index[b]
        if ib<ia: continue
        union=a|b
        value=sign(a,b)*sign(union,full^union)*D[full^union]
        M[ia,ib]=value
        M[ib,ia]=value
print(json.dumps({'event':'matrix_built','shape':M.dimensions(),'seconds':monotonic()-T}),flush=True)
r=int(M.rank())
print(json.dumps({'event':'rank','rank':r,'nullity':len(A)-r,'expected_forced_nullity':16,'seconds':monotonic()-T}),flush=True)
with args.output.open('w') as f:
    json.dump({'N':N,'q':5,'prime':P,'seed':20261020,'rank':r,'shape':[len(A),len(A)],'B':B,'C':C},f)
