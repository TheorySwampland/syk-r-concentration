"""Exact symbolic neighboring-spin elimination for scalar M_{3,0}.

The physical size n and total spins remain variables. No finite pair of
physical parameters or exterior rank matrix is sampled.
"""

from pathlib import Path
import json
import sympy as sp

N, B, T, e, w = sp.symbols("N B T e w")
P = (64*B**4-(144*N+512)*B**3
     +(112*N**2+256*N+768)*B**2
     +(-34*N**3+80*N**2-192*N)*B
     +3*N**4-12*N**3-96*N**2)


def run():
    result = {}
    for branch, nvalue in (("diagonal", 4*e*(e+1)),
                           ("pell", 2*e*(e+1)-4)):
        for offset in (-1, 1):
            value = sp.factor(P.subs({N:nvalue, B:(e+offset)*(e+offset+1)}))
            key = f"{branch}_{offset:+d}"
            result[key] = str(value)
            print(key, value, flush=True)
    odd = P.subs(B,T*(T+1))
    next_odd = P.subs(B,(T+2)*(T+3))
    resultant = sp.factor(sp.resultant(odd,next_odd,N))
    result["odd_distance_two"] = str(resultant)
    print("odd resultant", resultant, flush=True)
    compressed = sp.factor(sp.rem(resultant,T*T+3*T-w,T))
    result["odd_distance_two_w"] = str(compressed)
    print("compressed", compressed, flush=True)
    exceptional = (T-3)*(T-5)*(T-7)
    exceptional_basis = sp.groebner([odd, next_odd, exceptional], N, T, order="lex")
    result["odd_exception_ideal"] = [str(sp.factor(poly.as_expr()))
                                      for poly in exceptional_basis.polys]
    assert result["odd_exception_ideal"] == ["N - 80", "(T - 7)*(T - 5)*(T - 3)"]
    result["odd_spin_one"] = str(sp.factor(P.subs(B, 2)))
    result["odd_spin_three"] = str(sp.factor(P.subs(B, 12)))
    x = sp.symbols("x")
    result["spin_three_cubic_shift"] = str(sp.expand(
        (N**3-60*N**2+864*N-2304).subs(N,80+x)))
    result["resultant_quartic_shift"] = str(sp.expand(
        (T**4+6*T**3+253*T**2+732*T-704).subs(T,x+1)))
    Path(__file__).with_name("scalar-depth-three-gap.json").write_text(
        json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    run()
