"""Exact reduced axial constants for the arithmetically forced h=4 overlap.

This computes only fixed-size Clebsch--Gordan multiplicity data, then builds
the complete weight-m normal over Q[m]. It does not construct an exterior
matrix or sample numerical physical ranks.
"""

from functools import lru_cache
from math import factorial, comb
from pathlib import Path
import json

import sympy as sp
import scalar_depth_three as body

aux = body.aux
n, T = body.n, body.T
base = Path(__file__).parent
physical_n = sp.Integer(8)
spins = (3, 4, 5, 6, 7, 9)


def N(J):
    return (sp.factorial(physical_n-J)*sp.factorial(J)**2
            *sp.factorial(physical_n+J+1)
            /(2*sp.factorial(physical_n)**2*sp.factorial(2*J+1)))


def block_data(t):
    parity = "odd" if t % 2 else "even"
    data = json.loads((base/f"scalar-depth-three-{parity}.json").read_text())
    symbolic = sp.Matrix([[sp.sympify(v, locals={"n": n, "T": T}) for v in row]
                          for row in data["matrix"]])
    keep = (0, 1, 3) if t == 7 else (0,) if t == 9 else tuple(range(symbolic.rows))
    symbolic = symbolic.extract(keep, keep)
    matrix = symbolic.subs({n: physical_n, T: t})
    kernel = matrix.nullspace()
    assert len(kernel) == 1, (t, matrix, kernel)
    rows = [tuple(sp.sympify(v, locals={"T": T}).subs(T, t) for v in data["basis"][i])
            for i in keep]
    return rows, kernel[0]


data = {t: block_data(t) for t in spins}


@lru_cache(None)
def lowered(t, power):
    result = {}
    rows, coefficients = data[t]
    for (J, L, c), amplitude in zip(rows, coefficients):
        for i in range(int(c)+1):
            coefficient = amplitude*aux.cg(J, L, c, i)
            for p in range(power+1):
                key = (J, i+p, L, int(c)-i+power-p)
                result[key] = result.get(key, 0)+coefficient*comb(power, p)
    normalization = aux.fall(2*sp.Integer(t), power)
    return {key: sp.factor(value/normalization) for key, value in result.items() if value}


@lru_cache(None)
def pairing(tr, tc, magnetic, axial=True):
    result = 0
    operators = (("FH", -1, (1, 1, 0)), ("HH", 2, (0, 2, 0)),
                 ("HE", 1, (0, 1, 1)))
    for (Jr, ir, Lr, br), ar in lowered(tr, tr-magnetic).items():
        for (Jc, ic, Lc, bc), ac in lowered(tc, tc-magnetic).items():
            if axial:
                for op, sign, monomial in operators:
                    bp = body.body_pair(Lr, br, Lc, bc, monomial)
                    if bp:
                        ap = aux.aux_pair(Jr, ir, Jc, ic, op)
                        result += ar*ac*sign*bp*ap*N(Jr)
            elif Jr == Jc and ir == ic:
                bp = (body.body_pair(Lr, br, Lc, bc, (1, 0, 1))
                      -body.body_pair(Lr, br, Lc, bc, (0, 2, 0)))
                result += ar*ac*bp*sp.factorial(ir)*aux.fall(2*Jr, ir)*N(Jr)
    result = sp.factor(sp.cancel(result).subs(n, physical_n))
    assert not result.has(sp.Float), result
    return result


