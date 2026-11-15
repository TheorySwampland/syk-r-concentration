# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Preserve a rational coefficient witness for scalar maximum drift."""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from pathlib import Path

from maximum_drift_probe import np, eigh, fixed_matrix, selected_record
from maximum_drift_control import spectrum


def record(V, A, J, seed, central):
    H, E, _, _ = spectrum(V, A, J)
    E, U = eigh(H, check_finite=False)
    Avec = U.conj().T @ A @ U
    W = np.einsum("ki,mkl,lj->mij", U.conj(), V, U, optimize=True)
    selection = np.flatnonzero(abs(E) <= 1) if central else np.arange(len(E))
    result = selected_record(E, Avec, W, J, selection, seed)
    result.update({
        "all_eigenvalue": E.tolist(),
        "all_A_diagonal": np.diag(Avec).real.tolist(),
        "all_level_band_margin": float(np.min(abs(abs(E) - 1))),
        "eigenvector_real": U.real.tolist(),
        "eigenvector_imag": U.imag.tolist(),
    })
    return result


def direct_maximum_difference(V, A, J, central, h):
    H = np.einsum("m,mij->ij", J, V)

    def maximum(matrix):
        E, U = eigh(matrix, check_finite=False)
        a = np.diag(U.conj().T @ A @ U).real
        selection = np.flatnonzero(abs(E) <= 1) if central else np.arange(len(E))
        order = selection[np.argsort(abs(a[selection]))[::-1]]
        return int(order[0]), float(abs(a[order[0]])), float(abs(a[order[0]]) - abs(a[order[1]]))

    j0, center, _ = maximum(H)
    value = 0.0
    changes = 0
    margin = np.inf
    for direction in V:
        pair = []
        for sign in (1, -1):
            j, f, gap = maximum(H + sign * h * direction)
            changes += int(j != j0)
            margin = min(margin, gap)
            pair.append(f)
        value += (pair[0] + pair[1] - 2 * center) / h**2
    return {"coefficient_step": h, "direct_maximum_hessian_sum": float(value), "selected_index_changes": changes, "least_maximum_margin": float(margin)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=598)
    parser.add_argument("--commuting-scale", type=float, default=0.01)
    parser.add_argument("--central", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    V, A = fixed_matrix(10)
    J = np.random.default_rng(args.seed).standard_normal(len(V))
    supports = list(combinations(range(10), 4))
    commuting = np.array([((0 in I) + (1 in I)) != 1 for I in supports])
    J[commuting] *= args.commuting_scale
    denominator = 10**6
    numerator = np.rint(denominator * J).astype(np.int64)
    rational = numerator / denominator
    Gamma = np.rint((V * np.sqrt(len(V))).real).astype(np.int64) + 1j * np.rint((V * np.sqrt(len(V))).imag).astype(np.int64)
    Bnum = np.einsum("m,mij->ij", numerator, Gamma)
    result = {
        "N": 10, "D": 16, "M": 210,
        "seed": args.seed,
        "commuting_scale": args.commuting_scale,
        "central_selector": args.central,
        "numpy_version": np.__version__,
        "support_order": "lexicographic itertools.combinations(range(10),4), zero based",
        "normalization": "Gamma_I=-product of four JW Majoranas; H=sum J Gamma/sqrt(210); A=i gamma1 gamma2=-Z1; B=sqrt(210)H; original full iid noise directions remain unscaled",
        "original_coefficient": J.tolist(),
        "rational_denominator": denominator,
        "rational_coefficient_numerator": numerator.tolist(),
        "B_numerator_real": np.rint(Bnum.real).astype(np.int64).tolist(),
        "B_numerator_imag": np.rint(Bnum.imag).astype(np.int64).tolist(),
        "A_diagonal": np.diag(A).real.astype(int).tolist(),
        "record": {
            "original": record(V, A, J, args.seed, args.central),
            "rational_six_decimal": record(V, A, rational, args.seed, args.central),
        },
        "rational_direct_maximum_finite_difference": [direct_maximum_difference(V, A, rational, args.central, h) for h in (0.0003, 0.0001, 0.00003)],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    for name, r in result["record"].items():
        print(name, json.dumps({k: r[k] for k in ("index_zero_based", "energy", "maximum", "runner_up_margin", "nearest_gap", "absolute_maximum_drift", "signed_pair_drift", "signed_coherent_drift")}))
    print(json.dumps(result["rational_direct_maximum_finite_difference"], indent=2))


if __name__ == "__main__":
    main()
