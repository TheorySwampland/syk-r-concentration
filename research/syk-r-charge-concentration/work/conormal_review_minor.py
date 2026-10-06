"""Check the six-term lower-regular witness without recomputing its nullspaces.

Run with uv run python <this-file>.
"""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def form(data):
    return {tuple(map(int, label)): Fraction(coefficient) for label, coefficient in data.items()}


def wedge(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if set(a) & set(b):
                continue
            sign = -1 if sum(i > j for i in a for j in b) % 2 else 1
            label = tuple(sorted(a + b))
            result[label] = result.get(label, 0) + sign * ca * cb
    return {label: coefficient for label, coefficient in result.items() if coefficient}


def determinant(matrix):
    result = Fraction(1)
    for column in range(len(matrix)):
        pivot = next((row for row in range(column, len(matrix)) if matrix[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            matrix[pivot], matrix[column] = matrix[column], matrix[pivot]
            result = -result
        diagonal = matrix[column][column]
        result *= diagonal
        for row in range(column + 1, len(matrix)):
            ratio = matrix[row][column] / diagonal
            for target in range(column + 1, len(matrix)):
                matrix[row][target] -= ratio * matrix[column][target]
    return result


data = json.loads(Path(__file__).with_name("conormal-product-check.json").read_text())["six_term"]
witness = data["lower_regular_witness"]
alpha, b = form(data["alpha"]), form(witness["B"])
assert not wedge(alpha, b)
columns = [wedge(b, {label: Fraction(1)}) for label in combinations(range(1, 10), 2)]
rows = [tuple(map(int, label)) for label in witness["minor_target_row_order"]]
assert len(rows) == len(set(rows)) == len(columns) == 36
minor = [[column.get(row, Fraction(0)) for column in columns] for row in rows]
det = determinant(minor)
assert det == witness["minor_determinant"] == 2**28
print(json.dumps({"alpha_wedge_B_zero": True, "minor_size": 36, "determinant": int(det)}))
