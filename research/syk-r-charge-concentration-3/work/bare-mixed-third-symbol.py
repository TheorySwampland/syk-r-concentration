"""General symbolic string calculation for bare C^2 D.

Run with uv run --with sympy python <this-file>.
The variable q remains indeterminate throughout. No finite exterior matrix or
finite (q,N) rank certificate is constructed. This verifies the rational scalar
identities in bare-mixed-third.md, not the full RC proposition.
"""
import sympy as s
q,x=s.symbols('q x')
def can(z):return s.factor(s.cancel(z))
def coeff(P,r):return s.expand(P).coeff(x,r)
def K(t,A,B):return sum((-1)**r*s.binomial(t,r)*s.rf(B-t+1,r)/s.ff(A,r)*x**r for r in range(t+1))
def gg():return sum((-1)**r*s.rf(q+1,r)/s.factorial(r)*x**r for r in range(6))
def jhat():return sum((-1)**r*s.rf(q+3,r)/s.factorial(r)*x**r for r in range(6))
G=gg();JH=jhat();L=1+x
GD0=-q*(2*q+1)
GD=GD0*sum((-1)**r*s.ff(q-1,r)*s.rf(q,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(5))
JD0=(q-1)*(q+2)*(q+3)/2
JD=JD0*sum((-1)**r*s.ff(q-2,r)*s.rf(q+1,r)/(s.factorial(r)*s.ff(q,r))*x**r for r in range(5))
UD0=-(2*q+1)*(q+2)**2/(2*(q+1))
UD=UD0*sum((-1)**r*s.rf(q-1,r)/s.factorial(r)*x**r for r in range(5))
KD=(q-2)/(2*q)*GD;JHD=q*q/(2*(q+1)*(q+2)*(q+3))*JD
HD=UD+L*KD+L*L*JHD;FHD=q*KD+2*(q+1)*L*JHD;F2HD=2*(q+1)*(q+2)*JHD
# fixed old block for capacities A=2k, B=q, total primitive index q-k
rows2=[('a0',4),('a1',3),('a1',4),('b',2),('b',3),('b',4),('odd',3),('odd',4)]
def base(k):
 A=2*k;B=q;U=K(k+1,A,B);V=K(k,A,B);T=K(k-1,A,B)
 rows=[('a0',r) for r in range(k+2,2*k+1)]+[('a1',r) for r in range(k+1,2*k+1)]+[('b',r) for r in range(k,2*k+1)]+[('odd',r) for r in range(k+1,2*k+1)]
 pol=[{'a0':L*G*U,'a1':-q*G*U/2,'b':0,'odd':0},{'a0':L**2*G*V,'a1':-q*L*G*V,'b':q*q*G*V/4,'odd':0},{'a0':L**3*G*T,'a1':-(3*q+2)*L**2*G*T/2,'b':(q+1)**2*L*G*T,'odd':0},{'a0':0,'a1':0,'b':-G*V,'odd':L*G*V}]
 return s.Matrix([[can(coeff(P[row],r)) for P in pol] for row,r in rows])
def poly_response(H,FH,F2H,DG,U,V,T,Beta,A,B,fac):
 phi=U*K(2,A,B)+V*L*K(1,A,B)+T*L*L
 fp=q*V*K(1,A,B)+2*(q+1)*T*L
 f2p=2*(q+1)*(q+2)*T
 bet=Beta*K(1,A,B)
 P={'a0':fac*H*phi,'a1':-fac*(H*fp+FH*phi)/2,'b':fac*((H*f2p+FH*fp+F2H*phi)/4-DG*bet),'odd':fac*H*bet}
 return s.Matrix([can(coeff(P[row],r)) for row,r in rows2])
def initial_response(H,FH,F2H,DG,phi,fp,beta,fac,rows):
 P={'a0':fac*H*phi,'a1':-fac*(H*fp+FH*phi)/2,'b':fac*((FH*fp+F2H*phi)/4-DG*beta),'odd':fac*H*beta}
 return s.Matrix([can(coeff(P[row],rr)) for row,rr in rows])
def basepair(a,b):
 U=K(2,a,b);V=K(1,a,b)
 rows=[('a1',a),('b',a-1),('b',a),('odd',a)]
 pol=[{'a1':-q*G*U/2,'b':0,'odd':0},{'a1':-q*L*G*V,'b':q*q*G*V/4,'odd':0},{'a1':-(3*q+2)*L**2*G/2,'b':(q+1)**2*L*G,'odd':0},{'a1':0,'b':-G*V,'odd':L*G*V}]
 return s.Matrix([[can(coeff(P[row],rr)) for P in pol] for row,rr in rows]),rows
# Mixed order (1,1) on initial bare source, including both first odd corrections.
HD2=can(coeff(HD,2))
r11=s.Matrix([-q*(2*q+1)/(2*(q-1)),(2*q+1)/2,-(q-2)*(q+1)*(2*q+1)/(4*(q-1)),-HD2/(2*q*(q-1))-q*(q+2)/16])
x11=(-base(1).inv()*r11).applyfunc(can)
# A21 on bare: direct highest C²D coefficient.
r21_direct=s.Matrix([(2*q+1)/(24*(q-1)),0,-(q+1)*(2*q+1)/(24*(q-1)),0,0,(q+1)*(q+2)*(2*q+1)/(48*(q-1)),0,0])
# A11 on first C odd correction.
f=(2*q+1)/(12*(q-1))
P={'a0':0,'a1':0,'b':-f*x*x*G,'odd':f*x*x*L*G}
r11xC=s.Matrix([can(coeff(P[row],r)) for row,r in rows2])
# A10 on mixed second correction; H_C=-Z_C G, with lowering -X²/12.
rCx11=poly_response(-G,-2*(q+1)*L*JH,-2*(q+1)*(q+2)*JH,0,*list(x11),2,q,-x*x/12)
# A01 on pure-C second correction.
ub=2/(q**3*(2*q+1));vb=-ub;bb=-1/(2*q*(2*q+1))
rDxCC=poly_response(HD,FHD,F2HD,GD,ub,vb,0,bb,4,q-2,-1/(q*(q-1)))
r=(r21_direct+r11xC+rCx11+rDxCC).applyfunc(can)
# Middle C² column at capacity zero.
um=(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1));vm=-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1));tm=(3*q+2)/(q*(q+1)*(q+2));bm=-q/(4*(2*q+1))
rm=poly_response(-G,-2*(q+1)*L*JH,-2*(q+1)*(q+2)*JH,0,um,vm,tm,bm,2,q,-x*x/12)
B=base(2)
# Lower CD symbols from source capacities 2,q−2.
qmid=[um,vm,tm,bm]
qhigh=[2*(3*q+2)/(q*q*(q+1)),-2*(5*q+4)/(q*q*(q+2)),2*(2*q+1)/(q*(q+1)*(q+2)),0]
CDr=[]
for mode,co in [('m',qmid),('h',qhigh)]:
 phi=L if mode=='m' else K(1,2,q-2)
 fp=q if mode=='m' else 0
 bet=q*q/4 if mode=='m' else 0
 Bp,rp=basepair(2,q)
 rr=initial_response(HD,FHD,F2HD,GD,phi,fp,bet,-1/(q*(q-1)),rp)
 xd=(-Bp.inv()*rr).applyfunc(can)
 direct=initial_response(2*q*(2*q+1)*L*G,2*q*q*(2*q+1)*G,0,2*q*(2*q+1)*G,phi,fp,bet,x*x/(12*q*(q-1)),rows2)
 cx=poly_response(-G,-2*(q+1)*L*JH,-2*(q+1)*(q+2)*JH,0,*list(xd),2,q,-x*x/12)
 dx=poly_response(HD,FHD,F2HD,GD,*co,4,q-2,-1/(q*(q-1)))
 Rcd=(direct+cx+dx).applyfunc(can)
 CDr.append(Rcd)
