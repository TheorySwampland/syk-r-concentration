# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Estimate the exact quartic-noise row susceptibility with independent probes.

The estimator is unbiased conditional on the Hamiltonian. Standard errors are
pointwise sample diagnostics, not simultaneous confidence bounds or a theorem.
"""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from math import comb
from pathlib import Path
import time

from diag_probe import hamiltonian, monomial_action, summary
import numpy as np
import scipy
from scipy.linalg import eigh


def exact_row(N, basis, lookup, vectors, inverse_gap):
    """Sum all coefficient directions; used only at the smallest size."""
    result = np.zeros(len(basis))
    for support in combinations(range(N), 4):
        target, phase = monomial_action(support, basis, N // 2)
        acted = np.empty_like(vectors)
        acted[lookup[target], :] = -phase[:, None] * vectors
        matrix = vectors.conj().T @ acted
        result += np.sum(np.abs(matrix) ** 2 * inverse_gap, axis=0) / comb(N, 4)
    return result


def run_sample(N, seed, probes, exact_max_N):
    started = time.monotonic()
    H, basis, lookup, checks = hamiltonian(N, 4, np.random.default_rng(seed))
    energy, vectors = eigh(H, check_finite=False,
                           driver="evr" if len(basis) >= 4096 else "evd")
    gap = np.abs(energy[:, None] - energy[None, :])
    np.fill_diagonal(gap, np.inf)
    minimum_gap = float(np.min(gap))
    if minimum_gap < 1e-11:
        raise ValueError("Unresolved eigenvalue gap; row susceptibility not reliable.")
    inverse_gap = 2.0 / gap
    representative = np.unique([0, len(basis) // 2, len(basis) - 1])
    residual = float(np.max(np.linalg.norm(
        H @ vectors[:, representative] - vectors[:, representative] * energy[representative],
        axis=0)))
    if residual > 1e-10:
        raise ValueError("Eigenvector residual exceeds diagnostic tolerance.")
    diagonalization_seconds = time.monotonic() - started
    del H, gap
    rng = np.random.default_rng(seed + 10_000_000)
    values = []
    unitary_checks = []
    for probe in range(probes):
        V, _, _, vcheck = hamiltonian(N, 4, rng)
        transformed = vectors.conj().T @ (V @ vectors)
        unitary_checks.append(float(abs(np.vdot(transformed, transformed).real / len(basis)
                                         - vcheck["realized_second_moment"])))
        values.append(np.sum(np.abs(transformed) ** 2 * inverse_gap, axis=0))
        if probe == 0 or (probe + 1) % 8 == 0 or probe + 1 == probes:
            print(json.dumps({"N": N, "seed": seed, "probe": probe + 1,
                              "seconds": round(time.monotonic() - started, 2)}), flush=True)
    samples = np.asarray(values)
    estimate = samples.mean(axis=0)
    standard_error = samples.std(axis=0, ddof=1) / np.sqrt(probes)
    band = np.flatnonzero(np.abs(energy) <= 1)
    cumulative = -np.concatenate(([0.0], np.cumsum(energy)))
    cut_budget = cumulative[:-1] + cumulative[1:]
    worst = int(band[np.argmax(estimate[band])])
    result = {
        "N": N, "seed": seed, "noise_seed": seed + 10_000_000,
        "probes": probes, "dimension": len(basis), "band_count": len(band),
        "check": {**checks, "minimum_gap": minimum_gap,
                  "representative_residual": residual,
                  "largest_noise_basis_trace_error": max(unitary_checks)},
        "diagonalization_seconds": diagonalization_seconds,
        "band_row_estimate": summary(estimate[band]),
        "band_pointwise_relative_se": summary(standard_error[band] / estimate[band]),
        "band_realized_cut_budget": summary(cut_budget[band]),
        "band_mean_regular_to_realized_cut_ratio": float(
            estimate[band].mean() / cut_budget[band].mean()),
        "maximum_estimated_row": {"index": worst, "energy": float(energy[worst]),
                                  "estimate": float(estimate[worst]),
                                  "pointwise_se": float(standard_error[worst])},
        "row": {"energy": energy.tolist(), "estimate": estimate.tolist(),
                "pointwise_se": standard_error.tolist(),
                "realized_cut_budget": cut_budget.tolist()},
    }
    if N <= exact_max_N:
        exact = exact_row(N, basis, lookup, vectors, inverse_gap)
        result["row"]["exact_regular"] = exact.tolist()
        result["band_exact_regular"] = summary(exact[band])
        result["exact_comparison"] = {
            "relative_l2_error": float(np.linalg.norm(estimate - exact) / np.linalg.norm(exact)),
            "maximum_pointwise_standardized_error": float(
                np.max(np.abs(estimate - exact) / np.maximum(standard_error, 1e-30))),
        }
    result["total_seconds"] = time.monotonic() - started
    print(json.dumps({"N": N, "seed": seed, "completed": True,
                      "band_row": result["band_row_estimate"],
                      "seconds": result["total_seconds"]}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", nargs="+", type=int, default=[10, 18, 26])
    parser.add_argument("--sample", type=int, default=1)
    parser.add_argument("--probe", type=int, default=16)
    parser.add_argument("--seed", type=int, default=631115)
    parser.add_argument("--exact-max-N", type=int, default=10)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("noise-susceptibility-probe.json"))
    args = parser.parse_args()
    if args.probe < 2:
        raise ValueError("At least two probes are required for sample standard errors.")
    data = {
        "purpose": "Finite-size scale exploration for the regular reduced curvature budget",
        "normalization": "2 sum_{k != j} c_jk / |E_j-E_k|; H variance one, positive parity",
        "limitation": "Pointwise probe SE is not a simultaneous confidence bound. Singular curvature is not measured.",
        "numpy": np.__version__, "scipy": scipy.__version__, "sample": [],
    }
    for N in args.N:
        for sample in range(args.sample):
            data["sample"].append(run_sample(N, args.seed + 1000 * N + sample,
                                             args.probe, args.exact_max_N))
            args.output.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
