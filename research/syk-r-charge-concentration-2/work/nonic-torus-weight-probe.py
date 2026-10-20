"""Rank every canonical diagonal needed for actual second-ideal injection.

Run:
    uv run --no-project sage -python <this file> --output <record.json>

The stored coefficients are read from nonic-torus-quotient-probe.json.
Local module action is reduced using literal multiplication by the physical
G2 cubic, so this tests actual annihilator quotients.
"""

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import struct
import time
from collections import Counter
from pathlib import Path

from sage.all import GF, matrix, vector


LOCAL_WEIGHT = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1))
TYPE_WEIGHT = {"zero": (0, 0), "short": (1, 0), "long": (1, -1), "double": (2, 0)}


def load_module(name, path):
    specification = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def mask_weight(mask):
    return tuple(
        sum(LOCAL_WEIGHT[index][coordinate] for index in range(7) if mask >> index & 1)
        for coordinate in range(2)
    )


def monomial_basis(degree, weight):
    return [
        sum(1 << index for index in subset)
        for subset in itertools.combinations(range(7), degree)
        if mask_weight(sum(1 << index for index in subset)) == weight
    ]


def local_free_module(algebra, weight_type, prime):
    field = GF(prime)
    weight = TYPE_WEIGHT[weight_type]
    record = {}
    state = []
    graded_rank = []
    for degree in range(5):
        source = monomial_basis(degree, weight)
        target = monomial_basis(degree + 3, weight)
        target_index = {mask: index for index, mask in enumerate(target)}
        operator = matrix(field, len(target), len(source))
        for column, mask in enumerate(source):
            image = algebra.multiply_form(algebra.LOCAL_PHI, [(mask, 1)])
            for output_mask, value in image.items():
                operator[target_index[output_mask], column] = value
        if weight_type == "zero":
            representative = [
                mask for mask, local_degree in zip(algebra.LOCAL_LIFT, algebra.LOCAL_DEGREE)
                if local_degree == degree
            ]
            selected_column = [source.index(mask) for mask in representative]
        else:
            selected_column = list(operator.pivots())
            representative = [source[index] for index in selected_column]
        physical_rank = int(operator.rank())
        if physical_rank != len(selected_column):
            raise AssertionError(("local quotient spanning", weight_type, degree))
        graded_rank.append(physical_rank)
        column_basis = operator.matrix_from_columns(selected_column)
        selected_row = list(column_basis.transpose().pivots())
        if len(selected_row) != len(selected_column):
            raise AssertionError(("local basis rank", weight_type, degree))
        inverse = column_basis.matrix_from_rows(selected_row).inverse()
        offset = len(state)
        state.extend({"degree": degree, "lift": mask} for mask in representative)
        record[degree] = {
            "target": target,
            "target_index": target_index,
            "column_basis": column_basis,
            "selected_row": selected_row,
            "inverse": inverse,
            "offset": offset,
        }
    action = []
    for multiplier in range(7):
        multiplier_action = {}
        for input_index, input_state in enumerate(state):
            target_degree = input_state["degree"] + algebra.LOCAL_DEGREE[multiplier]
            raw = algebra.multiply_form(
                [(algebra.LOCAL_LIFT[multiplier], 1)],
                [(input_state["lift"], 1)],
            )
            image = algebra.multiply_form(algebra.LOCAL_PHI, raw.items())
            if target_degree not in record:
                if image:
                    raise AssertionError(("missing local degree", target_degree, image))
                multiplier_action[input_index] = []
                continue
            target_record = record[target_degree]
            target_vector = vector(
                field,
                [image.get(mask, 0) for mask in target_record["target"]],
            )
            reduced = target_record["inverse"] * vector(
                field,
                [target_vector[index] for index in target_record["selected_row"]],
            )
            if target_record["column_basis"] * reduced != target_vector:
                raise AssertionError(("physical local action", weight_type, multiplier, input_index))
            multiplier_action[input_index] = [
                (target_record["offset"] + index, int(value))
                for index, value in enumerate(reduced)
                if value
            ]
        action.append(multiplier_action)
    return {
        "type": weight_type,
        "weight": weight,
        "state": state,
        "action": action,
        "physical_phi_rank_by_source_degree": graded_rank,
    }


