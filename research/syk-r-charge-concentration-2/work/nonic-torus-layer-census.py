from math import comb,factorial
from itertools import product
import json
from pathlib import Path

def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c

def coeff(p,d):return p[d] if 0<=d<len(p) else 0

types={
 'zero':{'multiplicity':1,'F':[1,1,3,1,1],'H':[0,0,0,3,3]},
 'short':{'multiplicity':6,'F':[0,1,2,1],'H':[0,0,0,2,2]},
 'long':{'multiplicity':6,'F':[0,0,1],'H':[0,0,0,1,1]},
 'double_short':{'multiplicity':6,'F':[0],'H':[0,0,0,1,1]},
}
names=list(types)

def layer(row,k,degree):
 ans=0
 for flags in product([0,1],repeat=4):
  s=sum(flags)
  if s<k:continue
  p=[1,3,3,1]
  for name,flag in zip(row,flags):p=mul(p,types[name]['F' if flag else 'H'])
  ans+=comb(s,k)*coeff(p,degree-3*k)
 return ans

records=[]
for counts in product(range(5),repeat=4):
 if sum(counts)!=4:continue
 row=[name for name,c in zip(names,counts) for _ in range(c)]
 multiplicity=factorial(4)
 for c in counts:multiplicity//=factorial(c)
 for name,c in zip(names,counts):multiplicity*=types[name]['multiplicity']**c
 s=layer(row,2,11);t=layer(row,3,20)
 s3=layer(row,3,11);t4=layer(row,4,20)
 records.append({'type_count':dict(zip(names,counts)),'weight_count':multiplicity,'layer2_source11':s,'layer3_target20':t,'layer2_to3_defect':max(0,s-t),'layer3_source11':s3,'layer4_target20':t4,'layer3_to4_defect':max(0,s3-t4),'E11':sum(layer(row,k,11) for k in range(5))})
result={'status':'exact character dimension census; not a rank certificate','local_type':types,'dimension':31,'spectator_count':3,'weight_count':sum(r['weight_count']for r in records),'total':{key:sum(r['weight_count']*r[key]for r in records)for key in ['layer2_source11','layer3_target20','layer2_to3_defect','layer3_source11','layer4_target20','layer3_to4_defect','E11']},'maximum_per_weight':{key:max(r[key]for r in records)for key in ['layer2_source11','layer3_target20','layer3_source11','layer4_target20','E11']},'record':records}
print(json.dumps(result['total'],indent=2)); print(json.dumps(result['maximum_per_weight'],indent=2))
Path('research/syk-r-charge-concentration-2/work/nonic-torus-layer-census.json').write_text(json.dumps(result,indent=2)+'\n')
