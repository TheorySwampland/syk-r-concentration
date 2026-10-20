"""One literal exterior-algebra check of the projected-star inverse interface.

Run with uv run --no-project python <this.py> [--engine <native-executable>].
Reference factors, kernels, and inverse actions use independent Python arithmetic.
Only the new projected-star native interface is executed; older pipelines are not.
"""

import argparse
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import random
import shlex
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
P = 251
SEED = 2026102009452


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path), "bytes": path.stat().st_size}


def publish(path, value):
    path = Path(path)
    temporary = path.with_name(path.name + f".partial.{os.getpid()}")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) % P for col in bt] for row in a]


def rref(a):
    a = [[x % P for x in row] for row in a]
    pivot_columns = []
    for col in range(len(a[0])):
        k = len(pivot_columns)
        candidate = next((i for i in range(k, len(a)) if a[i][col]), None)
        if candidate is None:
            continue
        a[k], a[candidate] = a[candidate], a[k]
        inverse = pow(a[k][col], -1, P)
        a[k] = [x * inverse % P for x in a[k]]
        for i in range(len(a)):
            if i != k:
                scale = a[i][col]
                a[i] = [(x - scale * y) % P for x, y in zip(a[i], a[k])]
        pivot_columns.append(col)
        if len(pivot_columns) == len(a):
            break
    return a, pivot_columns


def rank(a):
    return len(rref(a)[1])


def nullspace(a):
    reduced, pivots = rref(a)
    free = [j for j in range(len(a[0])) if j not in pivots]
    kernel = [[0] * len(free) for _ in range(len(a[0]))]
    for j, col in enumerate(free):
        kernel[col][j] = 1
        for i, pivot in enumerate(pivots):
            kernel[pivot][j] = -reduced[i][col] % P
    return kernel


def solve(a, rhs):
    n = len(a)
    aug = [[x % P for x in left + right] for left, right in zip(a, rhs)]
    for j in range(n):
        candidate = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[candidate] = aug[candidate], aug[j]
        inverse = pow(aug[j][j], -1, P)
        aug[j] = [x * inverse % P for x in aug[j]]
        for i in range(n):
            if i != j:
                scale = aug[i][j]
                aug[i] = [(x - scale * y) % P for x, y in zip(aug[i], aug[j])]
    return [row[n:] for row in aug]


def full_row_factor(a):
    """Independent complete-pivot LU after explicit physical basis transports."""
    rows, cols = len(a), len(a[0])
    row_order = list(reversed(range(rows)))
    column_order = list(range(11 % cols, cols)) + list(range(11 % cols))
    lu = [[a[i][j] % P for j in column_order] for i in row_order]
    for k in range(rows):
        candidate = next(((i, j) for i in range(k, rows)
                          for j in range(k, cols) if lu[i][j]), None)
        if candidate is None:
            raise AssertionError("physical B is not full row rank")
        i, j = candidate
        lu[k], lu[i] = lu[i], lu[k]
        row_order[k], row_order[i] = row_order[i], row_order[k]
        for row in lu:
            row[k], row[j] = row[j], row[k]
        column_order[k], column_order[j] = column_order[j], column_order[k]
        inverse = pow(lu[k][k], -1, P)
        for i in range(k + 1, rows):
            scale = lu[i][k] * inverse % P
            for j in range(k + 1, cols):
                lu[i][j] = (lu[i][j] - scale * lu[k][j]) % P
            lu[i][k] = scale
    lower = [[(1 if i == j else lu[i][j] if i > j else 0)
              for j in range(rows)] for i in range(rows)]
    upper = [[lu[i][j] if i <= j else 0 for j in range(cols)] for i in range(rows)]
    assert product(lower, upper) == [[a[i][j] % P for j in column_order] for i in row_order]
    assert row_order != list(range(rows))
    assert column_order != list(range(cols))
    return lu, row_order, column_order, upper