def tensor_basis(module, total_degree, spectator_type):
    spectator = (0, 3, 4, 7) if spectator_type == "zero" else (1, 5)
    return [
        (*local, mask)
        for local in itertools.product(*(range(len(item["state"])) for item in module))
        for mask in spectator
        if sum(module[index]["state"][value]["degree"] for index, value in enumerate(local))
        + mask.bit_count()
        == total_degree
    ]


def tensor_action(algebra, module, coefficient_state, source_state, prime):
    spectator_sign = algebra.wedge_sign(coefficient_state[4], source_state[4])
    if not spectator_sign:
        return []
    left_degree = [algebra.LOCAL_DEGREE[value] for value in coefficient_state[:4]]
    right_degree = [
        module[index]["state"][value]["degree"]
        for index, value in enumerate(source_state[:4])
    ]
    left_degree.append(coefficient_state[4].bit_count())
    right_degree.append(source_state[4].bit_count())
    parity = sum(
        left_degree[index] * right_degree[previous]
        for index in range(5)
        for previous in range(index)
    ) % 2
    sign = spectator_sign * (-1 if parity else 1)
    local_action = [
        module[index]["action"][multiplier][source]
        for index, (multiplier, source) in enumerate(
            zip(coefficient_state[:4], source_state[:4])
        )
    ]
    if any(not item for item in local_action):
        return []
    result = []
    for term in itertools.product(*local_action):
        value = sign
        for _, local_value in term:
            value *= local_value
        result.append(
            (
                (*(entry[0] for entry in term), coefficient_state[4] | source_state[4]),
                value % prime,
            )
        )
    return result


def coefficient_from_record(algebra, record):
    lookup = {mask: index for index, mask in enumerate(algebra.LOCAL_LIFT)}
    return [
        [
            (
                tuple(lookup[(mask >> (7 * index)) & 127] for index in range(4))
                + (mask >> 28,),
                value,
            )
            for mask, value in form
        ]
        for form in record["physical_multiplier_coefficient"]
    ]


def block_entry(
    algebra, module, coefficient, source, target, prime, active, ideal_degree=2
):
    target_index = {state: index for index, state in enumerate(target)}
    pair = list(itertools.combinations(active, ideal_degree))
    triple = list(itertools.combinations(active, ideal_degree + 1))
    triple_index = {subset: index for index, subset in enumerate(triple)}
    for generator in active:
        placement = []
        for pair_index, subset in enumerate(pair):
            if generator in subset:
                continue
            row_block = triple_index[tuple(sorted((*subset, generator)))]
            sign = -1 if sum(value < generator for value in subset) % 2 else 1
            placement.append((row_block, pair_index, sign))
        for column, source_state in enumerate(source):
            accumulator = Counter()
            for coefficient_state, coefficient_value in coefficient[generator]:
                for target_state, value in tensor_action(
                    algebra, module, coefficient_state, source_state, prime
                ):
                    accumulator[target_index[target_state]] += coefficient_value * value
            for row, value in accumulator.items():
                value %= prime
                if not value:
                    continue
                for row_block, column_block, sign in placement:
                    yield (
                        row_block * len(target) + row,
                        column_block * len(source) + column,
                        sign * value % prime,
                    )


