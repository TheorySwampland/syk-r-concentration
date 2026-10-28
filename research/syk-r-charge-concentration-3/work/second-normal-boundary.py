"""Extreme odd second-normal row, with q indeterminate.

Run from the repository root with uv run --with sympy.
Saved first lifts are reused; their checks are not rerun.
"""

from pathlib import Path
import json

base = Path("research/syk-r-charge-concentration-3")
exec((base / "check/odd_mixed_second.py").read_text().split("\nX0=")[0])
saved = json.loads((base / "check/odd_mixed_second.json").read_text())


def matrix(data):
    return s.Matrix([[s.sympify(x, locals={"q": q}) for x in row] for row in data])


X0 = s.Matrix([[0, 1], [1, 0], [0, 0], [q * q / 4, 0]])
XD = matrix(saved["first_D_correction"])
graph = matrix(saved["graph"])
raw = ((DD(1, 0, 2) * X0 + DD(1, 1, 1) * XD) * graph).applyfunc(can)
old = DD(1, 2, 0)
expected = (
    q**2 * (103*q**5 + 242*q**4 + 160*q**3 - 7*q**2 - 50*q - 16)
    / (96*(q+1)*(q+2)*(q+3)*(2*q+1))
)
assert can(raw[-1] - expected) == 0
assert old[-2:, :] == s.zeros(2, 4)
record = {
    "scope": "q=2s+1 >= 5; q kept indeterminate",
    "row": RR(1, 2),
    "old_matrix": [[str(x) for x in row] for row in old.tolist()],
    "corrected_graph_column": [str(x) for x in raw],
    "nonzero_last_odd_coordinate": str(can(expected)),
    "check": {"last_odd_formula": True, "old_odd_rows_zero": True},
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps({"output": str(output), "check": record["check"]}))
