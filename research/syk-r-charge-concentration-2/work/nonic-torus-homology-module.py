"""Exact torus-weight modules for H = Ann(phi)/(phi) in seven variables.

Run:
    uv run --no-project python <this file> --output <record.json>

Importable API:
    local_module(weight, prime=32003)

The returned dictionary has basis_degree, basis_rep (literal exterior cycles),
and action[0..6] as sparse (output, input, coefficient) triples. Local actor
indices are exactly those of nonic-torus-quotient-constructor.py.
Only seven-variable matrices are constructed, with at most five monomials
in any one torus-weight/degree sector.
"""

import argparse
import hashlib
import itertools
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


LOCAL_NAME = ("1", "z", "p1", "p2", "p3", "u", "tau")
LOCAL_DEGREE = (0, 1, 2, 2, 2, 3, 4)
LOCAL_LIFT = (0, 1, 6, 24, 96, 84, 30)
LOCAL_PHI = ((7, 1), (25, 1), (97, 1), (42, 1), (84, 1))
COORDINATE_WEIGHT = ((0, 0), (1, 0), (-1, 0), (0, 1),
                     (0, -1), (-1, -1), (1, 1))
CANONICAL_WEIGHT = {
    "zero": (0, 0),
    "short": (1, 0),
    "long": (1, -1),
    "double_short": (2, 0),
}


def wedge_sign(left, right):
    if left & right:
        return 0
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left -= bit
    return -1 if parity else 1


def multiply(left, right):
    answer = Counter()
    for left_mask, left_value in left.items():
        for right_mask, right_value in right.items():
            sign = wedge_sign(left_mask, right_mask)
            if sign:
                answer[left_mask | right_mask] += (
                    sign * left_value * right_value
                )
    return {mask: value for mask, value in answer.items() if value}


def weight(mask):
    return tuple(
        sum(COORDINATE_WEIGHT[i][coordinate] for i in range(7)
            if mask & (1 << i))
        for coordinate in range(2)
    )


@lru_cache(maxsize=None)
def exterior_basis(degree, torus_weight):
    return tuple(
        mask for mask in range(128)
        if mask.bit_count() == degree and weight(mask) == torus_weight
    )


def rref(rows, column_count):
    rows = [[Fraction(value) for value in row] for row in rows]
    pivot = []
    next_row = 0
    for column in range(column_count):
        found = next(
            (i for i in range(next_row, len(rows)) if rows[i][column]),
            None,
        )
        if found is None:
            continue
        rows[next_row], rows[found] = rows[found], rows[next_row]
        scalar = rows[next_row][column]
        rows[next_row] = [value / scalar for value in rows[next_row]]
        for i in range(len(rows)):
            if i == next_row or not rows[i][column]:
                continue
            scalar = rows[i][column]
            rows[i] = [
                value - scalar * pivot_value
                for value, pivot_value in zip(rows[i], rows[next_row])
            ]
        pivot.append(column)
        next_row += 1
        if next_row == len(rows):
            break
    return rows, tuple(pivot)


def nullspace(rows, column_count):
    reduced, pivot = rref(rows, column_count)
    result = []
    for free in range(column_count):
        if free in pivot:
            continue
        vector = [Fraction(0)] * column_count
        vector[free] = Fraction(1)
        for row, column in enumerate(pivot):
            vector[column] = -reduced[row][free]
        result.append(vector)
    return result


def independent_columns(columns, row_count):
    rows = [
        [column[row] for column in columns]
        for row in range(row_count)
    ]
    _, pivot = rref(rows, len(columns))
    return [columns[i] for i in pivot]


def coordinates(columns, vector):
    count = len(columns)
    rows = [
        [column[row] for column in columns] + [value]
        for row, value in enumerate(vector)
    ]
    reduced, pivot = rref(rows, count)
    if len(pivot) != count:
        raise AssertionError("Dependent coordinate columns")
    if any(all(value == 0 for value in row[:count]) and row[count]
           for row in reduced):
        raise AssertionError("Vector outside the local cycle space")
    answer = [Fraction(0)] * count
    for row, column in enumerate(pivot):
        answer[column] = reduced[row][count]
    return answer


@lru_cache(maxsize=None)
def sector(degree, torus_weight):
    """Exact rational cycle, boundary, and homology representatives."""
    basis = exterior_basis(degree, torus_weight)
    target = exterior_basis(degree + 3, torus_weight)
    outgoing = [
        multiply(dict(LOCAL_PHI), {mask: Fraction(1)})
        for mask in basis
    ]
    matrix = [
        [column.get(mask, Fraction(0)) for column in outgoing]
        for mask in target
    ]
    cycle = nullspace(matrix, len(basis))
    incoming = [
        multiply(dict(LOCAL_PHI), {mask: Fraction(1)})
        for mask in exterior_basis(degree - 3, torus_weight)
    ]
    boundary = independent_columns(
        [[column.get(mask, Fraction(0)) for mask in basis]
         for column in incoming],
        len(basis),
    )
    spanning = list(boundary)
    homology = []
    for vector in cycle:
        enlarged = independent_columns(spanning + [vector], len(basis))
        if len(enlarged) > len(spanning):
            spanning.append(vector)
            homology.append(vector)
    assert len(spanning) == len(cycle)
    for vector in spanning:
        form = {mask: value for mask, value in zip(basis, vector) if value}
        assert not multiply(dict(LOCAL_PHI), form)
    return {
        "exterior_basis": basis,
        "boundary": tuple(tuple(v) for v in boundary),
        "homology": tuple(tuple(v) for v in homology),
        "outgoing_rank": len(basis) - len(cycle),
    }