def rank_block(
    algebra, module, coefficient, prime, spectator_type, active,
    source_degree=5, ideal_degree=2,
):
    source = tensor_basis(module, source_degree, spectator_type)
    target = tensor_basis(module, source_degree + 6, spectator_type)
    column_count = len(list(itertools.combinations(active, ideal_degree))) * len(source)
    row_count = len(list(itertools.combinations(active, ideal_degree + 1))) * len(target)
    metadata = {
        "local_type": [item["type"] for item in module],
        "spectator_weight_type": spectator_type,
        "active_position": active,
        "source_multiplicity_degree": source_degree,
        "target_multiplicity_degree": source_degree + 6,
        "source_ideal_degree": ideal_degree,
        "target_ideal_degree": ideal_degree + 1,
        "source_multiplicity_dimension": len(source),
        "target_multiplicity_dimension": len(target),
        "row_count": row_count,
        "column_count": column_count,
    }
    if not column_count:
        return {**metadata, "rank": 0, "nullity": 0, "skipped": "zero source"}
    started = time.monotonic()
    operator = matrix(GF(prime), row_count, column_count)
    digest = hashlib.sha256()
    count = 0
    for row, column, value in block_entry(
        algebra, module, coefficient, source, target, prime, active, ideal_degree
    ):
        operator[row, column] = value
        digest.update(struct.pack("<IIH", row, column, value))
        count += 1
    construction_seconds = time.monotonic() - started
    started = time.monotonic()
    rank = int(operator.rank())
    rank_seconds = time.monotonic() - started
    maximal_minor = None
    if rank == column_count:
        row_index = list(operator.transpose().pivots())
        determinant = int(operator.matrix_from_rows(row_index).determinant())
        if not determinant:
            raise AssertionError("The selected maximal minor vanished.")
        maximal_minor = {
            "row_index": row_index,
            "column_index": "all columns in generated order",
            "determinant_mod_prime": determinant,
        }
    return {
        **metadata,
        "rank": rank,
        "nullity": column_count - rank,
        "nonzero_entry_count": count,
        "matrix_sha256": digest.hexdigest(),
        "maximal_minor": maximal_minor,
        "construction_seconds": construction_seconds,
        "rank_seconds": rank_seconds,
    }


def scalar_homology_module(degree):
    """One associated H-degree copy; all positive local degrees act as zero."""
    return {
        "type": f"homology_degree_{degree}",
        "weight": "arbitrary local homology weight",
        "state": [{"degree": degree, "lift": None}],
        "action": [{0: [(0, 1)]}] + [{0: []} for _ in range(6)],
    }


def report_progress(record):
    print(
        json.dumps(
            {
                key: record[key]
                for key in (
                    "component", "local_type", "spectator_weight_type",
                    "row_count", "column_count", "rank", "nullity",
                )
            }
        ),
        flush=True,
    )


