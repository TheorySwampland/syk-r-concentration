"""Actual repaired mixed third coefficient, symbolic in q; uv run --with sympy."""
import sympy as S
import json
from pathlib import Path
q,x=S.symbols('q x')
def can(v):return S.factor(S.cancel(v))
def poly(a):return sum(v*x**i for i,v in enumerate(a))
def co(v,r):return S.expand(v).coeff(x,r)
L=1+x
g=sum((-1)**r*S.rf(q+1,r)/S.factorial(r)*x**r for r in range(3))
j=sum((-1)**r*S.rf(q+3,r)/S.factorial(r)*x**r for r in range(3))
def E(t,e):
 k=q+t;out=[e]
 for r in range(2):out.append(can(-(k-1-r)*(2*q-k+r)*out[-1]/((r+1)*(q-r))))
 return poly(out)
def AB(t,a):
 k=q+t;aa=[a];bb=[can(2*a/(3*q-k))]
 for r in range(2):
  bb.append(can((2*aa[-1]-(k-1-r)*(2*q-k+r)*bb[-1])/((r+1)*(q-r))))
  aa.append(can(-(k-2-r)*(2*q-k-1+r)*aa[-1]/((r+1)*(q-r))))
 return poly(aa),poly(bb)
Eu=E(1,2*(2*q+1));Eg=E(0,-q*(2*q+1));Ej=E(-1,(q-1)*(q+2)*(q+3)/2)
Au,Bu=AB(1,-q*(4*q*q-1));Ag,Bg=AB(0,q*q*(q-1)*(2*q+1)/2);Aj,Bj=AB(-1,-(q-1)*(q-2)*(q+2)*(q+3)*(2*q+1)/12)
sig=-4*(q+1)/(q+2)**2
K1=(q-2)*Eg/(2*q);J1=q*q*Ej/(2*(q+1)*(q+2)*(q+3))
D1=(Eu/sig+L*K1+L*L*J1,q*K1+2*(q+1)*L*J1,2*(q+1)*(q+2)*J1,Eg)
Ka=-2*Ag/q;Kb=-2*Bg/q+(q+2)*Eg/(2*q)
Ja=q*(q-2)*Aj/(2*(q+1)*(q+2)*(q+3));Jb=q*(q-2)*Bj/(2*(q+1)*(q+2)*(q+3))+q*Ej/((q+1)*(q+2)*(q+3))
D2a=(Au/sig+L*Ka+L*L*Ja,q*Ka+2*(q+1)*L*Ja,2*(q+1)*(q+2)*Ja,Ag)
D2b=(Bu/sig+L*Kb+L*L*Jb,q*Kb+2*(q+1)*L*Jb,2*(q+1)*(q+2)*Jb,Bg)
C1=(-g,-2*(q+1)*L*j,-2*(q+1)*(q+2)*j,0)
gcd=2*q*(2*q+1)*g
CD1=(L*gcd,q*gcd,0,gcd)
auc=2*(q-1)*(4*q*q-1);buc=2*(4*q*q-1)
agc=-q*(q-2)*(4*q*q-1);bgc=-2*q*(q-2)*(2*q+1)
ajc=(q-2)*(q-3)*(q+2)*(q+3)*(2*q+1)/2;bjc=ajc/q
jgcd=-(q-2)*(q+2)*(q+3)*(2*q+1)/q
ggcd=2*q*(2*q+1)
kac=(q-2)*agc/(2*q);kbc=(q-2)*bgc/(2*q)+(q+2)*ggcd/(2*q)
jac=q*q*ajc/(2*(q+1)*(q+2)*(q+3));jbc=q*q*(bjc-jgcd)/(2*(q+1)*(q+2)*(q+3))
# Only C-degree zero survives after the C-top lowering.
CD2a=(auc/sig+kac+jac,q*kac+2*(q+1)*jac,2*(q+1)*(q+2)*jac,agc)
CD2b=(buc/sig+kbc+jbc,q*kbc+2*(q+1)*jbc,2*(q+1)*(q+2)*jbc,bgc)
def src(c):
 U,V,T,B=c
 K1=1-q*x/2;K2=1-(q-1)*x+q*(q-1)*x*x/2
 return (U*K2+V*L*K1+T*L*L,q*V*K1+2*(q+1)*T*L,2*(q+1)*(q+2)*T,B*K1)
mid=(L,q,0,q*q/4);bare=(1,0,0,0);lowest=(L*L,2*(q+1)*L,2*(q+1)*(q+2),0)
def odd(b):return (0,0,0,b)
rB=[('a1',2),('b',1),('b',2),('odd',2)]
rT=[('a0',2),('a1',1),('a1',2),('b',0),('b',1),('b',2),('odd',1),('odd',2)]
def act(F,Sr,factor,rows):
 h,fh,f2h,gg=F;ph,fp,f2p,be=Sr
 pol={'a0':h*ph,'a1':-(h*fp+fh*ph)/2,'b':(h*f2p+fh*fp+f2h*ph)/4-gg*be,'odd':h*be}
 return S.Matrix([can(co(factor*pol[r],i)) for r,i in rows])
