import sympy as S
from sympy.polys.matrices import DomainMatrix
import sys
sv=int(sys.argv[1]);jg=int(sys.argv[2]);d=sv+1;n=S.symbols('n')
def bas(T,j):
 return [(a,b,l) for l in range(5) for b in range(j//2+1) if (a:=j-2*b-l)>=0 and a+b<=d+T]
def rc(a,b,l):return S.binomial(4,l)*2**a*S.factorial(d)/S.factorial(d-a-b)/S.factorial(a)/S.factorial(b)
def Q(T,j):
 bs=bas(T,j);pos={v:i for i,v in enumerate(bs)};cols=[]
 for y in range(T+1):
  for z in range(T-y+1):
   ell=j-y-2*z
   if ell<0:continue
   vv=S.zeros(len(bs),1)
   for a,b,l in bas(0,ell):vv[pos[a+y,b+z,l]]=rc(a,b,l)
   cols.append(vv)
 R=S.Matrix.hstack(*cols)
 return S.Matrix.hstack(*R.T.nullspace()).T
def mul(v,T,j,da,db):
 dest=bas(T+da+db,j+da+2*db);pos={v:i for i,v in enumerate(dest)};out=S.zeros(len(dest),1)
 for co,(a,b,l) in zip(v,bas(T,j)):out[pos[a+da,b+db,l]]+=co
 return out
# x multiplication leaves indexj butdegreeT+1
def mx(v,T,j):
 dest=bas(T+1,j);pos={v:i for i,v in enumerate(dest)};out=S.zeros(len(dest),1)
 for co,mon in zip(v,bas(T,j)):out[pos[mon]]+=co
 return out
def E(v,T,j):
 dest=bas(T,j-1);pos={v:i for i,v in enumerate(dest)};out=S.zeros(len(dest),1)
 for co,(a,b,l) in zip(v,bas(T,j)):
  if a:out[pos[a-1,b,l]]+=a*co
  if b:out[pos[a+1,b-1,l]]+=2*b*co
  if l:out[pos[a,b,l-1]]+=l*co
 return out
def lift(j):
 bs=bas(0,j);cols=[]
 for i,mon in enumerate(bs):
  if mon==(0,0,j):continue
  v=S.zeros(len(bs),1);v[i]=1;cols.append(v)
 return S.Matrix.hstack(*cols)
gamma=S.zeros(len(bas(0,jg)),1)
if jg==1:gamma[bas(0,jg).index((1,0,0))]=1
else:
 for mon,co in [((0,1,0),sv+3),((2,0,0),-2*(sv+1)),((1,0,1),-4)]:gamma[bas(0,jg).index(mon)]=co
jb=jg+1;jt=jg+2;Pb=lift(jb);Pt=lift(jt)
u=S.symbols('v0:'+str(Pb.cols+Pt.cols));be=Pb*S.Matrix(u[:Pb.cols]);th=Pt*S.Matrix(u[Pb.cols:])
al=-(n-6)/(3*(n-2));C=-(n-4)/(2*(n-1));B=1/(2*(n-1));L=3/(2*(n-1));M=-1/(2*(n-1)*(n-2))
eq=[]
eq+=list(Q(0,jg)*(E(be,0,jb)-gamma))
eq+=list(Q(0,jb)*(E(th,0,jt)-be))
eq+=list(Q(1,jb)*(mx(be,0,jb)-al*mul(gamma,0,jg,1,0)))
eq+=list(Q(1,jt)*(mx(th,0,jt)-C*mul(be,0,jb,1,0)-B*mul(gamma,0,jg,0,1)))
cut=len(eq)
eq+=list(Q(2,jt+2)*(mul(th,0,jt,2,0)-L*mul(be,0,jb,1,1)-M*mul(gamma,0,jg,0,2)))
AA,rr=S.linear_eq_to_matrix(eq,u)
piv=DomainMatrix.from_Matrix(AA.T).to_field().rref()[1];inds=list(piv)
As=AA[inds,:];rs=rr[inds,:]
print('s,jg',sv,jg,'shape',AA.shape,'cut',cut,'inds',inds)
print('det',S.factor(As.det()))
sol=S.solve(list(As*S.Matrix(u)-rs),u,dict=True)[0]
print('sourcebasis',bas(0,jb),bas(0,jt))
print('sol',{str(k):S.factor(v) for k,v in sol.items()})
print('res',[S.factor(v) for v in AA*S.Matrix([sol[x] for x in u])-rr])
