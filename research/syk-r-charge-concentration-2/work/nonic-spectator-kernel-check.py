"""One actual ambient-nine deficient spectator fixture for the new helper."""

import importlib.util
import itertools
import json
from pathlib import Path
import struct
import tempfile


WORK = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "mixed_pipeline", WORK / "nonic-mixed-second-order.py"
)
pipeline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pipeline)
P = 251


def sign(left, right):
    parity = sum((right & ((1 << i) - 1)).bit_count()
                 for i in range(9) if left & (1 << i))
    return -1 if parity % 2 else 1


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    return [[sum(x * y for x, y in zip(row, column)) % P
             for column in transpose(b)] for row in a]


def eliminate(matrix):
    a = [[value % P for value in row] for row in matrix]
    order, columns, determinant = list(range(len(a))), [], 1
    for j in range(len(a[0])):
        k = len(columns)
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            order[k], order[pivot] = order[pivot], order[k]
            determinant = -determinant
        diagonal = a[k][j]
        determinant = determinant * diagonal % P
        inverse = pow(diagonal, -1, P)
        a[k] = [x * inverse % P for x in a[k]]
        for i in range(k + 1, len(a)):
            scale = a[i][j]
            a[i] = [(x - scale * y) % P for x, y in zip(a[i], a[k])]
        columns.append(j)
        if len(columns) == len(a):
            break
    return order[:len(columns)], columns, determinant


