"""Certify a small local quadratic model for the coupled cubic ideal.

Run with:
    uv run --no-project sage -python <this file> --output <record.json>

The script constructs only local exterior matrices and truncated four-variable
Koszul blocks. It never constructs the physical wall matrix.
"""

import argparse
from collections import Counter
import hashlib
import itertools
import json
from pathlib import Path
import random

from sage.all import GF, QQ, matrix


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


def wedge(left, right):
    result = Counter()
    for a, x in left.items():
        for b, y in right.items():
            sign = wedge_sign(a, b)
            if sign:
                result[a | b] += sign * x * y
    return {a: x for a, x in result.items() if x}


def multiplication_matrix(n, form, degree, form_degree):
    source = exterior_basis(n, degree)
    target = exterior_basis(n, degree + form_degree)
    row_of = {mask: row for row, mask in enumerate(target)}
    result = matrix(QQ, len(target), len(source))
    for column, mask in enumerate(source):
        for support, coefficient in form.items():
            sign = wedge_sign(support, mask)
            if sign:
                result[row_of[support | mask], column] = sign * coefficient
    return result


def local_jordan(record):
    n = record["dimension"]
    cubic = dict(record["coefficient"])
    socle = n - 3
    hilbert = {
        7: [1, 7, 21, 7, 1],
        9: [1, 9, 36, 80, 36, 9, 1],
        10: [1, 10, 45, 119, 119, 45, 10, 1],
    }[n]
    seed = 2026102200 + n
    generator = random.Random(seed)
    quadratic = {
        support: generator.choice([-3, -2, -1, 1, 2, 3])
        for support in exterior_basis(n, 2)
    }
    rank = {(degree, 0): value for degree, value in enumerate(hilbert)}
    power = {0: 1}
    certificate = []
    for exponent in range(1, socle // 2 + 1):
        power = wedge(power, quadratic)
        form = wedge(cubic, power)
        for degree in range(socle - 2 * exponent + 1):
            operator = multiplication_matrix(
                n, form, degree, 3 + 2 * exponent
            )
            value = int(operator.rank())
            rank[degree, exponent] = value
            certificate.append(
                {
                    "source_degree": degree,
                    "quadratic_power": exponent,
                    "row_count": operator.nrows(),
                    "column_count": operator.ncols(),
                    "rank_over_QQ": value,
                }
            )

    def get_rank(degree, exponent):
        return rank.get((degree, exponent), 0)

    barcode = []
    for start in range(socle + 1):
        for end in range(start, socle + 1, 2):
            length = (end - start) // 2 + 1
            multiplicity = (
                get_rank(start, length - 1)
                - get_rank(start - 2, length)
                - get_rank(start, length)
                + get_rank(start - 2, length + 1)
            )
            if multiplicity < 0:
                raise AssertionError((n, start, end, multiplicity))
            if multiplicity:
                barcode.append(
                    {
                        "start_degree": start,
                        "length": length,
                        "multiplicity": multiplicity,
                    }
                )
    recovered = [
        sum(
            bar["multiplicity"]
            for bar in barcode
            if bar["start_degree"] <= degree
            <= bar["start_degree"] + 2 * (bar["length"] - 1)
            and (degree - bar["start_degree"]) % 2 == 0
        )
        for degree in range(socle + 1)
    ]
    if recovered != hilbert:
        raise AssertionError((n, recovered, hilbert))
    return {
        "dimension": n,
        "quadratic_seed": seed,
        "quadratic_coefficient": sorted(quadratic.items()),
        "hilbert": hilbert,
        "power_rank": certificate,
        "graded_jordan_barcode": barcode,
    }


def tensor_strings(left, right):
    result = Counter()
    for (start, length), multiplicity in left.items():
        for (other_start, other_length), other_multiplicity in right.items():
            for index in range(min(length, other_length)):
                result[
                    start + other_start + 2 * index,
                    length + other_length - 1 - 2 * index,
                ] += multiplicity * other_multiplicity
    return result


def monomials(length, degree):
    return [
        exponent
        for exponent in itertools.product(*(range(value) for value in length))
        if sum(exponent) == degree
    ]


def koszul_block(length, source_degree, coefficient, field):
    source_monomial = monomials(length, source_degree)
    target_monomial = monomials(length, source_degree + 4)
    source_pair = list(itertools.combinations(range(4), 2))
    target_triple = list(itertools.combinations(range(4), 3))
    source = list(itertools.product(source_pair, source_monomial))
    target = list(itertools.product(target_triple, target_monomial))
    row_of = {value: index for index, value in enumerate(target)}
    operator = matrix(field, len(target), len(source))
    for column, (pair, exponent) in enumerate(source):
        for index in range(4):
            if index in pair:
                continue
            triple = tuple(sorted((*pair, index)))
            sign = -1 if sum(value < index for value in pair) % 2 else 1
            for shift, value in coefficient[index]:
                output = tuple(a + b for a, b in zip(exponent, shift))
                if any(a >= b for a, b in zip(output, length)):
                    continue
                operator[row_of[triple, output], column] += sign * value
    return operator


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    argument = parser.parse_args()
    local_source = (
        Path(__file__).parent / "coupled-cubic-local-certificate.json"
    )
    input_record = json.loads(local_source.read_text())
    local = [local_jordan(record) for record in input_record["local"]]
    local_of = {record["dimension"]: record for record in local}
    block_dimension = [7, 9, 9, 10]
    bars = [
        {
            (bar["start_degree"], bar["length"]): bar["multiplicity"]
            for bar in local_of[n]["graded_jordan_barcode"]
        }
        for n in block_dimension
    ]
    total_string = {(0, 1): 1}
    for item in bars:
        total_string = tensor_strings(total_string, item)
    source_dimension = 0
    fourth_power_kernel = 0
    kernel_string = []
    for (start, length), multiplicity in sorted(total_string.items()):
        end = start + 2 * (length - 1)
        if start <= 6 <= end and (6 - start) % 2 == 0:
            source_dimension += multiplicity
            if end < 14:
                fourth_power_kernel += multiplicity
                kernel_string.append(
                    {
                        "start_degree": start,
                        "length": length,
                        "multiplicity": multiplicity,
                    }
                )

    truncated_type = Counter()
    for combination in itertools.product(*(list(item.items()) for item in bars)):
        start = sum(key[0] for key, _ in combination)
        if start > 6 or start % 2:
            continue
        length = tuple(key[1] for key, _ in combination)
        multiplicity = 1
        for _, value in combination:
            multiplicity *= value
        degree = (6 - start) // 2
        if monomials(length, degree):
            truncated_type[length, degree] += multiplicity

    quartic_seed = 2026102235
    generator = random.Random(quartic_seed)
    quartic_support = [
        exponent
        for exponent in itertools.product(range(5), repeat=4)
        if sum(exponent) == 4
    ]
    coefficient = [
        [
            (exponent, generator.choice([-3, -2, -1, 1, 2, 3]))
            for exponent in quartic_support
        ]
        for _ in range(4)
    ]
    prime = 65521
    field = GF(prime)
    block_record = []
    rank_lower = kernel_upper = total_source = 0
    for (length, degree), multiplicity in sorted(truncated_type.items()):
        operator = koszul_block(length, degree, coefficient, field)
        value = int(operator.rank())
        source = operator.ncols()
        nullity = source - value
        rank_lower += multiplicity * value
        kernel_upper += multiplicity * nullity
        total_source += multiplicity * source
        block_record.append(
            {
                "truncation_length": length,
                "polynomial_source_degree": degree,
                "multiplicity": multiplicity,
                "row_count": operator.nrows(),
                "column_count": source,
                "rank_mod_prime": value,
                "kernel_upper_over_QQ": nullity,
            }
        )
    if total_source != 6 * source_dimension:
        raise AssertionError((total_source, source_dimension))
    result = {
        "status": "local exact Jordan and finite-field quotient Koszul certificate",
        "wall_matrix_constructed": False,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "local_cubic_source_sha256": hashlib.sha256(
            local_source.read_bytes()
        ).hexdigest(),
        "local_quadratic": local,
        "block_dimension": block_dimension,
        "sum_quadratic_fourth_power": {
            "source_degree": 6,
            "target_degree": 14,
            "source_dimension": source_dimension,
            "exact_kernel_dimension": fourth_power_kernel,
            "kernel_string": kernel_string,
        },
        "quartic_koszul": {
            "seed": quartic_seed,
            "prime": prime,
            "coefficient": coefficient,
            "block_count": len(block_record),
            "largest_row_count": max(row["row_count"] for row in block_record),
            "largest_column_count": max(
                row["column_count"] for row in block_record
            ),
            "source_dimension": total_source,
            "rank_lower_over_QQ": rank_lower,
            "kernel_upper_over_QQ": kernel_upper,
            "block": block_record,
        },
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "L4_kernel": fourth_power_kernel,
                "free_Koszul_source": total_source,
                "free_Koszul_rank_lower": rank_lower,
                "free_Koszul_kernel_upper": kernel_upper,
                "block_count": len(block_record),
                "largest_block": [
                    result["quartic_koszul"]["largest_row_count"],
                    result["quartic_koszul"]["largest_column_count"],
                ],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
