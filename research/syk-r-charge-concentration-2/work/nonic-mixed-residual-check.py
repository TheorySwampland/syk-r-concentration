"""One literal exterior fixture for the thin two-kernel residual engine."""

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


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def product(left, right):
    return [[sum(x * y for x, y in zip(row, column)) % P
             for column in transpose(right)] for row in left]


def rref(matrix):
    a = [[value % P for value in row] for row in matrix]
    pivot, determinant, row_order = [], 1, list(range(len(a)))
    for j in range(len(a[0])):
        i = len(pivot)
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        if i != k:
            a[i], a[k] = a[k], a[i]
            row_order[i], row_order[k] = row_order[k], row_order[i]
            determinant = -determinant
        determinant = determinant * a[i][j] % P
        inverse = pow(a[i][j], -1, P)
        a[i] = [x * inverse % P for x in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                scale = a[k][j]
                a[k] = [(x - scale * y) % P for x, y in zip(a[k], a[i])]
        pivot.append(j)
        if len(pivot) == len(a):
            break
    return a, pivot, determinant


def rank(matrix):
    return len(rref(matrix)[1])


def kernel(matrix):
    reduced, pivot, _ = rref(matrix)
    n = len(matrix[0])
    free = sorted(set(range(n)) - set(pivot))
    result = [[0] * len(free) for _ in range(n)]
    for j, column in enumerate(free):
        result[column][j] = 1
        for i, row in enumerate(pivot):
            result[row][j] = -reduced[i][column] % P
    return result


def sign(left, right):
    parity = sum((right & ((1 << i) - 1)).bit_count()
                 for i in range(9) if left & (1 << i))
    return -1 if parity % 2 else 1


def subsets(coordinate, degree):
    return sorted(sum(1 << i for i in indices)
                  for indices in itertools.combinations(coordinate, degree))


def physical_fixture():
    # beta=e012+e345, gamma=e257+e167+e467+e158+e068+e368.
    coefficient = {7: 1, 56: 1}
    gamma = {mask: 1 for mask in (164, 194, 208, 290, 321, 328)}
    core_two = subsets(range(7), 2)
    wa = [(1 << i) | (1 << 7) | (1 << 8) for i in range(7)]
    ua = subsets(range(7), 3)
    wb = [mask | (1 << 7) for mask in core_two]
    ub = [mask | (1 << 8) for mask in reversed(core_two)]
    ba, bd = wa + ua, wb + ub
    full = (1 << 9) - 1

    def pairing(left, right, c):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (c.get(middle, 0) * sign(left, middle)
                * sign(left | middle, right)) % P

    def matrix(left, right, c):
        return [[pairing(i, j, c) for j in right] for i in left]

    a, d, g = matrix(ba, ba, coefficient), matrix(bd, bd, coefficient), matrix(ba, bd, gamma)
    ka, kd = kernel(a), kernel(d)
    # These are exact changes of kernel coordinates, with physical row order
    # unchanged. The input columns deliberately differ from RREF pivot order.
    a_order = list(reversed(range(len(ka[0]))))
    d_order = list(range(5, len(kd[0]))) + list(range(5))
    ka = [[row[i] for i in a_order] for row in ka]
    kd = [[row[i] for i in d_order] for row in kd]
    return a, d, g, ka, kd, {
        "ambient_dimension": 9, "coefficient_degree": 3, "wall_degree": 3,
        "coefficient": coefficient, "gamma": gamma,
        "a_physical_basis_mask": ba, "d_physical_basis_mask": bd,
        "a_kernel_column_transport": a_order, "d_kernel_column_transport": d_order,
    }


def write_raw(path, matrix):
    path.write_bytes(b"".join(struct.pack("<f", value if value <= 125 else value - P)
                              for row in matrix for value in row))
    return path


def read_raw(path, rows, cols):
    values = [int(value[0]) % P for value in struct.iter_unpack("<f", Path(path).read_bytes())]
    assert len(values) == rows * cols
    return [values[i * cols:(i + 1) * cols] for i in range(rows)]


def write_triplet(path, matrix, cancellation_pair=0):
    record = [(i, j, value % P) for i, row in enumerate(matrix)
              for j, value in enumerate(row) if value % P]
    if cancellation_pair:
        i, j, _ = record[0]
        record += [(i, j, value) for _ in range(cancellation_pair) for value in (125, 126)]
    path.write_bytes(b"".join(struct.pack("<IIH", *item) for item in record))
    return path


def run_case(directory, binary, a, d, g, ka, kd, sources):
    directory.mkdir()
    m, n = len(ka[0]), len(kd[0])
    a_file = write_raw(directory / "KA.f32", ka)
    d_file = write_raw(directory / "KD.f32", kd)
    g_file = write_triplet(directory / "G.bin", g, 1074 if any(map(any, g)) else 0)
    output = directory / "result.json"
    files = {name: directory / f"{name}.f32" for name in ("U", "T", "LA", "Ures", "factor")}
    command = [
        binary, "--a-rows", len(a), "--a-cols", m, "--d-rows", len(d), "--d-cols", n,
        "--prime", P, "--a-kernel", a_file, "--a-kernel-sha256", pipeline.sha(a_file),
        "--d-kernel", d_file, "--d-kernel-sha256", pipeline.sha(d_file),
        "--g-input", g_file, "--g-sha256", pipeline.sha(g_file),
        "--u-output", files["U"], "--t-output", files["T"], "--left-output", files["LA"],
        "--residual-output", files["Ures"], "--factor-output", files["factor"],
        "--source-sha256", sources["nonic-mixed-residual-engine.cpp"],
        "--backend-sha256", sources["nonic-wall-rank-engine.cpp"],
        "--output", output,
    ]
    _, stderr, elapsed = pipeline.run(command, 60)
    native = pipeline.read_json(output)
    u = product(transpose(g), ka)
    t = product(transpose(u), kd)
    assert read_raw(files["U"], len(d), m) == u
    assert read_raw(files["T"], m, n) == t
    assert native["rank"] == rank(t)
    assert native["first_order_rank_gain"] == 2 * rank(t)
    minor = native["minor"]
    r, c = minor["row_index"], minor["column_index"]
    if r:
        selected = [[t[i][j] for j in c] for i in r]
        assert rank(selected) == len(r)
        assert rref(selected)[2] == minor["determinant_mod_prime"]
    else:
        assert minor["determinant_mod_prime"] == 1
    for key in ("u", "t"):
        assert native[key]["sha256"] == pipeline.sha(native[key]["path"])
    if native["full_column_rank"]:
        h = m - n
        la = read_raw(files["LA"], m, h)
        residual = read_raw(files["Ures"], len(d), h)
        free = sorted(set(range(m)) - set(r))
        assert native["free_a_coordinate_index"] == free
        assert [la[i] for i in free] == [[int(i == j) for j in range(h)] for i in range(h)]
        assert rank(la) == h
        assert not any(map(any, product(transpose(t), la)))
        assert residual == product(u, la)
        assert not any(map(any, product(transpose(kd), residual)))
        assert rank(residual) > 0
        for key in ("left_kernel", "residual"):
            assert native[key]["sha256"] == pipeline.sha(native[key]["path"])
        lu = read_raw(files["factor"], m, n)
        lower = [[lu[i][j] if i > j else int(i == j) for j in range(n)] for i in range(m)]
        upper = [[lu[i][j] if i <= j else 0 for j in range(n)] for i in range(n)]
        factor = native["factorization"]
        assert product(lower, upper) == [[t[i][j] for j in factor["column_order"]]
                                        for i in factor["row_order"]]
        assert factor["row_order"] != list(range(m))
        assert factor["column_order"] != list(range(n))
        assert native["periodic_target_reduction_count"] >= 2
        assert native["status"] == "exact_first_order_residual"
        return {
            "rank_T": rank(t), "left_kernel_dimension": h, "rank_Ures": rank(residual),
            "all_U_T_LA_Ures_entries_checked_in_physical_coordinates": True,
            "ordered_minor_determinant_checked": True,
            "factorization_permutation_identity_checked": True,
            "nontrivial_row_and_column_permutation": True,
            "free_coordinate_identity_checked": True,
            "duplicate_cancellation_and_1073_record_reduction_checked": True,
            "kernel_compatibility_checked": True, "native_seconds": elapsed,
            "native_stderr": stderr.strip(), "certificate": pipeline.record(output),
        }
    assert native["status"] == "needs_two_sided"
    assert not files["LA"].exists() and not files["Ures"].exists()
    assert native["left_kernel"] is None and native["residual"] is None
    return {
        "status": native["status"], "rank_T": rank(t),
        "only_U_T_and_factor_written": True, "certificate": pipeline.record(output),
    }


def main():
    directory = Path(tempfile.mkdtemp(prefix="nonic-mixed-residual-"))
    a, d, g, ka, kd, fixture = physical_fixture()
    assert (rank(a), rank(d), len(ka[0]), len(kd[0])) == (14, 24, 28, 18)
    assert rank(ka) == len(ka[0]) and rank(kd) == len(kd[0])
    assert not any(map(any, product(a, ka)))
    assert not any(map(any, product(d, kd)))
    sources = {name: pipeline.sha(WORK / name) for name in (
        "nonic-mixed-residual-engine.cpp", "nonic-wall-rank-engine.cpp",
    )}
    binary = pipeline.build("nonic-mixed-residual-engine.cpp")
    success = run_case(directory / "full-column", binary, a, d, g, ka, kd, sources)
    # The same physical beta with gamma=0 checks the clear two-sided stop.
    stopped = run_case(directory / "zero-gamma", binary, a, d,
                       [[0] * len(d) for _ in a], ka, kd, sources)
    result = {
        "status": "actual_exterior_two_kernel_residual_check_passed", "prime": P,
        "fixture": fixture, "old_A_rank": rank(a), "old_D_rank": rank(d),
        "old_A_kernel_dimension": len(ka[0]), "old_D_kernel_dimension": len(kd[0]),
        "full_column": success, "two_sided_stop": stopped,
        "source_sha256": sources, "check_script_sha256": pipeline.sha(Path(__file__)),
        "artifact_directory": str(directory),
    }
    pipeline.publish(WORK / "nonic-mixed-residual-check.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
