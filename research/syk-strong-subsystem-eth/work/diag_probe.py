# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "scipy>=1.14"]
# ///
"""Small reproducible exact-diagonalization probe of the specified SYK sector.

The first tensor factor is the most significant bit. Covariance uses
Gamma[a,b] = <i gamma_a gamma_b>, a < b, with antisymmetric completion.
Run using uv run diag_probe.py --help. This is numerical evidence, not a proof.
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
import scipy
from scipy.linalg import eigh


def sector_basis(n: int) -> np.ndarray:
    return np.array([s for s in range(1 << n) if s.bit_count() % 2 == 0])


def monomial_action(indices: tuple[int, ...], basis: np.ndarray, n: int):
    """Return full-basis output indices and phases for an ordered product."""
    state = basis.copy()
    phase = np.ones(len(basis), dtype=np.complex128)
    for a in reversed(indices):
        qubit = a // 2
        shift = n - 1 - qubit
        prefix = state >> (shift + 1)
        parity = np.bitwise_count(prefix).astype(np.int8) % 2
        phase *= 1 - 2 * parity
        if a % 2:
            bit = ((state >> shift) & 1).astype(np.int8)
            phase *= 1j * (1 - 2 * bit)
        state ^= 1 << shift
    return state, phase


def hamiltonian(N: int, q: int, rng: np.random.Generator):
    n = N // 2
    basis = sector_basis(n)
    lookup = np.full(1 << n, -1, dtype=int)
    lookup[basis] = np.arange(len(basis))
    H = np.zeros((len(basis), len(basis)), dtype=np.complex128)
    couplings = rng.standard_normal(comb(N, q))
    columns = np.arange(len(basis))
    # i^(q/2) gives exactly the specified minus sign for q=4.
    prefactor = 1j ** (q // 2) / np.sqrt(len(couplings))
    for indices, J in zip(combinations(range(N), q), couplings):
        state, phase = monomial_action(indices, basis, n)
        H[lookup[state], columns] += prefactor * J * phase
    hermitian_error = float(np.max(np.abs(H - H.conj().T)))
    second_moment_error = float(abs(np.vdot(H, H).real / len(basis) - np.mean(couplings**2)))
    assert hermitian_error < 1e-12
    assert second_moment_error < 1e-12
    return H, basis, lookup, {
        "hermitian_error": hermitian_error,
        "second_moment_error": second_moment_error,
        "realized_second_moment": float(np.mean(couplings**2)),
    }


def summary(values: np.ndarray):
    return {
        "minimum": float(np.min(values)),
        "median": float(np.median(values)),
        "q90": float(np.quantile(values, 0.9)),
        "q99": float(np.quantile(values, 0.99)),
        "maximum": float(np.max(values)),
        "rms": float(np.sqrt(np.mean(values**2))),
    }


def check_jordan_wigner_convention():
    """Compare the bit action to the stated tensor-product matrices."""
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.diag([1, -1])
    I = np.eye(2)
    gamma = []
    for j in range(3):
        for A in (X, Y):
            G = np.array([[1]])
            for k in range(3):
                G = np.kron(G, Z if k < j else A if k == j else I)
            gamma.append(G)
    basis = np.arange(8)
    for degree in (1, 2, 4):
        for indices in combinations(range(6), degree):
            target = np.eye(8, dtype=complex)
            for a in indices:
                target = target @ gamma[a]
            state, phase = monomial_action(indices, basis, 3)
            actual = np.zeros((8, 8), dtype=complex)
            actual[state, basis] = phase
            assert np.array_equal(actual, target)


def run_sample(N: int, q: int, seed: int, covariance: bool):
    started = time.monotonic()
    H, basis, lookup, check = hamiltonian(N, q, np.random.default_rng(seed))
    build_seconds = time.monotonic() - started
    # macOS Accelerate zheevd rejected its queried workspace at D=4096;
    # the evr driver avoids that platform-specific workspace failure.
    driver = "evr" if len(basis) >= 4096 else "evd"
    eigenvalues, vectors = eigh(H, overwrite_a=False, check_finite=False, driver=driver)
    diagonalization_seconds = time.monotonic() - started - build_seconds
    representative = np.unique([0, len(basis) // 2, len(basis) - 1])
    selected_vectors = vectors[:, representative]
    check["representative_eigenvector_residual"] = float(np.max(np.linalg.norm(H @ selected_vectors - selected_vectors * eigenvalues[representative], axis=0)))
    assert check["representative_eigenvector_residual"] < 1e-10
    band = np.flatnonzero(np.abs(eigenvalues) <= 1)
    gaps = np.diff(eigenvalues)
    assert np.min(gaps) > 1e-10, "Numerically unresolved degeneracy; eigenbasis probe insufficient."
    check["minimum_gap"] = float(np.min(gaps))
    result = {
        "N": N,
        "q": q,
        "seed": seed,
        "sector_dimension": len(basis),
        "eigh_driver": driver,
        "band_count": len(band),
        "band_fraction": len(band) / len(basis),
        "spectrum_extreme": [float(eigenvalues[0]), float(eigenvalues[-1])],
        "check": check,
        "build_seconds": build_seconds,
        "diagonalization_seconds": diagonalization_seconds,
    }
    if not len(band):
        result["delta_m1"] = result["delta_m2"] = 2
        return result
    n = N // 2
    z = 1 - 2 * ((basis >> (n - 1)) & 1)
    local_z = np.abs(z @ np.abs(vectors)**2)
    result["m1_band"] = summary(local_z[band])
    result["m1_all"] = summary(local_z)
    result["delta_m1"] = float(np.max(local_z[band]))
    result["delta_m1_energy"] = float(eigenvalues[band[np.argmax(local_z[band])]])
    m2 = []
    full_vector = np.zeros(1 << n, dtype=np.complex128)
    for j in band:
        full_vector[basis] = vectors[:, j]
        amplitudes = full_vector.reshape(4, -1)
        rho = amplitudes @ amplitudes.conj().T
        rho1 = np.trace(rho.reshape(2, 2, 2, 2), axis1=1, axis2=3)
        assert abs(np.sum(np.abs(np.linalg.eigvalsh(rho1) - 0.5)) - local_z[j]) < 1e-11
        m2.append(np.sum(np.abs(np.linalg.eigvalsh(rho) - 0.25)))
    m2 = np.asarray(m2)
    result["m2_band"] = summary(m2)
    result["delta_m2"] = float(np.max(m2))
    result["delta_m2_energy"] = float(eigenvalues[band[np.argmax(m2)]])
    assert result["delta_m2"] + 1e-12 >= result["delta_m1"]
    if covariance:
        Gamma = np.zeros((len(eigenvalues), N, N))
        for a, b in combinations(range(N), 2):
            state, phase = monomial_action((a, b), basis, n)
            expectation = np.sum(vectors[lookup[state], :].conj() * ((1j * phase)[:, None] * vectors), axis=0)
            assert np.max(np.abs(expectation.imag)) < 1e-12
            Gamma[:, a, b] = expectation.real
            Gamma[:, b, a] = -expectation.real
        norm = np.max(np.abs(np.linalg.eigvalsh(1j * Gamma)), axis=1)
        frobenius_sq = np.sum(Gamma**2, axis=(1, 2))
        assert np.max(norm) <= 1 + 1e-11
        assert abs(np.max(np.abs(Gamma[:, 0, 1])) - result["m1_all"]["maximum"]) < 1e-12
        result["covariance_norm_band"] = summary(norm[band])
        result["covariance_norm_all"] = summary(norm)
        result["covariance_frobenius_sq_band"] = summary(frobenius_sq[band])
        worst = band[np.argmax(norm[band])]
        result["covariance_norm_max_energy"] = float(eigenvalues[worst])
    result["total_seconds"] = time.monotonic() - started
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, nargs="+", default=[10, 18])
    parser.add_argument("--sample", type=int, default=10)
    parser.add_argument("--q", type=int, default=4, choices=[2, 4])
    parser.add_argument("--seed", type=int, default=630010)
    parser.add_argument("--covariance-max-N", type=int, default=18)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("diag-probe.json"))
    args = parser.parse_args()
    check_jordan_wigner_convention()
    data = {
        "description": "Exact positive-parity SYK diagonalization; first tensor factor is the most significant bit; fixed band [-1,1]; trace norm has no factor 1/2.",
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "sample": [],
    }
    for N in args.N:
        if N % 8 != 2 or N < 10:
            raise ValueError("This probe is restricted to the problem subsequence N=8k+2, k>=1.")
        for j in range(args.sample):
            seed = args.seed + 1000 * N + j
            result = run_sample(N, args.q, seed, N <= args.covariance_max_N)
            data["sample"].append(result)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(data, indent=2) + "\n")
            print(json.dumps({k: result.get(k) for k in ["N", "q", "seed", "band_count", "delta_m1", "delta_m2", "covariance_norm_band", "total_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
