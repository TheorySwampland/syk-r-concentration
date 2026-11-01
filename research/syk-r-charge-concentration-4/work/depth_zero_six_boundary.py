"""Prepare the complete M_{0,6} upper boundary and its actual axial normal.

The auxiliary degree n stays indeterminate and T=n-2 throughout.  Only the
absent J=T+3=n+1 summand is removed.  Running without --compute does no
matrix work; use the coordinated heavy slot for --compute [--axial].
"""

import argparse
import json
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix

import depth_zero_six_spectrum as spectrum
from first_depth_axial import dual_determinant

n, T = spectrum.n, spectrum.T
BASE = Path(__file__).parent
RETAINED = (0, 1, 2, 4, 5, 6, 7)


def write_result(destination, result):
    destination.write_text(json.dumps(result, indent=2) + "\n")


def determinant_univariate(matrix):
    scaled = matrix.copy()
    denominators = []
    for i in range(matrix.rows):
        denominator = sp.lcm([sp.denom(sp.cancel(v)) for v in matrix.row(i)])
        denominators.append(denominator)
        for j in range(matrix.cols):
            scaled[i, j] = sp.cancel(matrix[i, j]*denominator)
    ring = sp.QQ.poly_ring(n)
    value = DomainMatrix.from_Matrix(scaled).convert_to(ring).det()
    return sp.factor(sp.cancel(ring.to_sympy(value)/sp.prod(denominators)))


def run(destination, axial=False):
    data = json.loads((BASE / "depth-zero-six-even.json").read_text())
    symbols = {"n": n, "T": T}
    full = sp.Matrix([[sp.sympify(v, locals=symbols) for v in row]
                      for row in data["matrix"]])
    matrix = full.extract(RETAINED, RETAINED).subs(T, n-2).applyfunc(sp.factor)
    basis = tuple(tuple(sp.sympify(v, locals=symbols).subs(T, n-2)
                        for v in data["basis"][index])
                  for index in RETAINED)
    result = {
        "boundary": "T=n-2; n remains formal, physical n even and n>=10",
        "retained_even_indices": list(RETAINED),
        "basis": [[str(v) for v in row] for row in basis],
        "pairing": data["pairing"],
        "row_normalization": data["row_normalization"],
        "matrix": [[str(v) for v in matrix.row(i)] for i in range(matrix.rows)],
    }
    write_result(destination, result)
    determinant = determinant_univariate(matrix)
    result["determinant"] = str(determinant)
    result["determinant_numerator_mod_n_minus_32"] = str(
        sp.rem(sp.fraction(determinant)[0], n-32, n))
    write_result(destination, result)
    print("boundary determinant", determinant, flush=True)
    if not axial:
        return

    derivative = sp.zeros(len(basis))
    result["deformation"] = "Omega_epsilon=xF-(1+epsilon)yH-zE"
    result["axial_matrix"] = []
    for i, row in enumerate(basis):
        for j, column in enumerate(basis):
            derivative[i, j] = spectrum.gram_entry(row, column, axial=True)
        result["axial_matrix"].append([str(v) for v in derivative.row(i)])
        write_result(destination, result)
        print("boundary axial row", i, "done", flush=True)

    field = sp.QQ.frac_field(n)
    recovered, variation = dual_determinant(matrix, derivative, field)
    assert sp.cancel(field.to_sympy(recovered)-determinant) == 0
    variation = sp.factor(field.to_sympy(variation))
    numerator, denominator = sp.fraction(variation)
    result["det_derivative"] = str(variation)
    result["candidate_boundary_normal"] = {
        "relation": "n-32",
        "numerator_remainder": str(sp.rem(numerator, n-32, n)),
        "denominator_remainder": str(sp.rem(denominator, n-32, n)),
    }
    write_result(destination, result)
    print("boundary determinant derivative", variation, flush=True)
    print("candidate boundary normal", result["candidate_boundary_normal"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--axial", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=BASE / "depth-zero-six-boundary.json")
    args = parser.parse_args()
    if args.compute:
        run(args.output, args.axial)
    else:
        print("Prepared only; use --compute [--axial] after the coordinated slot is idle.")
