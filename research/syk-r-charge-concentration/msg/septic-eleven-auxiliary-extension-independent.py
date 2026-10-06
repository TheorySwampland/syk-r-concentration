"""Independent reconstruction and exact replay of the three septic blocks.

The actual coefficients are reconstructed from their declared hash rule.
Matrices are built by partitioning the complement of each coefficient support,
rather than importing the author generator or using recorded matrix entries.
Run with: uv run python <this-file>
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path
import struct
import time


DIRECTORY = Path(__file__).resolve().parent
PRIME = 65521
FROZEN = {
    "septic-eleven-auxiliary-extension.py":
        "17c3513004d35d88b4a8fb45584249cd4361ef0381fb4d460b033d0ee542c210",
    "septic-eleven-auxiliary-extension.json":
        "db5e7438b53d51762a53aa7a5d7769b8eac2f5f44bf637b80bae735ce6169624",
}


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mask_of(support: tuple[int, ...]) -> int:
    return sum(1 << i for i in support)


def literal_sign(sequence: tuple[int, ...]) -> int:
    return -1 if sum(a > b for i, a in enumerate(sequence)
                     for b in sequence[i + 1:]) % 2 else 1


def coefficient(degree: int, support: tuple[int, ...]) -> int:
    word = f"septic28-aux11-v1:2807:{degree}:{mask_of(support)}".encode("ascii")
    value = int.from_bytes(hashlib.sha256(word).digest()[:8], "big") % 200
    return value - 100 if value < 100 else value - 99


def determinant_mod(matrix: list[list[int]]) -> tuple[int, int, int]:
    a = [[value % PRIME for value in row] for row in matrix]
    n = len(a)
    determinant, pivots, swaps = 1, 0, 0
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0, pivots, swaps
        if pivot != k:
            a[pivot], a[k] = a[k], a[pivot]
            determinant = -determinant
            swaps += 1
        value = a[k][k]
        determinant = determinant * value % PRIME
        inverse = pow(value, -1, PRIME)
        pivot_tail = a[k][k + 1:]
        for i in range(k + 1, n):
            factor = a[i][k] * inverse % PRIME
            if factor:
                a[i][k + 1:] = [(x - factor * y) % PRIME
                                 for x, y in zip(a[i][k + 1:], pivot_tail)]
            a[i][k] = 0
        pivots += 1
    return determinant, pivots, swaps


def pfaffian_mod(matrix: list[list[int]]) -> tuple[int, int, int]:
    a = [[value % PRIME for value in row] for row in matrix]
    n = len(a)
    assert n % 2 == 0
    pfaffian, pivots, swaps = 1, 0, 0
    for k in range(0, n, 2):
        pivot = next((j for j in range(k + 1, n) if a[k][j]), None)
        if pivot is None:
            return 0, pivots, swaps
        if pivot != k + 1:
            # Restore the lower triangle of the current Schur block before
            # performing a simultaneous row and column transposition.
            for i in range(k, n):
                for j in range(k, i):
                    a[i][j] = -a[j][i] % PRIME
            a[k + 1], a[pivot] = a[pivot], a[k + 1]
            for row in a:
                row[k + 1], row[pivot] = row[pivot], row[k + 1]
            pfaffian = -pfaffian
            swaps += 1
        value = a[k][k + 1]
        pfaffian = pfaffian * value % PRIME
        inverse = pow(value, -1, PRIME)
        first, second = a[k], a[k + 1]
        for i in range(k + 2, n):
            first_scaled = first[i] * inverse % PRIME
            second_scaled = second[i] * inverse % PRIME
            for j in range(i + 1, n):
                a[i][j] = (a[i][j] + second_scaled * first[j]
                           - first_scaled * second[j]) % PRIME
        pivots += 1
    return pfaffian, pivots, swaps


def leibniz(matrix: list[list[int]]) -> int:
    return sum(literal_sign(permutation)
               * math.prod(matrix[i][j] for i, j in enumerate(permutation))
               for permutation in itertools.permutations(range(len(matrix))))


def small_arithmetic_checks() -> dict:
    examples = [[], [[5]], [[0, 2], [2, 4]], [[1, 1], [1, 1]],
                [[0, 0, 3], [0, 5, 7], [3, 7, 11]],
                [[((min(i, j) + 2) * (max(i, j) + 3) + (i == j)) % 11 - 5
                  for j in range(6)] for i in range(6)]]
    for matrix in examples:
        assert determinant_mod(matrix)[0] == leibniz(matrix) % PRIME
    pfaffian_examples = ((2, 3, 5, 7, 11, 13), (0, 2, 3, 5, 7, 11),
                         (0, 0, 3, 5, 7, 11), (0, 0, 0, 5, 7, 11))
    assert pfaffian_mod([]) == (1, 0, 0)
    for a, b, c, d, e, f in pfaffian_examples:
        matrix = [[0, a, b, c], [-a, 0, d, e],
                  [-b, -d, 0, f], [-c, -e, -f, 0]]
        expected = (a * f - b * e + c * d) % PRIME
        assert pfaffian_mod(matrix)[0] == expected
        assert expected * expected % PRIME == leibniz(matrix) % PRIME
    return {"leibniz_determinant_examples": len(examples),
            "pfaffian_examples_including_empty": len(pfaffian_examples) + 1}


def reconstruct(length: int, forms: dict[int, dict[tuple[int, ...], int]]):
    degree = length + 1
    point = tuple(range(11))
    basis = [(power, support) for power in range(length)
             for support in itertools.combinations(point, degree - 2 * power)
             if degree - 2 * power >= 0]
    position = {entry: i for i, entry in enumerate(basis)}
    matrix = [[0] * len(basis) for _ in basis]
    assignments = 0
    for coefficient_degree, form in forms.items():
        coefficient_power = (7 - coefficient_degree) // 2
        for support, value in form.items():
            complement = tuple(i for i in point if i not in support)
            for row_power in range(length):
                column_power = length - 1 - coefficient_power - row_power
                if not 0 <= column_power < length:
                    continue
                row_degree = degree - 2 * row_power
                column_degree = degree - 2 * column_power
                if min(row_degree, column_degree) < 0:
                    continue
                assert row_degree + column_degree == len(complement)
                for row_support in itertools.combinations(complement, row_degree):
                    column_support = tuple(i for i in complement if i not in row_support)
                    row = position[row_power, row_support]
                    column = position[column_power, column_support]
                    assert matrix[row][column] == 0
                    matrix[row][column] = literal_sign(row_support + support + column_support) * value
                    assignments += 1
    parity = -1 if degree % 2 else 1
    assert all(matrix[j][i] == parity * matrix[i][j]
               for i in range(len(basis)) for j in range(len(basis)))
    if parity == -1:
        assert all(matrix[i][i] == 0 for i in range(len(basis)))
    return basis, matrix, assignments


def main() -> None:
    started = time.monotonic()
    for name, digest in FROZEN.items():
        assert file_digest(DIRECTORY / name) == digest, name
    assert all(PRIME % divisor for divisor in range(2, math.isqrt(PRIME) + 1))
    arithmetic_checks = small_arithmetic_checks()
    point = tuple(range(11))
    forms = {degree: {support: coefficient(degree, support)
                      for support in itertools.combinations(point, degree)}
             for degree in (7, 5, 3)}
    assert sum(map(len, forms.values())) == 957
    reconstructed = []
    output_blocks = []
    for length in (1, 2, 3):
        basis, matrix, assignments = reconstruct(length, forms)
        if length == 2:
            pfaffian, pivots, swaps = pfaffian_mod(matrix)
            determinant = pfaffian * pfaffian % PRIME
            arithmetic = {"method": "Pfaffian alternating block elimination",
                          "pfaffian_mod_prime": pfaffian,
                          "pfaffian_pivots": pivots,
                          "simultaneous_transpositions": swaps}
        else:
            determinant, pivots, swaps = determinant_mod(matrix)
            arithmetic = {"method": "modular Gaussian elimination",
                          "nonzero_pivots": pivots, "row_swaps": swaps}
        assert determinant != 0
        entries = [value % PRIME for row in matrix for value in row]
        digest = hashlib.sha256(struct.pack(f"<{len(entries)}H", *entries)).hexdigest()
        serialized_basis = [{"t_power": power, "indices_zero_based": list(support),
                             "mask": mask_of(support)} for power, support in basis]
        block = {
            "string_length": length,
            "weighted_source_degree": length + 1,
            "dimension": len(basis),
            "symmetry": "alternating" if length == 2 else "symmetric",
            "ordered_basis": serialized_basis,
            "entries_row_major_mod_prime": entries,
            "entries_uint16_little_endian_sha256": digest,
            "determinant_mod_prime": determinant,
            "literal_signed_assignments": assignments,
            "independent_arithmetic": arithmetic,
        }
        output_blocks.append(block)
        reconstructed.append((basis, matrix))
        print(f"Reconstructed length {length}, dimension {len(basis)}, determinant {determinant}.", flush=True)

    # Only after all independent reconstructions and determinant calculations,
    # compare with the retained coefficient, basis, matrix, and determinant data.
    certificate = json.loads((DIRECTORY / "septic-eleven-auxiliary-extension.json").read_text())
    expected_coefficients = [{"degree": degree, "indices_zero_based": list(support),
                              "mask": mask_of(support), "coefficient": value}
                             for degree, form in forms.items() for support, value in form.items()]
    assert certificate["coefficients"] == expected_coefficients
    assert certificate["prime"] == PRIME
    assert certificate["auxiliary_dimension"] == 11
    assert certificate["physical_dimension"] == 28
    assert certificate["interaction_degree"] == 7
    assert certificate["generator_sha256"] == FROZEN["septic-eleven-auxiliary-extension.py"]
    assert certificate["total_recorded_matrix_entries"] == 182997
    comparison_keys = ("string_length", "weighted_source_degree", "dimension", "symmetry",
                       "ordered_basis", "entries_row_major_mod_prime",
                       "entries_uint16_little_endian_sha256", "determinant_mod_prime")
    for independent, recorded in zip(output_blocks, certificate["blocks"], strict=True):
        for key in comparison_keys:
            assert independent[key] == recorded[key], (independent["string_length"], key)

    first_basis, first_matrix = reconstructed[0]
    third_basis, third_matrix = reconstructed[2]
    third_position = {entry: i for i, entry in enumerate(third_basis)}
    positions = [third_position[1, support] for _, support in first_basis]
    assert [[third_matrix[i][j] for j in positions] for i in positions] == first_matrix
    assert [block["determinant_mod_prime"] for block in output_blocks] == [51876, 46127, 62038]
    report = {
        "status": "PASS",
        "method": "independent coefficient-support partition reconstruction and exact integer modular elimination",
        "author_generator_read_before_reconstruction": False,
        "author_generator_imported_or_executed": False,
        "frozen_author_artifact_sha256": FROZEN,
        "verifier_sha256": file_digest(Path(__file__)),
        "prime": PRIME,
        "prime_trial_division_checked": True,
        "small_arithmetic_checks": arithmetic_checks,
        "auxiliary_dimension": 11,
        "coefficient_count": len(expected_coefficients),
        "coefficients": expected_coefficients,
        "blocks": output_blocks,
        "all_coefficient_basis_entry_and_determinant_data_match": True,
        "total_recorded_matrix_entries": sum(block["dimension"] ** 2 for block in output_blocks),
        "shared_quadratic_block_integer_equality": True,
        "rational_joint_nonsingularity": True,
        "elapsed_seconds": round(time.monotonic() - started, 3),
    }
    destination = DIRECTORY / "septic-eleven-auxiliary-extension-independent.json"
    destination.write_text(json.dumps(report, separators=(",", ":")) + "\n")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ("coefficients", "blocks")}, indent=2, sort_keys=True))
    print("Pfaffian:", output_blocks[1]["independent_arithmetic"]["pfaffian_mod_prime"])


if __name__ == "__main__":
    main()
