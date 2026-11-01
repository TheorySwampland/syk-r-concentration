# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Compressed finite-time average of Z1 for one q4 and q2 SYK sample."""

import json
from pathlib import Path

from diag_probe import check_jordan_wigner_convention, hamiltonian
import numpy as np
from scipy.linalg import eigh


def main():
    check_jordan_wigner_convention()
    N = 18
    seed = 648010
    multiplier = [0, 1, 2, 4, 8, 16, 32, 64, 128]
    data = {
        "description": "Positive-parity central-band compression of (1/T) integral_0^T exp(itH) Z1 exp(-itH) dt; exact eigenbasis kernel; no factor 1/2 in trace norm conventions.",
        "N": N,
        "seed": seed,
        "sample": [],
    }
    for q in (4, 2):
        H, basis, _, check = hamiltonian(N, q, np.random.default_rng(seed))
        energy, vector = eigh(H, check_finite=False, driver="evd")
        band = np.abs(energy) <= 1
        E = energy[band]
        V = vector[:, band]
        z = 1 - 2 * ((basis >> (N // 2 - 1)) & 1)
        A = V.conj().T @ (z[:, None] * V)
        diagonal = np.diag(A).real
        assert np.max(np.abs(A - A.conj().T)) < 1e-12
        delta = E[:, None] - E[None, :]
        result = {
            "q": q,
            "band_count": int(np.count_nonzero(band)),
            "sector_dimension": len(basis),
            "diagonal_norm": float(np.max(np.abs(diagonal))),
            "diagonal_schatten_power": {str(p): float(np.sum(diagonal**p)) for p in (2, 4, 8, 16)},
            "check": check,
            "time": [],
        }
        for factor in multiplier:
            T = np.sqrt(N) * factor
            half_phase = 0.5 * T * delta
            kernel = np.exp(1j * half_phase) * np.sinc(half_phase / np.pi)
            averaged = A * kernel
            assert np.max(np.abs(averaged - averaged.conj().T)) < 1e-12
            assert np.max(np.abs(np.diag(averaged) - diagonal)) < 1e-12
            eigenvalue = np.linalg.eigvalsh(averaged)
            norm = float(np.max(np.abs(eigenvalue)))
            assert norm + 1e-12 >= result["diagonal_norm"]
            result["time"].append({
                "T_over_sqrt_N": factor,
                "T": float(T),
                "operator_norm": norm,
                "excess_over_diagonal_norm": norm - result["diagonal_norm"],
                "schatten_power": {str(p): float(np.sum(eigenvalue**p)) for p in (2, 4, 8, 16)},
            })
        data["sample"].append(result)
        print(json.dumps(result), flush=True)
    Path(__file__).with_name("time-average-probe.json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
