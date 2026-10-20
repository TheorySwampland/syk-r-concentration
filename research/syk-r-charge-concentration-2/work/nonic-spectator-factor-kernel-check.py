"""Tiny physical fixture for recovering a spectator kernel from a full factor."""

import importlib.util
import itertools
import json
from pathlib import Path
import struct
import tempfile


WORK = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "spectator_check", WORK / "nonic-spectator-kernel-check.py"
)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
pipeline = check.pipeline
P = check.P


def physical_fixture():
    ell = [1, 2, 3, 5, 7, 11, 13]
    omega = {(1 << 1) | (1 << 2): 1,
             (1 << 3) | (1 << 4): 5,
             (1 << 5) | (1 << 6): 7}
    coefficient = {}
    for i, value in enumerate(ell):
        left = 1 << i
        for right, weight in omega.items():
            if not left & right:
                mask = left | right
                coefficient[mask] = (coefficient.get(mask, 0)
                                     + value * weight * check.sign(left, right)) % P
    core_two = sorted(sum(1 << i for i in indices)
                      for indices in itertools.combinations(range(7), 2))
    w = [mask | (1 << 7) for mask in core_two]
    u = [mask | (1 << 8) for mask in reversed(core_two)]
    full = (1 << 9) - 1

    def pairing(left, right):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (coefficient.get(middle, 0) * check.sign(left, middle)
                * check.sign(left | middle, right)) % P

    b = [[pairing(left, right) for right in u] for left in w]
    wall = [[pairing(left, right) for right in w + u] for left in w + u]
    return ell, coefficient, b, wall


def packed_factor(matrix):
    """Return exact complete-pivot LU with deliberately unsorted free tails."""
    n = len(matrix)
    row_order = list(reversed(range(n)))
    column_order = list(range(8, n)) + list(range(8))
    packed = check.submatrix(matrix, row_order, column_order)
    rank = 0
    for k in range(n):
        pivot = next(((i, j) for i in range(k, n) for j in range(k, n)
                      if packed[i][j]), None)
        if pivot is None:
            break
        i, j = pivot
        packed[k], packed[i] = packed[i], packed[k]
        row_order[k], row_order[i] = row_order[i], row_order[k]
        for row in packed:
            row[k], row[j] = row[j], row[k]
        column_order[k], column_order[j] = column_order[j], column_order[k]
        inverse = pow(packed[k][k], -1, P)
        for i in range(k + 1, n):
            packed[i][k] = packed[i][k] * inverse % P
            scale = packed[i][k]
            for j in range(k + 1, n):
                packed[i][j] = (packed[i][j] - scale * packed[k][j]) % P
        rank += 1
    assert all(not packed[i][j]
               for i in range(rank, n) for j in range(rank, n))

    # Moving only the free tails preserves L*U. Both physical free orders
    # intentionally disagree with the ascending order required in X, Y and K.
    free_rows = sorted(row_order[rank:], reverse=True)
    free_columns = sorted(column_order[rank:])
    free_columns = free_columns[2:] + free_columns[:2]
    new_rows = row_order[:rank] + free_rows
    new_columns = column_order[:rank] + free_columns
    row_position = {value: i for i, value in enumerate(row_order)}
    column_position = {value: i for i, value in enumerate(column_order)}
    packed = check.submatrix(
        packed, [row_position[i] for i in new_rows],
        [column_position[j] for j in new_columns],
    )
    return packed, new_rows, new_columns, rank


def unpack(packed, rank):
    n = len(packed)
    lower = [[packed[i][j] if i > j else int(i == j)
              for j in range(rank)] for i in range(n)]
    upper = [[packed[i][j] if i <= j else 0
              for j in range(n)] for i in range(rank)]
    return lower, upper


def write_raw(path, matrix):
    path.write_bytes(b"".join(struct.pack("<f", value if value <= 125 else value - P)
                              for row in matrix for value in row))


