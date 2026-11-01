"""Exact off-diagonal normal at the uniform R_2 plus half-spin witness.

This is one fixed representation block, with arbitrary external multiplicity;
it does not enumerate physical parameter pairs. Run with uv run --with sympy
python <file>.
"""

from math import factorial
from pathlib import Path
import json
import sympy as S


def basis(degree):
    return [(degree-b-c,b,c) for c in range(degree+1) for b in range(degree-c+1)]


def add(dst,key,value):
    if value:
        dst[key]=dst.get(key,S.S.Zero)+value


def multiply(poly, shift):
    return {tuple(a+b for a,b in zip(key,shift)):value for key,value in poly.items()}


B2=basis(2); B4=basis(4)
position4={key:i for i,key in enumerate(B4)}
quotient=S.zeros(15)
for col,(a,b,c) in enumerate(B2):
    quotient[position4[(a+1,b,c+1)],col]+=1
    quotient[position4[(a,b+2,c)],col]-=1
for a,b,c in B4:
    power=b+2*c
    quotient[position4[(a,b,c)],6+power]+=S.Rational(factorial(4)*2**b,factorial(a)*factorial(b)*factorial(c))
reduction=quotient.inv()[:6,:]


def reduce_poly(poly):
    return reduction*S.Matrix([poly.get(key,0) for key in B4])


def op(kind,index,n):
    if kind=='E': return index-1,S.Integer(index)
    if kind=='F': return index+1,S.Integer(n-index)
    return index,S.Integer(n-2*index)


rows=((1,(2,0,0),(('F','F'),)),
      (-1,(1,1,0),(('F','H'),('H','F'))),
      (-1,(1,0,1),(('F','E'),('E','F'))),
      (1,(0,2,0),(('H','H'),)),
      (1,(0,1,1),(('H','E'),('E','H'))),
      (1,(0,0,2),(('E','E'),)))


target=[(i,j,k) for i in range(5) for j in range(2) for k in range(6)]
target_pos={key:i for i,key in enumerate(target)}
span=[{(2,0,0):S.S.One},{(1,1,0):S.S.One},
      {(1,0,1):S.S.One,(0,2,0):S.Integer(2)},{(0,1,1):S.S.One}]
span_weights=[4,2,0,-2]
source=[(i,j,k) for i in range(5) for j in range(2) for k in range(4)]
K=S.zeros(60,40)
for col,(i,j,k) in enumerate(source):
    output={}
    for sign,shift,pairs in rows:
        body=reduce_poly(multiply(span[k],shift))
        for oa,ob in pairs:
            ii,ci=op(oa,i,4);jj,cj=op(ob,j,1)
            if ci==0 or cj==0: continue
            for kk,value in enumerate(body):
                if value: add(output,(ii,jj,kk),sign*ci*cj*value)
    for key,value in output.items(): K[target_pos[key],col]=value

# P_2=(z u^2-2yuv+xv^2)^2 in the u^4,...,v^4 basis.
P=[{(0,0,2):1},{(0,1,1):-4},{(1,0,1):2,(0,2,0):4},
   {(1,1,0):-4},{(2,0,0):1}]
linear=[(1,0,0),(0,1,0),(0,0,1)]
parameters=[(i,j,k) for i in range(5) for j in range(2) for k in range(3)]
N=S.zeros(60,30)
for col,(i,j,k) in enumerate(parameters):
    cubic=multiply(P[i],linear[k])
    # Minus Omega_R(v) tensor D(P), v=f_0, Omega_R(v)=4x f_1-4y f_0.
    for ri,shift,coefficient in ((1,(1,0,0),-4),(0,(0,1,0),4)):
        body=reduce_poly(multiply(cubic,shift))
        for kk,value in enumerate(body):
            N[target_pos[(ri,j,kk)],col]+=coefficient*value

target_weight=[4-2*i+1-2*j+2*(B2[k][0]-B2[k][2]) for i,j,k in target]
source_weight=[4-2*i+1-2*j+span_weights[k] for i,j,k in source]
# A coefficient linear form has body weight 2,0,-2. The homomorphism
# direction has output minus input weight, and the fixed source has weight 4.
parameter_weight=[1-2*j-(4-2*i)+(2,0,-2)[k]+4 for i,j,k in parameters]
table=[]
for weight in sorted(set(target_weight)|set(parameter_weight),reverse=True):
    rr=[i for i,w in enumerate(target_weight) if w==weight]
    cc=[i for i,w in enumerate(source_weight) if w==weight]
    dd=[i for i,w in enumerate(parameter_weight) if w==weight]
    left=K.extract(rr,cc);right=N.extract(rr,dd)
    rank=left.rank();joint=left.row_join(right).rank()
    pivot_rows=left.T.rref()[1]
    minor=left.extract(pivot_rows,list(range(len(cc)))).det() if cc else S.S.One
    annihilators=left.T.nullspace()
    coker=S.Matrix.vstack(*(v.T for v in annihilators)) if annihilators else S.zeros(0,len(rr))
    obstruct=coker*right
    independent=obstruct.T.rref()[1]
    chosen=obstruct.extract(independent,list(range(len(dd))))
    chosen_functionals=coker.extract(independent,list(range(len(rr))))
    if independent:
        augmented=chosen.row_join(chosen_functionals).rref()[0]
        normal_form=augmented[:,:len(dd)]
        functionals=augmented[:,len(dd):]
        print('normal forms',weight, [parameters[d] for d in dd], normal_form.tolist())
    else:
        normal_form=S.zeros(0,len(dd));functionals=S.zeros(0,len(rr))
    table.append({'weight':weight,'target_dimension':len(rr),'repair_dimension':len(cc),
                  'parameter_dimension':len(dd),'repair_rank':rank,'joint_rank':joint,
                  'normal_rank':joint-rank,
                  'parameter_basis':[list(parameters[d]) for d in dd],
                  'repair_minor_rows':list(pivot_rows),'repair_minor':str(minor),
                  'normal_form':[[str(x) for x in normal_form.row(i)] for i in range(normal_form.rows)],
                  'cokernel_functionals':[[str(x) for x in functionals.row(i)] for i in range(functionals.rows)],
                  'repair_matrix':[[str(x) for x in left.row(i)] for i in range(left.rows)],
                  'normal_matrix':[[str(x) for x in right.row(i)] for i in range(right.rows)]})
    print(weight,len(rr),len(cc),len(dd),rank,joint,joint-rank)

