# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Diagnostic for the fourth Gaussian chaos in the second-derivative current.

Run: uv run fourth_chaos_probe.py --N 10 14 18 22 --sample 1
This is finite-size evidence, not an operator-norm proof.
"""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from math import comb
import os
from pathlib import Path
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "4")
os.environ.setdefault("OMP_NUM_THREADS", "4")

import numpy as np
from scipy.linalg import eigh

from diag_probe import monomial_action


def sample(N: int, seed: int):
    started = time.monotonic()
    n = N // 2
    basis = [
        np.array([s for s in range(1 << n) if s.bit_count() % 2 == parity])
        for parity in (0, 1)
    ]
    d = len(basis[0])
    lookup = [np.full(1 << n, -1, dtype=int) for _ in range(2)]
    for parity in range(2):
        lookup[parity][basis[parity]] = np.arange(d)
    H = [np.zeros((d, d), dtype=complex) for _ in range(2)]
    M = comb(N, 4)
    coupling = np.random.default_rng(seed).standard_normal(M)
    for indices, value in zip(combinations(range(N), 4), coupling):
        for parity in range(2):
            output, phase = monomial_action(indices, basis[parity], n)
            H[parity][lookup[parity][output], np.arange(d)] -= value * phase / np.sqrt(M)
    q = float(np.mean(coupling**2))
    maps = []
    for i in range(N):
        output, phase = monomial_action((i,), basis[0], n)
        maps.append((lookup[1][output], phase))

    def sigma1_from_minus(matrix):
        result = np.zeros_like(matrix)
        for permutation, phase in maps:
            result += phase.conj()[:, None] * matrix[np.ix_(permutation, permutation)] * phase[None, :]
        return result / N

    powers = []
    for matrix in H:
        square = matrix @ matrix
        powers.append([np.eye(d), matrix, square, square @ matrix, square @ square])
    G = H[0]
    G2, G3, G4 = powers[0][2:]
    S2, S3, S4 = [sigma1_from_minus(powers[1][r]) for r in (2, 3, 4)]
    lambda4 = 1 - 8 / N
    R4 = (N / 8) * (S2 - (1 - 16 / N) * G2 - (16 * q / N) * np.eye(d))
    S8 = G2 - q * np.eye(d) - R4
    J = (N / 4) * (
        S4 + (1 - 4 * lambda4) * G4
        + G2 @ S2 + S2 @ G2 + 4 * G @ S2 @ G
        - 2 * G @ S3 - 2 * S3 @ G
    )
    J = (J + J.conj().T) / 2
    mean = 64 / N + (32 + 48 * comb(N - 4, 3) + 96 * comb(N - 4, 2) + 16 * (N - 4)) / M
    c4 = 8 * (N**3 - 6 * N**2 - N + 42) / M
    c8 = 64 * (N - 8) * (N + 3) / M
    J4 = J - mean * (2 * q - 1) * np.eye(d) - c4 * R4 - c8 * S8
    J4 = (J4 + J4.conj().T) / 2
    check = {
        "hamiltonian_hermiticity": float(max(np.max(np.abs(h - h.conj().T)) for h in H)),
        "sigma1_quartic_error": float(np.max(np.abs(sigma1_from_minus(H[1]) - lambda4 * H[0]))),
        "J_minimum_eigenvalue": float(eigh(J, eigvals_only=True, check_finite=False)[0]),
    }
    if N <= 10:
        direct = np.zeros_like(J)
        for permutation, phase in maps:
            gamma = np.zeros_like(J)
            gamma[permutation, np.arange(d)] = phase
            second = powers[1][2] @ gamma - 2 * H[1] @ gamma @ H[0] + gamma @ powers[0][2]
            direct += second.conj().T @ second / 4
        check["direct_current_error"] = float(np.max(np.abs(direct - J)))
        assert check["direct_current_error"] < 1e-10
    assert check["hamiltonian_hermiticity"] < 1e-11
    assert check["sigma1_quartic_error"] < 1e-11
    assert check["J_minimum_eigenvalue"] > -1e-9
    energy, vector = eigh(G, check_finite=False)
    central = vector[:, np.abs(energy) <= 1]
    compression = central.conj().T @ J4 @ central
    eig4 = eigh(J4, eigvals_only=True, check_finite=False)
    eigcentral = eigh(compression, eigvals_only=True, check_finite=False)
    return {
        "N": N, "seed": seed, "sector_dimension": d,
        "central_dimension": central.shape[1], "realized_q": q,
        "N_times_mean_J": N * mean,
        "N_times_J4_operator_norm": float(N * np.max(np.abs(eig4))),
        "N_times_J4_central_operator_norm": float(N * np.max(np.abs(eigcentral))),
        "N_times_J4_central_diagonal_max": float(N * np.max(np.abs(np.diag(compression)))),
        "N_times_J4_HS_norm": float(N * np.linalg.norm(J4) / np.sqrt(d)),
        "N_squared_times_J4_HS_norm": float(N**2 * np.linalg.norm(J4) / np.sqrt(d)),
        "N_times_J4_trace": float(N * np.trace(J4).real / d),
        "check": check, "seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, nargs="+", default=[10, 14, 18, 22])
    parser.add_argument("--sample", type=int, default=1)
    parser.add_argument("--seed", type=int, default=640041)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("fourth-chaos-probe.json"))
    args = parser.parse_args()
    result = {"description": __doc__, "sample": []}
    for N in args.N:
        for j in range(args.sample):
            row = sample(N, args.seed + 1000 * N + j)
            result["sample"].append(row)
            args.output.write_text(json.dumps(result, indent=2) + "\n")
            print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
