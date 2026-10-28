"""Exact symbolic boundary second-normal quotient; run with uv run --with sympy."""
import sympy as s
from functools import lru_cache
q=s.symbols('q');x=s.symbols('x')
def ff(a,k):return s.Mul(*(a-i for i in range(k)))
def rf(a,k):return s.Mul(*(a+i for i in range(k))) if k>=0 else s.Integer(1)/s.Mul(*(a-i for i in range(1,1-k)))
def can(a):return s.factor(s.cancel(a))
@lru_cache(None)
def proj(t,l,r):
 if r<0 or l<t:return s.Integer(0)
 z=s.Integer(-1 if (t-l)%2 else 1)*ff(q+t,l)/s.factorial(l)/s.factorial(l-t)
 z*=rf(2*q-t-l+2,t+l)*rf(q+2,-2*t)
 z*=(-1)**r*ff(q+t-l,r)*rf(q-t-l+1,r)/(s.factorial(r)*ff(q,r))
 return can(z)
def kap(l):return -q*((l-1)**2-((l+1)*q*q+4*(q+1-l))/(q+2)**2)/(4*(q+1)*(q+3))
@lru_cache(None)
def gc(l,r):return proj(0,l,r)
@lru_cache(None)
def hc(l,r):
 if r<0:return s.Integer(0)
 sig=-4*(q+1)/(q+2)**2;kk=1-s.Rational(l,2)*(q+2)/q
 return can(proj(1,l,r)/sig+kk*(proj(0,l,r)+proj(0,l,r-1))+kap(l)*(proj(-1,l,r)+2*proj(-1,l,r-1)+proj(-1,l,r-2)))
@lru_cache(None)
def fhc(l,r):
 if r<0:return s.Integer(0)
 kk=1-s.Rational(l,2)*(q+2)/q
 return can(q*kk*proj(0,l,r)+2*(q+1)*kap(l)*(proj(-1,l,r)+proj(-1,l,r-1)))
@lru_cache(None)
def f2hc(l,r):return can(2*(q+1)*(q+2)*kap(l)*proj(-1,l,r))
def K(t,b):
 if t<0 or t>2:return None
 return [can((-1)**r*s.binomial(t,r)*rf(b-t+1,r)/ff(2,r)) for r in range(t+1)]
def L(P,k=1):
 if P is None:return None
 out=[0]*(len(P)+k)
 for i,c in enumerate(P):
  for r in range(k+1):out[i+r]+=c*s.binomial(k,r)
 return list(map(can,out))
def cv(F,l,P,r):return 0 if P is None else can(sum(c*F(l,r-i) for i,c in enumerate(P)))
@lru_cache(None)
def rows(k):return [('a0',r) for r in range(max(0,4-k),3)]+[('a1',r) for r in range(max(0,3-k),3)]+[('b',r) for r in range(max(0,2-k),3)]+[('odd',r) for r in range(max(0,3-k),3)]
@lru_cache(None)
def mat(j,l):
 k=j+l;bj=q-2+2*j;bk=q-2+2*k
 fac=s.Integer(-1)**l/ff(bk,2*l)
 cols=[]
 for typ in range(4):
  if typ==0:P=K(j+1,bj);fp=None;f2p=None
  elif typ==1:
   v=K(j,bj);P=L(v);fp=None if v is None else [q*c for c in v];f2p=None
  elif typ==2:
   v=K(j-1,bj);P=L(v,2);fp=None if v is None else [2*(q+1)*c for c in L(v)];f2p=None if v is None else [2*(q+1)*(q+2)*c for c in v]
  else:P=K(j,bj);fp=None;f2p=None
  col=[]
  for row,r in rows(k):
   if typ==3:z=-cv(gc,l,P,r) if row=='b' else cv(hc,l,P,r) if row=='odd' else 0
   elif row=='a0':z=cv(hc,l,P,r)
   elif row=='a1':z=-(cv(hc,l,fp,r)+cv(fhc,l,P,r))/2
   elif row=='b':z=(cv(hc,l,f2p,r)+cv(fhc,l,fp,r)+cv(f2hc,l,P,r))/4
   else:z=0
   col.append(can(fac*z))
  cols.append(col)
 return s.Matrix(len(rows(k)),4,lambda i,j:cols[j][i])
X0=s.Matrix([[0,1],[1,0],[0,0],[q*q/4,0]])
R1=(mat(0,1)*X0).applyfunc(can)
B1=mat(1,0)
X1=(-B1.inv()*R1).applyfunc(can)
R2=(mat(0,2)*X0+mat(1,1)*X1).applyfunc(can)
B2=mat(2,0)[:,[1,2,3]]
piv=[3,4,6];rest=[0,1,2,5,7]
P=B2[piv,:]
QQ=s.zeros(5,8)
Z=(B2[rest,:]*P.inv()).applyfunc(can)
for i,r in enumerate(rest):
 QQ[i,r]=1
 for j,c in enumerate(piv):QQ[i,c]=-Z[i,j]
Q2=(QQ*R2).applyfunc(can)
import json
from pathlib import Path
m=Q2[:,0];h=Q2[:,1]
F=s.zeros(3,5)
for a in range(3):
 F[a,a]=1
 F[a,3]=can(-h[a]/h[3])
 F[a,4]=can(-(m[a]-h[a]*m[3]/h[3])/m[4])
assert (QQ*B2).applyfunc(can)==s.zeros(5,3)
assert (F*Q2).applyfunc(can)==s.zeros(3,2)
expected_m4=q**3*(59*q**4+341*q**3+288*q**2-152*q-104)/(384*(q-1)*(q+2)*(2*q+1))
expected_h3=(q-2)*(2*q+1)*(26*q**5+296*q**4+859*q**3+973*q**2+450*q+72)/(96*q*(q-1)*(q+1)**2)
assert can(m[4]-expected_m4)==0
assert can(h[3]-expected_h3)==0
assert h[4]==0
def data(M):return [[str(can(M[i,j])) for j in range(M.cols)] for i in range(M.rows)]
result={"parameter":"q is symbolic; boundary application q=2s>=4","row":rows(2),"old_column":["middle","lowest","odd"],"source_column":["middle","highest"],"old_matrix":data(B2),"old_quotient":data(QQ),"first_source_correction":data(X1),"raw_second":data(R2),"second_normal":data(Q2),"second_quotient":data(F),"check":{"old_image_annihilated":True,"second_image_annihilated":True,"middle_odd_scalar":True,"highest_bottom_scalar":True,"highest_odd_zero":True}}
out=Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"output":str(out),"check":result["check"]}))
