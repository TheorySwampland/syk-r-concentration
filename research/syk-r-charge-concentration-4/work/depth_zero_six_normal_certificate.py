"""Low-degree certificates for the complete M_{0,6} actual axial normal.

Reads the saved actual determinant derivatives; does not rebuild a matrix,
sample a physical parameter, or compute a new compound determinant.
"""

import json
from pathlib import Path

import sympy as sp

n, T = sp.symbols("n T", integer=True, positive=True)
N, H, z = sp.symbols("N H z")
BASE = Path(__file__).parent
t = T*(T+1)


def casimir_core(expression):
    """Rewrite a polynomial in n(n+2) without choosing a square root."""
    centered = sp.Poly(sp.expand(expression.subs(n, z-1)), z)
    result = 0
    for (power,), coefficient in centered.terms():
        assert power % 2 == 0
        result += coefficient*(N+1)**(power//2)
    result = sp.expand(result)
    assert sp.expand(result.subs(N, n*(n+2))-expression) == 0
    return result


def run():
    common = n**2*(n-4)*(n-2)**2*(n+2)**2*(n+4)**2*(n+6)
    prefactor = {
        "odd": -302330880000*common*(T+1)**3*(T+2)*(T+3)*(2*T+3)*(2*T+5)**2
        /(T**4*(T-2)*(T-1)*(2*T-1)**2*(2*T+1)**2),
        "even": 107495424000000*common*(T+1)*(T+2)**2*(2*T+3)**3*(2*T+5)*(2*T+7)
        /(T**2*(T-1)**2*(2*T-3)*(2*T-1)*(2*T+1)**4),
    }
    core = {
        "odd": ((7*T+47)*N**2
                +(10*T**4+6*T**3-38*T**2+50*T+564)*N
                -24*T**6-72*T**5+72*T**4+264*T**3+144*T**2),
        "even": ((T+6)*N**3
                 +(-8*T**3-26*T**2+70*T+528)*N**2
                 +(-10*T**6-22*T**5+114*T**4+142*T**3-416*T**2-240*T+1152)*N
                 +12*T**8+48*T**7-96*T**6-456*T**5-204*T**4+408*T**3+288*T**2),
    }
    resonance = {
        "odd": N-2*t+12,
        "even": N**2+8*(11-t)*N+8*(t**2-14*t+24),
    }
    result = {
        "normal_definition": "trace(adj(M) M_axial_prime), with the complete saved body pairing",
        "casimir": "N=n(n+2)=4H; t=T(T+1)",
        "physical_range": "n even, n>=10; stable odd 3<=T<=n-3, stable even 4<=T<=n-4",
    }
    for parity in ("odd", "even"):
        source = BASE / f"depth-zero-six-{parity}-axial.json"
        data = json.loads(source.read_text())
        value = sp.sympify(data["det_derivative"], locals={"n": n, "T": T})
        extracted = casimir_core(sp.cancel(value/prefactor[parity]))
        assert sp.expand(extracted-core[parity]) == 0
        quotient, remainder = sp.div(core[parity], resonance[parity], N)
        remainder = sp.factor(remainder)
        result[parity] = {
            "source": source.name,
            "actual_prefactor": str(prefactor[parity]),
            "core_N_T": str(core[parity]),
            "resonance_N_T": str(resonance[parity]),
            "quotient_N_T": str(quotient),
            "remainder_N_T": str(remainder),
        }
        print(parity, "core remainder", remainder, flush=True)

    reduced = 5*N-6*t+12
    resultant = sp.factor(sp.resultant(resonance["even"], reduced, N))
    forced_gcd = sp.factor(sp.gcd(resonance["even"].subs(T, 6), reduced.subs(T, 6)))
    discriminant = 2*H**2-16*H+25
    root_product = sp.factor((8*H-30)**2-36*discriminant)
    assert root_product == -8*H*(H-12)
    result["even"].update({
        "reduced_normal_core": str(reduced),
        "normal_resultant_N": str(resultant),
        "only_even_candidate_T": 6,
        "candidate_common_N_factor": str(forced_gcd),
        "physical_N_lower_bound": 120,
        "root_discriminant_H": str(discriminant),
        "normal_at_quadratic_roots": "8H-30 minus/plus 6 sqrt(2H^2-16H+25)",
        "normal_root_product_H": str(root_product),
    })
    destination = BASE / "depth-zero-six-normal-certificate.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print("even resultant", resultant, flush=True)
    print("even root product", root_product, flush=True)
    print("saved", destination, flush=True)


if __name__ == "__main__":
    run()
