"""Exact top repair and mixed transfer; run with uv run --with sympy."""
import json
from pathlib import Path
import sympy as s
baseline=Path(__file__).with_name("mixed_second_quotient.py")
# Load only the coefficient definitions; do not rerun or rewrite the baseline check.
exec(baseline.read_text().split("X0=")[0])
published=json.loads(baseline.with_suffix(".json").read_text())
def matrix(key):
 return s.Matrix([[s.sympify(x,locals={"q":q}) for x in row] for row in published[key]])
QQ=matrix("old_quotient");F=matrix("second_quotient")
def data(M):return [[str(can(M[i,j])) for j in range(M.cols)] for i in range(M.rows)]
result={"parameter":"q is symbolic; application q=2s>=4","baseline_commit":"ef11b79","baseline":"mixed_second_quotient.json","check":{"top_repair_ratio":True}}
def top_repair_record():
 sig=-4*(q+1)/(q+2)**2
 ag=q*q*(q-1)*(2*q+1)/2; bg=ag/q
 aj=-(q-1)*(q-2)*(q+2)*(q+3)*(2*q+1)/12; bj=2*aj/(2*q+1)
 au=-q*(2*q-1)*(2*q+1); bu=2*au/(2*q-1)
 g1=-q*(2*q+1); j1=(q-1)*(q+2)*(q+3)/2
 ak=-2*ag/q; bk=-2*bg/q+(q+2)*g1/(2*q)
 tau=q*(q-2)/(2*(q+1)*(q+2)*(q+3))
 al=tau*aj; bl=tau*bj+q*j1/((q+1)*(q+2)*(q+3))
 ah=au/sig+ak+al; bh=bu/sig+bk+bl
 af=q*ak+2*(q+1)*al; bf=q*bk+2*(q+1)*bl
 aff=2*(q+1)*(q+2)*al; bff=2*(q+1)*(q+2)*bl
 def effective(a,b):return can((2*a/q-b)/((q+1)*(q+2)))
 eg=effective(ag,bg); eh=effective(ah,bh)
 ef=effective(af,bf); eff=effective(aff,bff)
 c=q*q/4; d=q*q*(4*q+5)/8; den=(q+1)*(q+2)
 h1=-(7*q*q+10*q+4)/4
 raw=s.Matrix([-(q*eh+ef)/2,(q*ef+eff)/4-c*eg-g1*d*2/den,c*eh+h1*d*2/den]).applyfunc(can)
 bare=s.Matrix([(2*q+1)*(q*q+8*q+4)/(24*(q+1)*(q+2)),(2*q+1)*(5*q*q+4*q-4)/(48*(q+1)),-q*(7*q*q+10*q+4)/(32*(q+1))])
 aa=7*q*q+10*q+4;bb=(3*q+2)*(10*q*q+17*q+6)
 functional=s.Matrix([[aa*(q+1)**2,aa*(3*q+2)/2,bb]])
 middle_scalar=can((functional*raw)[0]);bare_scalar=can((functional*bare)[0])
 ratio=can(-middle_scalar/bare_scalar)
 pol=369*q**5+1535*q**4+2412*q**3+1828*q*q+672*q+96
 assert can(ratio+2*pol/((7*q*q+10*q+4)*(13*q*q+28*q+12)))==0
 return {"raw_middle":data(raw),"raw_bare":data(bare),"functional":data(functional),"middle_scalar":str(middle_scalar),"bare_scalar":str(bare_scalar),"repair_ratio":str(ratio)}
result["top_second_repair"]=top_repair_record()
xc=s.Matrix([(11*q*q+14*q+4)/(q*q*(q+1)*(2*q+1)),-(17*q*q+26*q+8)/(q*q*(q+2)*(2*q+1)),(3*q+2)/(q*(q+1)*(q+2)),-q/(4*(2*q+1))])
mixed_a=q*(2*q+1)/((q+1)*(q+2))
mixed_direct=s.Matrix([mixed_a,0,-q*mixed_a,0,0,0,0,q*q*mixed_a/4])
mixed_raw=(mixed_direct+mat(1,1)*xc).applyfunc(can)
result["mixed_CD_transfer"]={"convention":"A_CD x0 + A_D x_C; no partial first-D source lift","direct":data(mixed_direct),"raw":data(mixed_raw),"old_quotient":data((QQ*mixed_raw).applyfunc(can)),"second_quotient":data((F*QQ*mixed_raw).applyfunc(can))}
out=Path(__file__).with_suffix(".json")
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"output":str(out),"check":result["check"]}))
