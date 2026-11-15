# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Exact columns of the odd transfer current in the specified SYK sector.

The calculation tests the positive correction isolated by the sixth-transfer
formula. It does not infer an asymptotic rate or rare-disorder control.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

from diag_probe import hamiltonian, monomial_action, summary
import numpy as np
import scipy
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh


def partner_maps(N, basis, lookup):
    target, phase = monomial_action(tuple(range(0, N, 2)), basis, N // 2)
    maps = []
    for a in range(N):
        final, gamma_phase = monomial_action((a,), target, N // 2)
        maps.append((lookup[final], gamma_phase * phase))
    return maps


def sigma_one(matrix, maps):
    # Each map is the unitary part of gamma_a C on positive parity.
    conjugate = matrix.conj()
    answer = np.zeros_like(matrix)
    for permutation, phase in maps:
        answer[np.ix_(permutation, permutation)] += (
            phase[:, None] * conjugate * phase.conj()[None, :])
    return answer / len(maps)


def direct_small_check(N, G, basis, K3):
    full_dimension = 1 << (N // 2)
    negative = np.array([s for s in range(full_dimension) if s.bit_count() % 2])
    negative_lookup = np.full(full_dimension, -1, dtype=int)
    negative_lookup[negative] = np.arange(len(negative))
    target, phase = monomial_action(tuple(range(0, N, 2)), basis, N // 2)
    opposite = np.empty_like(G)
    opposite[np.ix_(negative_lookup[target], negative_lookup[target])] = (
        phase[:, None] * G.conj() * phase.conj()[None, :])
    full = np.zeros((full_dimension, full_dimension), dtype=complex)
    full[np.ix_(basis, basis)] = G
    full[np.ix_(negative, negative)] = opposite
    direct = np.zeros_like(full)
    J = np.zeros_like(full)
    for a in range(N):
        target, phase = monomial_action((a,), np.arange(full_dimension), N // 2)
        gamma = np.zeros_like(full)
        gamma[target, np.arange(full_dimension)] = phase
        d = (gamma @ full - full @ gamma) / 2
        x = full @ d - d @ full
        direct += d @ x
        J += x @ x
    return {
        "direct_current_error": float(np.max(np.abs(direct[np.ix_(basis, basis)] - K3))),
        "trace_identity_error": float(abs(np.trace(full @ direct - J / 2)) / full_dimension),
    }


def run_sample(N, seed):
    started = time.monotonic()
    G, basis, lookup, check = hamiltonian(N, 4, np.random.default_rng(seed))
    maps = partner_maps(N, basis, lookup)
    check["channel_quartic_error"] = float(np.max(np.abs(
        sigma_one(G, maps) - (1 - 8 / N) * G)))
    G2 = G @ G
    G3 = G2 @ G
    S2 = sigma_one(G2, maps)
    S3 = sigma_one(G3, maps)
    K3 = N / 4 * (2 * S2 @ G + G @ S2 - S3 - (2 - 24 / N) * G3)
    del G3, S3
    S = N / 4 * ((1 - 16 / N) * G2 - S2)
    check["antihermitian_identity_error"] = float(np.max(np.abs(
        K3 - K3.conj().T - (G @ S - S @ G))))
    del G2, S2, S
    hermitian = (K3 + K3.conj().T) / 2
    V8 = N / 8 * ((1 - 8 / N) * hermitian - sigma_one(hermitian, maps))
    check["degree_eight_channel_error"] = float(np.max(np.abs(
        sigma_one(V8, maps) - (1 - 16 / N) * V8)))
    check["degree_eight_hermitian_error"] = float(np.max(np.abs(V8 - V8.conj().T)))
    del hermitian
    if N == 10:
        check.update(direct_small_check(N, G, basis, K3))
    driver = "evr" if len(basis) >= 4096 else "evd"
    energy, vectors = eigh(G, check_finite=False, driver=driver)
    check["all_eigenvector_residual"] = float(np.max(np.linalg.norm(
        G @ vectors - vectors * energy, axis=0)))
    check["minimum_gap"] = float(np.min(np.diff(energy)))
    band = np.flatnonzero(np.abs(energy) <= 1)
    if not len(band) or check["minimum_gap"] < 1e-10:
        raise ValueError("Empty band or numerically unresolved eigenvalue gap.")
    state = {}
    for name, matrix in [("K3", K3), ("V8", V8)]:
        acted = matrix @ vectors
        state[name + "_column_square_scaled"] = N * np.sum(np.abs(acted)**2, axis=0)
        diagonal = np.einsum("ij,ij->j", vectors.conj(), acted)
        state[name + "_diagonal_square_scaled"] = N * np.abs(diagonal)**2
    if len(basis) <= 256:
        extreme = eigh(V8, eigvals_only=True, check_finite=False)
        full_norm = float(np.max(np.abs(extreme)))
        norm_residual = 0.0
    else:
        extreme, extremal_vector = eigsh(V8, k=2, which="LM", tol=1e-9,
                                        v0=np.random.default_rng(seed + 17).normal(size=len(basis)))
        full_norm = float(np.max(np.abs(extreme)))
        norm_residual = float(np.max(np.linalg.norm(
            V8 @ extremal_vector - extremal_vector * extreme, axis=0)))
    check["extremal_eigenvector_residual"] = norm_residual
    error = max(value for key, value in check.items()
                if key.endswith("error") or key.endswith("residual"))
    if error > 1e-8:
        raise ValueError(f"Algebraic or eigenvector check failed: {check}")
    result = {
        "N": N, "seed": seed, "dimension": len(basis), "band_count": len(band),
        "check": check, "V8_full_norm_square_scaled": N * full_norm**2,
        "full_state_mean": {name: float(np.mean(value)) for name, value in state.items()},
        "band_summary": {name: summary(value[band]) for name, value in state.items()},
        "energy": energy.tolist(), "band_index": band.tolist(),
        "state": {name: value.tolist() for name, value in state.items()},
        "seconds": time.monotonic() - started,
    }
    print(json.dumps({"N": N, "seed": seed, "seconds": result["seconds"],
                      "band_max_V8": result["band_summary"]["V8_column_square_scaled"]["maximum"],
                      "full_norm_V8": result["V8_full_norm_square_scaled"]}), flush=True)
    return result


def write_data(data, path):
    header = {key: value for key, value in data.items() if key != "sample"}
    lines = [json.dumps(header, indent=2)[:-2] + ',\n  "sample": [']
    for index, sample in enumerate(data["sample"]):
        comma = "," if index + 1 < len(data["sample"]) else ""
        lines.append("    " + json.dumps(sample, separators=(",", ":")) + comma)
    path.write_text("\n".join(lines) + "\n  ]\n}\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", nargs="+", type=int, default=[10, 18])
    parser.add_argument("--sample", type=int, default=8)
    parser.add_argument("--seed", type=int, default=631117)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("odd-current-probe.json"))
    args = parser.parse_args()
    if any(N < 10 or N % 8 != 2 for N in args.N):
        raise ValueError("Use N=8k+2>=10.")
    data = {
        "purpose": "Exact eigenstate column squares of the positive sixth-transfer correction",
        "normalization": "G has variance one; reported squares multiplied by N",
        "limitation": "Finite-size samples do not establish uniform asymptotic decay or rare-disorder control.",
        "numpy": np.__version__, "scipy": scipy.__version__, "sample": [],
    }
    for N in args.N:
        for index in range(args.sample):
            data["sample"].append(run_sample(N, args.seed + 1000 * N + index))
            write_data(data, args.output)


if __name__ == "__main__":
    main()