def symmetry_multiplicity(record):
    names = [
        name for name in record["local_type"]
        if not name.startswith("homology_degree_")
    ]
    value = math.factorial(len(names))
    for count in Counter(names).values():
        value //= math.factorial(count)
    value *= 6 ** sum(name != "zero" for name in names)
    value *= 1 if record["spectator_weight_type"] == "zero" else 2
    if len(names) == 3:
        value *= 4 * 27
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    directory = Path(__file__).parent
    constructor_path = directory / "nonic-torus-quotient-constructor.py"
    coefficient_path = directory / "nonic-torus-quotient-probe.json"
    algebra = load_module("quotient", constructor_path)
    coefficient_record = json.loads(coefficient_path.read_text())
    prime = coefficient_record["prime"]
    coefficient = coefficient_from_record(algebra, coefficient_record)
    local = {
        weight_type: local_free_module(algebra, weight_type, prime)
        for weight_type in ("zero", "short", "long", "double")
    }
    expected_local_rank = {
        "zero": [1, 1, 3, 1, 1],
        "short": [0, 1, 2, 1, 0],
        "long": [0, 0, 1, 0, 0],
        "double": [0, 0, 0, 0, 0],
    }
    for name, item in local.items():
        if item["physical_phi_rank_by_source_degree"] != expected_local_rank[name]:
            raise AssertionError(("local character", name, item))
    records = []
    for weight_type in itertools.combinations_with_replacement(("zero", "short", "long"), 4):
        for spectator_type in ("zero", "nonzero"):
            record = rank_block(
                algebra,
                [local[item] for item in weight_type],
                coefficient,
                prime,
                spectator_type,
                [0, 1, 2, 3],
            )
            record["component"] = "second ideal layer, four active factors"
            records.append(record)
            report_progress(record)
    for weight_type in itertools.combinations_with_replacement(("zero", "short", "long"), 3):
        for homology_degree in (3, 4):
            for spectator_type in ("zero", "nonzero"):
                record = rank_block(
                    algebra,
                    [local[item] for item in weight_type]
                    + [scalar_homology_module(homology_degree)],
                    coefficient,
                    prime,
                    spectator_type,
                    [0, 1, 2],
                )
                record["component"] = "second ideal layer, three active factors"
                record["homology_factor_degree"] = homology_degree
                record["homology_weight_handling"] = (
                    "each actual H weight is a direct sum of these scalar "
                    "degree-three and degree-four associated pieces"
                )
                records.append(record)
                report_progress(record)
    for weight_type in itertools.combinations_with_replacement(("zero", "short", "long"), 4):
        for spectator_type in ("zero", "nonzero"):
            record = rank_block(
                algebra,
                [local[item] for item in weight_type],
                coefficient,
                prime,
                spectator_type,
                [0, 1, 2, 3],
                source_degree=2,
                ideal_degree=3,
            )
            record["component"] = "third ideal layer, four active factors"
            records.append(record)
            report_progress(record)
    source_dimension = Counter()
    for record in records:
        record["symmetry_and_homology_multiplicity"] = symmetry_multiplicity(record)
        source_dimension[record["component"]] += (
            record["symmetry_and_homology_multiplicity"] * record["column_count"]
        )
    expected_dimension = {
        "second ideal layer, four active factors": 813906,
        "second ideal layer, three active factors": 97200,
        "third ideal layer, four active factors": 1860,
    }
    if dict(source_dimension) != expected_dimension:
        raise AssertionError(("global source dimension", source_dimension))
    result = {
        "status": "actual second- and third-ideal-layer diagonal rank certificate",
        "prime": prime,
        "seed": coefficient_record["seed"],
        "same_physical_coefficients_in_every_tested_block": True,
        "coefficient_record": coefficient_path.name,
        "coefficient_record_sha256": hashlib.sha256(coefficient_path.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "constructor_sha256": hashlib.sha256(constructor_path.read_bytes()).hexdigest(),
        "local_module": {
            name: {
                "weight": item["weight"],
                "state": item["state"],
                "action": item["action"],
                "physical_phi_rank_by_source_degree": item["physical_phi_rank_by_source_degree"],
            }
            for name, item in local.items()
        },
        "local_weight_orbit_size": {"zero": 1, "short": 6, "long": 6, "double": 6},
        "global_source_dimension_by_component": dict(source_dimension),
        "global_second_ideal_layer_source_dimension": 813906 + 97200,
        "global_third_ideal_layer_source_dimension": 1860,
        "global_second_ideal_power_source_dimension": 813906 + 97200 + 1860,
        "matrix_digest_encoding": (
            "constructor iteration order, each nonzero entry packed as "
            "little-endian uint32 row, uint32 column, uint16 value"
        ),
        "canonical_block_count": len(records),
        "nonzero_source_block_count": sum(record["column_count"] > 0 for record in records),
        "all_tested_blocks_injective": all(record["nullity"] == 0 for record in records),
        "generic_symmetry_extension": (
            "G2 Weyl symmetry in each cubic block, permutations of the four "
            "identical cubic blocks, and the spectator-pair exchange transport "
            "nonempty coefficient opens. Their finite intersection proves "
            "generic simultaneous injectivity; untested signed weights are "
            "not claimed to be certified at the stored coefficient."
        ),
        "block": records,
        "homology_factor_diagonal_blocks_tested": True,
        "homology_degree_filtration": (
            "H_i is supported only in degrees three and four. Local positive "
            "degree coefficients strictly increase H degree and are "
            "off-diagonal. The diagonal in either degree sees only the "
            "literal scalar coefficient in the inactive block."
        ),
        "third_ideal_layer_diagonal_blocks_tested": True,
        "full_physical_boundary_rank_tested": False,
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
