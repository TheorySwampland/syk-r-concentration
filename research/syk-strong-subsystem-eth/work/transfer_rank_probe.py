# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Exact finite-size probe of the current-resolvent transfer-rank criterion.

This uses every selected-sector eigenvector, the exact particle-hole partner
basis, and spectral sums rather than noisy resolvent solves. Eta is in physical
K=sqrt(N) H units; eta=0 denotes the exact finite-size limiting atom.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import time

from diag_probe import hamiltonian, monomial_action, summary
import numpy as np
import scipy
from scipy.linalg import eigh


def norm_batch(matrix):
    return np.linalg.svd(matrix, compute_uv=False)[:, 0]


def write_data(data, path):
    text = json.dumps(data, indent=2)
    number = r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?"
    text = re.sub(r"\[\s*(" + number + r"(?:\s*,\s*" + number + r")*)\s*\]",
                  lambda match: "[" + re.sub(r"\s+", "", match[1]) + "]", text)
    path.write_text(text + "\n")


def run_sample(N, seed, eta_grid):
    started = time.monotonic()
    H, basis, lookup, checks = hamiltonian(N, 4, np.random.default_rng(seed))
    driver = "evr" if len(basis) >= 4096 else "evd"
    energy, vectors = eigh(H, check_finite=False, driver=driver)
    checks["all_eigenvector_residual"] = float(np.max(np.linalg.norm(
        H @ vectors - vectors * energy, axis=0)))
    checks["minimum_physical_gap"] = float(np.min(np.diff(energy)) * np.sqrt(N))
    if checks["minimum_physical_gap"] < 1e-10:
        raise ValueError("Unresolved gap; the exact zero atom is not reliable.")
    negative = np.array([s for s in range(1 << (N // 2)) if s.bit_count() % 2])
    neg_lookup = np.full(1 << (N // 2), -1, dtype=int)
    neg_lookup[negative] = np.arange(len(negative))
    target, phase = monomial_action(tuple(range(0, N, 2)), basis, N // 2)
    partner = np.empty_like(vectors)
    partner[neg_lookup[target], :] = phase[:, None] * vectors.conj()
    frequency = np.sqrt(N) * (energy[:, None] - energy[None, :])
    band = np.flatnonzero(np.abs(energy) <= 1)
    if not len(band):
        raise ValueError("Empty central band in diagnostic sample.")
    result = {"N": N, "seed": seed, "dimension": len(basis), "eigh_driver": driver,
              "band_count": len(band), "check": checks, "probe": {}}
    families = {
        "bilinear": [((0,), 1), ((1,), 1), ((2,), 1)],
        "quartic": [((0,), 1), ((1, 2, 3), -1j), ((4,), 1)],
    }
    for name, probes in families.items():
        transition = []
        for support, factor in probes:
            target, phase = monomial_action(support, basis, N // 2)
            acted = np.empty_like(vectors)
            acted[neg_lookup[target], :] = (factor * phase)[:, None] * vectors
            transition.append(partner.conj().T @ acted)
        T = np.asarray(transition)
        total = np.einsum("akj,bkj->jab", T.conj(), T)
        atom = np.einsum("aj,bj->jab", np.diagonal(T, axis1=1, axis2=2).conj(),
                         np.diagonal(T, axis1=1, axis2=2))
        gamma_norm = norm_batch(total.imag)
        target_absolute = np.abs(total[:, 0, 1].imag)
        family_check = {
            "car_real_gram_error": float(np.max(np.abs(total.real - np.eye(3)))),
            "zero_atom_second_eigenvalue": float(np.max(np.linalg.eigvalsh(atom)[:, -2])),
            "target_pairing_skew_error": float(np.max(np.abs(
                T[1] + T[1].T if name == "quartic" else T[1] - T[1].T))),
        }
        if name == "quartic":
            family_check["c_odd_partner_overlap"] = float(np.max(np.abs(np.diag(T[1]))))
        rows = []
        for eta in eta_grid:
            if eta == 0:
                weight = np.eye(len(basis))
            else:
                weight = eta**2 / (frequency**2 + eta**2)
            residual = np.einsum("akj,kj,bkj->jab", T.conj(), weight, T)
            current = np.einsum("akj,kj,bkj->jab", T.conj(), 1 - weight, T)
            real_eigenvalue = np.linalg.eigvalsh(current.real)
            real_spread = real_eigenvalue[:, -1] - real_eigenvalue[:, 0]
            imaginary_norm = norm_batch(current.imag)
            second_residual = np.linalg.eigvalsh(residual)[:, -2]
            bound = real_spread + imaginary_norm + second_residual
            cross_bound = np.abs(current[:, 0, 1].imag) + np.sqrt(np.maximum(
                0, residual[:, 0, 0].real * residual[:, 1, 1].real))
            identity_error = float(np.max(np.abs(current + residual - total)))
            if identity_error > 1e-11 or np.min(bound - gamma_norm) < -1e-10:
                raise ValueError("Transfer identity or rank inequality failed.")
            if np.min(cross_bound - target_absolute) < -1e-10:
                raise ValueError("Target cross-entry inequality failed.")
            metrics = {"real_spread": real_spread, "imaginary_norm": imaginary_norm,
                       "second_residual": second_residual, "rank_bound": bound,
                       "target_cross_bound": cross_bound}
            rows.append({"eta_physical": eta, "identity_error": identity_error,
                         "band_summary": {key: summary(val[band]) for key, val in metrics.items()},
                         "state": {key: val[band].tolist() for key, val in metrics.items()}})
        result["probe"][name] = {
            "check": family_check,
            "band_gamma_norm": summary(gamma_norm[band]),
            "band_target_absolute": summary(target_absolute[band]),
            "band_zero_atom_norm": summary(norm_batch(atom)[band]),
            "energy": energy[band].tolist(), "index": band.tolist(), "resolution": rows,
        }
        if max(family_check.values()) > 1e-10:
            raise ValueError("CAR or particle-hole convention check failed.")
    if checks["all_eigenvector_residual"] > 1e-10:
        raise ValueError("Eigenvector residual exceeds tolerance.")
    result["seconds"] = time.monotonic() - started
    print(json.dumps({"N": N, "seed": seed, "band_count": len(band),
                      "seconds": result["seconds"], "completed": True}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", nargs="+", type=int, default=[10, 18])
    parser.add_argument("--sample", type=int, default=10)
    parser.add_argument("--seed", type=int, default=631116)
    parser.add_argument("--eta", nargs="+", type=float,
                        default=[3, 1, .3, .1, .03, .01, .003, .001, 0])
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("transfer-rank-probe.json"))
    args = parser.parse_args()
    if any(N < 10 or N % 8 != 2 for N in args.N) or any(e < 0 for e in args.eta):
        raise ValueError("Use N=8k+2>=10 and nonnegative physical eta.")
    data = {"purpose": "Resolve the terms of the exact current-resolvent criterion",
            "normalization": "K=sqrt(N) H; selected band is original H energy [-1,1]",
            "limitation": "Finite-size disorder samples do not control rare events or asymptotic suprema.",
            "scalar_choice": "c is the midpoint of the largest and smallest eigenvalues of Re F",
            "zero_resolution": "eta=0 is the finite-size limit, with only exact partner atoms in R",
            "numpy": np.__version__, "scipy": scipy.__version__, "sample": []}
    for N in args.N:
        for j in range(args.sample):
            data["sample"].append(run_sample(N, args.seed + 1000 * N + j, args.eta))
            write_data(data, args.output)


if __name__ == "__main__":
    main()
