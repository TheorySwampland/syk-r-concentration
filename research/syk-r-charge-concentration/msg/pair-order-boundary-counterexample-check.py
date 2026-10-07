"""Independent tuple-basis check of two prescribed exterior minors.

No author implementation is imported or read. No row search or rank scan occurs.
Run with uv run --no-project python <this file>.
"""

import hashlib
import itertools
import json
from pathlib import Path


def add(*forms):
    result = {}
    for form in forms:
        for term, coefficient in form.items():
            result[term] = result.get(term, 0) + coefficient
    return {term: coefficient for term, coefficient in result.items() if coefficient}


def scale(form, coefficient):
    return {term: coefficient * value for term, value in form.items() if coefficient * value}


def wedge(left, right):
    result = {}
    for first, a in left.items():
        for second, b in right.items():
            if set(first).intersection(second):
                continue
            sequence = first + second
            inversions = sum(
                sequence[i] > sequence[j]
                for i in range(len(sequence))
                for j in range(i + 1, len(sequence))
            )
            key = tuple(sorted(sequence))
            result[key] = result.get(key, 0) + (-1) ** inversions * a * b
    return {term: coefficient for term, coefficient in result.items() if coefficient}


def contract(form, coordinate):
    result = {}
    for term, coefficient in form.items():
        if coordinate in term:
            index = term.index(coordinate)
            key = term[:index] + term[index + 1:]
            result[key] = result.get(key, 0) + (-1) ** index * coefficient
    return {term: coefficient for term, coefficient in result.items() if coefficient}


def decode(mask):
    return tuple(i for i in range(10) if mask & (1 << i))


def encode(form):
    return sorted([[sum(1 << i for i in term), value] for term, value in form.items()])


def paired_member(form, pair_count, pair_degree):
    for term in form:
        occupancy = [len(set(term).intersection({2 * i, 2 * i + 1})) for i in range(pair_count)]
        if occupancy.count(2) != pair_degree or occupancy.count(1) != 1:
            return False
        if len(term) != 2 * pair_degree + 1 or max(term) >= 2 * pair_count:
            return False
    return bool(form)


def bareiss(matrix):
    matrix = [row[:] for row in matrix]
    size = len(matrix)
    assert size and all(len(row) == size for row in matrix)
    sign, previous = 1, 1
    for k in range(size - 1):
        if matrix[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, size) if matrix[i][k]), None)
            if pivot_row is None:
                return 0
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                matrix[i][j] = quotient
        for i in range(k + 1, size):
            matrix[i][k] = 0
        previous = pivot
    return sign * matrix[-1][-1]


# Reconstruct the forms entirely from the prescribed formula.
a = (1, 2, 3, 5)
b = (7, 11, 13, 17)
pairs = [{(2 * i, 2 * i + 1): 1} for i in range(5)]
omega = add(*pairs[:4])
A = {}
for i in range(4):
    x_part = wedge({(2 * i,): 1}, add(pairs[(i + 1) % 4], scale(pairs[(i + 2) % 4], -1)))
    y_part = wedge({(2 * i + 1,): 1}, add(pairs[(i + 2) % 4], scale(pairs[(i + 3) % 4], -1)))
    A = add(A, scale(x_part, a[i]), scale(y_part, b[i]))
D = wedge(omega, A)
C = add(D, wedge(pairs[4], A))
z = add(omega, scale(pairs[4], -1))
primitive = add(*(contract(contract(A, 2 * i), 2 * i + 1) for i in range(4)))

assert not primitive
assert not wedge(A, wedge(omega, omega))
assert not wedge(C, z)
assert z and paired_member(A, 4, 1) and paired_member(D, 4, 2) and paired_member(C, 5, 2)

# The author record supplies only the predeclared row selection to the check.
directory = Path(__file__).resolve().parent
evidence_path = directory / "pair-order-boundary-counterexample.json"
evidence_bytes = evidence_path.read_bytes()
evidence = json.loads(evidence_bytes)
checks = {}
for key, form, degree in (("cubic_degree_two", A, 2), ("quintic_degree_one", D, 1)):
    selected = evidence[key]
    columns = list(itertools.combinations(range(8), degree))
    assert columns == [decode(mask) for mask in selected["source_masks"]]
    rows = [decode(mask) for mask in selected["target_masks"]]
    assert len(rows) == len(set(rows)) == len(columns) == selected["minor_size"]
    assert all(len(row) == degree + (3 if degree == 2 else 5) for row in rows)
    images = [wedge(form, {column: 1}) for column in columns]
    matrix = [[column.get(row, 0) for column in images] for row in rows]
    determinant = bareiss(matrix)
    assert determinant == selected["determinant"] != 0
    checks[key] = {
        "size": len(rows),
        "determinant": determinant,
        "matrix_sha256": hashlib.sha256(json.dumps(matrix, separators=(",", ":")).encode()).hexdigest(),
        "rows": rows,
        "columns_are_all_lexicographic_tuples": True,
    }

# Coefficient agreement is checked only after independent reconstruction.
assert encode(A) == evidence["cubic_coefficients"]
assert encode(D) == evidence["quintic_coefficients"]
assert encode(z) == evidence["cycle_coefficients"]
result = {
    "status": "PASS",
    "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "author_record_sha256": hashlib.sha256(evidence_bytes).hexdigest(),
    "implementation": "Sorted tuples, concatenation inversion signs, fraction-free Bareiss determinant",
    "prescribed_minor_check": checks,
    "primitive_contraction_is_zero": not primitive,
    "A_times_omega_squared_is_zero": not wedge(A, wedge(omega, omega)),
    "C_times_cycle_is_zero": not wedge(C, z),
    "cycle_is_nonzero": bool(z),
    "paired_family_membership": {"A_B_4_1": paired_member(A, 4, 1), "D_B_4_2": paired_member(D, 4, 2), "C_B_5_2": paired_member(C, 5, 2)},
    "independent_coefficients_match_author_record": True,
}
(directory / "pair-order-boundary-counterexample-check.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "determinants": {name: item["determinant"] for name, item in checks.items()}, "primitive": not primitive, "literal_cycle": not wedge(C, z)}, indent=2))