total={'description':'Exact R2 tensor T block; scalar depth three; arbitrary external multiplicity',
       'rank_repair':K.rank(),'rank_joint':K.row_join(N).rank(),
       'normal_rank':K.row_join(N).rank()-K.rank(),'weight_table':table,
       'body_basis':[list(key) for key in B2],
       'body_reduction':[[str(x) for x in reduction.row(i)] for i in range(reduction.rows)]}
assert total['normal_rank']==sum(row['normal_rank'] for row in table)

def full_operator(n1,n2,alternating=False):
    auxiliary=[(i,j) for i in range(n1+1) for j in range(n2+1) if not alternating or i<j]
    apos={key:i for i,key in enumerate(auxiliary)}
    matrix=S.zeros(len(auxiliary)*6)
    for ac,(i,j) in enumerate(auxiliary):
        for bc,key in enumerate(B2):
            for sign,shift,pairs in rows:
                body=reduce_poly(multiply({key:S.S.One},shift))
                for oa,ob in pairs:
                    ii,ci=op(oa,i,n1);jj,cj=op(ob,j,n2)
                    if ci==0 or cj==0: continue
                    orientation=1
                    if alternating:
                        if ii==jj: continue
                        if ii>jj: ii,jj=jj,ii;orientation=-1
                    ar=apos[(ii,jj)]
                    for br,value in enumerate(body):
                        matrix[6*ar+br,6*ac+bc]+=sign*orientation*ci*cj*value
    return auxiliary,matrix

def highest_blocks(aux,matrix,n1,n2,alternating):
    apos={key:i for i,key in enumerate(aux)};bpos={key:i for i,key in enumerate(B2)}
    raising=S.zeros(matrix.rows)
    weights=[]
    for ac,(i,j) in enumerate(aux):
        for bc,(a,b,c) in enumerate(B2):
            col=6*ac+bc
            weights.append(n1+n2-2*i-2*j+2*a-2*c)
            for ii,jj,coefficient in ((i-1,j,i),(i,j-1,j)):
                if not coefficient: continue
                orientation=1
                if alternating:
                    if ii==jj:continue
                    if ii>jj:ii,jj=jj,ii;orientation=-1
                raising[6*apos[(ii,jj)]+bc,col]+=orientation*coefficient
            if b:raising[6*ac+bpos[(a+1,b-1,c)],col]+=b
            if c:raising[6*ac+bpos[(a,b+1,c-1)],col]+=2*c
    result=[];variable=S.Symbol('t')
    for weight in sorted(set(weights),reverse=True):
        if weight<0: continue
        columns=[i for i,w in enumerate(weights) if w==weight]
        next_rows=[i for i,w in enumerate(weights) if w==weight+2]
        highest=raising.extract(next_rows,columns).nullspace()
        if not highest:continue
        H=S.Matrix.hstack(*highest)
        rows0=H.T.rref()[1]
        action=matrix.extract(columns,columns)*H
        reduced=H.extract(rows0,range(H.cols)).inv()*action.extract(rows0,range(H.cols))
        assert H*reduced==action
        charpoly=S.factor(reduced.charpoly(variable).as_expr())
        result.append({'highest_weight':weight,'multiplicity':H.cols,
                       'matrix':[[str(x) for x in reduced.row(i)] for i in range(reduced.rows)],
                       'determinant':str(reduced.det()),'characteristic_polynomial':str(charpoly)})
        print('highest block',n1,n2,alternating,weight,H.cols,charpoly)
    return result

complete=[]
for name,n1,n2,alternating in [('R2_exterior',4,4,True),('R2_half',4,1,False),('half_half',1,1,False),('R3_exterior',6,6,True),('R3_half',6,1,False)]:
    aux,matrix=full_operator(n1,n2,alternating)
    rank=matrix.rank()
    complete.append({'block':name,'dimension':matrix.rows,'rank':rank,'kernel_dimension':matrix.cols-rank,
                     'highest_block':highest_blocks(aux,matrix,n1,n2,alternating),
                     'matrix':[[str(x) for x in matrix.row(i)] for i in range(matrix.rows)]})
    print('full block',name,matrix.rows,rank,matrix.cols-rank)
total['full_block']=complete
Path(__file__).with_suffix('.json').write_text(json.dumps(total,indent=2)+'\n')
print({key:value for key,value in total.items() if key not in ('weight_table','body_basis','body_reduction','full_block')})
