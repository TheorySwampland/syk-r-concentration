"""Necessary isolated-weight gate for selected torus symmetry breaks.

Run:
    uv run --no-project python <this file> --output <record.json>

No multiplication matrix is constructed. Relations define a connected
subtorus, so quotient-weight equality is tested modulo the rational span
of the relation lattice, including its saturation.
"""

import argparse
import itertools
import json
from fractions import Fraction
from math import comb, lcm
from pathlib import Path


SHORT = ((1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1))
LONG = ((1, -1), (2, 1), (-1, 1), (1, 2), (-2, -1), (-1, -2))
DOUBLE = tuple((2 * a, 2 * b) for a, b in SHORT)
LOCAL = (
    [((0, 0), 0)]
    + [(value, 1) for value in SHORT]
    + [(value, 2) for value in LONG]
    + [(value, 3) for value in DOUBLE]
)


def flattened(block, spectator=0):
    return tuple(value for weight in block for value in weight) + (spectator,)


def relation(*block, spectator=0):
    assert len(block) == 4
    return flattened(block, spectator)


def full_support():
    answer = []
    for local in itertools.product(LOCAL, repeat=4):
        minimum = sum(value[1] for value in local)
        for spectator in (-1, 0, 1):
            if minimum + abs(spectator) <= 11:
                answer.append(flattened([value[0] for value in local], spectator))
    return answer


def obstruction_weight():
    result = {}
    for double_count, spectator_set, label in (
        (2, (0,), "two_double_two_long"),
        (1, (-1, 1), "one_double_three_long"),
        (0, (0,), "four_long"),
    ):
        for double_position in itertools.combinations(range(4), double_count):
            local = [
                DOUBLE if index in double_position else LONG
                for index in range(4)
            ]
            for block in itertools.product(*local):
                for spectator in spectator_set:
                    weight = flattened(block, spectator)
                    assert weight not in result
                    result[weight] = label
    return result


def quotient_functional(relations):
    """Integral linear coordinates on the quotient by the saturated lattice."""
    rows = [[Fraction(value) for value in row] for row in relations]
    next_row = 0
    pivot = []
    for column in range(9):
        found = next(
            (index for index in range(next_row, len(rows))
             if rows[index][column]),
            None,
        )
        if found is None:
            continue
        rows[next_row], rows[found] = rows[found], rows[next_row]
        scalar = rows[next_row][column]
        rows[next_row] = [value / scalar for value in rows[next_row]]
        for index in range(len(rows)):
            if index == next_row:
                continue
            scalar = rows[index][column]
            rows[index] = [
                value - scalar * lead
                for value, lead in zip(rows[index], rows[next_row])
            ]
        pivot.append(column)
        next_row += 1
        if next_row == len(rows):
            break
    if next_row != len(rows):
        raise ValueError("Dependent relation list")
    result = []
    for column in range(9):
        if column in pivot:
            continue
        form = [Fraction(0)] * 9
        form[column] = Fraction(1)
        for index, pivot_column in enumerate(pivot):
            form[pivot_column] = -rows[index][column]
        denominator = lcm(*(value.denominator for value in form))
        result.append(tuple(
            (index, int(value * denominator))
            for index, value in enumerate(form) if value
        ))
    return result


def quotient_key(weight, functional):
    return tuple(
        sum(weight[index] * value for index, value in form)
        for form in functional
    )


def census(name, relations, support, obstruction):
    functional = quotient_functional(relations)
    obstruction_key = {
        weight: quotient_key(weight, functional) for weight in obstruction
    }
    fiber_count = dict.fromkeys(obstruction_key.values(), 0)
    for weight in support:
        key = quotient_key(weight, functional)
        if key in fiber_count and fiber_count[key] < 2:
            fiber_count[key] += 1
    by_kind = {
        "two_double_two_long": 0,
        "one_double_three_long": 0,
        "four_long": 0,
    }
    for weight, kind in obstruction.items():
        if fiber_count[obstruction_key[weight]] == 1:
            by_kind[kind] += 1
    total = sum(by_kind.values())
    return {
        "name": name,
        "relation_rank": len(relations),
        "retained_torus_rank": 9 - len(relations),
        "relation": relations,
        "quotient_functional": functional,
        "forced_isolated_kernel_by_kind": by_kind,
        "forced_isolated_kernel": total,
        "excluded_by_cohomology_budget_454": total > 454,
        "passing_this_necessary_gate_is_not_a_rank_certificate": True,
    }


