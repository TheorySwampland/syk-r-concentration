"""Tiny literal exterior-algebra integration for the new deformation pipeline."""

import importlib.util
import itertools
import json
from pathlib import Path
import random
import struct
import tempfile


WORK = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "mixed_pipeline", WORK / "nonic-mixed-second-order.py"
)
pipeline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pipeline)
P = 251


def rank(matrix):
    a = [list(map(lambda x: x % P, row)) for row in matrix]
    pivot = 0
    for col in range(len(a[0]) if a else 0):
        candidate = next((i for i in range(pivot, len(a)) if a[i][col]), None)
        if candidate is None:
            continue
        a[pivot], a[candidate] = a[candidate], a[pivot]
        inverse = pow(a[pivot][col], -1, P)
        a[pivot] = [x * inverse % P for x in a[pivot]]
        for i in range(pivot + 1, len(a)):
            scale = a[i][col]
            if scale:
                a[i] = [(x - scale * y) % P for x, y in zip(a[i], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) % P for col in bt] for row in a]


def solve(a, rhs):
    n = len(a)
    aug = [[x % P for x in row + right] for row, right in zip(a, rhs)]
    for j in range(n):
        i = next(i for i in range(j, n) if aug[i][j])
        aug[i], aug[j] = aug[j], aug[i]
        inverse = pow(aug[j][j], -1, P)
        aug[j] = [x * inverse % P for x in aug[j]]
        for i in range(n):
            if i != j:
                scale = aug[i][j]
                aug[i] = [(x - scale * y) % P for x, y in zip(aug[i], aug[j])]
    return [row[n:] for row in aug]


def triplet(path, matrix):
    path.write_bytes(b"".join(struct.pack("<IIH", i, j, value % P)
                              for i, row in enumerate(matrix)
                              for j, value in enumerate(row) if value % P))
    return path


def raw(path, rows, cols):
    values = [int(value[0]) % P for value in struct.iter_unpack("<f", path.read_bytes())]
    assert len(values) == rows * cols
    return [values[i * cols:(i + 1) * cols] for i in range(rows)]


def subsets(coordinates, degree):
    return sorted(sum(1 << i for i in indices)
                  for indices in itertools.combinations(coordinates, degree))


