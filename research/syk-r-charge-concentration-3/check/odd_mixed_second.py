"""Uniform odd-boundary mixed second normal; run with uv run --with sympy."""
from pathlib import Path
exec(Path('research/syk-r-charge-concentration-3/check/mixed_second_quotient.py').read_text().split('X0=')[0])
from functools import lru_cache
# Override only the fixed-capacity lift and matrix assembly.
def KK(t,a,b):
 if t<0 or t>a:return None
 return [can((-1)**r*s.binomial(t,r)*rf(b-t+1,r)/ff(a,r)) for r in range(t+1)]
def RR(a,k):return [('a0',r) for r in range(max(0,a+2-k),a+1)]+[('a1',r) for r in range(max(0,a+1-k),a+1)]+[('b',r) for r in range(max(0,a-k),a+1)]+[('odd',r) for r in range(max(0,a+1-k),a+1)]
def source(a,b,j,typ):
 if typ==0:return KK(j+1,a,b),None,None
 if typ==1:
  v=KK(j,a,b);return L(v),None if v is None else [q*c for c in v],None
 if typ==2:
  v=KK(j-1,a,b);return L(v,2),None if v is None else [2*(q+1)*c for c in L(v)],None if v is None else [2*(q+1)*(q+2)*c for c in v]
 return KK(j,a,b),None,None
@lru_cache(None)
def DD(a,j,l):
 k=j+l;bj=q-a+2*j;bk=q-a+2*k;fac=s.Integer(-1)**l/ff(bk,2*l);out=[]
 for typ in range(4):
  P,fp,f2p=source(a,bj,j,typ);col=[]
  for row,r in RR(a,k):
   if typ==3:z=-cv(gc,l,P,r) if row=='b' else cv(hc,l,P,r) if row=='odd' else 0
   elif row=='a0':z=cv(hc,l,P,r)
   elif row=='a1':z=-(cv(hc,l,fp,r)+cv(fhc,l,P,r))/2
   elif row=='b':z=(cv(hc,l,f2p,r)+cv(fhc,l,fp,r)+cv(f2hc,l,P,r))/4
   else:z=0
   col.append(can(fac*z))
  out.append(col)
 return s.Matrix(len(RR(a,k)),4,lambda i,j:out[j][i])
def gg(r):return 0 if r<0 else (-1)**r*rf(q+1,r)/s.factorial(r)
def jj(r):return 0 if r<0 else (-1)**r*rf(q+3,r)/s.factorial(r)
def ccH(l,r):return -gg(r)
def ccF(l,r):return -2*(q+1)*(jj(r)+jj(r-1))
def ccFF(l,r):return -2*(q+1)*(q+2)*jj(r)
def CC(a,j):
 b=q+2*j-a;fac=-s.Rational(1,(a+1)*(a+2));out=[]
 for typ in range(4):
  P,fp,f2p=source(a,b,j,typ);col=[]
  for row,r in RR(a+2,j+1):
   r-=2
   if typ==3:z=cv(ccH,1,P,r) if row=='odd' else 0
   elif row=='a0':z=cv(ccH,1,P,r)
   elif row=='a1':z=-(cv(ccH,1,fp,r)+cv(ccF,1,P,r))/2
   elif row=='b':z=(cv(ccH,1,f2p,r)+cv(ccF,1,fp,r)+cv(ccFF,1,P,r))/4
   else:z=0
   col.append(can(fac*z))
  out.append(col)
 return s.Matrix(len(RR(a+2,j+1)),4,lambda i,j:out[j][i])
X0=s.Matrix([[0,1],[1,0],[0,0],[q*q/4,0]])
mu=(2*q**6-101*q**5-242*q**4-117*q**3+78*q*q+76*q+16)/(64*(q+1)**3)
nu=(q-1)*(12*q**5+12*q**4-51*q**3-87*q*q-46*q-8)/(32*(q+1)**3)
graph=s.Matrix([1,can(-mu/nu)])
BD=DD(1,1,0)[:,[1,2,3]];R1D=(DD(1,0,1)*X0).applyfunc(can)
pivD=[1,2,3]
XD3=(-BD[pivD,:].inv()*R1D[pivD,:]).applyfunc(can)
XD=s.zeros(4,2)
for i in range(3):
 for j in range(2):XD[i+1,j]=XD3[i,j]
