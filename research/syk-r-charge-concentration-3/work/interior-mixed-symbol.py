"""Exact interior mixed second symbol over Q(q,a).

Run: uv run --with sympy python <this-file>
The calculation uses universal string coefficients, not finite (q,N) examples
or physical exterior matrices. It retains both actual first-source corrections.
"""
import sympy as s
import json
from pathlib import Path
from functools import lru_cache
q,a=s.symbols('q a'); b=q+4-a; R=a-4
DM=s.polys.matrices.DomainMatrix

def can(z):return s.cancel(z)
def factor(z):return s.factor(s.cancel(z))
def ff(z,k):return s.Mul(*(z-i for i in range(k)))
def rf(z,k):
 return s.Mul(*(z+i for i in range(k))) if k>=0 else s.Integer(1)/s.Mul(*(z-i for i in range(1,-k+1)))
@lru_cache(None)
def g(k,off):
 r=R+off
 if off>=0:z=s.Integer(-1)**off*rf(q+R+1,off)/rf(R+1,off)
 else:
  m=-off;z=s.Integer(-1)**m*ff(R,m)/rf(q+R-m+1,m)
 return can(z*rf(q+r+1,k)/rf(q+1,k))
@lru_cache(None)
def p(t,l,off):
 if l<t:return s.Integer(0)
 r=R+off
 c=s.Integer(-1 if (t-l)%2 else 1)*ff(q+t,l)/(s.factorial(l)*s.factorial(l-t))*rf(2*q-t-l+2,t+l)*rf(q+2,-2*t)
 aa=l-t;bb=t+l
 z=c*g(0,off)*ff(q-r,aa)/ff(q,aa)
 z*=ff(q,bb)/ff(q+r,bb) if bb>=0 else (q+r+1)/(q+1)
 return can(z)
@lru_cache(None)
def coef(kind,name,off):
 if kind=='base':
  return {'G':lambda:g(0,off),'H':lambda:g(0,off)+g(0,off-1),'F':lambda:q*g(0,off),'F2':lambda:s.Integer(0)}[name]()
 if kind=='C':
  return {'G':lambda:s.Integer(0),'H':lambda:-g(0,off),'F':lambda:-2*(q+1)*g(1,off),'F2':lambda:-2*(q+1)*(q+2)*g(2,off)}[name]()
 if kind=='CD':
  c=2*q*(2*q+1)
  return {'G':lambda:c*g(0,off),'H':lambda:c*(g(0,off)+g(0,off-1)),'F':lambda:q*c*g(0,off),'F2':lambda:s.Integer(0)}[name]()
 l=1 if kind=='D' else 2
 k=1-s.Rational(l,2)*(q+2)/q
 kap=-q*((l-1)**2-((l+1)*q*q+4*(q+1-l))/(q+2)**2)/(4*(q+1)*(q+3))
 sig=-4*(q+1)/(q+2)**2
 if name=='G':z=p(0,l,off)
 elif name=='H':z=p(1,l,off)/sig+k*(p(0,l,off)+p(0,l,off-1))+kap*(p(-1,l,off)+2*p(-1,l,off-1)+p(-1,l,off-2))
 elif name=='F':z=q*k*p(0,l,off)+2*(q+1)*kap*(p(-1,l,off)+p(-1,l,off-1))
 else:z=2*(q+1)*(q+2)*kap*p(-1,l,off)
 return can(z)
def K(t,u,v):
 if t<0:return []
 return [can(s.Integer(-1)**r*s.binomial(t,r)*rf(v-t+1,r)/ff(u,r)) for r in range(t+1)]
def mulL(P,n=1):
 z=[s.Integer(0)]*(len(P)+n)
 for i,c in enumerate(P):
  for j in range(n+1):z[i+j]+=c*s.binomial(n,j)
 return list(map(can,z))
def scale(P,c):return [c*v for v in P]
def add(*Ps):
 n=max([len(P) for P in Ps],default=0);z=[s.Integer(0)]*n
 for P in Ps:
  for i,v in enumerate(P):z[i]+=v
 return list(map(can,z))