def fixture(directory, alpha_nonzero):
    directory.mkdir()
    rng = random.Random(2026102009452)
    full = (1 << 9) - 1
    core_three, core_two = subsets(range(7), 3), subsets(range(7), 2)
    coefficient = {mask: rng.randrange(1, P) for mask in core_three}
    if alpha_nonzero:
        coefficient.update({(1 << i) | (1 << 7) | (1 << 8): rng.randrange(1, P)
                            for i in range(7)})
    gamma = {mask | (1 << spectator): rng.randrange(1, P)
             for spectator in (7, 8) for mask in core_two}
    wa = [(1 << i) | (1 << 7) | (1 << 8) for i in range(7)]
    # The first seven U columns meet coordinate zero, forcing a column swap.
    prefix = [mask for mask in core_three if mask & 1][:7]
    ua = prefix + [mask for mask in core_three if mask not in prefix]
    wb = [mask | (1 << 7) for mask in core_two]
    ub = [mask | (1 << 8) for mask in reversed(core_two)]
    ba, bb = wa + ua, wb + ub

    def pairing(left, right, c):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (c.get(middle, 0) * pipeline.exterior_sign(left, middle)
                * pipeline.exterior_sign(left | middle, right)) % P

    def matrix(left, right, c):
        return [[pairing(i, j, c) for j in right] for i in left]

    a = matrix(ba, ba, coefficient)
    b = matrix(wb, ub, coefficient)
    g = matrix(ba, bb, gamma)
    assert rank(b) == len(wb)
    assert all(not x for row in matrix(wb, wb, coefficient) for x in row)
    assert all(not x for row in matrix(ub, ub, coefficient) for x in row)
    a_cross = triplet(directory / "a-cross.bin", matrix(wa, ua, coefficient))
    a_d = triplet(directory / "a-D.bin", matrix(ua, ua, coefficient))
    b_cross = triplet(directory / "b-cross.bin", b)
    g_file = triplet(directory / "G.bin", g)
    a_rank, a_solve, a_schur = [directory / name for name in
                               ("a-rank.json", "a-solve.json", "a-schur.json")]
    b_rank = directory / "b-factor.json"
    base = ["uv", "run", "--no-project", "python"]
    for file, physical, rows, cols, output, factor in (
        (a_cross, matrix(wa, ua, coefficient), len(wa), len(ua),
         a_rank, directory / "a-factor.f32"),
        (b_cross, b, len(wb), len(ub), b_rank, directory / "b-factor.f32"),
    ):
        # Small PLUQ often preserves every row. Factor an explicitly permuted
        # physical row basis, then transport the complete certificate back.
        # The raw factors and their SHA are unchanged by this basis transport.
        before = list(reversed(range(rows)))
        factor_input = triplet(file.with_suffix(".permuted.bin"),
                               [physical[i] for i in before])
        source_output = output.with_suffix(".factor-source.json")
        pipeline.run(base + [WORK / "nonic-wall-rank-engine.py",
                            "--rows", rows, "--cols", cols, "--prime", P,
                            "--input", factor_input, "--output", source_output,
                            "--factor-output", factor], 60)
        derived = pipeline.read_json(source_output)
        derived["factorization"]["row_order"] = [
            before[i] for i in derived["factorization"]["row_order"]
        ]
        derived["minor"]["row_index"] = [before[i] for i in derived["minor"]["row_index"]]
        derived["input_path"] = str(file)
        derived["input_sha256"] = pipeline.sha(file)
        derived["explicit_row_basis_transport"] = before
        derived["source_factor_certificate"] = pipeline.record(source_output)
        pipeline.publish(output, derived)
    assert pipeline.read_json(a_rank)["rank"] == len(wa)
    pipeline.run(base + [WORK / "nonic-wall-rank-engine.py",
                        "--solve-certificate", a_rank, "--kernel-output", directory / "X.f32",
                        "--output", a_solve], 60)
    pipeline.run(base + [WORK / "nonic-wall-schur-engine.py",
                        "--solve-certificate", a_solve, "--d-input", a_d,
                        "--matrix-output", directory / "S.f32", "--output", a_schur], 60)
    kernel_file, kernel_certificate = directory / "K.f32", directory / "kernel.json"
    command, coordinate_rows = pipeline.kernel_command(
        a_rank, a_solve, a_schur, directory / "kernel-index",
        kernel_certificate, kernel_file, check=True,
    )
    pipeline.run(command, 60)
    h = len(coordinate_rows)
    k = raw(kernel_file, len(ba), h)
    assert rank(k) == h
    assert all(not x for row in product(a, k) for x in row)
    assert len(ba) - rank(a) == h
    incoming = triplet(directory / "incoming.bin", [[coefficient.get(mask, 0)] for mask in ba])
    output = directory / "coupling.json"
    u_file, z_file, h_file = [directory / name for name in ("U.f32", "Z.f32", "H2.f32")]
    command = pipeline.coupling_command(
        b_rank, kernel_file, g_file, len(ba), h, directory / "coupling-index",
        output, u_file, z_file, h_file, incoming, 1, coordinate_rows,
    )
    pipeline.run(command, 60)
    native = pipeline.read_json(output)
    u = product(transpose(g), k)
    z = solve(b, u[:len(wb)])
    t = product(transpose(u[len(wb):]), z)
    direct_h = [[(t[i][j] - t[j][i]) % P for j in range(h)] for i in range(h)]
    assert raw(u_file, len(bb), h) == u
    assert raw(z_file, len(wb), h) == z
    assert raw(h_file, h, h) == direct_h
    assert native["rank"] == rank(direct_h)
    ar = pipeline.read_json(a_rank)["factorization"]
    br = pipeline.read_json(b_rank)["factorization"]
    return {
        "alpha_nonzero": alpha_nonzero, "ambient_dimension": 9,
        "coefficient_degree": 3, "wall_degree": 3,
        "old_A_dimension": len(ba), "old_B_dimension": len(bb),
        "old_A_rank": rank(a), "old_B_rank": 2 * len(wb),
        "old_A_kernel_dimension": h,
        "old_A_schur_rank": pipeline.read_json(a_schur)["residual_rank"],
        "H2_rank": native["rank"],
        "kernel_exact_and_full_column_rank": True,
        "all_U_Z_H2_entries_equal_direct_physical_calculation": True,
        "incoming_check": native.get("incoming", native.get("incoming_consistency")),
        "nontrivial_A_row_permutation": ar["row_order"] != list(range(len(wa))),
        "nontrivial_A_column_permutation": ar["column_order"] != list(range(len(ua))),
        "nontrivial_B_row_permutation": br["row_order"] != list(range(len(wb))),
        "nontrivial_B_column_permutation": br["column_order"] != list(range(len(ub))),
        "artifact_directory": str(directory),
        "kernel_certificate": pipeline.record(kernel_certificate),
        "coupling_certificate": pipeline.record(output),
    }


def main():
    directory = Path(tempfile.mkdtemp(prefix="nonic-mixed-physical-"))
    fixtures = [fixture(directory / name, value) for name, value in
                (("zero-alpha", False), ("nonzero-alpha", True))]
    assert fixtures[0]["old_A_schur_rank"] == 0
    assert fixtures[0]["H2_rank"] > 0
    assert fixtures[1]["old_A_schur_rank"] > 0
    assert any(x["nontrivial_A_row_permutation"] for x in fixtures)
    assert any(x["nontrivial_A_column_permutation"] for x in fixtures)
    assert any(x["nontrivial_B_row_permutation"] for x in fixtures)
    result = {
        "status": "actual_exterior_second_order_integration_passed",
        "prime": P, "fixture": fixtures, "source_sha256": pipeline.source_digest(),
        "wrapper_sha256": pipeline.sha(WORK / "nonic-mixed-second-order.py"),
        "check_script_sha256": pipeline.sha(Path(__file__)),
    }
    pipeline.publish(WORK / "nonic-mixed-second-order-check.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
