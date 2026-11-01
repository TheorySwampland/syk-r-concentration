# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Bath energy-window geometry of the cubic low-coupling singular subspace."""

from __future__ import annotations

import argparse
from itertools import combinations
import json
from math import comb
from pathlib import Path
import time

from diag_probe import monomial_action, sector_basis
import numpy as np
from scipy.linalg import eigh, svd


def statistic(value):
    value = np.asarray(value)
    return {"minimum": float(np.min(value)), "median": float(np.median(value)),
            "mean": float(np.mean(value)), "maximum": float(np.max(value))}


def theoretical_transfer(N):
    L = N-2
    a0 = comb(L,4)/comb(N,4)
    a2 = comb(L,2)/comb(N,4)
    p43 = (4*comb(L-4,2)+4)/comb(L,3)
    p23even = (comb(L-3,2)+3)/comb(L,2)
    full_ratio = 4*(a0*p43+a2*p23even)
    bath_ratio = 4*a0*p43
    return {
        "definition": "Ratios of ensemble mean squared energy-transfer weight to ensemble mean total coupling weight; not a measured sample ratio.",
        "a0": a0, "a2": a2, "p43": p43, "p23_even": p23even,
        "actual_block_ratio_of_means": full_ratio,
        "H0_ratio_of_means": bath_ratio,
        "actual_block_rms": float(np.sqrt(full_ratio)),
        "H0_rms": float(np.sqrt(bath_ratio)),
        "leading_asymptotic_rms": float(np.sqrt(48/N)),
    }


def build_cavity(N, seed):
    n = N // 2
    basis = sector_basis(n)
    lookup = np.full(1 << n, -1, dtype=int)
    lookup[basis] = np.arange(len(basis))
    H = np.zeros((len(basis), len(basis)), dtype=complex)
    H0 = np.zeros_like(H)
    coupling = np.random.default_rng(seed).standard_normal(comb(N, 4))
    column = np.arange(len(basis))
    for indices, J in zip(combinations(range(N), 4), coupling):
        state, phase = monomial_action(indices, basis, n)
        entry = -J / np.sqrt(len(coupling)) * phase
        H[lookup[state], column] += entry
        if indices[0] >= 2:
            H0[lookup[state], column] += entry
    d = len(basis) // 2
    assert np.all(basis[:d] >> (n-1) == 0)
    assert np.all(basis[d:] >> (n-1) == 1)
    assert np.max(np.abs(H0[:d, d:])) == 0
    return H, H0


