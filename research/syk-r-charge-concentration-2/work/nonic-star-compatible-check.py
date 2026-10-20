"""One actual singular-Schur projected-star interface check.

The physical cubic has five charge-zero and four charge-one coordinates.
All reference factors and compatible solves use pure Python finite fields.
Only the new star-compatible native interface is invoked.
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
COEFFICIENT_SEED = 20261020164014
RHS_SEED = 20261020400814
REFERENCE_PATH = WORK / "nonic-star-projected-check.py"
spec = importlib.util.spec_from_file_location("independent_reference", REFERENCE_PATH)
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def submatrix(a, rows, columns):
    return [[a[i][j] for j in columns] for i in rows]


def subtract(a, b):
    return [[(x - y) % P for x, y in zip(left, right)] for left, right in zip(a, b)]


def physical_fixture():
    full = (1 << 9) - 1
    charged_mask = sum(1 << i for i in range(5, 9))
    masks = sorted(sum(1 << i for i in support)
                   for support in itertools.combinations(range(9), 3))
    charge_zero = [mask for mask in masks if (mask & charged_mask).bit_count() % 2 == 0]
    rng = random.Random(COEFFICIENT_SEED)
    coefficient = {mask: rng.randrange(1, P) for mask in charge_zero}
    w = [mask for mask in charge_zero if mask & 1]
    u = [mask for mask in charge_zero if not mask & 1]
    basis = w + u
    assert (len(basis), len(w), len(u)) == (40, 12, 28)

    def pairing(left, right):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (coefficient.get(middle, 0) * reference.exterior_sign(left, middle)
                * reference.exterior_sign(left | middle, right)) % P

    wall = [[pairing(left, right) for right in basis] for left in basis]
    b = [[pairing(left, right) for right in u] for left in w]
    f = [[pairing(left, right) for right in u] for left in u]
    assert all(not pairing(left, right) for left in w for right in w)
    assert reference.rank(b) == 12 and reference.rank(wall) == 36
    b_lu, b_row, b_column, b_upper = reference.full_row_factor(b)
    r, n = len(b), len(b[0])
    h = n - r
    x = reference.solve([row[:r] for row in b_upper], [row[r:] for row in b_upper])
    b_kernel = [[0] * h for _ in range(n)]
    for j in range(h):
        b_kernel[b_column[r + j]][j] = 1
        for i in range(r):
            b_kernel[b_column[i]][j] = -x[i][j] % P
    schur = reference.product(reference.product(reference.transpose(b_kernel), f), b_kernel)
    schur_rank = reference.rank(schur)
    assert h == 16 and schur_rank == 12
    s_rows = reference.rref(reference.transpose(schur))[1][::-1]
    s_columns = reference.rref(schur)[1]
    s_columns = s_columns[5:] + s_columns[:5]
    s_free_columns = sorted(set(range(h)) - set(s_columns))
    s_minor = submatrix(schur, s_rows, s_columns)
    assert reference.rank(s_minor) == schur_rank
    s_lu, s_row, s_column, _ = reference.full_row_factor(s_minor)
    width = 8
    rng = random.Random(RHS_SEED)
    known_solution = [[rng.randrange(P) for _ in range(width)] for _ in range(r + n)]
    rhs = reference.product(wall, known_solution)
    # Form the particular star solution in physical U-coordinate order,
    # independently of the native factors and their two permutation layers.
    b_pivot = submatrix(b, range(r), b_column[:r])
    pivot_solution = reference.solve(b_pivot, rhs[:r])
    y0 = [[0] * width for _ in range(n)]
    for i, original in enumerate(b_column[:r]):
        y0[original] = pivot_solution[i]
    v = reference.product(reference.transpose(b_kernel),
                          subtract(rhs[r:], reference.product(f, y0)))
    z_minor = reference.solve(s_minor, [v[i] for i in s_rows])
    z = [[0] * width for _ in range(h)]
    for i, original in enumerate(s_columns):
        z[original] = z_minor[i]
    assert reference.product(schur, z) == v
    # Compatibility has nonzero data outside the selected Schur row set.
    s_free_rows = sorted(set(range(h)) - set(s_rows))
    assert any(value for row in submatrix(v, s_free_rows, range(width)) for value in row)
    expected_form = reference.product(reference.transpose(rhs), known_solution)
    assert reference.rank(expected_form) > 0
    return {
        "coefficient": coefficient, "physical_basis": basis, "wall": wall, "b": b, "f": f,
        "b_lu": b_lu, "b_row_order": b_row, "b_column_order": b_column,
        "x": x, "b_kernel": b_kernel, "schur": schur, "schur_rank": schur_rank,
        "schur_pivot_rows": s_rows, "schur_pivot_columns": s_columns,
        "schur_free_columns": s_free_columns, "schur_minor": s_minor,
        "schur_minor_lu": s_lu, "schur_minor_row_order": s_row,
        "schur_minor_column_order": s_column, "known_solution": known_solution,
        "rhs": rhs, "y0": y0, "v": v, "expected_z": z, "expected_form": expected_form,
    }


def build_engine():
    source = WORK / "nonic-star-compatible-engine.cpp"
    shared = WORK / "nonic-wall-rank-engine.cpp"
    digest = hashlib.sha256(source.read_bytes() + shared.read_bytes()).hexdigest()
    target = Path(tempfile.gettempdir()) / f"nonic-star-compatible-engine-{digest[:20]}"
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
    directory = Path(tempfile.mkdtemp(prefix="nonic-star-compatible-check-", dir=UNIT / "tmp"))
    fixture = physical_fixture()
    r, n = len(fixture["b"]), len(fixture["b"][0])
    h, width = n - r, len(fixture["rhs"][0])
    files = {
        "b_factor": reference.write_raw(directory / "B-factor.f32", fixture["b_lu"]),
        "b_row_order": reference.write_order(directory / "B-row.u32", fixture["b_row_order"]),
        "b_column_order": reference.write_order(directory / "B-column.u32", fixture["b_column_order"]),
        "x": reference.write_raw(directory / "X.f32", fixture["x"]),
        "f": reference.write_triplet(directory / "F.bin", fixture["f"]),
        "schur": reference.write_raw(directory / "S.f32", fixture["schur"]),
        "schur_pivot_rows": reference.write_order(directory / "S-pivot-row.u32",
                                                 fixture["schur_pivot_rows"]),
        "schur_pivot_columns": reference.write_order(directory / "S-pivot-column.u32",
                                                    fixture["schur_pivot_columns"]),
        "schur_minor_factor": reference.write_raw(directory / "S-minor-factor.f32",
                                                  fixture["schur_minor_lu"]),
        "schur_minor_row_order": reference.write_order(directory / "S-minor-row.u32",
                                                       fixture["schur_minor_row_order"]),
        "schur_minor_column_order": reference.write_order(directory / "S-minor-column.u32",
                                                          fixture["schur_minor_column_order"]),
        "rhs": reference.write_raw(directory / "RHS.f32", fixture["rhs"]),
    }
    physical_reference = directory / "physical-reference.json"
    reference.publish(physical_reference, fixture | {
        "prime": P, "coefficient_seed": COEFFICIENT_SEED, "rhs_seed": RHS_SEED,
    })
    form_path, z_path = directory / "H.f32", directory / "z.f32"
    certificate_path = directory / "native.json"
    command = [
        str(engine), "--pivot-size", r, "--free-size", h, "--rhs-width", width, "--prime", P,
        "--b-factor", files["b_factor"], "--b-factor-sha256", reference.sha(files["b_factor"]),
        "--b-row-order", files["b_row_order"], "--b-column-order", files["b_column_order"],
        "--x", files["x"], "--x-sha256", reference.sha(files["x"]),
        "--f", files["f"], "--f-sha256", reference.sha(files["f"]),
        "--schur", files["schur"], "--schur-sha256", reference.sha(files["schur"]),
        "--schur-rank", fixture["schur_rank"],
        "--schur-pivot-rows", files["schur_pivot_rows"],
        "--schur-pivot-columns", files["schur_pivot_columns"],
        "--schur-minor-factor", files["schur_minor_factor"],
        "--schur-minor-factor-sha256", reference.sha(files["schur_minor_factor"]),
        "--schur-minor-row-order", files["schur_minor_row_order"],
        "--schur-minor-column-order", files["schur_minor_column_order"],
        "--rhs", files["rhs"], "--rhs-sha256", reference.sha(files["rhs"]),
        "--z-output", z_path, "--form-output", form_path, "--output", certificate_path,
    ]
    command = list(map(str, command))
    environment = dict(os.environ)
    environment["OMP_NUM_THREADS"] = "1"
    environment["VECLIB_MAXIMUM_THREADS"] = "1"
    start = time.monotonic()
    subprocess.run(command, check=True, timeout=60, env=environment)
    wall_seconds = time.monotonic() - start
    native = json.loads(certificate_path.read_text())
    assert native["schur_compatibility_verified"] is True
    assert native["z_free_rows_zero"] is True
    assert native["projected_alternating_verified"] is True
    actual_form = reference.read_raw(form_path, width, width)
    actual_z = reference.read_raw(z_path, h, width)
    assert actual_form == fixture["expected_form"]
    assert native["rank"] == reference.rank(actual_form)
    assert native["projected_rank"] == reference.rank(actual_form)
    assert actual_z == fixture["expected_z"]
    assert reference.product(fixture["schur"], actual_z) == fixture["v"]
    assert all(not value for row in submatrix(actual_z, fixture["schur_free_columns"], range(width))
               for value in row)
    result = {
        "status": "literal_singular_schur_star_compatible_interface_passed",
        "prime": P, "ambient_dimension": 9, "coefficient_degree": 3, "wall_degree": 3,
        "coordinate_charge": [0] * 5 + [1] * 4, "wall_charge": 0, "star_coordinate": 0,
        "coefficient_seed": COEFFICIENT_SEED, "rhs_seed": RHS_SEED,
        "physical_wall_dimension": r + n, "physical_wall_rank": reference.rank(fixture["wall"]),
        "physical_kernel_dimension": r + n - reference.rank(fixture["wall"]),
        "B_rows": r, "B_cols": n, "B_rank": reference.rank(fixture["b"]),
        "F_nonzero_entry_count": sum(bool(x) for row in fixture["f"] for x in row),
        "schur_dimension": h, "schur_rank": fixture["schur_rank"], "rhs_width": width,
        "rhs_construction": "U=A*V for deterministic dense thin V",
        "projected_reference": "U^T*V; A*V=U", "form_rank": reference.rank(actual_form),
        "nontrivial_B_row_order": fixture["b_row_order"] != list(range(r)),
        "nontrivial_B_column_order": fixture["b_column_order"] != list(range(n)),
        "nontrivial_schur_pivot_row_order":
            fixture["schur_pivot_rows"] != sorted(fixture["schur_pivot_rows"]),
        "nontrivial_schur_pivot_column_order":
            fixture["schur_pivot_columns"] != sorted(fixture["schur_pivot_columns"]),
        "nontrivial_schur_minor_row_order":
            fixture["schur_minor_row_order"] != list(range(fixture["schur_rank"])),
        "nontrivial_schur_minor_column_order":
            fixture["schur_minor_column_order"] != list(range(fixture["schur_rank"])),
        "all_form_entries_equal_known_compatible_solution": True,
        "all_z_entries_equal_direct_minor_solve": True,
        "schur_times_z_equals_v": True, "free_schur_solution_coordinates_zero": True,
        "compatibility_verified_by_native": True,
        "compatibility_requires_nonzero_unselected_rhs": True,
        "form_compared_entry_count": width * width, "z_compared_entry_count": h * width,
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
            ("nonic-star-compatible-engine.cpp", "nonic-wall-rank-engine.cpp")
        },
        "executable": reference.record(engine),
    }
    reference.publish(WORK / "nonic-star-compatible-check.json", result)
    print(json.dumps({key: result[key] for key in (
        "status", "physical_wall_dimension", "physical_wall_rank", "B_rows", "B_cols",
        "schur_dimension", "schur_rank", "rhs_width", "form_rank",
        "form_compared_entry_count", "z_compared_entry_count", "wall_seconds",
        "artifact_directory", "source_sha256",
    )}, indent=2))


if __name__ == "__main__":
    main()