GD20=q*q*(q-1)*(2*q+1)/2
GD2=GD20*sum((-1)**rr*s.ff(q-2,rr)*s.rf(q-1,rr)/(s.factorial(rr)*s.ff(q,rr))*x**rr for rr in range(5))
JD20=-(q-1)*(q-2)*(q+2)*(q+3)*(2*q+1)/12
JD2=JD20*sum((-1)**rr*s.ff(q-3,rr)*s.rf(q,rr)/(s.factorial(rr)*s.ff(q,rr))*x**rr for rr in range(5))
UD20=q*(2*q-1)*(2*q+1)*(q+2)**2/(4*(q+1))
UD2=UD20*sum((-1)**rr*s.ff(q-1,rr)*s.rf(q-2,rr)/(s.factorial(rr)*s.ff(q,rr))*x**rr for rr in range(5))
KD2=-2/q*GD2;JHD2=q*(q-2)/(2*(q+1)*(q+2)*(q+3))*JD2
HD2=UD2+L*KD2+L*L*JHD2;FHD2=q*KD2+2*(q+1)*L*JHD2;F2HD2=2*(q+1)*(q+2)*JHD2
D2r=[]
for mode in ['m','h']:
 phi=L if mode=='m' else K(1,4,q-4)
 fp=q if mode=='m' else 0
 bet=q*q/4 if mode=='m' else 0
 Bp,rp=basepair(4,q-2)
 rr=initial_response(HD,FHD,F2HD,GD,phi,fp,bet,-1/((q-2)*(q-3)),rp)
 xd=(-Bp.inv()*rr).applyfunc(can)
 direct=initial_response(HD2,FHD2,F2HD2,GD2,phi,fp,bet,1/(q*(q-1)*(q-2)*(q-3)),rows2)
 corr=poly_response(HD,FHD,F2HD,GD,*list(xd),4,q-2,-1/(q*(q-1)))
 D2r.append((direct+corr).applyfunc(can))

from sympy.polys.matrices import DomainMatrix
A7 = B.row_join(rm).row_join(CDr[0]).row_join(CDr[1])
assert DomainMatrix.from_Matrix(A7).to_field().rank() == 7
assert DomainMatrix.from_Matrix(A7.row_join(r)).to_field().rank() == 8
A8 = A7.row_join(D2r[1])
det = s.factor(DomainMatrix.from_Matrix(A8).to_field().det().as_expr())
P = (36128*q**13 - 67036*q**12 - 1108990*q**11 - 2259799*q**10
     - 595869*q**9 + 1429343*q**8 - 556105*q**7 - 1873156*q**6
     + 740384*q**5 + 2197412*q**4 + 977128*q**3 + 4976*q**2
     - 73248*q - 10368)
expected = (q**8*(q-4)*(q+1)**5*(q+2)**3*(2*q+1)**3*P
            / (56358560858112*(q-3)*(q-2)*(q-1)**2))
assert s.cancel(det - expected) == 0
h = s.symbols("h")
shifted = s.Poly(P.subs(q, h+8), h)
assert all(c > 0 for c in shifted.all_coeffs())
print("symbolic q identities passed")
print("old plus C2, CD middle, CD highest: rank 7")
print("adding corrected bare C2D: rank 8")
print("adding lower highest D2 instead: rank 8 for every q >= 8")
print("P(8+h), descending coefficient:", shifted.all_coeffs())
