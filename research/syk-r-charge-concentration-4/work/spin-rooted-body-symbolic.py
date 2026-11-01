import sympy as S
from itertools import product
s,n=S.symbols('s n')
D=s+1

def basis(j,deg=None):
 out=[]
 for l in range(5):
  for b in range(j//2+1):
   a=j-2*b-l
   if a>=0 and (deg is None or a+b<=deg):out.append((a,b,l))
 return out

def rcoeff(a,b,l):
 return S.binomial(4,l)*2**a*S.prod(D-i for i in range(a+b))/S.factorial(a)/S.factorial(b)

def relmat(T,j):
 bas=basis(j); pos={v:i for i,v in enumerate(bas)}; cols=[]
 for y in range(T+1):
  for z in range(T-y+1):
   x=T-y-z;l0=j-y-2*z
   if l0<0:continue
   v=S.zeros(len(bas),1)
   for a,b,l in basis(l0):v[pos[a+y,b+z,l]]=rcoeff(a,b,l)
   cols.append(v)
 return S.Matrix.hstack(*cols) if cols else S.zeros(len(bas),0)

cache={}
def quotient(T,j):
 key=(T,j)
 if key in cache:return cache[key]
 R=relmat(T,j)
 # leftnullspace gives exact quotient tests
 Q=S.Matrix.hstack(*R.T.nullspace()).T if R.cols else S.eye(R.rows)
 Q=Q.applyfunc(S.factor)
 cache[key]=Q
 return Q

def mul(v,j,da,db):
 dest=basis(j+da+2*db);pos={t:i for i,t in enumerate(dest)}
 out=S.zeros(len(dest),1)
 for coeff,(a,b,l) in zip(v,basis(j)):
  out[pos[a+da,b+db,l]]+=coeff
 return out

def raiseE(v,j):
 dest=basis(j-1);pos={t:i for i,t in enumerate(dest)}
 out=S.zeros(len(dest),1)
 for coeff,(a,b,l) in zip(v,basis(j)):
  if a:out[pos[a-1,b,l]]+=a*coeff
  if b:out[pos[a+1,b-1,l]]+=2*b*coeff
  if l:out[pos[a,b,l-1]]+=l*coeff
 return out

def lift_basis(j):
 # remove f**j pivot, coefficient binom4j nonzero; j<=4
 bas=basis(j);cols=[]
 for idx,mon in enumerate(bas):
  if mon==(0,0,j):continue
  v=S.zeros(len(bas),1);v[idx]=1;cols.append(v)
 return S.Matrix.hstack(*cols)

def run(jg):
 bas=basis(jg);gamma=S.zeros(len(bas),1)
 if jg==1:gamma[bas.index((1,0,0))]=1
 else:
  for mon,c in [((0,1,0),s+3),((2,0,0),-2*(s+1)),((1,0,1),-4)]:gamma[bas.index(mon)]=c
 jb=jg+1;jt=jg+2
 Pb=lift_basis(jb);Pt=lift_basis(jt)
 xb=S.symbols('b0:'+str(Pb.cols));xt=S.symbols('t0:'+str(Pt.cols));unknown=list(xb)+list(xt)
 beta=Pb*S.Matrix(xb);theta=Pt*S.Matrix(xt)
 alpha=-(n-6)/(3*(n-2));C=-(n-4)/(2*(n-1));B=1/(2*(n-1));L=3/(2*(n-1));M=-1/(2*(n-1)*(n-2))
 eq=[]
 eq+=list(quotient(0,jg)*(raiseE(beta,jb)-gamma))
 eq+=list(quotient(0,jb)*(raiseE(theta,jt)-beta))
 eq+=list(quotient(1,jb)*(beta-alpha*mul(gamma,jg,1,0))) # x beta no coefficient index shift
 eq+=list(quotient(1,jt)*(theta-C*mul(beta,jb,1,0)-B*mul(gamma,jg,0,1)))
 cut=len(eq)
 eq+=list(quotient(2,jt+2)*(mul(theta,jt,2,0)-L*mul(beta,jb,1,1)-M*mul(gamma,jg,0,2)))
 AA,rr=S.linear_eq_to_matrix(eq,unknown)
 print('jg',jg,'shape',AA.shape,'start',flush=True)
 print('cut',cut,flush=True)
 from sympy.polys.matrices import DomainMatrix
 A0=AA;r0=rr
 # choose independent coefficient rows symbolically, then show determinant
 piv=DomainMatrix.from_Matrix(A0.T).to_field().rref()[1]
 inds=list(piv)
 print('rowindices',inds,flush=True)
 As=A0[inds,:];rs=r0[inds,:]
 det=DomainMatrix.from_Matrix(As).to_field().det().as_expr()
 print('det',S.factor(det),flush=True)
 sol=S.solve(list(As*S.Matrix(unknown)-rs),unknown,dict=True)[0]
 print('solution',{str(k):S.factor(v) for k,v in sol.items()},flush=True)
 res=(AA*S.Matrix([sol[u] for u in unknown])-rr)
 print('residuals',[S.factor(v) for v in res],flush=True)

if __name__=='__main__':
 import sys
 run(int(sys.argv[1]))