def conv(kind,name,P,off):return can(sum(v*coef(kind,name,off-i) for i,v in enumerate(P)))
row=[('H',4),('F',3),('F',4),('B',2),('B',3),('B',4),('O',3),('O',4)]
def response(kind,phi,fp,f2p,beta,mult,shift,rows=row):
 out=[]
 for typ,off in rows:
  off-=shift
  if typ=='H':z=conv(kind,'H',phi,off)
  elif typ=='F':z=-(conv(kind,'H',fp,off)+conv(kind,'F',phi,off))/2
  elif typ=='B':z=(conv(kind,'H',f2p,off)+conv(kind,'F',fp,off)+conv(kind,'F2',phi,off))/4-conv(kind,'G',beta,off)
  else:z=conv(kind,'H',beta,off)
  out.append(can(mult*z))
 return s.Matrix(out)
def lift_response(kind,xx,u,v,mult,shift):
 U,V,T,Beta=xx
 phi=add(scale(K(2,u,v),U),scale(mulL(K(1,u,v)),V),scale([1,2,1],T))
 fp=add(scale(K(1,u,v),q*V),scale([1,1],2*(q+1)*T))
 f2=[2*(q+1)*(q+2)*T]
 return response(kind,phi,fp,f2,scale(K(1,u,v),Beta),mult,shift)
mid=s.Matrix([(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1)),-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1)),(3*q+2)/(q*(q+1)*(q+2)),-q/(4*(2*q+1))])
high=s.Matrix([2*(3*q+2)/(q*q*(q+1)),-2*(5*q+4)/(q*q*(q+2)),2*(2*q+1)/(q*(q+1)*(q+2)),0])
def initial(u,v,mode):
 return ([1,1],[q],[q*q/4]) if mode=='m' else (K(1,u,v),[],[])
def firstD(u,v,mode):
 phi,fp,beta=initial(u,v,mode)
 off=s.simplify(u-R)
 assert off.is_Integer
 off=int(off)
 rr=[('F',off),('B',off-1),('B',off),('O',off)]
 raw=response('D',phi,fp,[],beta,-1/((v+2)*(v+1)),0,rr)
 # Normalize the old square by G_{u-2}/((u-1)u).
 t=(u-1)*u/g(0,off-2)
 ra,rl,rh,ro=[can(z*t) for z in raw]
 Beta=can(-ro/(q*(2*q+1)))
 rrR=can((-rl-u*rh/(q+u-1))/(q+2))
 T=can((-rh/(q+u-1)-2*(q+1)*rrR)/(q*(q+1)**2))
 V=can(4*(rrR+Beta)/q**2)
 U=can((ra-(3*q+2)*q*(q-1)*T/2)/(q*q*(2*q+1))-V)
 return s.Matrix([U,V,T,Beta])

print('old target',flush=True)
U=K(3,a,b);V=K(2,a,b);T=K(1,a,b)
B0=s.Matrix.hstack(
 response('base',U,[],[],[],1,0),
 response('base',mulL(V),scale(V,q),[],[],1,0),
 response('base',mulL(T,2),scale(mulL(T),2*(q+1)),scale(T,2*(q+1)*(q+2)),[],1,0),
 response('base',[],[],[],V,1,0))
piv=[2,4,5,7];rem=[0,1,3,6]
print('old pivot determinant',factor(B0[piv,:].det()),flush=True)
def quotient(z):
 beta=can(z[7]/B0[7,3])
 rlow=can(z[4]-beta*B0[4,3]);rhigh=can(z[5]-beta*B0[5,3])
 dd=can(B0[4,1]*B0[5,2]-B0[5,1]*B0[4,2])
 vv=can((rlow*B0[5,2]-rhigh*B0[4,2])/dd)
 tt=can((B0[4,1]*rhigh-B0[5,1]*rlow)/dd)
 uu=can((z[2]-vv*B0[2,1]-tt*B0[2,2])/B0[2,0])
 ans=z-B0*s.Matrix([uu,vv,tt,beta])
 return ans[rem,:].applyfunc(can)
cols=[];raws=[];lift_record={}
for mode,xx in [('m',mid),('h',high)]:
 z=lift_response('C',xx,a-2,b,-1/(a*(a-1)),2)
 raws.append(z);cols.append(quotient(z));print('CC',mode,'done',flush=True)
