"""One compatible projected-form check on a singular actual spectator wall.

Reference arithmetic is pure Python. Only the new spectator-projected native
interface is invoked; existing native factor/kernel pipelines are not rerun.
"""

import argparse
import hashlib
import importlib.util
import itertools
import json
import os
from pathlib import Path
import random
import shlex
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
P = 251
RHS_SEED = 2026102015018
REFERENCE_PATH = WORK / "nonic-star-projected-check.py"
spec = importlib.util.spec_from_file_location("independent_reference", REFERENCE_PATH)
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def submatrix(a, rows, columns):
    return [[a[i][j] for j in columns] for i in rows]


def physical_fixture():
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
                                 + value * weight * reference.exterior_sign(left, right)) % P
    core_two = sorted(sum(1 << i for i in indices)
                      for indices in itertools.combinations(range(7), 2))
    w = [mask | (1 << 7) for mask in core_two]
    u = [mask | (1 << 8) for mask in reversed(core_two)]
    basis = w + u
    full = (1 << 9) - 1

    def pairing(left, right):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (coefficient.get(middle, 0) * reference.exterior_sign(left, middle)
                * reference.exterior_sign(left | middle, right)) % P

    b = [[pairing(left, right) for right in u] for left in w]
    wall = [[pairing(left, right) for right in basis] for left in basis]
    n = len(b)
    assert n == 21 and reference.rank(b) == 15 and reference.rank(wall) == 30
    assert all(wall[i][j] == (
        b[i][j - n] if i < n <= j else
        -b[j][i - n] % P if j < n <= i else 0
    ) for i in range(2 * n) for j in range(2 * n))
    # Select independent physical row/column sets, then deliberately reorder
    # both. The subsequent local LU adds separate nontrivial permutations.
    rows = reference.rref(reference.transpose(b))[1][::-1]
    columns = reference.rref(b)[1]
    columns = columns[4:] + columns[:4]
    r = len(rows)
    minor = submatrix(b, rows, columns)
    assert reference.rank(minor) == r == 15
    free_rows = sorted(set(range(n)) - set(rows))
    free_columns = sorted(set(range(n)) - set(columns))
    x = reference.solve(minor, submatrix(b, rows, free_columns))
    y = reference.solve(reference.transpose(minor),
                        reference.transpose(submatrix(b, free_rows, columns)))
    nullity = n - r
    left = [[0] * nullity for _ in range(n)]
    right = [[0] * nullity for _ in range(n)]
    for i in range(r):
        for j in range(nullity):
            left[rows[i]][j] = -y[i][j] % P
            right[columns[i]][j] = -x[i][j] % P
    for j in range(nullity):
        left[free_rows[j]][j] = 1
        right[free_columns[j]][j] = 1
    width = 8
    rng = random.Random(RHS_SEED)
    known_solution = [[rng.randrange(P) for _ in range(width)] for _ in range(2 * n)]
    rhs = reference.product(wall, known_solution)
    assert any(v for row in submatrix(rhs, free_rows, range(width)) for v in row)
    assert any(v for row in submatrix(rhs, [n + j for j in free_columns], range(width))
               for v in row)
    assert all(not v for row in reference.product(reference.transpose(left), rhs[:n])
               for v in row)
    assert all(not v for row in reference.product(reference.transpose(right), rhs[n:])
               for v in row)
    expected_form = reference.product(reference.transpose(rhs), known_solution)
    assert reference.rank(expected_form) > 0
    pivot_solution = reference.solve(minor, [rhs[i] for i in rows])
    expected_z = [[0] * width for _ in range(n)]
    for i, col in enumerate(columns):
        expected_z[col] = pivot_solution[i]
    assert reference.product(b, expected_z) == rhs[:n]
    t = reference.product(reference.transpose(rhs[n:]), expected_z)
    assert [[(t[i][j] - t[j][i]) % P for j in range(width)]
            for i in range(width)] == expected_form
    return {
        "ell": ell, "coefficient": coefficient, "physical_basis": basis,
        "b": b, "wall": wall, "minor": minor, "rows": rows, "columns": columns,
        "free_rows": free_rows, "free_columns": free_columns, "x": x, "y": y,
        "left_kernel": left, "right_kernel": right, "rhs": rhs,
        "known_solution": known_solution, "expected_z": expected_z,
        "expected_form": expected_form,
    }