B1=S.Matrix.hstack(*[act((L*g,q*g,0,g),src([int(i==j) for i in range(4)]),1,rB) for j in range(4)])
inv=B1.inv()
X1=S.Matrix([(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1)),-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1)),(3*q+2)/(q*(q+1)*(q+2)),-q/(4*(2*q+1))])
bd=q**3*(4*q+5)/8
r11=act(CD1,mid,-x*x/2,rB)+act(C1,odd(bd),-x*x/2,rB)+act(D1,src(X1),1,rB)
X11=(-inv*r11).applyfunc(can)
den=(q+1)*(q+2);denbare=q*(q-1)*den
D2eff=tuple(can((2*a/q-b)/den) for a,b in zip(D2a,D2b))
CD2eff=tuple(can((2*a/q-b)/den) for a,b in zip(CD2a,CD2b))
r12m=(act(CD2eff,mid,-x*x/2,rT)+act(CD1,odd(bd),-x*x/(q*den),rT)+act(D2eff,src(X1),1,rT)+act(D1,src(X11),2/(q*den),rT)).applyfunc(can)
bdb=-q*(q+2)/8
r11b=act(CD1,bare,x*x/(2*q*(q-1)),rB)+act(C1,odd(bdb),-x*x/2,rB)+act(D1,odd(S.Rational(1,2)),-1/(q*(q-1)),rB)
X11b=(-inv*r11b).applyfunc(can)
r12b=(act(CD2a,bare,-x*x/(2*denbare),rT)+act(CD1,odd(bdb),x*x/(2*den),rT)+act(D2a,odd(S.Rational(1,2)),1/denbare,rT)+act(D1,src(X11b),-1/den,rT)).applyfunc(can)
Tnu=(act(CD1,mid,x*x/(2*den),rT)+act(D1,src(X1),-1/den,rT)).applyfunc(can)
Told=act(C1,lowest,-x*x/2,rT)
# Complete top-D-second repair.
h1=-(7*q*q+10*q+4)/4;fh1=q*(-q*q+2*q+2)/2
v1=S.Matrix([(q*h1+fh1)/(2*den),-q**3*(4*q+5)/(8*den),-h1*q*q/(4*den)])
v2=S.Matrix([(2*q+1)*(q*q+8*q+4)/(24*den),(2*q+1)*(5*q*q+4*q-4)/(48*(q+1)),-q*(7*q*q+10*q+4)/(32*(q+1))])
old=S.Matrix([-(3*q+2)/2,(q+1)**2,0])
r02=S.Matrix([-(9*q**4+19*q**3+40*q*q+32*q+8)/(24*den),(40*q**5+87*q**4+44*q**3-2*q*q+12*q+8)/(24*den),-q*q*(73*q**3+202*q*q+182*q+56)/(48*den)])
repair=(-S.Matrix.hstack(v1,v2,old).inv()*r02).applyfunc(can)
R=(r12m+repair[0]*Tnu+repair[1]*r12b+repair[2]*Told).applyfunc(can)

base=Path(__file__).resolve().parent
published=json.loads((base/'mixed_second_quotient.json').read_text())
previous=json.loads((base/'mixed_third_repair.json').read_text())
def matrix(data):return S.Matrix([[S.sympify(t,locals={'q':q}) for t in row] for row in data])
Q=matrix(published['old_quotient']);QQ=matrix(published['second_quotient'])
assert (Tnu-matrix(previous['mixed_CD_transfer']['raw'])).applyfunc(can)==S.zeros(8,1)
assert (r02-matrix(previous['top_second_repair']['raw_middle'])).applyfunc(can)==S.zeros(3,1)
F=(QQ*Q*R).applyfunc(can)
D0=24*q*q*(q+1)**2*(q+2)**2*(7*q*q+10*q+4)*(13*q*q+28*q+12)*(59*q**4+341*q**3+288*q*q-152*q-104)*(26*q**5+296*q**4+859*q**3+973*q*q+450*q+72)
P=S.cancel(D0*(F[0]+4*F[2]/(q+1)))
assert S.fraction(P)[1]==1
h=S.symbols('h',nonnegative=True)
shift=S.Poly(P.subs(q,h+4),h)
assert shift.degree()==21 and all(a>0 for a in shift.all_coeffs())
def data(M):return [[str(can(M[i,j])) for j in range(M.cols)] for i in range(M.rows)]
result={
 'parameter':'q is symbolic; application q=2s>=4',
 'input':['mixed_second_quotient.json','mixed_third_repair.json'],
 'row':rT,
 'middle_CD_source':data(X11),
 'bare_CD_source':data(X11b),
 'raw_middle_CD2':data(r12m),
 'raw_bare_CD2':data(r12b),
 'order_D_middle_CD_transfer':data(Tnu),
 'old_lowest_C_transfer':data(Told),
 'top_repair':{'order_D_middle':str(repair[0]),'leading_bare':str(repair[1]),'old_lowest':str(repair[2])},
 'repaired_raw':data(R),
 'old_quotient':data(Q*R),
 'final_quotient':data(F),
 'positive_functional':{'denominator':str(S.factor(D0)),'polynomial':str(S.Poly(P,q).as_expr()),'shift':'q=h+4','ascending_positive_coefficient':[int(shift.nth(i)) for i in range(22)]},
 'check':{'shared_CD_transfer':True,'shared_top_repair':True,'positive_shift_coefficient':True}
}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'output':str(out),'check':result['check']}))
