"""Probe one actual nonic wall weight block with full physical multipliers.

Run:
    uv run --no-project sage -python <this file> \
        --type long long double_short double_short --spectator zero \
        --output <record.json>

Every multiplier coordinate in (Lambda^6 C^31)^T is available. The fixed
coefficient record is shared by every invocation; no quotient lift section
is substituted for the 1635-dimensional physical multiplier space.
"""

import argparse
import hashlib
import itertools
import json
import math
import random
import struct
import time
from collections import Counter
from pathlib import Path

from sage.all import GF, matrix


PRIME = 32003
SEED = 2026102131091635
FULL_MASK = (1 << 31) - 1
LOCAL_WEIGHT = (
    (0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1)
)
TYPE_WEIGHT = {
    "zero": (0, 0),
    "short": (1, 0),
    "long": (1, -1),
    "double_short": (2, 0),
}
LOCAL_PHI = ((7, 1), (25, 1), (97, 1), (42, 1), (84, 1))


def mask_weight(mask):
    return tuple(
        sum(
            LOCAL_WEIGHT[index][coordinate]
            for index in range(7)
            if mask >> index & 1
        )
        for coordinate in range(2)
    )


def local_basis(weight):
    return [
        mask for mask in range(128)
        if mask_weight(mask) == tuple(weight)
    ]


def physical_basis(weight, degree):
    """Return increasing global monomial masks at the specified T^9 weight."""
    local = [local_basis(weight[2 * index:2 * index + 2]) for index in range(4)]
    spectator_weight = weight[8]
    spectator = [
        mask for mask in range(8)
        if (mask & 1 != 0) - (mask & 2 != 0) == spectator_weight
    ]
    result = []
    for block in itertools.product(*local):
        occupied = sum(mask.bit_count() for mask in block)
        for tail in spectator:
            if occupied + tail.bit_count() == degree:
                result.append(
                    sum(mask << (7 * index) for index, mask in enumerate(block))
                    | (tail << 28)
                )
    return sorted(result)


def sign_mask(left):
    result = 0
    while left:
        bit = left & -left
        result ^= bit - 1
        left -= bit
    return result


def wedge_sign(left, right):
    if left & right:
        return 0
    return -1 if (sign_mask(left) & right).bit_count() & 1 else 1


def mask_digest(masks):
    digest = hashlib.sha256()
    for mask in masks:
        digest.update(struct.pack("<I", mask))
    return digest.hexdigest()


