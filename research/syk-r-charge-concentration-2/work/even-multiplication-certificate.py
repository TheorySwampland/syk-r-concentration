"""Certify four cubic multipliers in a ten-variable squarezero algebra.

Run:
    uv run --no-project python <this file> --output <record.json>

The full-rank matrix gives a characteristic-zero open-condition witness for
four paired six-forms on 31 physical variables. It certifies multiplication
with coefficient degree five, and hence the corresponding formal Koszul map.
It does not certify the transfer from that formal map to a nonic wall map.
"""

import argparse
import hashlib
import itertools
import json
import math
import random
from pathlib import Path


def basis(variable_count, degree):
    return [
        sum(1 << index for index in subset)
        for subset in itertools.combinations(range(variable_count), degree)
    ]


def rank_certificate(matrix, row_label, prime):
    """Return rank and a nonzero minor in the order of selected original rows."""
    pivot_count = 0
    determinant = 1
    selected_row = []
    for column in range(len(matrix[0])):
        pivot = next(
            (
                row
                for row in range(pivot_count, len(matrix))
                if matrix[row][column]
            ),
            None,
        )
        if pivot is None:
            continue
        matrix[pivot_count], matrix[pivot] = matrix[pivot], matrix[pivot_count]
        row_label[pivot_count], row_label[pivot] = (
            row_label[pivot],
            row_label[pivot_count],
        )
        selected_row.append(row_label[pivot_count])
        value = matrix[pivot_count][column]
        determinant = determinant * value % prime
        inverse = pow(value, -1, prime)
        pivot_tail = [
            value * inverse % prime for value in matrix[pivot_count][column:]
        ]
        matrix[pivot_count][column:] = pivot_tail
        for row in range(pivot_count + 1, len(matrix)):
            multiplier = matrix[row][column]
            if multiplier:
                matrix[row][column:] = [
                    (value - multiplier * entry) % prime
                    for value, entry in zip(matrix[row][column:], pivot_tail)
                ]
        pivot_count += 1
    return pivot_count, selected_row, determinant


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    prime = 32003
    assert all(prime % divisor for divisor in range(2, math.isqrt(prime) + 1))
    variable_count = 10
    source = basis(variable_count, 2)
    target = basis(variable_count, 5)
    multiplier = basis(variable_count, 3)
    target_index = {mask: index for index, mask in enumerate(target)}
    seed = 20261020
    generator = random.Random(seed)
    coefficient = [
        [generator.randrange(prime) for _ in multiplier] for _ in range(4)
    ]
    operator = [[0] * (4 * len(source)) for _ in target]
    for block, values in enumerate(coefficient):
        for column, source_mask in enumerate(source):
            for multiplier_mask, value in zip(multiplier, values):
                if not source_mask & multiplier_mask:
                    operator[target_index[source_mask | multiplier_mask]][
                        block * len(source) + column
                    ] = value
    rank, pivot_row, determinant = rank_certificate(
        operator, list(target), prime
    )
    assert rank == 180
    record = {
        "status": "full column rank over a prime field",
        "prime": prime,
        "variable_count": variable_count,
        "multiplier_degree": 3,
        "coefficient_degree": 2,
        "multiplier_count": 4,
        "row_count": len(target),
        "column_count": 4 * len(source),
        "rank": rank,
        "seed": seed,
        "basis_order": "itertools.combinations(range(10), degree)",
        "multiplier_mask": multiplier,
        "multiplier_coefficient": coefficient,
        "selected_minor_row_mask": pivot_row,
        "selected_minor_determinant_mod_prime": determinant,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "actual_nonic_wall_tested": False,
    }
    argument.output.write_text(json.dumps(record, indent=2) + "\n")
    print(
        json.dumps(
            {
                key: record[key]
                for key in (
                    "prime",
                    "row_count",
                    "column_count",
                    "rank",
                    "selected_minor_determinant_mod_prime",
                    "actual_nonic_wall_tested",
                )
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
