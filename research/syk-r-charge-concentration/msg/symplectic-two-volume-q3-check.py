from itertools import combinations
from math import comb
p=1009
q=3
N=10

def bases(d):
    return [sum(1<<i for i in c) for c in combinations(range(N),d)]

def wedge(x,y):
    if x&y:return None,0
    inv=sum((y&((1<<i)-1)).bit_count() for i in range(N) if x>>i&1)
    return x|y,(-1 if inv%2 else 1)

lo=bases(4); hi=bases(6); dom=bases(3)
idx={v:i for i,v in enumerate(hi)}
M=[[0]*len(lo) for _ in hi]
B=[[0]*len(dom) for _ in hi]
for j,a in enumerate(lo):
    for i in range(N//2):
        z,s=wedge(3<<(2*i),a)
        if s:M[idx[z]][j]=(M[idx[z]][j]+s)%p
for j,a in enumerate(dom):
    for eta in [sum(1<<(2*i) for i in range(q)),sum(1<<(2*i+1) for i in range(q))]:
        z,s=wedge(eta,a)
        if s:B[idx[z]][j]=(B[idx[z]][j]+s)%p
aug=[m+b[:] for m,b in zip(M,B)]
for col in range(len(lo)):
    pivot=next(i for i in range(col,len(lo)) if aug[i][col])
    aug[pivot],aug[col]=aug[col],aug[pivot]
    piv=aug[col]; scale=pow(piv[col],-1,p)
    piv[:]=[(v*scale)%p for v in piv]
    for i,row in enumerate(aug):
        if i!=col and row[col]:
            a=row[col]
            row[:]=[(x-a*y)%p for x,y in zip(row,piv)]
X=[row[len(lo):] for row in aug]
full=(1<<N)-1
S=[[0]*len(dom) for _ in dom]
for i,a in enumerate(lo):
    b=full^a
    sign=wedge(a,b)[1]
    br=B[idx[b]]
    for j,x in enumerate(X[i]):
        if x:
            for k,y in enumerate(br):
                if y:S[j][k]=(S[j][k]+sign*x*y)%p
assert all(S[i][j]==S[j][i] for i in range(len(dom)) for j in range(len(dom)))
rank=0
for col in range(len(dom)):
    pivot=next((i for i in range(rank,len(dom)) if S[i][col]),None)
    if pivot is None:continue
    S[pivot],S[rank]=S[rank],S[pivot]
    piv=S[rank];scale=pow(piv[col],-1,p)
    piv[:]=[(v*scale)%p for v in piv]
    for i in range(rank+1,len(dom)):
        row=S[i]
        if row[col]:
            a=row[col]
            row[:]=[(x-a*y)%p for x,y in zip(row,piv)]
    rank+=1
expected_rank=2*comb(2*q+1,q)-4*q-3
assert rank==expected_rank
print({'q':q,'field':p,'ambient_dimension':len(dom),'computed_rank':rank,'formula':expected_rank,'symmetric':True})
