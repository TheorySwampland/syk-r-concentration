"""Independently verify only the retained length-three weight-zero X13 block.

The matrix is rebuilt coefficient by coefficient from the published rule.
Two retained integer kernel columns and one independent 90-by-90 modular
minor establish exact rational rank 90. No other block is reconstructed.
"""

from hashlib import sha256
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path
import struct
import time


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "septic-thirteen-zero-block-independent.json"
PRIME = 65521
FROZEN = {
    "septic-thirteen-fifteen-auxiliary-extension.md":
        "5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358",
    "septic-auxiliary13-torus.json":
        "20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6",
    "septic-thirteen-zero-block-diagnostic.md":
        "9222180a1be6e66cc7d8eaf0b9e539d15cef6fc87dc4ebdebe45eaef6b1f54a9",
    "septic-thirteen-zero-block-diagnostic.py":
        "f74c72c21c85615fb95c51bda75c2ff3e44308967d730a9912ade419727a291a",
    "septic-thirteen-zero-block-diagnostic.json":
        "af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e",
}


def determinant_mod(matrix, prime):
    """Ordinary independent row Gaussian elimination over a prime field."""
    work = [[x % prime for x in row] for row in matrix]
    determinant = 1
    pivots = []
    swaps = []
    for column in range(len(work)):
        pivot_row = next(
            (row for row in range(column, len(work)) if work[row][column]),
            None,
        )
        if pivot_row is None:
            return 0, pivots, swaps
        if pivot_row != column:
            work[column], work[pivot_row] = work[pivot_row], work[column]
            determinant = -determinant
            swaps.append([column, pivot_row])
        pivot = work[column][column]
        pivots.append(pivot)
        determinant = determinant * pivot % prime
        inverse = pow(pivot, -1, prime)
        for row in range(column + 1, len(work)):
            multiplier = work[row][column] * inverse % prime
            work[row][column] = 0
            if multiplier:
                for target in range(column + 1, len(work)):
                    work[row][target] = (
                        work[row][target] - multiplier * work[column][target]
                    ) % prime
    return determinant % prime, pivots, swaps


def mask(indices):
    return sum(1 << index for index in indices)


def coefficient(degree, support):
    raw = f"septic-auxiliary-torus-v1:13:3213:{degree}:{mask(support)}"
    residue = int.from_bytes(sha256(raw.encode("ascii")).digest()[:8], "big") % 200
    return residue - 100 if residue < 100 else residue - 99


def sign(indices):
    inversions = sum(
        indices[left] > indices[right]
        for left in range(len(indices))
        for right in range(left + 1, len(indices))
    )
    return -1 if inversions % 2 else 1