def coefficient_record(path):
    multiplier_basis = physical_basis([0] * 9, 6)
    if len(multiplier_basis) != 1635:
        raise AssertionError(("physical multiplier dimension", len(multiplier_basis)))
    if path.exists():
        record = json.loads(path.read_text())
        if (
            record["seed"] != SEED
            or record["generation_modulus"] != PRIME
            or record["multiplier_basis_sha256"] != mask_digest(multiplier_basis)
        ):
            raise AssertionError("Existing coefficient record has different parameters.")
        return record
    generator = random.Random(SEED)
    multiplier = [
        [[mask, generator.randrange(PRIME)] for mask in multiplier_basis]
        for _ in range(4)
    ]
    coefficient = Counter()
    for block, form in enumerate(multiplier):
        for local_mask, local_value in LOCAL_PHI:
            cubic_mask = local_mask << (7 * block)
            for mask, value in form:
                sign = wedge_sign(cubic_mask, mask)
                if sign and value:
                    coefficient[cubic_mask | mask] += sign * local_value * value
    coefficient = [
        [mask, value]
        for mask, value in sorted(coefficient.items())
        if value
    ]
    if any(mask.bit_count() != 9 for mask, _ in coefficient):
        raise AssertionError("The physical coefficient is not homogeneous of degree nine.")
    record = {
        "status": "fixed actual nonic coefficient with full torus-invariant six-form multipliers",
        "seed": SEED,
        "generation_modulus": PRIME,
        "physical_variable_count": 31,
        "torus_rank": 9,
        "local_variable_order": ["z", "x1", "y1", "x2", "y2", "x3", "y3"],
        "spectator_variable_order": ["x", "y", "z0"],
        "local_weight": [list(weight) for weight in LOCAL_WEIGHT],
        "local_phi": list(LOCAL_PHI),
        "multiplier_basis_dimension": len(multiplier_basis),
        "multiplier_basis_sha256": mask_digest(multiplier_basis),
        "coefficient_encoding": [
            "increasing exterior support bit mask",
            "integer coefficient before reduction in the chosen probe field",
        ],
        "physical_multiplier_coefficient": multiplier,
        "physical_nonic_coefficient": coefficient,
        "nonic_monomial_count_over_QQ": len(coefficient),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    path.write_text(json.dumps(record, indent=2) + "\n")
    return record


def multiplication_entry(coefficient, source, target_index, prime):
    prepared = [
        (mask, value % prime, sign_mask(mask))
        for mask, value in coefficient
        if value % prime
    ]
    for column, source_mask in enumerate(source):
        for coefficient_mask, coefficient_value, parity_mask in prepared:
            if source_mask & coefficient_mask:
                continue
            row = target_index[source_mask | coefficient_mask]
            value = (
                -coefficient_value
                if (source_mask & parity_mask).bit_count() & 1
                else coefficient_value
            ) % prime
            yield row, column, value


def sparse_kernel(operator):
    return [
        [[column, int(value)] for column, value in enumerate(row) if value]
        for row in operator.right_kernel().basis_matrix().rows()
    ]


def maximal_minor(operator, rank):
    if not rank:
        return {"row_index": [], "column_index": [], "determinant_mod_prime": 1}
    column_index = list(operator.pivots())
    column_basis = operator.matrix_from_columns(column_index)
    row_index = list(column_basis.transpose().pivots())
    minor = column_basis.matrix_from_rows(row_index)
    determinant = int(minor.determinant())
    if not determinant or len(row_index) != rank:
        raise AssertionError("The selected maximal minor is not a rank witness.")
    return {
        "row_index": row_index,
        "column_index": column_index,
        "determinant_mod_prime": determinant,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--type", nargs=4, choices=TYPE_WEIGHT, required=True)
    parser.add_argument("--spectator", choices=("zero", "nonzero"), required=True)
    parser.add_argument("--prime", type=int, default=PRIME)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--stream", type=Path)
    argument = parser.parse_args()
    coefficient_path = Path(__file__).with_name("nonic-wall-coefficient.json")
    coefficient = coefficient_record(coefficient_path)
    weight = [
        coordinate
        for name in argument.type
        for coordinate in TYPE_WEIGHT[name]
    ] + [0 if argument.spectator == "zero" else 1]
    source = physical_basis(weight, 11)
    opposite = physical_basis([-value for value in weight], 11)
    target = [FULL_MASK ^ mask for mask in opposite]
    incoming_source = physical_basis(weight, 2)
    if len(source) != len(target):
        raise AssertionError("Complementary weight spaces have different dimensions.")
    if len(source) ** 2 * 8 > 2 * 1024**3:
        raise RuntimeError("The requested dense matrix exceeds the two-GiB gate.")
    print(
        json.dumps(
            {
                "stage": "constructing",
                "weight": weight,
                "matrix_dimension": len(source),
                "incoming_source_dimension": len(incoming_source),
                "dense_bytes": len(source) ** 2 * 8,
                "coefficient_monomial_count": coefficient["nonic_monomial_count_over_QQ"],
            }
        ),
        flush=True,
    )
    field = GF(argument.prime)
    operator = matrix(field, len(target), len(source))
    target_index = {mask: index for index, mask in enumerate(target)}
    digest = hashlib.sha256()
    count = 0
    stream = argument.stream.open("wb") if argument.stream else None
    started = time.monotonic()
    try:
        for row, column, value in multiplication_entry(
            coefficient["physical_nonic_coefficient"], source, target_index, argument.prime
        ):
            operator[row, column] = value
            packed = struct.pack("<IIH", row, column, value)
            digest.update(packed)
            if stream:
                stream.write(packed)
            count += 1
    finally:
        if stream:
            stream.close()
    construction_seconds = time.monotonic() - started
    started = time.monotonic()
    rank = int(operator.rank())
    rank_seconds = time.monotonic() - started
    kernel = sparse_kernel(operator)
    incoming = matrix(field, len(source), len(incoming_source))
    source_index = {mask: index for index, mask in enumerate(source)}
    for row, column, value in multiplication_entry(
        coefficient["physical_nonic_coefficient"], incoming_source,
        source_index, argument.prime,
    ):
        incoming[row, column] = value
    incoming_rank = int(incoming.rank())
    square_zero = not bool(operator * incoming)
    if not square_zero:
        raise AssertionError("Actual incoming vectors are not killed by the wall map.")
    if len(kernel) != len(source) - rank:
        raise AssertionError("The explicit kernel dimension disagrees with the rank.")
    result = {
        "status": "exact physical nonic wall block rank and kernel",
        "prime": argument.prime,
        "seed": coefficient["seed"],
        "local_type": argument.type,
        "spectator_type": argument.spectator,
        "weight": weight,
        "coefficient_record": coefficient_path.name,
        "coefficient_record_sha256": hashlib.sha256(coefficient_path.read_bytes()).hexdigest(),
        "source_degree": 11,
        "target_degree": 20,
        "source_basis_mask": source,
        "opposite_degree_eleven_basis_mask": opposite,
        "target_basis_mask": target,
        "source_basis_sha256": mask_digest(source),
        "target_basis_sha256": mask_digest(target),
        "incoming_source_basis_mask": incoming_source,
        "row_count": len(target),
        "column_count": len(source),
        "rank": rank,
        "nullity": len(source) - rank,
        "incoming_rank": incoming_rank,
        "cohomology_dimension": len(source) - rank - incoming_rank,
        "actual_incoming_composition_zero": square_zero,
        "incoming_composition_test_column_count": len(incoming_source),
        "kernel_basis_encoding": "each vector is a list of [source-column index, field coefficient]",
        "kernel_basis": kernel,
        "maximal_minor": maximal_minor(operator, rank),
        "nonzero_entry_count": count,
        "matrix_sha256": digest.hexdigest(),
        "matrix_digest_encoding": "unique entries in column/coefficient order, little-endian <IIH>",
        "matrix_row": [
            [int(value) for value in row] for row in operator.rows()
        ] if len(source) <= 128 else None,
        "construction_seconds": construction_seconds,
        "rank_seconds": rank_seconds,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "other_weight_blocks_tested": False,
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "rank": rank,
                "nullity": result["nullity"],
                "incoming_rank": incoming_rank,
                "cohomology_dimension": result["cohomology_dimension"],
                "construction_seconds": construction_seconds,
                "rank_seconds": rank_seconds,
                "kernel_basis": kernel if len(source) <= 16 else "saved",
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