def solve(a, rhs):
    n = len(a)
    aug = [[x % P for x in row + right] for row, right in zip(a, rhs)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[pivot] = aug[pivot], aug[j]
        inverse = pow(aug[j][j], -1, P)
        aug[j] = [x * inverse % P for x in aug[j]]
        for i in range(n):
            if i == j:
                continue
            scale = aug[i][j]
            aug[i] = [(x - scale * y) % P for x, y in zip(aug[i], aug[j])]
    return [row[n:] for row in aug]


def raw(path, rows, columns):
    values = [int(value[0]) % P for value in struct.iter_unpack("<f", Path(path).read_bytes())]
    assert len(values) == rows * columns
    return [values[i * columns:(i + 1) * columns] for i in range(rows)]


def submatrix(matrix, rows, columns):
    return [[matrix[i][j] for j in columns] for i in rows]


def main():
    directory = Path(tempfile.mkdtemp(prefix="nonic-spectator-kernel-"))
    # beta = ell wedge omega on the seven-dimensional core. This gives a
    # non-coordinate kernel, while remaining an actual exterior cubic.
    ell = [1, 2, 3, 5, 7, 11, 13]
    omega = {(1 << 1) | (1 << 2): 1,
             (1 << 3) | (1 << 4): 5,
             (1 << 5) | (1 << 6): 7}
    coefficient = {}
    for i, value in enumerate(ell):
        left = 1 << i
        for right, weight in omega.items():
            if left & right:
                continue
            mask = left | right
            coefficient[mask] = (coefficient.get(mask, 0)
                                 + value * weight * sign(left, right)) % P
    core_two = sorted(sum(1 << i for i in indices)
                      for indices in itertools.combinations(range(7), 2))
    w = [mask | (1 << 7) for mask in core_two]
    u = [mask | (1 << 8) for mask in reversed(core_two)]
    full = (1 << 9) - 1

    def pairing(left, right):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (coefficient.get(middle, 0) * sign(left, middle)
                * sign(left | middle, right)) % P

    b = [[pairing(left, right) for right in u] for left in w]
    wall_basis = w + u
    wall = [[pairing(left, right) for right in wall_basis] for left in wall_basis]
    rows, columns, _ = eliminate(b)
    n, r = len(b), len(rows)
    assert (n, r) == (21, 15)
    # Reorder the certified minor explicitly to exercise local PLUQ column
    # transport as well as the physical row and column basis maps.
    rows = rows[::-1]
    columns = columns[4:] + columns[:4]
    free_rows = sorted(set(range(n)) - set(rows))
    free_columns = sorted(set(range(n)) - set(columns))
    h, k = n - r, 2 * (n - r)
    minor = submatrix(b, rows, columns)
    assert len(eliminate(minor)[0]) == r
    assert all(wall[i][j] == (
        b[i][j - n] if i < n <= j else
        -b[j][i - n] % P if j < n <= i else 0
    ) for i in range(2 * n) for j in range(2 * n))
    b_file = directory / "B.bin"
    b_file.write_bytes(b"".join(struct.pack("<IIH", i, j, value)
                                for i, row in enumerate(b)
                                for j, value in enumerate(row) if value))
    original_certificate = directory / "known-rank.json"
    pipeline.publish(original_certificate, {
        "source": "exact Python elimination of actual exterior beta=ell wedge omega",
        "rank": r, "rows": n, "cols": n, "input_sha256": pipeline.sha(b_file),
        "minor": {"row_index": rows, "column_index": columns,
                  "determinant_mod_prime": eliminate(minor)[2]},
    })
    source_hash = {name: pipeline.sha(WORK / name) for name in (
        "nonic-spectator-kernel-engine.cpp", "nonic-wall-rank-engine.cpp"
    )}
    factor_file, kernel_file, x_file, y_file = [
        directory / name for name in ("M.f32", "K.f32", "X.f32", "Y.f32")
    ]
    certificate = directory / "kernel.json"
    binary = pipeline.build("nonic-spectator-kernel-engine.cpp")
    command = [
        binary, "--size", n, "--rank", r, "--prime", P,
        "--input", b_file, "--input-sha256", pipeline.sha(b_file),
        "--pivot-rows", pipeline.index_file(directory / "R.u32", rows),
        "--pivot-columns", pipeline.index_file(directory / "C.u32", columns),
        "--factor-output", factor_file, "--kernel-output", kernel_file,
        "--right-compact-output", x_file, "--left-compact-output", y_file,
        "--output", certificate,
        "--source-sha256", source_hash["nonic-spectator-kernel-engine.cpp"],
        "--backend-sha256", source_hash["nonic-wall-rank-engine.cpp"],
        "--rank-certificate-sha256", pipeline.sha(original_certificate),
    ]
    _, stderr, elapsed = pipeline.run(command, 60)
    native = pipeline.read_json(certificate)
    assert native["rank"] == r and native["known_wall_rank"] == 2 * r
    assert native["reconstructed_minor_rank"] == r
    assert native["reconstructed_minor_determinant_mod_prime"] == eliminate(minor)[2]
    assert native["coordinate_rows"] == free_rows + [n + j for j in free_columns]
    assert native["pivot_rows"]["sha256"] == pipeline.sha(directory / "R.u32")
    assert native["pivot_columns"]["sha256"] == pipeline.sha(directory / "C.u32")
    factor = native["factorization"]
    factor_rows, factor_columns = factor["row_order"], factor["column_order"]
    assert factor_columns != list(range(r))
    assert factor["physical_row_order"] == [rows[i] for i in factor_rows]
    assert factor["physical_column_order"] == [columns[i] for i in factor_columns]
    lu = raw(factor_file, r, r)
    lower = [[lu[i][j] if i > j else int(i == j) for j in range(r)] for i in range(r)]
    upper = [[lu[i][j] if i <= j else 0 for j in range(r)] for i in range(r)]
    assert product(lower, upper) == submatrix(minor, factor_rows, factor_columns)
    x = solve(minor, submatrix(b, rows, free_columns))
    y = solve(transpose(minor), transpose(submatrix(b, free_rows, columns)))
    assert raw(x_file, r, h) == x
    assert raw(y_file, r, h) == y
    expected_kernel = [[0] * k for _ in range(2 * n)]
    for i in range(r):
        for j in range(h):
            expected_kernel[rows[i]][j] = -y[i][j] % P
            expected_kernel[n + columns[i]][h + j] = -x[i][j] % P
    for j in range(h):
        expected_kernel[free_rows[j]][j] = 1
        expected_kernel[n + free_columns[j]][h + j] = 1
    kernel = raw(kernel_file, 2 * n, k)
    assert kernel == expected_kernel
    assert all(not x for row in product(wall, kernel) for x in row)
    assert len(eliminate(kernel)[0]) == k
    assert len(eliminate(wall)[0]) == 2 * r
    assert submatrix(kernel, native["coordinate_rows"], range(k)) == [
        [int(i == j) for j in range(k)] for i in range(k)
    ]
    for key in ("factorization", "kernel", "right_compact", "left_compact"):
        assert native[key]["sha256"] == pipeline.sha(native[key]["path"])
    result = {
        "status": "actual_exterior_spectator_kernel_passed",
        "prime": P, "ambient_dimension": 9, "coefficient_degree": 3, "wall_degree": 3,
        "coefficient_definition": "beta=ell wedge (e1e2+5e3e4+7e5e6)",
        "ell": ell, "coefficient_by_mask": coefficient,
        "block_size": n, "block_rank": r, "wall_dimension": 2 * n,
        "wall_rank": 2 * r, "kernel_dimension": k,
        "pivot_row_index": rows, "pivot_column_index": columns,
        "local_factor_row_order": factor_rows, "local_factor_column_order": factor_columns,
        "nontrivial_physical_row_and_column_order": True,
        "nontrivial_local_column_permutation": True,
        "factor_matches_original_ordered_minor": True,
        "all_compact_entries_equal_direct_solve": True,
        "all_kernel_entries_equal_direct_physical_calculation": True,
        "physical_kernel_residual_zero": True,
        "coordinate_rows_give_identity": True,
        "kernel_dimension_equals_exact_nullity": True,
        "source_sha256": source_hash,
        "check_script_sha256": pipeline.sha(Path(__file__)),
        "binary": pipeline.record(binary),
        "known_rank_certificate": pipeline.record(original_certificate),
        "kernel_certificate": pipeline.record(certificate),
        "artifact_directory": str(directory),
        "native_seconds": elapsed,
        "native_stderr": stderr.strip(),
    }
    pipeline.publish(WORK / "nonic-spectator-kernel-check.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