def main():
    if OUTPUT.exists():
        raise SystemExit(f"Refusing to overwrite {OUTPUT}")
    started = time.perf_counter()
    for name, digest in FROZEN.items():
        assert sha256((BASE / name).read_bytes()).hexdigest() == digest, name
    assert all(PRIME % d for d in range(2, isqrt(PRIME) + 1))
    assert determinant_mod([], PRIME)[0] == 1
    assert determinant_mod([[0, 2], [3, 4]], PRIME)[0] == PRIME - 6
    assert determinant_mod([[1, 2, 3], [4, 5, 6], [7, 8, 10]], PRIME)[0] == PRIME - 3
    assert determinant_mod([[1, 2], [2, 4]], PRIME)[0] == 0

    universe = tuple(range(13))
    basis = [
        (power, support)
        for power in range(3)
        for support in combinations(universe, 5 - 2 * power)
        if sum(index - 6 for index in support) == 0
    ]
    assert len(basis) == 92
    positions = {label: index for index, label in enumerate(basis)}
    matrix = [[0] * 92 for _ in range(92)]
    assigned = set()
    coefficients = []
    for degree in (7, 5, 3):
        middle_power = (7 - degree) // 2
        for support in combinations(universe, degree):
            if sum(index - 6 for index in support):
                continue
            value = coefficient(degree, support)
            coefficients.append({
                "degree": degree,
                "indices_zero_based": list(support),
                "mask": mask(support),
                "coefficient": value,
            })
            complement = tuple(index for index in universe if index not in support)
            for left_power in range(3):
                right_power = 2 - middle_power - left_power
                if not 0 <= right_power < 3:
                    continue
                for left in combinations(complement, 5 - 2 * left_power):
                    if sum(index - 6 for index in left):
                        continue
                    right = tuple(index for index in complement if index not in left)
                    row = positions[(left_power, left)]
                    column = positions[(right_power, right)]
                    assert (row, column) not in assigned
                    assigned.add((row, column))
                    matrix[row][column] = value * sign(left + support + right)

    assert len(coefficients) == 185
    assert all(matrix[i][j] == -matrix[j][i] for i in range(92) for j in range(92))
    alpha = (0, (4, 5, 6, 7, 8))
    alpha_index = positions[alpha]
    assert all(row[alpha_index] == 0 for row in matrix)
    assert all(entry == 0 for entry in matrix[alpha_index])

    # This is a fixed explicit minor, not a search over different candidates.
    other_index = next(index for index in range(92) if index != alpha_index)
    kept = [index for index in range(92) if index not in (alpha_index, other_index)]
    minor = [[matrix[row][column] for column in kept] for row in kept]
    determinant, pivots, swaps = determinant_mod(minor, PRIME)
    assert determinant != 0 and len(pivots) == 90

    # Read author arrays only after the independent construction and minor.
    candidate = json.loads((BASE / "septic-auxiliary13-torus.json").read_text())
    recorded = next(
        block for block in candidate["blocks"]
        if block["string_length"] == 3 and block["source_weight"] == 0
    )
    diagnostic = json.loads((BASE / "septic-thirteen-zero-block-diagnostic.json").read_text())
    labels = [
        {"t_power": power, "indices_zero_based": list(support), "mask": mask(support)}
        for power, support in basis
    ]
    entries = [entry for row in matrix for entry in row]
    modular = [entry % PRIME for entry in entries]
    packed_hash = sha256(struct.pack("<" + "H" * len(modular), *modular)).hexdigest()
    assert coefficients == candidate["coefficients"]
    assert labels == recorded["ordered_row_basis"] == recorded["ordered_column_basis"]
    assert labels == diagnostic["ordered_basis"]
    assert modular == recorded["entries_row_major_mod_prime"]
    assert packed_hash == recorded["entries_uint16_little_endian_sha256"]
    assert entries == diagnostic["integer_entries_row_major"]
    assert int(diagnostic["determinant_integer"]) == 0
    kernels = [[int(entry) for entry in column] for column in diagnostic["primitive_integer_kernel_columns"]]
    assert len(kernels) == 2 and all(len(column) == 92 for column in kernels)
    products = [[sum(a * b for a, b in zip(row, vector)) for row in matrix] for vector in kernels]
    assert all(all(entry == 0 for entry in product) for product in products)
    assert kernels[0][alpha_index] == 1
    assert sum(entry != 0 for entry in kernels[0]) == 1
    assert kernels[1][alpha_index] == 0
    assert sum(entry != 0 for entry in kernels[1]) == 91
    for vector in kernels:
        divisor = 0
        for entry in vector:
            divisor = gcd(divisor, abs(entry))
        assert divisor == 1
        assert next(entry for entry in vector if entry) > 0
    assert kernels[1][other_index] != 0

    output = {
        "status": "PASS",
        "method": "coefficient-support partition reconstruction; two exact integer kernel columns and one fixed 90-by-90 modular minor",
        "frozen_artifact_sha256": FROZEN,
        "verifier_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "author_code_read_before_reconstruction": False,
        "author_code_imported_or_executed": False,
        "prime": PRIME,
        "coefficient_count": len(coefficients),
        "independent_coefficients": coefficients,
        "independent_ordered_basis": labels,
        "independent_integer_entries_row_major": entries,
        "matrix_uint16_little_endian_sha256": packed_hash,
        "all_coefficients_bases_and_8464_entries_match": True,
        "alpha_basis_index": alpha_index,
        "permanent_alpha_row_and_column_zero": True,
        "minor_omitted_indices": [alpha_index, other_index],
        "minor_retained_indices": kept,
        "minor_dimension": 90,
        "minor_determinant_mod_prime": determinant,
        "minor_nonzero_pivots": pivots,
        "minor_row_swaps": swaps,
        "both_recorded_integer_kernel_products": products,
        "kernel_columns_independent": True,
        "kernel_column_nonzero_counts": [1, 91],
        "exact_rational_rank": 90,
        "exact_rational_nullity": 2,
        "determinant_integer": 0,
        "other_blocks_reconstructed_or_replayed": 0,
        "elapsed_seconds": round(time.perf_counter() - started, 6),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "status": output["status"],
        "minor_determinant_mod_prime": determinant,
        "exact_rational_rank": 90,
        "exact_rational_nullity": 2,
        "all_coefficients_bases_and_8464_entries_match": True,
        "other_blocks_reconstructed_or_replayed": 0,
        "elapsed_seconds": output["elapsed_seconds"],
        "output_sha256": sha256(OUTPUT.read_bytes()).hexdigest(),
    }))


if __name__ == "__main__":
    main()
