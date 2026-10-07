"""Exact certificate for one prescribed paired cubic and its quintic extension.

Run with uv run. No coefficient search is performed. Bit i denotes the i-th
generator in x_0,y_0,...,x_3,y_3,x,y order. All arithmetic is integral or rational.
"""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def add(left, right, scale=1):
    result = dict(left)
    for mask, value in right.items():
        result[mask] = result.get(mask, 0) + scale * value
    return {mask: value for mask, value in result.items() if value}


def wedge(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            if a & b:
                continue
            inversions = sum(
                (b & ((1 << i) - 1)).bit_count()
                for i in range(a.bit_length()) if a >> i & 1
            )
            mask = a | b
            result[mask] = result.get(mask, 0) + (-1) ** inversions * x * y
    return {mask: value for mask, value in result.items() if value}


def basis(n, degree):
    return [sum(1 << i for i in indices)
            for indices in combinations(range(n), degree)]


def matrix(form, n, degree):
    form_degree = next(iter(form)).bit_count()
    rows = basis(n, degree + form_degree)
    columns = basis(n, degree)
    row_index = {mask: i for i, mask in enumerate(rows)}
    result = [[0] * len(columns) for _ in rows]
    for j, mask in enumerate(columns):
        for target, value in wedge(form, {mask: 1}).items():
            result[row_index[target]][j] = value
    return rows, columns, result


def independent_rows(matrix):
    reduced = [[Fraction(value) for value in row] for row in matrix]
    labels = list(range(len(matrix)))
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next((i for i in range(rank, len(matrix))
                      if reduced[i][column]), None)
        if pivot is None:
            continue
        reduced[rank], reduced[pivot] = reduced[pivot], reduced[rank]
        labels[rank], labels[pivot] = labels[pivot], labels[rank]
        for i in range(rank + 1, len(matrix)):
            if reduced[i][column]:
                ratio = reduced[i][column] / reduced[rank][column]
                for j in range(column, len(matrix[0])):
                    reduced[i][j] -= ratio * reduced[rank][j]
        rank += 1
    return labels[:rank]


def determinant(matrix):
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for k in range(len(work) - 1):
        pivot_row = next((i for i in range(k, len(work)) if work[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            work[k], work[pivot_row] = work[pivot_row], work[k]
            sign *= -1
        pivot = work[k][k]
        for i in range(k + 1, len(work)):
            for j in range(k + 1, len(work)):
                numerator = pivot * work[i][j] - work[i][k] * work[k][j]
                assert numerator % previous == 0
                work[i][j] = numerator // previous
            work[i][k] = 0
        previous = pivot
    return sign * work[-1][-1]


def certificate(form, n, degree):
    rows, columns, entries = matrix(form, n, degree)
    selected = independent_rows(entries)
    assert len(selected) == len(columns)
    minor = [entries[i] for i in selected]
    value = determinant(minor)
    assert value
    return {
        "source_degree": degree,
        "source_masks": columns,
        "target_masks": [rows[i] for i in selected],
        "minor_size": len(columns),
        "determinant": value,
    }


def main():
    a = [1, 2, 3, 5]
    b = [7, 11, 13, 17]
    pairs = [{3 << (2 * i): 1} for i in range(4)]
    omega = {}
    cubic = {}
    for i in range(4):
        omega = add(omega, pairs[i])
        cubic = add(cubic, wedge(
            {1 << (2 * i): a[i]},
            add(pairs[(i + 1) % 4], pairs[(i + 2) % 4], -1),
        ))
        cubic = add(cubic, wedge(
            {1 << (2 * i + 1): b[i]},
            add(pairs[(i + 2) % 4], pairs[(i + 3) % 4], -1),
        ))
    lowering = {}
    for mask, value in cubic.items():
        for i in range(4):
            pair_mask = 3 << (2 * i)
            if mask & pair_mask == pair_mask:
                lowering = add(lowering, {mask ^ pair_mask: value})
    assert not lowering
    quintic = wedge(omega, cubic)
    xy = {3 << 8: 1}
    extension = add(quintic, wedge(xy, cubic))
    cycle = add(omega, xy, -1)
    assert not wedge(cubic, wedge(omega, omega))
    assert not wedge(extension, cycle)
    result = {
        "coordinate_order": ["x0", "y0", "x1", "y1", "x2", "y2", "x3", "y3", "x", "y"],
        "a": a,
        "b": b,
        "cubic_coefficients": sorted(cubic.items()),
        "quintic_coefficients": sorted(quintic.items()),
        "cubic_degree_two": certificate(cubic, 8, 2),
        "quintic_degree_one": certificate(quintic, 8, 1),
        "primitive": True,
        "cubic_times_omega_squared_zero": True,
        "extension_times_cycle_zero": True,
        "cycle_coefficients": sorted(cycle.items()),
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key]["determinant"] for key in
                      ("cubic_degree_two", "quintic_degree_one")}))


if __name__ == "__main__":
    main()
