# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Controlled pure-quartic pencils for the scalar maximum-drift probe."""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from pathlib import Path
import time

from maximum_drift_probe import np, eigh, fixed_matrix, selected_record


def spectrum(V, A, J):
    H = np.einsum("m,mij->ij", J, V)
    E, U = eigh(H, check_finite=False)
    Avec = U.conj().T @ A @ U
    W = np.einsum("ki,mkl,lj->mij", U.conj(), V, U, optimize=True)
    return H, E, Avec, W


def central_finite_difference(V, A, seed, step):
    J = np.random.default_rng(seed).standard_normal(len(V))
    H, E, Avec, W = spectrum(V, A, J)
    selected = np.flatnonzero(abs(E) <= 1)
    rec = selected_record(E, Avec, W, J, selected, seed)
    center = rec["maximum"]
    j0 = rec["index_zero_based"]
    total = 0.0
    switch = 0
    least_margin = np.inf
    least_band_margin = np.inf
    for direction in V:
        pair = []
        for sign in (1, -1):
            e, u = eigh(H + sign * step * direction, check_finite=False)
            a = np.diag(u.conj().T @ A @ u).real
            idx = np.flatnonzero(abs(e) <= 1)
            order = idx[np.argsort(abs(a[idx]))[::-1]]
            switch += int(order[0] != j0)
            pair.append(float(abs(a[order[0]])))
            least_margin = min(least_margin, float(abs(a[order[0]]) - abs(a[order[1]])))
            least_band_margin = min(least_band_margin, float(np.min(abs(abs(e) - 1))))
        total += (pair[0] + pair[1] - 2 * center) / step**2
    return {
        "coefficient_step": step,
        "direct_maximum_hessian_sum": float(total),
        "analytic_maximum_drift": rec["absolute_maximum_drift"],
        "selected_index_changes": switch,
        "least_maximum_margin": least_margin,
        "least_any_level_band_margin": least_band_margin,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    N = 10
    V, A = fixed_matrix(N)
    supports = list(combinations(range(N), 4))
    anticommutes = np.array([((0 in I) + (1 in I)) == 1 for I in supports])
    source_index = supports.index((0, 1, 2, 3))
    all_top = []
    central_top = []
    count = 0
    positive_all = 0
    positive_central = 0
    first_positive_all = None
    scales = [0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 3.0, 10.0, 30.0]
    source_strengths = [-3.0, -1.0, -0.3, 0.3, 1.0, 3.0]
    for seed in range(args.samples):
        base = np.random.default_rng(seed).standard_normal(len(V))
        pencils = []
        for scale in scales:
            J = base.copy()
            J[~anticommutes] *= scale
            pencils.append(("commuting_scale", scale, J))
        for strength in source_strengths:
            J = base.copy()
            # H changes by strength * Z1 Z2, staying in the pure quartic space.
            J[source_index] += strength * np.sqrt(len(V))
            pencils.append(("quartic_source", strength, J))
        for kind, parameter, J in pencils:
            _, E, Avec, W = spectrum(V, A, J)
            rec = selected_record(E, Avec, W, J, np.arange(len(E)), seed)
            rec.update({"pencil": kind, "parameter": parameter})
            count += 1
            positive_all += int(rec["absolute_maximum_drift"] > 1e-6)
            if first_positive_all is None and rec["absolute_maximum_drift"] > 1e-6:
                first_positive_all = rec
                print("first positive global", json.dumps(rec), flush=True)
            all_top.append(rec)
            all_top = sorted(all_top, key=lambda r: r["absolute_maximum_drift"], reverse=True)[:20]
            selected = np.flatnonzero(abs(E) <= 1)
            if len(selected):
                rec_c = selected_record(E, Avec, W, J, selected, seed)
                rec_c.update({"pencil": kind, "parameter": parameter})
                positive_central += int(rec_c["absolute_maximum_drift"] > 1e-6)
                central_top.append(rec_c)
                central_top = sorted(central_top, key=lambda r: r["absolute_maximum_drift"], reverse=True)[:20]
        if (seed + 1) % 200 == 0:
            print(f"base sample {seed+1}: {positive_all} positive global drifts among {count}", flush=True)
    witness_check = [central_finite_difference(V, A, 27348, h) for h in (0.003, 0.001, 0.0003)]
    result = {
        "N": N,
        "D": len(A),
        "M": len(V),
        "base_seed_range": [0, args.samples - 1],
        "commuting_scales": scales,
        "quartic_source_strengths": source_strengths,
        "pencil_count": count,
        "positive_global_count_above_1e-6": positive_all,
        "positive_central_count_above_1e-6": positive_central,
        "first_positive_global": first_positive_all,
        "global_largest_drift": all_top,
        "central_largest_drift": central_top,
        "iid_seed27348_direct_maximum_finite_difference": witness_check,
        "seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("pencil_count", "positive_global_count_above_1e-6", "positive_central_count_above_1e-6", "first_positive_global", "iid_seed27348_direct_maximum_finite_difference", "seconds")}, indent=2))


if __name__ == "__main__":
    main()
