"""Exact scalar M_{3,0} representation-boundary identities in symbolic n."""

import json
from pathlib import Path

import sympy as sp


def run():
    n, total_spin = sp.symbols("n T")
    base = Path(__file__).parent
    result = {
        "status": "Exact representation-boundary identities in symbolic n; "
        "no physical parameter enumeration."
    }
    for parity in ("odd", "even"):
        data = json.loads((base / f"scalar-depth-three-{parity}.json").read_text())
        matrices = [
            sp.Matrix(
                [
                    [sp.sympify(value, locals={"n": n, "T": total_spin}) for value in row]
                    for row in data[key]
                ]
            )
            for key in ("matrix", "axial_matrix")
        ]
        boundaries = (
            [
                ("odd-bottom", sp.Integer(1), [1, 2, 3]),
                ("odd-top", n - 1, [0, 1, 3]),
                ("odd-end", n + 1, [0]),
            ]
            if parity == "odd"
            else [("even-end", n, [0])]
        )
        for name, spin_value, indices in boundaries:
            matrix, derivative = [
                full.extract(indices, indices)
                .subs(total_spin, spin_value)
                .applyfunc(sp.factor)
                for full in matrices
            ]
            determinant = sp.factor(matrix.det())
            determinant_derivative = sp.factor(sp.trace(matrix.adjugate() * derivative))
            result[name] = {
                "total_spin": str(spin_value),
                "retained_indices": indices,
                "matrix": [[str(value) for value in matrix.row(i)] for i in range(matrix.rows)],
                "axial_matrix": [
                    [str(value) for value in derivative.row(i)] for i in range(derivative.rows)
                ],
                "determinant": str(determinant),
                "axial_determinant_derivative": str(determinant_derivative),
            }
            print(name, determinant, flush=True)
    (base / "scalar-depth-three-boundary.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    run()
