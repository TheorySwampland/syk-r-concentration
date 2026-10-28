"""Actual resonant mixed third matrix, symbolic in i; run with uv and SymPy."""
import sympy as S
from functools import lru_cache
import json
from pathlib import Path
i=S.symbols('i');q=3*i;A=i;B=2*i;x=S.symbols('x')
def can(v):return S.factor(S.cancel(v))
def ff(y,n):return S.Mul(*(y-k for k in range(n)))
def rf(y,n):return S.Mul(*(y+k for k in range(n))) if n>=0 else S.Integer(1)/S.Mul(*(y-k for k in range(1,-n+1)))
@lru_cache(None)
def gg(off):
 n=off+2
 if n>=0:return can(S.Integer(-1)**n*rf(q+A-1,n)/rf(A-1,n))
 m=-n;return can(S.Integer(-1)**m*ff(A-2,m)/rf(q+A-m-1,m))
@lru_cache(None)
def pc(t,l,off):
 if l<t:return S.Integer(0)
 r=A+off
 c=S.Integer(-1 if (t-l)%2 else 1)*ff(q+t,l)/(S.factorial(l)*S.factorial(l-t))
 c*=rf(2*q-t-l+2,t+l)*rf(q+2,-2*t)
 aa=l-t;bb=t+l
 return can(c*ff(q-r,aa)/ff(q,aa)*ff(q,bb)/ff(q+r,bb)*gg(off))
@lru_cache(None)
def ds(t,part,off):
 aa=pc(t,2,off)
 return aa if part=='a' else can((aa+(q+t-1)*pc(t,1,off)/2)/(q-1))
@lru_cache(None)
def cd(t,off):
 r=A+off
 if t==1:return S.Integer(0)
 if t==0:return can(2*q*(2*q+1)*gg(off))
 c=-(q-2)*(q+2)*(q+3)*(2*q+1)/q
 return can(c*(q-r-2)/(q-2)*(q+r+1)/(q+1)*gg(off))
@lru_cache(None)
def cds(t,part,off):
 r=A+off
 if t==1:
  c=2*(q-1)*(4*q*q-1);aa=c*q*(q-1)/((q+r)*(q+r-1))*gg(off)
 elif t==0:
  c=-q*(q-2)*(4*q*q-1);aa=c*(q-r-2)/(q-2)*q/(q+r)*gg(off)
 else:
  c=(q-2)*(q-3)*(q+2)*(q+3)*(2*q+1)/2
  aa=c*(q-r-2)*(q-r-3)/((q-2)*(q-3))*gg(off)
 aa=can(aa)
 return aa if part=='a' else can((aa+(q+t-2)*cd(t,off)/2)/(q-1))
sig=-4*(q+1)/(q+2)**2
@lru_cache(None)
def kcoef(kind,off):
 if kind=='D1':return can((q-2)*pc(0,1,off)/(2*q))
 if kind in ('D2a','D2b'):
  p=kind[-1];v=-2*ds(0,p,off)/q
  if p=='b':v+=(q+2)*pc(0,1,off)/(2*q)
  return can(v)
 if kind in ('CD2a','CD2b'):
  p=kind[-1];v=(q-2)*cds(0,p,off)/(2*q)
  if p=='b':v+=(q+2)*cd(0,off)/(2*q)
  return can(v)
 raise ValueError(kind)
@lru_cache(None)
def jcoef(kind,off):
 if kind=='D1':return can(q*q*pc(-1,1,off)/(2*(q+1)*(q+2)*(q+3)))
 if kind in ('D2a','D2b'):
  p=kind[-1];v=q*(q-2)*ds(-1,p,off)/(2*(q+1)*(q+2)*(q+3))
  if p=='b':v+=q*pc(-1,1,off)/((q+1)*(q+2)*(q+3))
  return can(v)
 if kind in ('CD2a','CD2b'):
  p=kind[-1];v=cds(-1,p,off)
  if p=='b':v-=cd(-1,off)
  return can(q*q*v/(2*(q+1)*(q+2)*(q+3)))
 raise ValueError(kind)
