"""One actual exterior-algebra integration check of the new Schur engine.

Run with uv run --no-project python <this.py>. The physical example has nine
variables, a cubic coefficient, and the alternating pairing on Lambda^3.
Its full matrix is only 84 by 84. This checks new Schur signs and the actual
column permutation, not previously accepted rank-engine fixtures.
"""

import hashlib
import itertools
import json
from pathlib import Path
import random
import struct
import subprocess
import tempfile


def sign(left, right):
    if left & right:
        return 0
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() % 2
        left -= bit
    return -1 if parity else 1


def direct_rank(matrix, prime):
    """Independent direct elimination of the small literal physical matrix."""
    work = [[value % prime for value in row] for row in matrix]
    row = 0
    for col in range(len(work[0])):
        pivot = next((i for i in range(row, len(work)) if work[i][col]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        inverse = pow(work[row][col], -1, prime)
        work[row] = [value * inverse % prime for value in work[row]]
        for i in range(row + 1, len(work)):
            value = work[i][col]
            if value:
                work[i] = [(a - value * b) % prime
                           for a, b in zip(work[i], work[row])]
        row += 1
        if row == len(work):
            break
    return row


def run(command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)


def main():
    work = Path(__file__).resolve().parent
    root = work.parents[2]
    temporary = Path(tempfile.mkdtemp(prefix="nonic-schur-exterior-"))
    prime, ambient, degree, seed = 251, 9, 3, 2026102109
    full = (1 << ambient) - 1
    basis = sorted(sum(1 << i for i in subset)
                   for subset in itertools.combinations(range(ambient), degree))
    rng = random.Random(seed)
    coefficient = {mask: rng.randrange(1, prime) for mask in basis}
    W = [mask for mask in basis if mask & 1]
    ordinary_U = [mask for mask in basis if not mask & 1]
    # First r columns all meet coordinate 1 or 2, forcing a zero row in that
    # square prefix. The successful PLUQ must genuinely permute columns.
    prefix = [mask for mask in ordinary_U if mask & 6][:len(W)]
    U = prefix + [mask for mask in ordinary_U if mask not in prefix]

    def pairing(left, right):
        if left & right:
            return 0
        middle = full ^ left ^ right
        return (coefficient[middle] * sign(left, middle)
                * sign(left | middle, right)) % prime

    B = [[pairing(left, right) for right in U] for left in W]
    D = [[pairing(left, right) for right in U] for left in U]
    literal_basis = W + U
    A = [[pairing(left, right) for right in literal_basis] for left in literal_basis]
    assert all((A[i][j] + A[j][i]) % prime == 0
               for i in range(len(A)) for j in range(len(A)))

    def triplet_file(name, matrix):
        path = temporary / name
        path.write_bytes(b"".join(
            struct.pack("<IIH", i, j, value)
            for i, row in enumerate(matrix)
            for j, value in enumerate(row) if value
        ))
        return path

    B_file, D_file = triplet_file("B.bin", B), triplet_file("D.bin", D)
    rank_file, solve_file, schur_file = (
        temporary / "rank.json", temporary / "solve.json", temporary / "schur.json"
    )
    factors, X_file, E_file = temporary / "factor.f32", temporary / "X.f32", temporary / "E.f32"
    base = ["uv", "run", "--no-project", "python"]
    run(base + [
        str(work / "nonic-wall-rank-engine.py"), "--rows", str(len(W)),
        "--cols", str(len(U)), "--prime", str(prime), "--input", str(B_file),
        "--output", str(rank_file), "--factor-output", str(factors), "--seed", str(seed),
    ])
    rank = json.loads(rank_file.read_text())
    assert rank["rank"] == len(W)
    run(base + [
        str(work / "nonic-wall-rank-engine.py"), "--solve-certificate", str(rank_file),
        "--kernel-output", str(X_file), "--output", str(solve_file),
    ])
    solve = json.loads(solve_file.read_text())
    order = solve["kernel_column_order"]
    assert order != list(range(len(U)))
    run(base + [
        str(work / "nonic-wall-schur-engine.py"), "--solve-certificate", str(solve_file),
        "--d-input", str(D_file), "--matrix-output", str(E_file), "--output", str(schur_file),
    ])
    schur = json.loads(schur_file.read_text())
    r, h = len(W), len(U) - len(W)
    X_flat = [int(value[0]) % prime for value in struct.iter_unpack("<f", X_file.read_bytes())]
    N = [[0] * h for _ in U]
    for i in range(r):
        N[order[i]] = [-X_flat[i * h + j] % prime for j in range(h)]
    for j in range(h):
        N[order[r + j]][j] = 1
    assert all(sum(B[i][k] * N[k][j] for k in range(len(U))) % prime == 0
               for i in range(r) for j in range(h))
    DN = [[sum(D[i][k] * N[k][j] for k in range(len(U))) % prime
           for j in range(h)] for i in range(len(U))]
    direct_E = [[sum(N[k][i] * DN[k][j] for k in range(len(U))) % prime
                 for j in range(h)] for i in range(h)]
    E_flat = [int(value[0]) % prime for value in struct.iter_unpack("<f", E_file.read_bytes())]
    assert E_flat == [value for row in direct_E for value in row]
    physical_rank = direct_rank(A, prime)
    residual_rank = direct_rank(direct_E, prime)
    assert physical_rank == 2 * r + residual_rank == schur["physical_wall_rank"]
    assert residual_rank == schur["residual_rank"]
    result = {
        "status": "actual_exterior_schur_integration_passed",
        "prime": prime, "ambient_dimension": ambient, "coefficient_degree": degree,
        "wall_degree": degree, "physical_dimension": len(A),
        "coordinate_star_dimension": r, "residual_dimension": h,
        "physical_rank": physical_rank, "residual_rank": residual_rank,
        "coefficient_seed": seed, "coefficient": list(coefficient.items()),
        "W_basis": W, "U_basis": U, "actual_column_order": order,
        "nontrivial_column_permutation_exercised": True,
        "literal_pairing": "top(row wedge C wedge column)",
        "literal_full_matrix_alternating_verified": True,
        "physical_B_times_kernel_basis_zero": True,
        "all_native_Schur_entries_equal_direct_N_transpose_D_N": True,
        "direct_full_physical_rank_equals_2r_plus_native_residual_rank": True,
        "rank_engine_sha256": hashlib.sha256((work / "nonic-wall-rank-engine.cpp").read_bytes()).hexdigest(),
        "schur_engine_sha256": hashlib.sha256((work / "nonic-wall-schur-engine.cpp").read_bytes()).hexdigest(),
        "check_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    output = work / "nonic-wall-schur-exterior-check.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("coefficient", "W_basis", "U_basis", "actual_column_order")}, indent=2))


if __name__ == "__main__":
    main()