def main():
    directory = Path(tempfile.mkdtemp(prefix="nonic-spectator-factor-kernel-"))
    ell, coefficient, b, wall = physical_fixture()
    packed, row_order, column_order, r = packed_factor(b)
    n, h = len(b), len(b) - r
    k = 2 * h
    assert (n, r, k) == (21, 15, 12)
    rows, columns = row_order[:r], column_order[:r]
    free_rows = sorted(row_order[r:])
    free_columns = sorted(column_order[r:])
    assert row_order != list(range(n)) and column_order != list(range(n))
    assert row_order[r:] != free_rows and column_order[r:] != free_columns
    assert len(check.eliminate(b)[0]) == r
    assert all(wall[i][j] == (
        b[i][j - n] if i < n <= j else
        -b[j][i - n] % P if j < n <= i else 0
    ) for i in range(2 * n) for j in range(2 * n))
    lower, upper = unpack(packed, r)
    assert check.product(lower, upper) == check.submatrix(b, row_order, column_order)
    minor = check.submatrix(b, rows, columns)
    determinant = 1
    for i in range(r):
        determinant = determinant * packed[i][i] % P
    assert determinant == check.eliminate(minor)[2] != 0

    full_file = directory / "full.f32"
    write_raw(full_file, packed)
    b_file = directory / "B.bin"
    b_file.write_bytes(b"".join(struct.pack("<IIH", i, j, value)
                                for i, row in enumerate(b)
                                for j, value in enumerate(row) if value))
    row_file = pipeline.index_file(directory / "all-row.u32", row_order)
    column_file = pipeline.index_file(directory / "all-column.u32", column_order)
    original_certificate = directory / "known-rank.json"
    pipeline.publish(original_certificate, {
        "source": "exact Python complete-pivot LU of actual exterior beta=ell wedge omega",
        "rank": r, "rows": n, "cols": n, "input_sha256": pipeline.sha(b_file),
        "minor": {"row_index": rows, "column_index": columns,
                  "determinant_mod_prime": determinant},
        "factorization": {
            **pipeline.record(full_file), "row_order": row_order,
            "column_order": column_order, "format": "float32-le-row-major",
        },
    })
    source_hash = {name: pipeline.sha(WORK / name) for name in (
        "nonic-spectator-factor-kernel-engine.cpp", "nonic-wall-rank-engine.cpp"
    )}
    factor_file, kernel_file, x_file, y_file = [
        directory / name for name in ("M.f32", "K.f32", "X.f32", "Y.f32")
    ]
    certificate = directory / "kernel.json"
    binary = pipeline.build("nonic-spectator-factor-kernel-engine.cpp")
    command = [
        binary, "--size", n, "--rank", r, "--prime", P,
        "--factor-input", full_file, "--factor-sha256", pipeline.sha(full_file),
        "--row-order", row_file, "--column-order", column_file,
        "--minor-determinant", determinant,
        "--factor-output", factor_file, "--kernel-output", kernel_file,
        "--right-compact-output", x_file, "--left-compact-output", y_file,
        "--output", certificate,
        "--source-sha256", source_hash["nonic-spectator-factor-kernel-engine.cpp"],
        "--backend-sha256", source_hash["nonic-wall-rank-engine.cpp"],
        "--rank-certificate-sha256", pipeline.sha(original_certificate),
    ]
    _, stderr, elapsed = pipeline.run(command, 60)
    native = pipeline.read_json(certificate)
    assert native["status"] == "exact_spectator_kernel_from_retained_factor"
    assert native["prime"] == P and native["size"] == n
    assert native["rank"] == r and native["known_wall_rank"] == 2 * r
    assert native["kernel_dimension"] == k
    assert native["retained_minor_rank"] == r
    assert native["retained_minor_determinant_mod_prime"] == determinant
    assert native["known_minor_determinant_mod_prime"] == determinant
    assert native["rank_recomputed"] is False
    assert native["full_matrix_rank_recomputed"] is False
    assert native["pivot_rows"]["index"] == rows
    assert native["pivot_columns"]["index"] == columns
    assert native["free_row_index"] == free_rows
    assert native["free_column_index"] == free_columns
    assert native["coordinate_rows"] == free_rows + [n + j for j in free_columns]
    assert native["full_input_factor"]["sha256"] == pipeline.sha(full_file)
    assert Path(native["full_input_factor"]["path"]).resolve() == full_file.resolve()
    assert native["rank_certificate_sha256"] == pipeline.sha(original_certificate)
    assert native["source_sha256"] == {
        "engine": source_hash["nonic-spectator-factor-kernel-engine.cpp"],
        "frozen_backend": source_hash["nonic-wall-rank-engine.cpp"],
    }
    factor = native["factorization"]
    assert factor["row_order"] == factor["column_order"] == list(range(r))
    assert factor["physical_row_order"] == rows
    assert factor["physical_column_order"] == columns
    lu = check.raw(factor_file, r, r)
    assert lu == check.submatrix(packed, range(r), range(r))
    minor_lower, minor_upper = unpack(lu, r)
    assert check.product(minor_lower, minor_upper) == minor
    x = check.solve(minor, check.submatrix(b, rows, free_columns))
    y = check.solve(check.transpose(minor),
                    check.transpose(check.submatrix(b, free_rows, columns)))
    assert check.raw(x_file, r, h) == x
    assert check.raw(y_file, r, h) == y
    expected_kernel = [[0] * k for _ in range(2 * n)]
    for i in range(r):
        for j in range(h):
            expected_kernel[rows[i]][j] = -y[i][j] % P
            expected_kernel[n + columns[i]][h + j] = -x[i][j] % P
    for j in range(h):
        expected_kernel[free_rows[j]][j] = 1
        expected_kernel[n + free_columns[j]][h + j] = 1
    kernel = check.raw(kernel_file, 2 * n, k)
    assert kernel == expected_kernel
    assert all(not value for row in check.product(wall, kernel) for value in row)
    assert len(check.eliminate(kernel)[0]) == k
    assert len(check.eliminate(wall)[0]) == 2 * r
    assert check.submatrix(kernel, native["coordinate_rows"], range(k)) == [
        [int(i == j) for j in range(k)] for i in range(k)
    ]
    for key, dimensions in (
        ("factorization", (r, r)), ("kernel", (2 * n, k)),
        ("right_compact", (r, h)), ("left_compact", (r, h)),
    ):
        assert (native[key]["rows"], native[key]["cols"]) == dimensions
        assert native[key]["sha256"] == pipeline.sha(native[key]["path"])
        assert native[key]["byte_count"] == 4 * dimensions[0] * dimensions[1]
    result = {
        "status": "actual_exterior_spectator_factor_kernel_passed",
        "prime": P, "ambient_dimension": 9, "coefficient_degree": 3, "wall_degree": 3,
        "coefficient_definition": "beta=ell wedge (e1e2+5e3e4+7e5e6)",
        "ell": ell, "coefficient_by_mask": coefficient,
        "block_size": n, "block_rank": r, "wall_dimension": 2 * n,
        "wall_rank": 2 * r, "kernel_dimension": k,
        "full_factor_row_order": row_order,
        "full_factor_column_order": column_order,
        "pivot_row_index": rows, "pivot_column_index": columns,
        "free_row_index": free_rows, "free_column_index": free_columns,
        "full_factor_generated_by_pure_python": True,
        "nontrivial_physical_row_and_column_order": True,
        "both_full_factor_free_tails_are_unsorted": True,
        "full_factor_reconstructs_original_physical_matrix": True,
        "compact_factor_matches_original_ordered_minor": True,
        "all_compact_entries_equal_direct_solve": True,
        "all_kernel_entries_equal_direct_physical_calculation": True,
        "physical_kernel_residual_zero": True,
        "coordinate_rows_give_identity": True,
        "kernel_dimension_equals_exact_nullity": True,
        "source_sha256": source_hash,
        "check_script_sha256": pipeline.sha(Path(__file__)),
        "pure_python_helper_sha256": pipeline.sha(WORK / "nonic-spectator-kernel-check.py"),
        "binary": pipeline.record(binary),
        "full_factor": pipeline.record(full_file),
        "known_rank_certificate": pipeline.record(original_certificate),
        "kernel_certificate": pipeline.record(certificate),
        "artifact_directory": str(directory),
        "native_seconds": elapsed, "native_stderr": stderr.strip(),
    }
    pipeline.publish(WORK / "nonic-spectator-factor-kernel-check.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
