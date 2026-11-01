"""Exact body certificate for M_{1,4}; no auxiliary-spin parameter instances."""

from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import json

degree = 4
potential = {}
for r in range(5):
    for t in range(5):
        entry = {}
        for k in range(max(0, r+t-4), min(r, t)+1):
            u, v, w = 4-r-t+k, r-k, t-k
            coefficient = Fraction(
                factorial(4),
                factorial(u)*factorial(v)*factorial(w)*factorial(k)
                *comb(4,r)*comb(4,t),
            ) * Fraction(-1,2)**(v+w)
            # Multiply by Q_dual = X Z - Y^2/4.
            for shift, scale in (((1,0,1),1),((0,2,0),Fraction(-1,4))):
                key = (k+shift[0],v+w+shift[1],u+shift[2])
                entry[key] = entry.get(key,Fraction(0)) + scale*coefficient
        potential[r,t] = entry

basis = {
    "A": {(2,0,0,1):1,(1,1,0,0):-1},
    "B": {(2,0,0,2):1,(1,1,0,1):-2,(1,0,1,0):1},
    "C": {(1,0,1,0):1,(0,2,0,0):-1},
    "D": {(2,0,0,3):1,(1,1,0,2):-3,(0,2,0,1):2,
          (1,0,1,1):1,(0,1,1,0):-1},
    "E": {(2,0,0,4):1,(0,2,0,2):4,(0,0,2,0):1,
          (1,1,0,3):-4,(1,0,1,2):2,(0,1,1,1):-4},
}


def moment(left,right,multiplier):
    answer = Fraction(0)
    for (a,b,c,r),coefficient in left.items():
        for (e,f,g,t),value in right.items():
            for (da,db,dc),scale in multiplier.items():
                exponent = (c+e+da,b+f+db,a+g+dc)
                answer += (
                    coefficient*value*scale*(-1)**(b+r)
                    *potential[4-r,t].get(exponent,0)
                    *factorial(exponent[0])*factorial(exponent[1])*factorial(exponent[2])
                )
    return answer


quadratic = {(1,0,1):1,(0,2,0):-1}
labels = list(basis)
gram = [[moment(basis[a],basis[b],quadratic) for b in labels] for a in labels]
data = {
    "source_basis": labels,
    "body_spin": [3,2,2,1,0],
    "potential": "Q_dual coeff_(a^r b^t)(Z-Y(a+b)/2+X*a*b)^4/(binom(4,r)binom(4,t))",
    "reference_multiplier": "Delta=x*z-y^2",
    "highest_gram": [[str(value) for value in row] for row in gram],
    "spin_two_determinant": str(gram[1][1]*gram[2][2]-gram[1][2]*gram[2][1]),
}
destination = Path(__file__).with_name("first-depth-four-body.json")
destination.write_text(json.dumps(data,indent=2)+"\n")
for label,row in zip(labels,gram):
    print(label,[str(value) for value in row])
print("saved",destination)
