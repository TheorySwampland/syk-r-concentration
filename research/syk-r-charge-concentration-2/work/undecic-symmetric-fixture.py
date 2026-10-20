"""One actual G2 wall fixture and one two-dimensional high-bit physical block."""

from __future__ import annotations

import argparse
import hashlib
from itertools import combinations
import json
from pathlib import Path
import struct
import subprocess
import sys


DIRECTORY = Path(__file__).resolve().parent
PRIME = 251


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_mask(path: Path, mask: list[int]) -> None:
    path.write_bytes(b"".join(struct.pack("<Q", value) for value in mask))


def save_coefficient(path: Path, coefficient: dict[int, int]) -> None:
    path.write_bytes(b"".join(
        struct.pack("<QH", mask, value % PRIME)
        for mask, value in sorted(coefficient.items())
    ))


def mask(indices) -> int:
    return sum(1 << index for index in indices)


def wedge_sign(left: int, right: int) -> int:
    parity = 0
    for index in range(left.bit_length()):
        if left & (1 << index):
            parity ^= (right & ((1 << index) - 1)).bit_count() & 1
    return -1 if parity else 1


def physical_matrix(basis: list[int], coefficient: dict[int, int], ambient: int):
    all_mask = (1 << ambient) - 1
    result = []
    for row in basis:
        line = []
        for column in basis:
            if row & column:
                line.append(0)
                continue
            complement = all_mask ^ row ^ column
            value = coefficient.get(complement, 0)
            value *= wedge_sign(row, complement) * wedge_sign(row | complement, column)
            line.append(value % PRIME)
        result.append(line)
    return result


def read_triplet(path: Path, row: int, column: int):
    result = [[0] * column for _ in range(row)]
    for i, j, value in struct.iter_unpack("<IIH", path.read_bytes()):
        result[i][j] = (result[i][j] + value) % PRIME
    return result


def read_float(path: Path, row: int, column: int):
    values = [value for value, in struct.iter_unpack("<f", path.read_bytes())]
    assert len(values) == row * column
    assert all(value.is_integer() for value in values)
    return [
        [int(value) % PRIME for value in values[i * column:(i + 1) * column]]
        for i in range(row)
    ]