def build_engine():
    source = WORK / "nonic-spectator-projected-engine.cpp"
    shared = WORK / "nonic-wall-rank-engine.cpp"
    digest = hashlib.sha256(source.read_bytes() + shared.read_bytes()).hexdigest()
    target = Path(tempfile.gettempdir()) / f"nonic-spectator-projected-engine-{digest[:20]}"
    if not target.exists():
        config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
        flags = []
        for option in ("--cflags", "--libs", "--blas-libs"):
            flags += shlex.split(subprocess.check_output([config, option], text=True))
        subprocess.run(["clang++", "-std=c++17", "-O3", "-DNDEBUG",
                        "-Wno-deprecated-declarations", str(source), "-o", str(target),
                        *flags, "-framework", "Accelerate"], check=True, timeout=180)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path)
    args = parser.parse_args()
    engine = (args.engine or build_engine()).resolve()
    directory = Path(tempfile.mkdtemp(prefix="nonic-spectator-projected-check-", dir=UNIT / "tmp"))
    fixture = physical_fixture()
    n, r, width = len(fixture["b"]), len(fixture["rows"]), len(fixture["rhs"][0])
    lu, local_rows, local_columns, _ = reference.full_row_factor(fixture["minor"])
    files = {
        "factor": reference.write_raw(directory / "M-factor.f32", lu),
        "factor_row_order": reference.write_order(directory / "M-row.u32", local_rows),
        "factor_column_order": reference.write_order(directory / "M-column.u32", local_columns),
        "pivot_rows": reference.write_order(directory / "R.u32", fixture["rows"]),
        "pivot_columns": reference.write_order(directory / "C.u32", fixture["columns"]),
        "right_compact": reference.write_raw(directory / "X.f32", fixture["x"]),
        "left_compact": reference.write_raw(directory / "Y.f32", fixture["y"]),
        "rhs": reference.write_raw(directory / "U.f32", fixture["rhs"]),
    }
    physical_reference = directory / "physical-reference.json"
    reference.publish(physical_reference, fixture | {
        "prime": P, "rhs_seed": RHS_SEED, "local_factor_row_order": local_rows,
        "local_factor_column_order": local_columns,
    })
    form_path, z_path = directory / "H.f32", directory / "Z.f32"
    certificate_path = directory / "native.json"
    # This argument block follows the standalone projected helper's contract.
    command = [
        str(engine), "--size", n, "--rank", r, "--rhs-width", width, "--prime", P,
        "--minor-factor", files["factor"],
        "--minor-factor-sha256", reference.sha(files["factor"]),
        "--minor-row-order", files["factor_row_order"],
        "--minor-column-order", files["factor_column_order"],
        "--pivot-rows", files["pivot_rows"], "--pivot-columns", files["pivot_columns"],
        "--x", files["right_compact"], "--x-sha256", reference.sha(files["right_compact"]),
        "--y", files["left_compact"], "--y-sha256", reference.sha(files["left_compact"]),
        "--rhs", files["rhs"], "--rhs-sha256", reference.sha(files["rhs"]),
        "--form-output", form_path, "--z-output", z_path, "--output", certificate_path,
    ]
    command = list(map(str, command))
    environment = dict(os.environ)
    environment["OMP_NUM_THREADS"] = "1"
    environment["VECLIB_MAXIMUM_THREADS"] = "1"
    start = time.monotonic()
    subprocess.run(command, check=True, timeout=60, env=environment)
    wall_seconds = time.monotonic() - start
    native = json.loads(certificate_path.read_text())
    assert native["compatibility_left_verified"] is True
    assert native["compatibility_right_verified"] is True
    actual_form = reference.read_raw(form_path, width, width)
    actual_z = reference.read_raw(z_path, n, width)
    assert actual_form == fixture["expected_form"]
    assert native["rank"] == reference.rank(actual_form)
    assert actual_z == fixture["expected_z"]
    assert reference.product(fixture["b"], actual_z) == fixture["rhs"][:n]
    assert all(not x for row in submatrix(actual_z, fixture["free_columns"], range(width))
               for x in row)
    result = {
        "status": "literal_singular_spectator_projected_interface_passed",
        "prime": P, "ambient_dimension": 9, "coefficient_degree": 3, "wall_degree": 3,
        "coefficient_definition": "beta=ell wedge (e1e2+5e3e4+7e5e6)",
        "ell": fixture["ell"], "block_size": n, "block_rank": r,
        "wall_dimension": 2 * n, "wall_rank": 2 * r,
        "kernel_dimension": 2 * (n - r), "rhs_width": width, "rhs_seed": RHS_SEED,
        "rhs_construction": "U=D*V for a deterministic dense thin V",
        "projected_reference": "U^T*V; D*V=U",
        "form_rank": reference.rank(actual_form),
        "pivot_row_index": fixture["rows"], "pivot_column_index": fixture["columns"],
        "local_factor_row_order": local_rows, "local_factor_column_order": local_columns,
        "nontrivial_physical_row_order": fixture["rows"] != sorted(fixture["rows"]),
        "nontrivial_physical_column_order": fixture["columns"] != sorted(fixture["columns"]),
        "nontrivial_local_row_order": local_rows != list(range(r)),
        "nontrivial_local_column_order": local_columns != list(range(r)),
        "both_rhs_compatibilities_exact_in_reference": True,
        "both_rhs_compatibilities_verified_by_native": True,
        "both_compatibility_checks_have_nonzero_free_rhs_entries": True,
        "all_form_entries_equal_compatible_solution_reference": True,
        "all_z_entries_equal_direct_pivot_solve": True,
        "b_times_z_equals_rhs_W": True, "free_solution_coordinates_zero": True,
        "form_compared_entry_count": width * width, "z_compared_entry_count": n * width,
        "old_native_pipeline_run_count": 0, "new_native_interface_run_count": 1,
        "artifact_directory": str(directory), "physical_reference": reference.record(physical_reference),
        "input": {key: reference.record(path) for key, path in files.items()},
        "native_certificate": reference.record(certificate_path),
        "form": reference.record(form_path), "z": reference.record(z_path),
        "native_result": native, "command": command, "wall_seconds": wall_seconds,
        "process_limit_seconds": 60, "check_script_sha256": reference.sha(Path(__file__)),
        "reference_helper": reference.record(REFERENCE_PATH),
        "source_sha256": {
            name: reference.sha(WORK / name) for name in
            ("nonic-spectator-projected-engine.cpp", "nonic-wall-rank-engine.cpp")
        },
        "executable": reference.record(engine),
    }
    reference.publish(WORK / "nonic-spectator-projected-check.json", result)
    print(json.dumps({key: result[key] for key in (
        "status", "block_size", "block_rank", "wall_rank", "kernel_dimension",
        "rhs_width", "form_rank", "form_compared_entry_count", "z_compared_entry_count",
        "wall_seconds", "artifact_directory", "source_sha256",
    )}, indent=2))


if __name__ == "__main__":
    main()