def basis_analysis(K, singular_vector, squared_singular, v, N, label):
    d = len(K)
    E, V = eigh(K, check_finite=False, driver="evr")
    # Singular vectors and squared singular values are in ascending order.
    transform = singular_vector.conj().T @ V
    P = transform[:d//2].conj().T @ transform[:d//2]
    G = transform.conj().T @ ((squared_singular/v)[:, None] * transform)
    difference = E[:, None] - E[None, :]
    commutator_squared = float(np.sum(difference**2 * np.abs(P)**2) / d)
    result = {
        "basis": label,
        "normalized_commutator_frobenius_squared": commutator_squared,
        "sqrt_N_times_normalized_commutator_frobenius": float(np.sqrt(N * commutator_squared)),
        "hamiltonian_rms": float(np.sqrt(np.mean(E**2))),
        "individual_eigenvector_dark_weight": statistic(np.diag(P).real),
        "individual_eigenvector_coupling_over_mean": statistic(np.diag(G).real),
        "window": [],
    }
    transfer = theoretical_transfer(N)
    for center in (-0.75, 0, 0.75):
        for c in (0.5, 1, 2, 4, 8):
            width = c / np.sqrt(N)
            chosen = np.flatnonzero(np.abs(E-center) <= width/2)
            if not len(chosen):
                continue
            index = np.ix_(chosen, chosen)
            principal = np.linalg.eigvalsh(P[index])
            gram = np.linalg.eigvalsh(G[index])
            f = len(chosen) / d
            # Large-d Haar rank-half projector edge, only a geometric comparator.
            radius = np.sqrt(f * (1-f))
            reference = [0.5-radius, 0.5+radius] if f <= 0.5 else [0, 1]
            result["window"].append({
                "center": center, "full_width_times_sqrt_N": c,
                "full_width": float(width), "dimension": len(chosen),
                "full_width_over_theoretical_actual_block_transfer_rms": float(width/transfer["actual_block_rms"]),
                "full_width_over_theoretical_H0_transfer_rms": float(width/transfer["H0_rms"]),
                "dimension_fraction": f,
                "dark_compression_eigenvalue": statistic(principal),
                "dark_compression_all_eigenvalue": principal.tolist(),
                "normalized_coupling_compression_eigenvalue": statistic(gram),
                "normalized_coupling_compression_all_eigenvalue": gram.tolist(),
                "haar_half_projector_asymptotic_edge": reference,
            })
    return result


def sample(N, seed, actual_block):
    started = time.monotonic()
    H, H0 = build_cavity(N, seed)
    d = len(H)//2
    B = H[:d, d:]
    U, singular, Vh = svd(B, full_matrices=False, check_finite=False, lapack_driver="gesdd")
    U = U[:, ::-1]
    V = Vh.conj().T[:, ::-1]
    squared = singular[::-1]**2
    v = 2 * comb(N-2, 3) / comb(N, 4)
    result = {
        "N": N, "bath_majorana_count": N-2, "seed": seed,
        "bath_sector_dimension": d,
        "mean_coupling_strength": v,
        "theoretical_transfer": theoretical_transfer(N),
        "normalized_squared_singular_value": statistic(squared/v),
        "normalized_squared_singular_all_value": (squared/v).tolist(),
        "bottom_half_normalized_squared_singular_value": statistic(squared[:d//2]/v),
        "top_half_normalized_squared_singular_value": statistic(squared[d//2:]/v),
        "sector": [],
    }
    print(json.dumps({"N": N, "stage": "singular decomposition", "elapsed": time.monotonic()-started}), flush=True)
    for side, unitary, block in (("plus", U, slice(0,d)), ("minus", V, slice(d,2*d))):
        record = {"parity": side, "analysis": [basis_analysis(H0[block,block], unitary, squared, v, N, "H0")]}
        if actual_block:
            record["analysis"].append(basis_analysis(H[block,block], unitary, squared, v, N, "H0+K" if side=="plus" else "H0-K"))
        result["sector"].append(record)
        print(json.dumps({"N": N, "stage": "bath sector "+side, "elapsed": time.monotonic()-started}), flush=True)
    E, state = eigh(H, check_finite=False, driver="evr")
    band = np.abs(E) <= 1
    u, w = state[:d,band], state[d:,band]
    plus_mass, minus_mass = np.sum(np.abs(u)**2,axis=0), np.sum(np.abs(w)**2,axis=0)
    plus_dark = np.sum(np.abs(U[:,:d//2].conj().T @ u)**2,axis=0)/plus_mass
    minus_dark = np.sum(np.abs(V[:,:d//2].conj().T @ w)**2,axis=0)/minus_mass
    polarization = plus_mass-minus_mass
    total_dark = plus_mass*plus_dark+minus_mass*minus_dark
    worst = int(np.argmax(np.abs(polarization)))
    result["central_eigenstate"] = {
        "count": int(np.sum(band)),
        "absolute_polarization": statistic(np.abs(polarization)),
        "plus_normalized_component_dark_weight": statistic(plus_dark),
        "minus_normalized_component_dark_weight": statistic(minus_dark),
        "total_dark_weight": statistic(total_dark),
        "correlation_absolute_polarization_and_total_dark_weight": float(np.corrcoef(np.abs(polarization),total_dark)[0,1]),
        "correlation_signed_polarization_and_dark_weight_difference": float(np.corrcoef(polarization,plus_dark-minus_dark)[0,1]),
        "most_polarized": {"energy": float(E[band][worst]), "polarization": float(polarization[worst]),
                           "plus_dark_weight": float(plus_dark[worst]), "minus_dark_weight": float(minus_dark[worst])},
        "all_state": [{"energy": float(e), "polarization": float(p), "plus_dark_weight": float(a), "minus_dark_weight": float(b)}
                      for e,p,a,b in zip(E[band],polarization,plus_dark,minus_dark)],
    }
    result["elapsed_seconds"] = time.monotonic()-started
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--N",type=int,nargs="+",default=[18])
    parser.add_argument("--actual-block",action="store_true")
    parser.add_argument("--output",type=Path,default=Path(__file__).with_name("resonant-probe.json"))
    args=parser.parse_args()
    data={"definition": "Dark projection is bottom half of cubic cavity block singular directions. Energy window full width is c/sqrt(N). Coupling is normalized by v=2*C(N-2,3)/C(N,4).", "sample": []}
    for N in args.N:
        item=sample(N,630010+1000*N,args.actual_block)
        data["sample"].append(item)
        args.output.write_text(json.dumps(data,indent=2)+"\n")
        print(json.dumps({"N":N,"stage":"complete","elapsed":item["elapsed_seconds"],"eigenstate":{k:v for k,v in item["central_eigenstate"].items() if k!="all_state"}}),flush=True)


if __name__=="__main__":
    main()