def modular(value, prime):
    value = Fraction(value)
    return (value.numerator * pow(value.denominator, -1, prime)) % prime


def rational_encoding(value):
    value = Fraction(value)
    return [value.numerator, value.denominator]


def modular_rank(rows, column_count, prime):
    rows = [[value % prime for value in row] for row in rows]
    next_row = 0
    for column in range(column_count):
        found = next(
            (i for i in range(next_row, len(rows)) if rows[i][column]),
            None,
        )
        if found is None:
            continue
        rows[next_row], rows[found] = rows[found], rows[next_row]
        scalar = pow(rows[next_row][column], -1, prime)
        rows[next_row] = [value * scalar % prime for value in rows[next_row]]
        for i in range(next_row + 1, len(rows)):
            scalar = rows[i][column]
            if scalar:
                rows[i] = [
                    (value - scalar * pivot_value) % prime
                    for value, pivot_value in zip(rows[i], rows[next_row])
                ]
        next_row += 1
        if next_row == len(rows):
            break
    return next_row


def local_module(torus_weight, prime=32003):
    """Return all homology states at one T2 weight and physical actor actions."""
    torus_weight = tuple(torus_weight)
    states = []
    offset = {}
    for degree in range(8):
        local = sector(degree, torus_weight)
        offset[degree] = len(states)
        for vector in local["homology"]:
            states.append((
                degree,
                {mask: value for mask, value in
                 zip(local["exterior_basis"], vector) if value},
            ))
    action = []
    action_qq = []
    for lift, actor_degree in zip(LOCAL_LIFT, LOCAL_DEGREE):
        entries = []
        exact_entries = []
        for source_index, (degree, representative) in enumerate(states):
            physical = multiply({lift: Fraction(1)}, representative)
            target_degree = degree + actor_degree
            target = sector(target_degree, torus_weight)
            target_vector = [
                physical.get(mask, Fraction(0))
                for mask in target["exterior_basis"]
            ]
            assert all(mask in target["exterior_basis"] for mask in physical)
            column_basis = target["boundary"] + target["homology"]
            coordinate = coordinates(column_basis, target_vector)
            for target_local, value in enumerate(
                coordinate[len(target["boundary"]):]
            ):
                if value:
                    exact_entries.append([
                        offset[target_degree] + target_local,
                        source_index,
                        *rational_encoding(value),
                    ])
                    entries.append([
                        offset[target_degree] + target_local,
                        source_index,
                        modular(value, prime),
                    ])
        action.append(entries)
        action_qq.append(exact_entries)
    degree_list = [degree for degree, _ in states]
    assert all(degree in (3, 4) for degree in degree_list)
    assert action[0] == [[i, i, 1] for i in range(len(states))]
    assert all(not entry for entry in action[2:])
    z_matrix = [
        [Fraction(0) for _ in states]
        for _ in states
    ]
    for row, column, numerator, denominator in action_qq[1]:
        z_matrix[row][column] = Fraction(numerator, denominator)
    _, z_pivot = rref(z_matrix, len(states))
    z_modular = [
        [modular(value, prime) for value in row]
        for row in z_matrix
    ]
    return {
        "weight": list(torus_weight),
        "prime": prime,
        "basis_degree": degree_list,
        "free_rank_polynomial": [
            sector(degree, torus_weight)["outgoing_rank"]
            for degree in range(8)
        ],
        "basis_rep": [
            [[mask, modular(value, prime)] for mask, value in sorted(form.items())]
            for _, form in states
        ],
        "basis_rep_QQ": [
            [[mask, *rational_encoding(value)] for mask, value in sorted(form.items())]
            for _, form in states
        ],
        "action": action,
        "action_QQ": action_qq,
        "z_rank": modular_rank(z_modular, len(states), prime),
        "z_rank_QQ": len(z_pivot),
        "action_encoding": "(output_state, input_state, coefficient_mod_prime)",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=32003)
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    all_weight = sorted({weight(mask) for mask in range(128)})
    modules = [local_module(value, argument.prime) for value in all_weight]
    modules = [module for module in modules if module["basis_degree"]]
    hilbert = [
        sum(module["basis_degree"].count(degree) for module in modules)
        for degree in range(8)
    ]
    outgoing_rank = [
        sum(sector(degree, value)["outgoing_rank"] for value in all_weight)
        for degree in range(8)
    ]
    assert hilbert == [0, 0, 0, 27, 27, 0, 0, 0]
    assert outgoing_rank == [1, 7, 21, 7, 1, 0, 0, 0]
    canonical = {
        name: local_module(value, argument.prime)
        for name, value in CANONICAL_WEIGHT.items()
    }
    record = {
        "status": "exact rational local homology constructor with finite-field actions",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "coordinate_name": ["z", "x1", "y1", "x2", "y2", "x3", "y3"],
        "coordinate_weight": COORDINATE_WEIGHT,
        "local_phi": LOCAL_PHI,
        "actor_name": LOCAL_NAME,
        "actor_degree": LOCAL_DEGREE,
        "actor_lift": LOCAL_LIFT,
        "prime": argument.prime,
        "local_outgoing_rank": outgoing_rank,
        "homology_hilbert": hilbert,
        "homology_weight_count": len(modules),
        "canonical": canonical,
        "all_weight_module": modules,
        "full_physical_boundary_rank_tested": False,
    }
    argument.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({
        "homology_hilbert": hilbert,
        "canonical_weight_dimension_z_rank": {
            name: [module["basis_degree"].count(3),
                   module["basis_degree"].count(4), module["z_rank"]]
            for name, module in canonical.items()
        },
        "homology_weight_count": len(modules),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