def multiply(left, right):
    return [
        [
            sum(left[i][k] * right[k][j] for k in range(len(right))) % PRIME
            for j in range(len(right[0]))
        ]
        for i in range(len(left))
    ]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def selected(matrix, rows, columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def rank_and_determinant(matrix):
    work = [line[:] for line in matrix]
    row_count, column_count = len(work), len(work[0])
    rank = 0
    determinant = 1
    for column in range(column_count):
        pivot = next((i for i in range(rank, row_count) if work[i][column]), None)
        if pivot is None:
            continue
        if pivot != rank:
            work[pivot], work[rank] = work[rank], work[pivot]
            determinant = -determinant
        value = work[rank][column]
        determinant = determinant * value % PRIME
        inverse = pow(value, -1, PRIME)
        for i in range(rank + 1, row_count):
            multiplier = work[i][column] * inverse % PRIME
            for j in range(column, column_count):
                work[i][j] = (work[i][j] - multiplier * work[rank][j]) % PRIME
        rank += 1
        if rank == row_count:
            break
    return rank, determinant % PRIME if rank == row_count == column_count else 0


def invoke(script: str, *argument) -> None:
    subprocess.run(
        [sys.executable, str(DIRECTORY / script), *(str(value) for value in argument)],
        check=True, timeout=350,
    )


def construct(directory, mode, row_path, column_path, coefficient_path,
              stem, ambient=7, source_degree=2, coefficient_degree=3):
    output = directory / f"{stem}.bin"
    report = directory / f"{stem}.json"
    invoke(
        "undecic-wall-stream.py", "--mode", mode, "--ambient", ambient,
        "--source-degree", source_degree, "--coefficient-degree", coefficient_degree,
        "--coordinate", 0, "--prime", PRIME, "--row-basis", row_path,
        "--column-basis", column_path, "--coeff", coefficient_path,
        "--output", output, "--report", report,
    )
    return output, report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-directory", type=Path,
        default=DIRECTORY / "undecic-symmetric-fixture",
    )
    argument = parser.parse_args()
    directory = argument.output_directory.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    # Standard G2 three-form, using zero-based coordinate labels.
    coefficient = {
        mask((0, 1, 2)): 1,
        mask((0, 3, 4)): 1,
        mask((0, 5, 6)): 1,
        mask((1, 3, 5)): 1,
        mask((1, 4, 6)): -1,
        mask((2, 3, 6)): -1,
        mask((2, 4, 5)): -1,
    }
    all_basis = sorted(mask(pair) for pair in combinations(range(7), 2))
    rows = list(reversed([value for value in all_basis if value & 1]))
    columns = [value for value in all_basis if not value & 1]
    basis = rows + columns
    row_path, column_path = directory / "row-mask.bin", directory / "column-mask.bin"
    source_path, coefficient_path = directory / "source-mask.bin", directory / "coefficient.bin"
    save_mask(row_path, rows)
    save_mask(column_path, columns)
    save_mask(source_path, basis)
    save_coefficient(coefficient_path, coefficient)
    full_input, _ = construct(
        directory, "pair", source_path, source_path, coefficient_path, "full-wall",
    )
    b_input, b_construction = construct(
        directory, "B", row_path, column_path, coefficient_path, "B",
    )
    d_input, d_construction = construct(
        directory, "D", column_path, column_path, coefficient_path, "D",
    )
    direct = physical_matrix(basis, coefficient, 7)
    assert read_triplet(full_input, 21, 21) == direct
    assert direct == transpose(direct)
    b_matrix = selected(direct, range(6), range(6, 21))
    d_matrix = selected(direct, range(6, 21), range(6, 21))
    assert read_triplet(b_input, 6, 15) == b_matrix
    assert read_triplet(d_input, 15, 15) == d_matrix
    b_report = json.loads(b_construction.read_bytes())
    rank_path, factor_path = directory / "rank.json", directory / "factor.f32"
    invoke(
        "undecic-wall-rank-engine.py", "--rows", 6, "--cols", 15, "--prime", PRIME,
        "--input", b_input, "--output", rank_path, "--factor-output", factor_path,
        "--coefficient-sha256", digest(coefficient_path),
        "--row-basis-sha256", digest(row_path), "--column-basis-sha256", digest(column_path),
        "--source-sha256", b_report["constructor_cpp_sha256"], "--seed", "G2-integral-unit-form",
    )
    rank = json.loads(rank_path.read_bytes())
    assert rank["rank"] == 6
    pivot_rank, pivot_determinant = rank_and_determinant(selected(
        b_matrix, rank["minor"]["row_index"], rank["minor"]["column_index"],
    ))
    assert pivot_rank == 6
    assert pivot_determinant == rank["minor"]["determinant_mod_prime"]
    order = rank["factorization"]["column_order"]
    row_order = rank["factorization"]["row_order"]
    assert order != list(range(15)) or row_order != list(range(6))
    solve_path, x_path = directory / "solve.json", directory / "X.f32"
    invoke(
        "undecic-wall-rank-engine.py", "--solve-certificate", rank_path,
        "--kernel-output", x_path, "--output", solve_path,
    )
    x = read_float(x_path, 6, 9)
    assert multiply(selected(b_matrix, range(6), order[:6]), x) == selected(
        b_matrix, range(6), order[6:],
    )
    kernel = [[-value % PRIME for value in line] for line in x] + [
        [int(i == j) for j in range(9)] for i in range(9)
    ]
    direct_schur = multiply(
        transpose(kernel), multiply(selected(d_matrix, order, order), kernel),
    )
    schur_path, s_path = directory / "schur.json", directory / "S.f32"
    invoke(
        "undecic-wall-schur-engine.py", "--solve-certificate", solve_path,
        "--d-input", d_input, "--d-certificate", d_construction,
        "--matrix-output", s_path, "--output", schur_path,
    )
    schur = json.loads(schur_path.read_bytes())
    actual_schur = read_float(s_path, 9, 9)
    assert actual_schur == direct_schur
    assert actual_schur == transpose(actual_schur)
    diagonal_nonzero = sum(bool(actual_schur[i][i]) for i in range(9))
    assert diagonal_nonzero > 0
    assert diagonal_nonzero == schur["schur_nonzero_diagonal_count"]
    direct_rank, direct_determinant = rank_and_determinant(direct)
    residual_rank, residual_determinant = rank_and_determinant(actual_schur)
    assert (direct_rank, residual_rank) == (21, 9)
    assert schur["physical_wall_rank"] == direct_rank
    assert schur["physical_wall_determinant_mod_prime"] == direct_determinant
    assert schur["residual_determinant_mod_prime"] == residual_determinant
    physical_minor = schur["physical_minor"]
    lifted_rank, lifted_determinant = rank_and_determinant(selected(
        direct, physical_minor["row_index"], physical_minor["column_index"],
    ))
    assert lifted_rank == 21
    assert lifted_determinant == physical_minor["determinant_mod_prime"]

    high_row = mask([*range(1, 16), 33])
    high_coefficient_mask = mask((0, 18, 34))
    high_column = ((1 << 35) - 1) ^ high_row ^ high_coefficient_mask
    high_basis = [high_row, high_column]
    assert all(value.bit_count() == 16 for value in high_basis)
    high_source_path = directory / "high-bit-source-mask.bin"
    high_coefficient_path = directory / "high-bit-coefficient.bin"
    save_mask(high_source_path, high_basis)
    save_coefficient(high_coefficient_path, {high_coefficient_mask: 7})
    high_input, high_report = construct(
        directory, "pair", high_source_path, high_source_path,
        high_coefficient_path, "high-bit-pair", ambient=35,
        source_degree=16, coefficient_degree=3,
    )
    high_direct = physical_matrix(high_basis, {high_coefficient_mask: 7}, 35)
    assert high_direct == [[0, 244], [244, 0]]
    assert read_triplet(high_input, 2, 2) == high_direct
    source_names = [
        "undecic-wall-rank-engine.cpp", "undecic-wall-rank-engine.py",
        "undecic-wall-schur-engine.cpp", "undecic-wall-schur-engine.py",
        "undecic-wall-stream.cpp", "undecic-wall-stream.py",
        "undecic-star-prepare.py", "undecic-symmetric-fixture.py",
    ]
    resource = json.loads((DIRECTORY / "undecic-star-resource-plan.json").read_bytes())
    original_unchanged = {
        name: digest(DIRECTORY / name) == expected
        for name, expected in resource["closed_q9_source_sha256"].items()
    }
    assert all(original_unchanged.values())
    result = {
        "status": "one G2 physical fixture and one high-bit physical block passed",
        "prime": PRIME,
        "G2": {
            "ambient": 7, "coefficient_degree": 3, "source_degree": 2,
            "wall_dimension": 21, "wall_rank": direct_rank,
            "wall_determinant_mod_prime": direct_determinant,
            "B_shape": [6, 15], "B_rank": 6,
            "B_ordered_pivot_determinant_mod_prime": pivot_determinant,
            "nontrivial_factor_order": True,
            "residual_dimension": 9, "residual_rank": residual_rank,
            "residual_determinant_mod_prime": residual_determinant,
            "residual_nonzero_diagonal_count": diagonal_nonzero,
            "saved_factor_kernel_relation_verified": True,
            "ordered_physical_minor_determinant_verified": True,
        },
        "high_bit": {
            "ambient": 35, "coefficient_degree": 3, "source_degree": 16,
            "source_mask": high_basis, "coefficient_mask": high_coefficient_mask,
            "coefficient_value": 7, "physical_principal_matrix": high_direct,
            "rank_job_launched": False,
            "constructor_certificate": str(high_report),
        },
        "closed_q9_source_unchanged": original_unchanged,
        "source_sha256": {name: digest(DIRECTORY / name) for name in source_names},
        "artifact": {
            path.name: {"sha256": digest(path), "bytes": path.stat().st_size}
            for path in sorted(directory.iterdir()) if path.is_file()
        },
        "production_launched": False,
    }
    report_path = directory / "result.json"
    report_path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["G2"], indent=2))
    print(report_path)


if __name__ == "__main__":
    main()
