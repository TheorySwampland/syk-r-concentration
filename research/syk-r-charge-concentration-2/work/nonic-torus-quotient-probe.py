"""One exact rank probe in the actual four-free-factor torus quotient.

Run:
    uv run --no-project sage -python <this file> --output <record.json>

The default is the extra spectator-pair torus (T^9), whose zero-weight matrix
has 4916 rows and 2094 columns. This is one block of one associated layer,
not the full physical degree-eleven boundary matrix.
"""

import argparse
import hashlib
import importlib.util
import json
import random
import struct
import time
from pathlib import Path

from sage.all import GF, matrix


def load_constructor():
    path = Path(__file__).with_name("nonic-torus-quotient-constructor.py")
    specification = importlib.util.spec_from_file_location("quotient", path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return path, module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    constructor_path, algebra = load_constructor()
    algebra.verify_local_quotient()
    prime = 32003
    seed = 202610213109
    generator = random.Random(seed)
    multiplier_basis = algebra.basis(6, True)
    source = algebra.basis(5, True)
    target = algebra.basis(11, True)
    coefficient = [
        [(state, generator.randrange(prime)) for state in multiplier_basis]
        for _ in range(4)
    ]
    physical_coefficient = [
        [[algebra.lift(state), value] for state, value in form if value]
        for form in coefficient
    ]
    print(
        json.dumps(
            {
                "stage": "constructing",
                "row_count": 4 * len(target),
                "column_count": 6 * len(source),
                "multiplier_basis_count": len(multiplier_basis),
                "dense_float64_bytes": 4 * len(target) * 6 * len(source) * 8,
            }
        ),
        flush=True,
    )
    started = time.monotonic()
    operator = matrix(GF(prime), 4 * len(target), 6 * len(source))
    count = 0
    matrix_digest = hashlib.sha256()
    for row, column, value in algebra.koszul_entry(coefficient, prime, True):
        operator[row, column] = value
        matrix_digest.update(struct.pack("<IIH", row, column, value))
        count += 1
    construction_seconds = time.monotonic() - started
    print(
        json.dumps(
            {
                "stage": "ranking",
                "nonzero_entry_count": count,
                "construction_seconds": construction_seconds,
            }
        ),
        flush=True,
    )
    started = time.monotonic()
    rank = int(operator.rank())
    rank_seconds = time.monotonic() - started
    maximal_minor = None
    if rank == operator.ncols():
        selected_row = list(operator.transpose().pivots())
        determinant = int(operator.matrix_from_rows(selected_row).determinant())
        if not determinant:
            raise AssertionError("The selected maximal minor vanished.")
        maximal_minor = {
            "row_index": selected_row,
            "column_index": "all columns in recorded order",
            "determinant_mod_prime": determinant,
        }
    result = {
        "status": "exact rank of one actual associated-layer quotient block",
        "prime": prime,
        "seed": seed,
        "torus_rank": 9,
        "torus_weight": [0] * 9,
        "block": "four active cubic factors, ideal layer two to three",
        "source": "Lambda^2(C^4) tensor F^5",
        "target": "Lambda^3(C^4) tensor F^11",
        "quotient": "(Lambda(C^7)/Ann(phi))^tensor4 tensor Lambda(C^3)",
        "multiplier_basis_count": len(multiplier_basis),
        "row_count": operator.nrows(),
        "column_count": operator.ncols(),
        "nonzero_entry_count": count,
        "matrix_sha256": matrix_digest.hexdigest(),
        "matrix_digest_encoding": (
            "constructor iteration order, each nonzero entry packed as "
            "little-endian uint32 row, uint32 column, uint16 value"
        ),
        "rank": rank,
        "nullity": operator.ncols() - rank,
        "maximal_minor": maximal_minor,
        "physical_multiplier_coefficient_encoding": [
            "bit mask of increasing exterior support in 31 variables",
            "integer coefficient reduced modulo prime",
        ],
        "physical_multiplier_coefficient": physical_coefficient,
        "source_basis_state": [list(state) for state in source],
        "target_basis_state": [list(state) for state in target],
        "local_state_name": list(algebra.LOCAL_NAME),
        "local_state_degree": list(algebra.LOCAL_DEGREE),
        "local_state_physical_lift": list(algebra.LOCAL_LIFT),
        "local_phi": list(algebra.LOCAL_PHI),
        "all_49_local_products_verified_after_physical_phi_multiplication": True,
        "constructor_sha256": hashlib.sha256(constructor_path.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "construction_seconds": construction_seconds,
        "rank_seconds": rank_seconds,
        "full_physical_boundary_rank_tested": False,
        "other_weight_blocks_tested": False,
        "homology_factor_diagonal_blocks_tested": False,
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "rank": rank,
                "column_count": operator.ncols(),
                "nullity": operator.ncols() - rank,
                "rank_seconds": rank_seconds,
                "full_physical_boundary_rank_tested": False,
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