def candidate():
    zero, short, other_short, long = (0, 0), (1, 0), (0, 1), (1, -1)
    ab = relation(short, short, zero, zero)
    ac = relation(short, zero, short, zero)
    cd = relation(zero, zero, short, short)
    pair_second = relation(other_short, other_short, zero, zero)
    break_a_first = relation(short, zero, zero, zero)
    break_a_second = relation(other_short, zero, zero, zero)
    return [
        ("disjoint_short_pair", [ab, cd]),
        ("three_block_short_chain", [ab, ac]),
        ("full_pair_diagonal", [ab, pair_second]),
        ("full_pair_sheared", [ab, relation(other_short, long, zero, zero)]),
        ("full_pair_dilated", [
            ab, relation(other_short, (0, 2), zero, zero),
        ]),
        ("full_pair_diagonal_with_spectator", [
            ab, relation(other_short, other_short, zero, zero, spectator=1),
        ]),
        ("two_short_pair_with_spectator", [
            relation(short, short, zero, zero, spectator=1),
            relation(zero, zero, short, short, spectator=1),
        ]),
        ("three_block_one_full_projection", [
            ab, relation(other_short, zero, short, zero),
        ]),
        ("four_block_full_diagonal", [
            relation(short, short, short, short),
            relation(other_short, other_short, other_short, other_short),
        ]),
        ("four_block_rotated_diagonal", [
            relation(short, short, short, short),
            relation(other_short, other_short, (-1, -1), (-1, -1)),
        ]),
        ("overlapping_three_block_full_projection", [
            relation(short, short, short, zero),
            relation(zero, other_short, other_short, short),
        ]),
        ("full_one_block_and_short_second", [
            break_a_first, break_a_second,
            relation(zero, short, zero, zero),
        ]),
        ("full_pair_diagonal_and_spectator", [
            ab, pair_second, relation(zero, zero, zero, zero, spectator=1),
        ]),
        ("full_one_block_and_short_coupled_pair", [
            break_a_first, break_a_second, cd,
        ]),
    ]


def polynomial_product(*polynomials):
    answer = [1]
    for polynomial in polynomials:
        product = [0] * (len(answer) + len(polynomial) - 1)
        for i, value in enumerate(answer):
            for j, other in enumerate(polynomial):
                product[i + j] += value * other
        answer = product
    return answer


def rank_six_dimension_gate():
    """Drop the whole first local torus and one short direction in the second."""
    first = [comb(7, degree) for degree in range(8)]
    neutral_three = [1, 3, 3, 1]
    partial = {
        0: polynomial_product(neutral_three, [1, 0, 4, 0, 1]),
        1: polynomial_product(neutral_three, [0, 2, 0, 2]),
        2: polynomial_product(neutral_three, [0, 0, 1]),
    }
    local = {
        "zero": [1, 1, 3, 5, 5, 3, 1, 1],
        "short": [0, 1, 2, 3, 3, 2, 1, 0],
        "long": [0, 0, 1, 1, 1, 1, 0, 0],
        "double": [0, 0, 0, 1, 1, 0, 0, 0],
    }
    spectator = {0: [1, 1, 1, 1], 1: [0, 1, 1]}
    rows = []
    for charge in range(3):
        for pair in itertools.combinations_with_replacement(local, 2):
            for spectator_weight in range(2):
                polynomial = polynomial_product(
                    first, partial[charge], local[pair[0]], local[pair[1]],
                    spectator[spectator_weight],
                )
                rows.append({
                    "partial_block_absolute_charge": charge,
                    "remaining_local_type": pair,
                    "spectator_absolute_weight": spectator_weight,
                    "source_dimension": polynomial[11],
                })
    rows.sort(key=lambda row: row["source_dimension"], reverse=True)
    invariant = polynomial_product(
        first, partial[0], local["zero"], local["zero"], spectator[0],
    )
    return {
        "retained_torus_rank": 6,
        "physical_invariant_six_form_dimension": invariant[6],
        "weight_type_case_count": len(rows),
        "largest_source_dimension": rows[0]["source_dimension"],
        "all_type_dimension": rows,
        "matrix_allocated": False,
        "known_long_double_frobenius_parity_lower_bound": 396,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    support = full_support()
    obstruction = obstruction_weight()
    assert len(obstruction) == 19440
    assert set(obstruction).issubset(support)
    rows = []
    for name, relations in candidate():
        row = census(name, relations, support, obstruction)
        rows.append(row)
        print(name, row["forced_isolated_kernel_by_kind"],
              "total =", row["forced_isolated_kernel"], flush=True)
    result = {
        "status": "necessary isolated-weight census; no multiplication matrix",
        "full_T9_degree_11_support_count": len(support),
        "original_obstruction_weight_count": len(obstruction),
        "cohomology_budget_after_parity": 454,
        "candidate": rows,
        "full_one_block_and_short_second_resource_gate": rank_six_dimension_gate(),
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