@lru_cache(None)
def mult(kind,row,off):
 if kind=='base':
  return can(gg(off)+gg(off-1)) if row=='h' else q*gg(off) if row=='f' else 0 if row=='f2' else gg(off)
 if kind=='C1':
  def jh(r):return can(gg(r)*(q+A+r+1)*(q+A+r+2)/((q+1)*(q+2)))
  return -gg(off) if row=='h' else can(-2*(q+1)*(jh(off)+jh(off-1))) if row=='f' else can(-2*(q+1)*(q+2)*jh(off)) if row=='f2' else 0
 if kind=='CD1':
  return can(cd(0,off)+cd(0,off-1)) if row=='h' else q*cd(0,off) if row=='f' else 0 if row=='f2' else cd(0,off)
 if kind in ('D2eff','CD2eff'):
  pre='D2' if kind=='D2eff' else 'CD2'
  return can((2*mult(pre+'a',row,off)/B-mult(pre+'b',row,off))/((B+1)*(B+2)))
 if row=='g':return pc(0,1,off) if kind=='D1' else ds(0,kind[-1],off) if kind.startswith('D2') else cds(0,kind[-1],off)
 if row=='f2':return can(2*(q+1)*(q+2)*jcoef(kind,off))
 if row=='f':return can(q*kcoef(kind,off)+2*(q+1)*(jcoef(kind,off)+jcoef(kind,off-1)))
 uu=pc(1,1,off) if kind=='D1' else ds(1,kind[-1],off) if kind.startswith('D2') else cds(1,kind[-1],off)
 return can(uu/sig+kcoef(kind,off)+kcoef(kind,off-1)+jcoef(kind,off)+2*jcoef(kind,off-1)+jcoef(kind,off-2))
def K(t,a,b):return [can(S.Integer(-1)**r*S.binomial(t,r)*rf(b-t+1,r)/ff(a,r)) for r in range(t+1)]
def Lmul(p,k=1):
 out=[S.Integer(0)]*(len(p)+k)
 for r,c in enumerate(p):
  for h in range(k+1):out[r+h]+=c*S.binomial(k,h)
 return list(map(can,out))
def add(*ps):
 n=max(len(p) for p in ps);return [can(sum(p[r] if r<len(p) else 0 for p in ps)) for r in range(n)]
def scale(c,p):return [can(c*t) for t in p]
def source_columns(a,b):
 ku=K(2,a,b);kv=K(1,a,b);kt=[S.Integer(1)];z=[S.Integer(0)]
 return [(ku,z,z,z),(Lmul(kv),scale(q,kv),z,z),(Lmul(kt,2),scale(2*(q+1),Lmul(kt)),scale(2*(q+1)*(q+2),kt),z),(z,z,z,kv)]
def combine(cols,c):return tuple(add(*(scale(c[k],cols[k][j]) for k in range(len(cols)))) for j in range(4))
def conv(kind,row,p,off):return can(sum(c*mult(kind,row,off-r) for r,c in enumerate(p)))
rC=[('a1',2),('b',1),('b',2),('odd',2)]
rD=[('a1',0),('b',-1),('b',0),('odd',0)]
rT=[('a0',2),('a1',1),('a1',2),('b',0),('b',1),('b',2),('odd',1),('odd',2)]
def act(kind,src,shift,factor,rows):
 ph,fp,f2p,be=src;v=[]
 for row,off in rows:
  off-=shift
  if row=='a0':z=conv(kind,'h',ph,off)
  elif row=='a1':z=-(conv(kind,'h',fp,off)+conv(kind,'f',ph,off))/2
  elif row=='b':z=(conv(kind,'h',f2p,off)+conv(kind,'f',fp,off)+conv(kind,'f2',ph,off))/4-conv(kind,'g',be,off)
  else:z=conv(kind,'h',be,off)
  v.append(can(factor*z))
 return S.Matrix(v)