for mode,xc in [('m',mid),('h',high)]:
 u=a-2;v=b-2;phi,fp,beta=initial(u,v,mode)
 xd=firstD(u,v,mode);lift_record['CD_'+mode]=xd;print('CD',mode,'D lift done',flush=True)
 z=response('CD',phi,fp,[],beta,1/(a*(a-1)*b*(b-1)),2)
 z+=lift_response('C',xd,a-2,b,-1/(a*(a-1)),2)
 z+=lift_response('D',xc,a,b-2,-1/(b*(b-1)),0)
 z=z.applyfunc(can);raws.append(z);cols.append(quotient(z));print('CD',mode,'done',flush=True)
for mode in ['m','h']:
 u=a;v=b-4;phi,fp,beta=initial(u,v,mode)
 xd=firstD(u,v,mode);lift_record['DD_'+mode]=xd;print('DD',mode,'D lift done',flush=True)
 z=response('DD',phi,fp,[],beta,1/(b*(b-1)*(b-2)*(b-3)),0)
 z+=lift_response('D',xd,a,b-2,-1/(b*(b-1)),0)
 z=z.applyfunc(can);raws.append(z);cols.append(quotient(z));print('DD',mode,'done',flush=True)
N=s.Matrix.hstack(*cols)

D4=a*(a-1)*(a-2)*(a-3)
old_expected=-2*q**6*(q+1)**5*(q+2)*(2*q+1)**2*(2*q+3)*(q+a-3)**4*(q+a-2)/D4**4
assert can(B0[piv,:].det()-old_expected)==0
F=N[:,:4]
det_cc_cd=factor(DM.from_Matrix(F).to_field().det().as_expr())
L1=4*a*q+a+8*q*q+q-4
L2=36*q**3+76*q*q+32*q-6-a*(10*q*q+5*q-3)
expected=-3*q**5*(q-1)*(2*q+1)*L1*L2/(64*D4**4*(q+1)**2*(2*q+3)*(b-1)**2*b**2)
assert can(det_cc_cd-expected)==0
det_cd_dd=factor(DM.from_Matrix(N[:,2:6]).to_field().det().as_expr())
P=next(f for f,e in s.factor_list(s.fraction(can(det_cd_dd))[0])[1]
       if s.degree(f,a)==9 and s.degree(f,q)==19)
expected_cd_dd=-q**8*(q-a)*(q-1)*(q+2)*(2*q+1)*P/(147456*D4**4*(q+1)**5*(2*q+3)*(b-3)**2*(b-2)**2*(b-1)**4*b**4)
assert can(det_cd_dd-expected_cd_dd)==0
leading=s.Poly(P,a).LC()
leading_expected=3*(q+1)**3*(q+2)**3*(4*q+1)*(8*q**3+98*q*q+151*q+88)
assert can(leading-leading_expected)==0
Q=s.Matrix.hstack(*(quotient(s.eye(8)[:,j]) for j in range(8)))
assert (Q*B0).applyfunc(can)==s.zeros(4,4)
assert (Q*s.Matrix.hstack(*raws)-N).applyfunc(can)==s.zeros(4,6)
record={
 'scope':'Interior target a+b=q+4; q and a remain indeterminate.',
 'normalization':'Rows divided by G_(a-4); row order a0:a, a1:a-1,a, bottom:a-2,a-1,a, odd:a-1,a.',
 'column_order':['CC_middle','CC_highest','CD_middle','CD_highest','DD_middle','DD_highest'],
 'old_matrix':[[str(factor(B0[i,j])) for j in range(4)] for i in range(8)],
 'old_pivot':piv,
 'old_pivot_determinant':str(old_expected),
 'old_quotient':[[str(factor(Q[i,j])) for j in range(8)] for i in range(4)],
 'first_D_source_correction':{k:[str(factor(z)) for z in v] for k,v in lift_record.items()},
 'raw_second_column':[[str(factor(z)) for z in v] for v in raws],
 'second_symbol':[[str(factor(N[i,j])) for j in range(6)] for i in range(4)],
 'CC_CD_determinant':str(det_cc_cd),
 'CD_DD_determinant':str(det_cd_dd),
 'CD_DD_exception_polynomial':str(P),
 'exception_polynomial_a_degree':9,
 'exception_polynomial_a_leading_coefficient':str(leading_expected)
}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
print('General interior symbol identities passed.')
print('C2 plus CD columns have a uniformly nonzero determinant for a,b >= 5.')
print('CD plus D2 exception polynomial has exact degree 9 in a for every q > 0.')