graph_defect=(BD*XD3+R1D)*graph
assert graph_defect.applyfunc(can)==s.zeros(4,1)
XC=s.Matrix([[(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1)),2*(3*q+2)/(q*q*(q+1))],[-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1)),-2*(5*q+4)/(q*q*(q+2))],[(3*q+2)/(q*(q+1)*(q+2)),2*(2*q+1)/(q*(q+1)*(q+2))],[-q/(4*(2*q+1)),0]])
assert (DD(3,1,0)*XC+CC(1,0)*X0).applyfunc(can)==s.zeros(4,2)
k=(2*q+1)/(3*(q+1));c=q*q/4
Direct=s.Matrix([[k*(1-q),k*(1-2*q)],[-q*k,-q*k/2],[q*q*k,q*q*k],[0,0],[0,0],[0,0],[c*k,0],[-q*c*k,0]])
CD=(Direct+DD(3,1,1)*XC+CC(1,1)*XD).applyfunc(can)
X1D2=(-DD(3,1,0).inv()*DD(3,0,1)*X0).applyfunc(can)
D2=(DD(3,0,2)*X0+DD(3,1,1)*X1D2).applyfunc(can)
B=DD(3,2,0);piv=[1,3,4,6];rest=[0,2,5,7]
P=B[piv,:]
Q=s.zeros(4,8);Z=(B[rest,:]*P.inv()).applyfunc(can)
for i,r in enumerate(rest):
 Q[i,r]=1
 for j,c in enumerate(piv):Q[i,c]=-Z[i,j]
N=(Q*D2).applyfunc(can)
ZG=(Q*CD*graph).applyfunc(can)
m=N[:,0];h=N[:,1]
F=s.zeros(2,4)
for a in range(2):
 F[a,a]=1;F[a,2]=can(-h[a]/h[2]);F[a,3]=can(-(m[a]-h[a]*m[2]/h[2])/m[3])
assert (F*N).applyfunc(can)==s.zeros(2,2)
res=(F*ZG).applyfunc(can)
import json
from pathlib import Path
assert (Q*B).applyfunc(can)==s.zeros(4,4)
def data(M):return [[str(can(M[i,j])) for j in range(M.cols)] for i in range(M.rows)]
def positivity(expr):
 num,den=s.fraction(can(expr))
 u=s.symbols("u",nonnegative=True)
 nc=s.Poly(s.expand(num.subs(q,u+5)),u).all_coeffs()
 dc=s.Poly(s.expand(den.subs(q,u+5)),u).all_coeffs()
 assert all(c>0 for c in nc)
 assert all(c>0 for c in dc)
 return {"shift":"q=u+5","numerator_descending":[str(c) for c in nc],"denominator_descending":[str(c) for c in dc]}
certificate={"positive_final_second_coordinate":positivity(res[1]),"negative_middle_D2_pivot":positivity(-m[3]),"negative_highest_D2_pivot":positivity(-h[2])}
result={"parameter":"q=2s+1>=5, with q kept symbolic","row":RR(3,2),"graph":data(graph),"first_D_old_matrix":data(BD),"first_D_correction":data(XD),"first_C_correction":data(XC),"direct_CD":data(Direct),"corrected_CD":data(CD),"old_matrix":data(B),"old_quotient":data(Q),"D2_raw":data(D2),"D2_old_quotient":data(N),"D2_quotient":data(F),"CD_graph_old_quotient":data(ZG),"CD_graph_final_quotient":data(res),"positivity_certificate":certificate,"check":{"first_D_graph_repaired":True,"first_C_columns_repaired":True,"old_image_annihilated":True,"D2_image_annihilated":True,"odd_graph_uniformly_nonzero":True}}
out=Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"output":str(out),"check":result["check"]}))