def run():
    norms = {t: pairing(t, t, t, False) for t in spins}
    assert all(norms.values()), norms
    m = sp.symbols("m", integer=True)
    matrix = sp.zeros(len(spins))
    constants = {}
    for i, tr in enumerate(spins):
        highest = pairing(tr, tr, tr)
        value = sp.factor(highest/(norms[tr]*(3*tr**2-tr*(tr+1))))
        matrix[i, i] = value*(3*m**2-tr*(tr+1))
        constants[f"{tr},{tr}"] = str(value)
        print("self", tr, value, "norm", norms[tr], flush=True)
        for j in range(i+1, len(spins)):
            tc = spins[j]
            gap = tc-tr
            if gap > 2:
                continue
            magnetic = tr
            p = pairing(tr, tc, magnetic)
            reverse = pairing(tc, tr, magnetic)
            assert sp.factor(p-reverse) == 0, (tr, tc, p, reverse)
            down_at_top = sp.factor(p/norms[tr])
            high_norm_at_low = norms[tc]/sp.binomial(2*tc, tc-tr)
            up_at_top = sp.factor(p/high_norm_at_low)
            if gap == 1:
                up = sp.factor(up_at_top/tr)
                down = sp.factor(down_at_top/(tr*((tr+1)**2-tr**2)))
                matrix[j, i] = up*m
                matrix[i, j] = down*m*((tr+1)**2-m**2)
            else:
                up = up_at_top
                down = sp.factor(down_at_top/(((tr+1)**2-tr**2)*((tr+2)**2-tr**2)))
                matrix[j, i] = up
                matrix[i, j] = down*((tr+1)**2-m**2)*((tr+2)**2-m**2)
            constants[f"{tc},{tr}"] = str(up)
            constants[f"{tr},{tc}"] = str(down)
            print("cross", tr, tc, up, down, flush=True)
    result = {"spins": spins, "norms": {str(t): str(norms[t]) for t in spins},
              "kernel_coordinates": {str(t): [str(x) for x in data[t][1]] for t in spins},
              "reduced_constants": constants,
              "magnetic_matrix": [[str(x) for x in matrix.row(i)] for i in range(matrix.rows)]}
    destination = base/"scalar-depth-three-joint-normal.json"
    destination.write_text(json.dumps(result, indent=2)+"\n")
    # One exact polynomial per representation support band, with m symbolic.
    determinants = {}
    for lower, indices in ((0, tuple(range(6))), (4, (1, 2, 3, 4, 5)),
                           (5, (2, 3, 4, 5)), (6, (3, 4, 5)),
                           (7, (4, 5)), (8, (5,))):
        determinant = sp.factor(matrix.extract(indices, indices).det(method="domain-ge"))
        determinants[str(lower)] = str(determinant)
        print("band", lower, "det", determinant, flush=True)
    result["band_determinants"] = determinants
    weight_polynomials = {
        "0": m*(m**2-1)*(m**2-4)*(m**2-9),
        "5": m**2-25, "6": m**2-36, "7": m**2-49,
        "8": (m**2-64)*(m**2-81),
    }
    weight_gcd = {}
    for label, allowed in weight_polynomials.items():
        numerator = sp.fraction(sp.sympify(determinants[label], locals={"m": m}))[0]
        divisor = sp.Poly(sp.gcd(numerator, allowed), m).monic().as_expr()
        assert divisor == 1, (label, divisor)
        weight_gcd[label] = str(divisor)
    numerator4 = sp.fraction(sp.sympify(determinants["4"], locals={"m": m}))[0]
    divisor4 = sp.Poly(sp.gcd(numerator4, (m**2-16)**2), m).monic().as_expr()
    assert divisor4 == m**2-16
    weight_gcd["4"] = str(divisor4)
    result["exact_weight_gcd"] = weight_gcd

    def ids(weight):
        return tuple(i for i, spin in enumerate(spins) if abs(weight) <= spin)

    def axial_block(weight):
        return matrix.extract(ids(weight), ids(weight)).subs(m, weight)

    def step(weight, up):
        destination_weight = weight+1 if up else weight-1
        source_ids, target_ids = ids(weight), ids(destination_weight)
        answer = sp.zeros(len(target_ids), len(source_ids))
        for i, row in enumerate(target_ids):
            if row in source_ids:
                answer[i, source_ids.index(row)] = spins[row]-weight if up else spins[row]+weight
        return answer

    def biaxial_step(weight, up):
        sign = 1 if up else -1
        first, second = step(weight, up), step(weight+sign, up)
        return (second*first*axial_block(weight)
                -2*second*axial_block(weight+sign)*first
                +axial_block(weight+2*sign)*second*first)/12

    a4 = axial_block(4)
    radical = a4.nullspace()
    assert len(radical) == 1, a4
    v = radical[0]
    metric4 = sp.diag(*(norms[spins[i]]/sp.binomial(2*spins[i], spins[i]-4)
                        for i in ids(4)))
    assert metric4*a4 == (metric4*a4).T
    left = v.T*metric4
    schur = (biaxial_step(2, True)*axial_block(2).inv()*biaxial_step(4, False)
             +biaxial_step(6, False)*axial_block(6).inv()*biaxial_step(4, True))
    scalar = sp.factor((left*schur*v)[0]/(left*v)[0])
    result["positive_radical"] = [str(x) for x in v]
    result["biaxial_second_order_schur_sum"] = str(scalar)
    print("second order sum", scalar, flush=True)
    destination.write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    run()