z=[S.Integer(0)];one=[S.Integer(1)]
X0=[(Lmul(one),[q],z,[q*q/4]),(K(1,A,B),z,z,z)]
CC=source_columns(A+2,B);DD=source_columns(A,B+2)
BC=S.Matrix.hstack(*(act('base',src,0,1,rC) for src in CC));BD=S.Matrix.hstack(*(act('base',src,0,1,rD) for src in DD))
IC=BC.inv();ID=BD.inv();fc=-S.Integer(1)/((A+1)*(A+2));fd=2/(B*(B+1)*(B+2))
XC=(-IC*S.Matrix.hstack(*(act('C1',src,2,fc,rC) for src in X0))).applyfunc(can)
betas=[];XD=[]
for src in X0:
 beta=can(act('D1',src,0,1,[('b',0)])[0]/gg(0));betas.append(beta);XD.append((z,z,z,[beta]))
XCD=[];XD2=[];R=[]
for col in range(2):
 xc=combine(CC,XC[:,col])
 rcd=act('CD1',X0[col],2,fc,rC)+act('C1',XD[col],2,fc,rC)+act('D1',xc,0,1,rC)
 xcd=(-IC*rcd).applyfunc(can);XCD.append(xcd)
 rd2=act('D2eff',X0[col],0,1,rD)+act('D1',XD[col],0,fd,rD)
 xd2=(-ID*rd2).applyfunc(can);XD2.append(xd2)
 r=(act('CD2eff',X0[col],2,fc,rT)+act('CD1',XD[col],2,fc*fd,rT)+act('D2eff',xc,0,1,rT)+act('D1',combine(CC,xcd),0,fd,rT)+act('C1',combine(DD,xd2),2,fc,rT)).applyfunc(can)
 R.append(r)
raw=S.Matrix.hstack(*R)
path=Path(__file__).resolve().parents[1]/'work'/'resonant-collision-quotient.json'
dat=json.loads(path.read_text())
def mat(rows):return S.Matrix([[S.sympify(t,locals={'i':i}) for t in row] for row in rows])
QQ=mat(dat['composite_quotient']);F=(QQ*raw).applyfunc(can)

determinant=can(F.det())
T=135*i**5+468*i**4+312*i**3+28*i*i-17*i-2
prefactor=243*i**3*(3*i-1)*(12*i*i-3*i-1)*(12*i*i+2*i-1)*T/(128*(i-1)**2*(i+1)**4*(i+2)**2*(2*i+1)**2*(3*i+1)**2*(4*i-1)**2*(6*i+1))
P=S.cancel(determinant/prefactor)
assert S.fraction(P)[1]==1 and S.Poly(P,i).degree()==20
h=S.symbols('h',nonnegative=True)
shift=S.Poly(P.subs(i,h+3),h)
assert all(t>0 for t in shift.all_coeffs())
assert all(t>0 for t in S.Poly(T.subs(i,h+3),h).all_coeffs())
expected=S.Matrix([(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1)),-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1)),(3*q+2)/(q*(q+1)*(q+2)),-q/(4*(2*q+1))])
assert (XC[:,0]-expected).applyfunc(can)==S.zeros(4,1)
def data(M):return [[str(can(M[r,c])) for c in range(M.cols)] for r in range(M.rows)]
result={
 'parameter':'i is symbolic; q=3i, A=i, B=2i; application i>=3',
 'input':'../work/resonant-collision-quotient.json',
 'normalization':'all raw rows divided by G_(i-2)',
 'raw_row':['a0_(i+2)','a1_(i+1)','a1_(i+2)','b_i','b_(i+1)','b_(i+2)','odd_(i+1)','odd_(i+2)'],
 'source_column':['middle','one-step highest'],
 'C_old_matrix':data(BC),'D_old_matrix':data(BD),
 'first_C_source':data(XC),'first_D_odd_scalar':[str(t) for t in betas],
 'mixed_CD_source':data(S.Matrix.hstack(*XCD)),
 'second_D_source':data(S.Matrix.hstack(*XD2)),
 'raw_third':data(raw),'composite_quotient':data(QQ),'third_matrix':data(F),
 'determinant':str(determinant),'determinant_prefactor':str(prefactor),
 'positive_polynomial':str(S.Poly(P,i).as_expr()),
 'shift':'i=h+3','ascending_positive_coefficient':[int(shift.nth(k)) for k in range(21)],
 'check':{'universal_first_C_lift':True,'determinant_factorization':True,'positive_shift_coefficient':True}
}
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'output':str(out),'check':result['check']}))
