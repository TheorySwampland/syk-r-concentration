"""Symbolic verification of the first two coupled collision rows.

Run: uv run --with sympy python <this-file>
This constructs fixed-size universal string matrices over Q(q). It never
substitutes finite (q,N) values or assembles a physical exterior matrix.
"""
import sympy as s
import json
from pathlib import Path
from functools import lru_cache
q,x=s.symbols('q x');L=1+x
DM=s.polys.matrices.DomainMatrix

def can(z):return s.cancel(z)
def fac(z):return s.factor(s.cancel(z))
def coef(p,r):return s.expand(p).coeff(x,r)
def K(t,a,b):
 if t<0:return 0
 return sum((-1)**r*s.binomial(t,r)*s.rf(b-t+1,r)/s.ff(a,r)*x**r for r in range(t+1))
RMAX=8
G=sum((-1)**r*s.rf(q+1,r)/s.factorial(r)*x**r for r in range(RMAX+1))
JH=sum((-1)**r*s.rf(q+3,r)/s.factorial(r)*x**r for r in range(RMAX+1))
GD=-q*(2*q+1)*sum((-1)**r*s.ff(q-1,r)*s.rf(q,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(RMAX+1))
JD=(q-1)*(q+2)*(q+3)/2*sum((-1)**r*s.ff(q-2,r)*s.rf(q+1,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(RMAX+1))
UD=-(2*q+1)*(q+2)**2/(2*(q+1))*sum((-1)**r*s.rf(q-1,r)/s.factorial(r)*x**r for r in range(RMAX+1))
KD=(q-2)/(2*q)*GD;JHD=q*q/(2*(q+1)*(q+2)*(q+3))*JD
HD=UD+L*KD+L*L*JHD;FHD=q*KD+2*(q+1)*L*JHD;F2HD=2*(q+1)*(q+2)*JHD
GD2=q*q*(q-1)*(2*q+1)/2*sum((-1)**r*s.ff(q-2,r)*s.rf(q-1,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(RMAX+1))
JD2=-(q-1)*(q-2)*(q+2)*(q+3)*(2*q+1)/12*sum((-1)**r*s.ff(q-3,r)*s.rf(q,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(RMAX+1))
UD2=q*(2*q-1)*(2*q+1)*(q+2)**2/(4*(q+1))*sum((-1)**r*s.ff(q-1,r)*s.rf(q-2,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(RMAX+1))
KD2=-2/q*GD2;JHD2=q*(q-2)/(2*(q+1)*(q+2)*(q+3))*JD2
HD2=UD2+L*KD2+L*L*JHD2;FHD2=q*KD2+2*(q+1)*L*JHD2;F2HD2=2*(q+1)*(q+2)*JHD2
Cco=(-G,-2*(q+1)*L*JH,-2*(q+1)*(q+2)*JH,0)
Dco=(HD,FHD,F2HD,GD)
DDco=(HD2,FHD2,F2HD2,GD2)
CDco=(2*q*(2*q+1)*L*G,2*q*q*(2*q+1)*G,0,2*q*(2*q+1)*G)

def rows(a,depth):
 return [('a0',r) for r in range(a+2-depth,a+1)]+[('a1',r) for r in range(a+1-depth,a+1)]+[('b',r) for r in range(a-depth,a+1)]+[('odd',r) for r in range(a+1-depth,a+1)]
def response(co,phi,fp,f2p,beta,mult,rr):
 H,FH,F2H,DG=co
 pol={'a0':mult*H*phi,'a1':-mult*(H*fp+FH*phi)/2,'b':mult*((H*f2p+FH*fp+F2H*phi)/4-DG*beta),'odd':mult*H*beta}
 return s.Matrix([can(coef(pol[t],r)) for t,r in rr])
@lru_cache(None)
def basepair(a,depth):
 b=q+2*depth-a
 rr=rows(a,depth)
 U=K(depth+1,a,b);V=K(depth,a,b);T=K(depth-1,a,b)
 baseco=(L*G,q*G,0,G)
 cols=[]
 for phi,fp,f2p,beta in [(U,0,0,0),(L*V,q*V,0,0),(L**2*T,2*(q+1)*L*T,2*(q+1)*(q+2)*T,0),(0,0,0,V)]:
  cols.append(response(baseco,phi,fp,f2p,beta,1,rr))
 return s.Matrix.hstack(*cols)
qmid=s.Matrix([(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1)),-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1)),(3*q+2)/(q*(q+1)*(q+2)),-q/(4*(2*q+1))])
qhigh=s.Matrix([2*(3*q+2)/(q*q*(q+1)),-2*(5*q+4)/(q*q*(q+2)),2*(2*q+1)/(q*(q+1)*(q+2)),0])

def lift_response(co,xx,a,b,mult,rr):
 U,V,T,Beta=xx
 phi=U*K(2,a,b)+V*L*K(1,a,b)+T*L*L
 fp=q*V*K(1,a,b)+2*(q+1)*T*L
 f2p=2*(q+1)*(q+2)*T
 return response(co,phi,fp,f2p,Beta*K(1,a,b),mult,rr)
@lru_cache(None)
def firstD(k,mode):
 a=2*k;b=q-a
 phi=L if mode=='m' else K(1,a,b);fp=q if mode=='m' else 0;bet=q*q/4 if mode=='m' else 0
 rr=rows(a,1)
 z=response(Dco,phi,fp,0,bet,-1/((b+2)*(b+1)),rr)
 return (-basepair(a,1).inv()*z).applyfunc(can)
@lru_cache(None)
def CC(k,mode):
 a=2*k;b=q-a
 xx=qmid if mode=='m' else qhigh
 return lift_response(Cco,xx,a+2,b,-x*x/((a+4)*(a+3)),rows(a+4,2)).applyfunc(can)
@lru_cache(None)
def CD(k,mode):
 a=2*k;b=q-a
 phi=L if mode=='m' else K(1,a,b);fp=q if mode=='m' else 0;bet=q*q/4 if mode=='m' else 0
 rr=rows(a+2,2)
 direct=response(CDco,phi,fp,0,bet,x*x/((a+2)*(a+1)*(b+2)*(b+1)),rr)
 cx=lift_response(Cco,firstD(k,mode),a,b+2,-x*x/((a+2)*(a+1)),rr)
 dx=lift_response(Dco,qmid if mode=='m' else qhigh,a+2,b,-1/((b+2)*(b+1)),rr)
 return (direct+cx+dx).applyfunc(can)
@lru_cache(None)
def DD(k,mode):
 a=2*k;b=q-a
 phi=L if mode=='m' else K(1,a,b);fp=q if mode=='m' else 0;bet=q*q/4 if mode=='m' else 0
 rr=rows(a,2)
 direct=response(DDco,phi,fp,0,bet,1/((b+4)*(b+3)*(b+2)*(b+1)),rr)
 corr=lift_response(Dco,firstD(k,mode),a,b+2,-1/((b+4)*(b+3)),rr)
 return (direct+corr).applyfunc(can)
@lru_cache(None)
def quotient(l):
 a=2*l+4; B=basepair(a,2)
 piv=[1,3,4,6];rem=[0,2,5,7]
 Q=s.zeros(4,8)
 P=B[piv,:]
 Z=(-B[rem,:]*P.inv()).applyfunc(can)
 for i,r in enumerate(rem):Q[i,r]=1
 for i in range(4):
  for j,r in enumerate(piv):Q[i,r]=Z[i,j]
 return Q
print('build first two coupled rows',flush=True)
Q0=quotient(0);Q1=quotient(1)
row0=[Q0*CC(0,'m')]
row0 += [Q0*CD(1,m) for m in ['m','h']]
row0 += [Q0*DD(2,m) for m in ['m','h']]
row0 += [s.zeros(4,1),s.zeros(4,1)]
print('row zero complete',flush=True)
row1=[s.zeros(4,1)]
row1 += [Q1*CC(1,m) for m in ['m','h']]
row1 += [Q1*CD(2,m) for m in ['m','h']]
row1 += [Q1*DD(3,m) for m in ['m','h']]
print('row one complete',flush=True)
M=s.Matrix.vstack(s.Matrix.hstack(*row0),s.Matrix.hstack(*row1)).applyfunc(can)
# Corrected bare C^2 D coefficient, with all lower source lifts retained.
HD2coef=can(coef(HD,2))
r11=s.Matrix([-q*(2*q+1)/(2*(q-1)),(2*q+1)/2,
 -(q-2)*(q+1)*(2*q+1)/(4*(q-1)),
 -HD2coef/(2*q*(q-1))-q*(q+2)/16])
x11=(-basepair(2,1).inv()*r11).applyfunc(can)
r_direct=s.Matrix([(2*q+1)/(24*(q-1)),0,
 -(q+1)*(2*q+1)/(24*(q-1)),0,0,
 (q+1)*(q+2)*(2*q+1)/(48*(q-1)),0,0])
f=(2*q+1)/(12*(q-1))
p11={'a0':0,'a1':0,'b':-f*x*x*G,'odd':f*x*x*L*G}
r11x=s.Matrix([can(coef(p11[t],r)) for t,r in rows(4,2)])
rCx=lift_response(Cco,x11,2,q,-x*x/12,rows(4,2))
xb=s.Matrix([2/(q**3*(2*q+1)),-2/(q**3*(2*q+1)),0,
 -1/(2*q*(2*q+1))])
rDx=lift_response(Dco,xb,4,q-2,-1/(q*(q-1)),rows(4,2))
r_bare=(r_direct+r11x+rCx+rDx).applyfunc(can)
lam=s.Integer(2)/q**2;mu=-(11*q+6)/(3*q**2*(2*q+1))
b0=Q0*r_bare
b1=Q1*(lam*CC(1,'m')+mu*CC(1,'h'))
bb=s.Matrix.vstack(b0,b1).applyfunc(can)

assert DM.from_Matrix(M).to_field().rank() == 7
assert DM.from_Matrix(M.row_join(bb)).to_field().rank() == 8
det=DM.from_Matrix(M.row_join(bb)).to_field().det().as_expr()
det = s.factor(det)
factor = next(f for f, multiplicity in s.factor_list(s.fraction(s.cancel(det))[0])[1]
              if s.degree(f,q) == 29)
h=s.symbols('h')
positive_shift=s.Poly(factor.subs(q,h+32),h).all_coeffs()
assert all(c>0 for c in positive_shift)
record={
 'scope':'Two universal coupled rows; q is indeterminate throughout.',
 'matrix':[[str(fac(M[i,j])) for j in range(M.cols)] for i in range(M.rows)],
 'rhs':[str(fac(v)) for v in bb],
 'augmented_determinant':str(det),
 'degree_29_factor':str(factor),
 'positive_shift_32_descending_coefficient':[str(v) for v in positive_shift],
 'rank':7,
 'augmented_rank':8,
 'uniform_range':'every real q >= 32 for the displayed scalar matrix'
}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
print('Symbolic coupled-row identity passed; rank 7, augmented rank 8.')
print('Every coefficient after shifting the degree-29 factor by q=32+h is positive.')
