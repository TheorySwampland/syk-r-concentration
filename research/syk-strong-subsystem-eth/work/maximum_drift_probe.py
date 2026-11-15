# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Exact full-quartic OU drift of a unique maximal bilinear diagonal.

This is a finite-size exploratory sign probe, not an ETH extrapolation.
Run with uv run maximum_drift_probe.py --help.
"""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from math import comb
import os
from pathlib import Path
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.linalg import eigh

from diag_probe import monomial_action, sector_basis


def fixed_matrix(N: int):
    n = N // 2
    basis = sector_basis(n)
    D = len(basis)
    lookup = np.full(1 << n, -1, dtype=int)
    lookup[basis] = np.arange(D)
    V = np.zeros((comb(N, 4), D, D), dtype=np.complex128)
    for index, support in enumerate(combinations(range(N), 4)):
        state, phase = monomial_action(support, basis, n)
        V[index, lookup[state], np.arange(D)] = -phase / np.sqrt(len(V))
    # i gamma_1 gamma_2 = -Z_1 under the supplied Jordan--Wigner convention.
    A = np.diag(-(1 - 2 * ((basis >> (n - 1)) & 1))).astype(complex)
    assert np.max(np.abs(V - V.conj().transpose(0, 2, 1))) < 1e-14
    return V, A


def branch_drift(E, Avec, W, j):
    gap = E[j] - E
    r = np.zeros_like(E)
    mask = np.arange(len(E)) != j
    r[mask] = 1 / gap[mask]
    column = W[:, :, j]
    tangent = column * r
    squared_rotation = float(np.vdot(tangent, tangent).real)
    first = 2 * np.einsum("mk,kl,ml->", tangent.conj(), Avec, tangent).real
    second_vector = np.einsum("mkl,ml->mk", W, tangent)
    second = 4 * np.einsum("k,mk->", Avec[j] * r, second_vector).real
    third = -4 * np.einsum(
        "m,k,mk->", W[:, j, j].real, Avec[j] * r**2, column
    ).real
    a = np.diag(Avec).real
    fourth = -2 * a[j] * squared_rotation
    drift = float(first + second + third + fourth)
    c = np.sum(np.abs(column) ** 2, axis=0)
    pair = float(2 * np.sum(c * (a - a[j]) * r**2))
    gradient = 2 * np.einsum("k,mk->m", Avec[j], tangent).real
    return {
        "signed_diagonal": float(a[j]),
        "drift": drift,
        "pair_drift": pair,
        "coherent_drift": drift - pair,
        "rotation_susceptibility": squared_rotation,
        "gradient": gradient,
        "term": [float(first), float(second), float(third), float(fourth)],
    }


def selected_record(E, Avec, W, J, selected, seed):
    a = np.diag(Avec).real
    order = selected[np.argsort(np.abs(a[selected]))[::-1]]
    j = int(order[0])
    sign = float(np.sign(a[j]))
    raw = branch_drift(E, Avec, W, j)
    gradient = raw.pop("gradient")
    gaps = np.abs(E - E[j])
    gaps[j] = np.inf
    return {
        "seed": seed,
        "index_zero_based": j,
        "energy": float(E[j]),
        "maximum": float(abs(a[j])),
        "runner_up_margin": float(abs(a[j]) - abs(a[order[1]])) if len(order) > 1 else None,
        "nearest_gap": float(np.min(gaps)),
        "band_edge_distance": float(abs(1 - abs(E[j]))),
        "absolute_maximum_drift": sign * raw["drift"],
        "signed_pair_drift": sign * raw["pair_drift"],
        "signed_coherent_drift": sign * raw["coherent_drift"],
        "radial_derivative_error": float(abs(np.dot(J, gradient))),
        **raw,
    }


def finite_difference(V, A, seed, j, step):
    J = np.random.default_rng(seed).standard_normal(len(V))
    H = np.einsum("m,mij->ij", J, V)

    def diagonal(matrix):
        _, U = eigh(matrix, check_finite=False)
        return float(np.vdot(U[:, j], A @ U[:, j]).real)

    center = diagonal(H)
    total = 0.0
    for direction in V:
        total += (diagonal(H + step * direction) - 2 * center + diagonal(H - step * direction)) / step**2
    return {"coefficient_step": step, "hessian_sum": float(total)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, default=10)
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed-start", type=int, default=0)
    parser.add_argument("--keep-records", action="store_true")
    parser.add_argument("--progress-every", type=int, default=1000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    V, A = fixed_matrix(args.N)
    D = len(A)
    all_record = []
    central_record = []
    first_positive = None
    for seed in range(args.seed_start, args.seed_start + args.samples):
        J = np.random.default_rng(seed).standard_normal(len(V))
        H = np.einsum("m,mij->ij", J, V)
        E, U = eigh(H, check_finite=False)
        Avec = U.conj().T @ A @ U
        W = np.einsum("ki,mkl,lj->mij", U.conj(), V, U, optimize=True)
        rec = selected_record(E, Avec, W, J, np.arange(D), seed)
        all_record.append(rec)
        central = np.flatnonzero(abs(E) <= 1)
        if len(central):
            central_record.append(selected_record(E, Avec, W, J, central, seed))
        if first_positive is None and rec["absolute_maximum_drift"] > 1e-6:
            first_positive = rec
        if (seed - args.seed_start + 1) % args.progress_every == 0:
            print(f"completed {seed - args.seed_start + 1}; positive all-spectrum drift {sum(x['absolute_maximum_drift'] > 1e-6 for x in all_record)}", flush=True)

    def summarize(records):
        values = np.array([r["absolute_maximum_drift"] for r in records])
        return {
            "count": len(records),
            "positive_count_above_1e-6": int(np.count_nonzero(values > 1e-6)),
            "minimum": float(values.min()),
            "median": float(np.median(values)),
            "maximum": float(values.max()),
            "maximum_radial_derivative_error": max(r["radial_derivative_error"] for r in records),
        }

    witness = first_positive or max(all_record, key=lambda r: r["absolute_maximum_drift"])
    check = [finite_difference(V, A, witness["seed"], witness["index_zero_based"], h) for h in (1e-3, 3e-4, 1e-4)]
    result = {
        "N": args.N,
        "D": D,
        "M": len(V),
        "normalization": "H=sum J_I Gamma_I/sqrt(binomial(N,4)); positive parity; A=i gamma1 gamma2=-Z1",
        "seed_start": args.seed_start,
        "samples": args.samples,
        "all_spectrum_summary": summarize(all_record),
        "central_summary": summarize(central_record),
        "selected_witness": witness,
        "selected_witness_finite_difference": check,
        "all_spectrum_largest_drift": sorted(all_record, key=lambda r: r["absolute_maximum_drift"], reverse=True)[:20],
        "central_largest_drift": sorted(central_record, key=lambda r: r["absolute_maximum_drift"], reverse=True)[:20],
        "seconds": time.monotonic() - started,
        "numpy_version": np.__version__,
    }
    if args.keep_records:
        result["all_spectrum_record"] = all_record
        result["central_record"] = central_record
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("all_spectrum_summary", "central_summary", "selected_witness", "selected_witness_finite_difference", "seconds")}, indent=2))


if __name__ == "__main__":
    main()
