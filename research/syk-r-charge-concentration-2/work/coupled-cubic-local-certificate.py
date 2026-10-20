"""Fix small rational cubic forms for the four-block wall candidate.

Run with:
    uv run --no-project sage -python <this file> --output <record.json>

Only local multiplication matrices are constructed. This script does not
construct or rank-test the degree-eleven wall coefficient on 35 variables.
"""

import argparse
import hashlib
import itertools
import json
import random
from pathlib import Path

from sage.all import QQ, matrix


def exterior_basis(n, degree):
    return [
        sum(1 << i for i in indices)
        for indices in itertools.combinations(range(n), degree)
    ]


def wedge_sign(left, right):
    if left & right:
        return 0
    parity = 0
    scan = left
    while scan:
        bit = scan & -scan
        parity ^= (right & (bit - 1)).bit_count() & 1
        scan -= bit
    return -1 if parity else 1


def multiplication_matrix(n, form, degree):
    source = exterior_basis(n, degree)
    target = exterior_basis(n, degree + 3)
    row_of = {mask: row for row, mask in enumerate(target)}
    result = matrix(QQ, len(target), len(source))
    for column, mask in enumerate(source):
        for coefficient_mask, coefficient in form:
            sign = wedge_sign(coefficient_mask, mask)
            if sign:
                result[row_of[coefficient_mask | mask], column] = (
                    sign * coefficient
                )
    return result


def local_record(n, seed):
    generator = random.Random(seed)
    form = [
        (mask, generator.randint(-3, 3))
        for mask in exterior_basis(n, 3)
    ]
    form = [(mask, value) for mask, value in form if value]
    rank_record = []
    for degree in range(4):
        operator = multiplication_matrix(n, form, degree)
        rank = int(operator.rank())
        rank_record.append(
            {
                "source_degree": degree,
                "row_count": operator.nrows(),
                "column_count": operator.ncols(),
                "rank_over_QQ": rank,
                "kernel_dimension": operator.ncols() - rank,
            }
        )
    expected = [0, 0, 0, {7: 28, 9: 4, 10: 1}[n]]
    actual = [entry["kernel_dimension"] for entry in rank_record]
    if actual != expected:
        raise AssertionError((n, seed, actual, expected))
    return {
        "dimension": n,
        "seed": seed,
        "coefficient_encoding": [
            "bit mask of increasing exterior support",
            "integer coefficient",
        ],
        "coefficient": form,
        "multiplication": rank_record,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    records = [
        local_record(7, 2026102107),
        local_record(9, 2026102109),
        local_record(10, 2026102110),
    ]
    output = {
        "status": "exact rational local rank certificate",
        "wall_rank_tested": False,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "local": records,
        "block_dimension": [7, 9, 9, 10],
        "nine_dimensional_form_reused_on_disjoint_blocks": True,
        "common_annihilator_first_degree": 12,
        "common_annihilator_dimension_in_degree_12": 28 * 4 * 4,
    }
    argument.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "local_kernel_dimension": {
                    str(record["dimension"]): [
                        row["kernel_dimension"]
                        for row in record["multiplication"]
                    ]
                    for record in records
                },
                "degree_12_common_annihilator": 28 * 4 * 4,
                "wall_rank_tested": False,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
