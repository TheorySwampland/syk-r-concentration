"""Actual two-row transfer, with q and a indeterminate.

Run from the repository root with uv run --with sympy.
The inherited six-column symbol is read, not regenerated.
"""

import json
from pathlib import Path

import sympy as s


q, a = s.symbols("q a")
root = Path(__file__).parent
source = json.loads((root / "interior-mixed-symbol.json").read_text())
normal = s.Matrix(
    [
        [s.sympify(entry, locals={"q": q, "a": a}) for entry in row]
        for row in source["second_symbol"]
    ]
)
C, M, D = normal[:, :2], normal[:, 2:4], normal[:, 4:6]
pair = M.row_join(C)
transfer = (-pair.inv() * D).applyfunc(s.cancel)
P, Q = transfer[:2, :], transfer[2:, :]
E = (Q - P.subs(a, a - 2) * P).applyfunc(s.cancel)
determinant = s.factor(E.det(method="domain-ge"))
numerator, denominator = s.fraction(determinant)
exception = max(
    (factor for factor, _ in s.factor_list(numerator)[1]),
    key=lambda factor: s.degree(factor, a),
)
leading = s.factor(s.Poly(exception, a).LC())
expected_leading = (
    2 * (q - 2) ** 4 * (q + 1) ** 3 * (q + 2) ** 3
    * (2 * q + 1) * (4 * q + 1) ** 2
)
assert s.cancel(leading - expected_leading) == 0
assert s.Poly(exception, a).degree() == 11
assert (pair * transfer + D).applyfunc(s.cancel) == s.zeros(4, 2)


def matrix_data(matrix):
    return [[str(s.factor(entry)) for entry in row] for row in matrix.tolist()]


record = {
    "scope": "Actual interval transfer; q and target capacity a are indeterminate.",
    "source": "interior-mixed-symbol.json",
    "valid_interior": "a >= 7, q-a >= 1; actual capacities retain their parity.",
    "P": matrix_data(P),
    "Q": matrix_data(Q),
    "compatibility_E": matrix_data(E),
    "determinant": str(determinant),
    "exception_polynomial": str(exception),
    "exception_degree_in_a": 11,
    "leading_coefficient": str(leading),
    "check": {
        "actual_row_equation": True,
        "exception_degree": True,
        "positive_leading_factorization": True,
    },
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"output": str(output), "check": record["check"]}))
