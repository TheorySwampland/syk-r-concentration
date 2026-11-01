"""Actual axial determinant variation on the complete M_{0,4} channel.

The auxiliary size n and total spin T remain indeterminates. The matched
highest basis and the full old-new body pairing are held fixed while the
same three matrix entries undergo an actual relative axial deformation.
"""

import json
from pathlib import Path

import sympy as sp

import depth_zero_four_spectrum as spectrum
from first_depth_axial import dual_determinant


def run():
    n, total_spin = spectrum.n, spectrum.T
    base = Path(__file__).parent
    data = json.loads((base / "depth-zero-four-even.json").read_text())
    symbols = {"n": n, "T": total_spin}
    matrix = sp.Matrix([
        [sp.sympify(value, locals=symbols) for value in row]
        for row in data["matrix"]
    ])
    basis = tuple(
        tuple(sp.sympify(value, locals=symbols) for value in row)
        for row in data["basis"]
    )

    # d/d epsilon at Omega_epsilon = xF-(1+epsilon)yH-zE.
    spectrum.aux.rows = (
        ("FH", -1, (1, 1, 0)),
        ("HH", 2, (0, 2, 0)),
        ("HE", 1, (0, 1, 1)),
    )
    derivative = sp.zeros(len(basis))
    for i, row in enumerate(basis):
        for j, column in enumerate(basis):
            derivative[i, j] = spectrum.gram_entry(row, column)
        print("axial row", i, "done", flush=True)

    result = {
        "basis": data["basis"],
        "matrix": [
            [str(value) for value in derivative.row(i)]
            for i in range(derivative.rows)
        ],
        "deformation": "Omega_epsilon=xF-(1+epsilon)yH-zE",
    }
    destination = base / "depth-zero-four-axial.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    field = sp.QQ.frac_field(n, total_spin)
    determinant, variation = dual_determinant(matrix, derivative, field)
    variation = sp.factor(field.to_sympy(variation))
    result["det_derivative"] = str(variation)
    relation = 3*n**2 + 6*n + 8 - 4*total_spin*(total_spin+1)
    numerator, denominator = sp.fraction(variation)
    remainder = sp.factor(sp.rem(numerator, relation, n))
    result["resonance"] = {
        "relation": str(relation),
        "numerator_remainder": str(remainder),
        "denominator": str(denominator),
    }
    print("det derivative", variation, flush=True)
    print("resonance numerator remainder", remainder, flush=True)
    destination.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    run()