def write_raw(path, a):
    path.write_bytes(b"".join(struct.pack("<f", (x % P) - (P if x % P > P // 2 else 0))
                              for row in a for x in row))
    return path


def read_raw(path, rows, cols):
    values = [entry[0] for entry in struct.iter_unpack("<f", path.read_bytes())]
    assert len(values) == rows * cols
    assert all(math.isfinite(x) and x == int(x) for x in values)
    values = [int(x) % P for x in values]
    return [values[i * cols:(i + 1) * cols] for i in range(rows)]


def write_triplet(path, a):
    path.write_bytes(b"".join(struct.pack("<IIH", i, j, x % P)
                              for i, row in enumerate(a)
                              for j, x in enumerate(row) if x % P))
    return path


def write_order(path, values):
    path.write_bytes(b"".join(struct.pack("<I", value) for value in values))
    return path


def subsets(coordinates, degree):
    return sorted(sum(1 << i for i in indices)
                  for indices in itertools.combinations(coordinates, degree))


def exterior_sign(left, right):
    parity = sum((right & ((1 << i) - 1)).bit_count()
                 for i in range(9) if left >> i & 1) % 2
    return -1 if parity else 1


def physical_fixture():
    rng = random.Random(SEED)
    full = (1 << 9) - 1
    core_three = subsets(range(7), 3)
    core_two = subsets(range(7), 2)
    coefficient = {mask: rng.randrange(1, P) for mask in core_three}
    coefficient.update({(1 << i) | (1 << 7) | (1 << 8): rng.randrange(1, P)
                        for i in range(7)})
    gamma = {mask | (1 << spectator): rng.randrange(1, P)
             for spectator in (7, 8) for mask in core_two}
    charge_zero = sorted(core_three + [(1 << i) | (1 << 7) | (1 << 8)
                                      for i in range(7)])
    charge_one = sorted(mask | (1 << spectator)
                        for spectator in (7, 8) for mask in core_two)
    w = [mask for mask in charge_one if mask & 1]
    u = [mask for mask in charge_one if not mask & 1]
    basis = w + u

    def pairing(left, right, c):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (c.get(middle, 0) * exterior_sign(left, middle)
                * exterior_sign(left | middle, right)) % P

    def matrix(left, right, c):
        return [[pairing(i, j, c) for j in right] for i in left]

    wall = matrix(basis, basis, coefficient)
    b = matrix(w, u, coefficient)
    f = matrix(u, u, coefficient)
    assert (len(w), len(u)) == (12, 30)
    assert rank(wall) == 42
    assert all(not x for row in matrix(w, w, coefficient) for x in row)
    assert any(x for row in f for x in row)
    old_wall = matrix(charge_zero, charge_zero, coefficient)
    kernel = nullspace(old_wall)
    cross = matrix(charge_zero, basis, gamma)
    rhs = product(transpose(cross), kernel)
    assert len(kernel[0]) == 10
    return {
        "wall": wall, "b": b, "f": f, "rhs": rhs, "old_wall": old_wall,
        "kernel": kernel, "cross": cross, "basis": basis, "charge_zero_basis": charge_zero,
        "coefficient": coefficient, "gamma": gamma,
    }


def build_engine():
    source = WORK / "nonic-star-projected-engine.cpp"
    shared = WORK / "nonic-wall-rank-engine.cpp"
    digest = hashlib.sha256(source.read_bytes() + shared.read_bytes()).hexdigest()
    target = Path(tempfile.gettempdir()) / f"nonic-star-projected-engine-{digest[:20]}"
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
    directory = Path(tempfile.mkdtemp(prefix="nonic-star-projected-check-", dir=UNIT / "tmp"))
    fixture = physical_fixture()
    r, n = len(fixture["b"]), len(fixture["b"][0])
    h, width = n - r, len(fixture["rhs"][0])
    lu, row_order, column_order, upper = full_row_factor(fixture["b"])
    x = solve([row[:r] for row in upper], [row[r:] for row in upper])
    null_b = [[0] * h for _ in range(n)]
    for j in range(h):
        null_b[column_order[r + j]][j] = 1
        for i in range(r):
            null_b[column_order[i]][j] = -x[i][j] % P
    schur = product(product(transpose(null_b), fixture["f"]), null_b)
    assert rank(schur) == h == 18
    assert any(x for row in schur for x in row)
    schur_lu, schur_row_order, schur_column_order, _ = full_row_factor(schur)
    expected_solution = solve(fixture["wall"], fixture["rhs"])
    expected_form = product(transpose(fixture["rhs"]), expected_solution)
    assert rank(expected_form) == 6
    files = {
        "b_factor": write_raw(directory / "B-factor.f32", lu),
        "b_row_order": write_order(directory / "B-row.u32", row_order),
        "b_column_order": write_order(directory / "B-column.u32", column_order),
        "x": write_raw(directory / "X.f32", x),
        "f": write_triplet(directory / "F.bin", fixture["f"]),
        "schur": write_raw(directory / "S.f32", schur),
        "schur_factor": write_raw(directory / "S-factor-reference.f32", schur_lu),
        "schur_factor_row_order": write_order(directory / "S-row.u32", schur_row_order),
        "schur_factor_column_order": write_order(directory / "S-column.u32", schur_column_order),
        "rhs_reference": write_raw(directory / "RHS-reference.f32", fixture["rhs"]),
        "g": write_triplet(directory / "G.bin", fixture["cross"]),
        "kernel": write_raw(directory / "K.f32", fixture["kernel"]),
    }
    reference = directory / "physical-reference.json"
    publish(reference, fixture | {
        "prime": P, "coefficient_seed": SEED, "B_row_order": row_order,
        "B_column_order": column_order, "B_kernel": null_b, "schur": schur,
        "S_row_order": schur_row_order, "S_column_order": schur_column_order,
        "expected_solution": expected_solution, "expected_form": expected_form,
    })
    form_path = directory / "form.f32"
    solution_path = directory / "solution.f32"
    rhs_path = directory / "RHS.f32"
    schur_factor_path = directory / "S-factor.f32"
    certificate_path = directory / "native.json"
    command = [
        str(engine), "--pivot-size", r, "--free-size", h, "--rhs-width", width, "--prime", P,
        "--b-factor", files["b_factor"], "--b-factor-sha256", sha(files["b_factor"]),
        "--b-row-order", files["b_row_order"], "--b-column-order", files["b_column_order"],
        "--x", files["x"], "--x-sha256", sha(files["x"]),
        "--f", files["f"], "--f-sha256", sha(files["f"]),
        "--schur", files["schur"], "--schur-sha256", sha(files["schur"]),
        "--schur-factor", files["schur_factor"],
        "--schur-factor-sha256", sha(files["schur_factor"]),
        "--schur-factor-row-order", files["schur_factor_row_order"],
        "--schur-factor-column-order", files["schur_factor_column_order"],
        "--g-input", files["g"], "--g-sha256", sha(files["g"]),
        "--kernel-input", files["kernel"], "--kernel-sha256", sha(files["kernel"]),
        "--kernel-rows", len(fixture["kernel"]), "--kernel-cols", width,
        "--rhs-output", rhs_path,
        "--form-output", form_path, "--solution-output", solution_path,
        "--schur-factor-output", schur_factor_path, "--output", certificate_path,
    ]
    command = list(map(str, command))
    environment = dict(os.environ)
    environment["OMP_NUM_THREADS"] = "1"
    environment["VECLIB_MAXIMUM_THREADS"] = "1"
    start = time.monotonic()
    subprocess.run(command, check=True, timeout=60, env=environment)
    wall_seconds = time.monotonic() - start
    native = json.loads(certificate_path.read_text())
    assert read_raw(rhs_path, r + n, width) == fixture["rhs"]
    assert read_raw(form_path, width, width) == expected_form
    assert read_raw(solution_path, r + n, width) == expected_solution
    assert sha(schur_factor_path) == sha(files["schur_factor"])
    result = {
        "status": "literal_projected_star_inverse_interface_passed",
        "prime": P, "ambient_dimension": 9, "coefficient_degree": 3, "wall_degree": 3,
        "old_charge_sector": 1, "star_coordinate": 0, "coefficient_seed": SEED,
        "physical_wall_dimension": r + n, "physical_wall_rank": rank(fixture["wall"]),
        "B_rows": r, "B_cols": n, "B_rank": rank(fixture["b"]),
        "F_nonzero_entry_count": sum(bool(x) for row in fixture["f"] for x in row),
        "schur_dimension": h, "schur_rank": rank(schur), "rhs_width": width,
        "rhs_origin": "G^T K; literal charge-one gamma coupling and independent old-charge-zero kernel",
        "form_rank": rank(expected_form),
        "nontrivial_B_row_permutation": row_order != list(range(r)),
        "nontrivial_B_column_permutation": column_order != list(range(n)),
        "nontrivial_S_row_permutation": schur_row_order != list(range(h)),
        "nontrivial_S_column_permutation": schur_column_order != list(range(h)),
        "retained_schur_factor_unchanged_after_reuse": True,
        "all_streamed_rhs_entries_equal_literal_G_transpose_K": True,
        "all_projected_form_entries_equal_direct_inverse": True,
        "all_solution_entries_equal_direct_inverse": True,
        "form_compared_entry_count": width * width,
        "rhs_compared_entry_count": (r + n) * width,
        "solution_compared_entry_count": (r + n) * width,
        "reference_method": "independent pure-Python finite-field elimination on literal full physical matrices",
        "old_native_pipeline_run_count": 0, "new_native_interface_run_count": 1,
        "artifact_directory": str(directory), "physical_reference": record(reference),
        "input": {key: record(path) for key, path in files.items()},
        "native_certificate": record(certificate_path),
        "rhs": record(rhs_path), "form": record(form_path), "solution": record(solution_path),
        "retained_schur_factor": record(schur_factor_path),
        "native_result": native, "command": command, "wall_seconds": wall_seconds,
        "process_limit_seconds": 60, "check_script_sha256": sha(Path(__file__)),
        "native_source_sha256": sha(WORK / "nonic-star-projected-engine.cpp"),
        "shared_source_sha256": sha(WORK / "nonic-wall-rank-engine.cpp"),
        "source_sha256": {
            name: sha(WORK / name) for name in
            ("nonic-star-projected-engine.cpp", "nonic-wall-rank-engine.cpp")
        },
        "executable": record(engine),
    }
    publish(WORK / "nonic-star-projected-check.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
