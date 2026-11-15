#!/usr/bin/env python3
"""Small-N quartic SYK covariance probe; run with uv run --with numpy.

Only N=10 and N=18 are supported. The positive-parity block is represented
by signed permutation actions of Jordan--Wigner Majorana monomials.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
from pathlib import Path
import platform
import resource
import sys
import time

# Set before importing NumPy, including the Accelerate control on macOS.
THREAD_VARIABLES = (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMEXPR_NUM_THREADS",
)
for variable in THREAD_VARIABLES:
    os.environ[variable] = "1"

import numpy as np


def gamma_action(index: int, state: np.ndarray, parity: np.ndarray):
    """Return target and phase of gamma_index on computational basis states.

    Sites are numbered from the least significant bit. The odd member in
    zero-based indexing uses Y, with Y|0> = i|1> and Y|1> = -i|0>.
    """
    site = index // 2
    sign = 1 - 2 * parity[state & ((1 << site) - 1)]
    phase = sign.astype(np.complex128)
    if index % 2:
        phase *= 1j * (1 - 2 * ((state >> site) & 1))
    return state ^ (1 << site), phase


def build_action(n_majorana: int):
    n_site = n_majorana // 2
    full_dimension = 1 << n_site
    parity = np.array([x.bit_count() & 1 for x in range(full_dimension)])
    all_state = np.arange(full_dimension, dtype=np.int64)
    basis = all_state[parity == 0]
    dimension = basis.size
    block_index = np.full(full_dimension, -1, dtype=np.int64)
    block_index[basis] = np.arange(dimension)

    # Exact action checks for every Majorana square and anticommutator.
    for a in range(n_majorana):
        target, phase = gamma_action(a, all_state, parity)
        target2, phase2 = gamma_action(a, target, parity)
        assert np.array_equal(target2, all_state)
        assert np.array_equal(phase * phase2, np.ones(full_dimension))
        for b in range(a):
            t_ab, p_b = gamma_action(b, target, parity)
            t_b, p0_b = gamma_action(b, all_state, parity)
            t_ba, p_a = gamma_action(a, t_b, parity)
            assert np.array_equal(t_ab, t_ba)
            assert np.array_equal(phase * p_b, -p0_b * p_a)

    quartic = list(itertools.combinations(range(n_majorana), 4))
    permutation = np.empty((len(quartic), dimension), dtype=np.int32)
    phase = np.empty((len(quartic), dimension), dtype=np.complex128)
    source = np.arange(dimension)
    for row, indices in enumerate(quartic):
        target = basis.copy()
        amplitude = -np.ones(dimension, dtype=np.complex128)
        # The rightmost Majorana acts first in -gamma_a gamma_b gamma_c gamma_d.
        for index in reversed(indices):
            target, factor = gamma_action(index, target, parity)
            amplitude *= factor
        assert np.all(parity[target] == 0)
        permutation[row] = block_index[target]
        phase[row] = amplitude
        assert np.array_equal(permutation[row, permutation[row]], source)
        assert np.array_equal(amplitude[permutation[row]], amplitude.conj())
        assert np.array_equal(amplitude * amplitude[permutation[row]], np.ones(dimension))
        assert amplitude[permutation[row] == source].sum() == 0

    return permutation, phase, {
        "majorana_square": True,
        "all_majorana_anticommutator": True,
        "positive_parity_preserved": True,
        "all_quartic_hermitian_involution": True,
        "all_quartic_trace_zero": True,
    }


def describe(values):
    values = np.asarray(values, dtype=float)
    mean = float(values.mean())
    standard_deviation = float(values.std(ddof=1)) if values.size > 1 else 0.0
    return {
        "count": int(values.size),
        "mean": mean,
        "sample_standard_deviation": standard_deviation,
        "coefficient_of_variation": standard_deviation / abs(mean) if mean else None,
        "minimum": float(values.min()),
        "q10": float(np.quantile(values, 0.10)),
        "median": float(np.median(values)),
        "q90": float(np.quantile(values, 0.90)),
        "maximum": float(values.max()),
    }


def one_seed(n_majorana, seed, permutation, phase, central_count=4):
    count, dimension = permutation.shape
    generator = np.random.default_rng(seed)
    coupling = generator.standard_normal(count)
    hamiltonian = np.zeros((dimension, dimension), dtype=np.complex128)
    source = np.arange(dimension)
    for row in range(count):
        hamiltonian[permutation[row], source] += coupling[row] * phase[row]
    hamiltonian /= np.sqrt(count)

    radius_squared = float(coupling @ coupling / count)
    matrix_second_moment = float(np.vdot(hamiltonian, hamiltonian).real / dimension)
    hermitian_error = float(np.max(np.abs(hamiltonian - hamiltonian.conj().T)))
    trace_error = float(abs(np.trace(hamiltonian)))
    second_moment_error = abs(matrix_second_moment - radius_squared)
    assert hermitian_error < 1e-12
    assert trace_error < 1e-11
    assert second_moment_error < 1e-11

    eigenvalue, eigenvector = np.linalg.eigh(hamiltonian)
    central = np.sort(np.argsort(np.abs(eigenvalue))[:central_count])
    assert np.all(np.diff(central) == 1)
    vector = eigenvector[:, central]
    energy = eigenvalue[central]
    eigen_residual = float(np.max(np.abs(hamiltonian @ vector - vector * energy)))
    assert eigen_residual < 1e-11
    assert np.all(np.diff(eigenvalue) > 0)
    assert abs(float(eigenvalue @ eigenvalue / dimension) - radius_squared) < 1e-11

    transition = np.zeros((central_count, central_count))
    covariance = np.zeros_like(transition)
    max_diagonal_imaginary = 0.0
    max_projected_hermitian_error = 0.0
    # Q_A v at row x equals conjugate(phase_A[x]) * v[permutation_A[x]].
    # Batching bounds the action workspace independently of M.
    for first in range(0, count, 64):
        last = min(first + 64, count)
        acted = phase[first:last].conj()[:, :, None] * vector[permutation[first:last]]
        projected = np.einsum("di,adj->aij", vector.conj(), acted, optimize=True)
        max_projected_hermitian_error = max(
            max_projected_hermitian_error,
            float(np.max(np.abs(projected - projected.conj().transpose(0, 2, 1)))),
        )
        diagonal = np.diagonal(projected, axis1=1, axis2=2)
        max_diagonal_imaginary = max(max_diagonal_imaginary, float(np.max(np.abs(diagonal.imag))))
        transition += np.sum(np.abs(projected) ** 2, axis=0)
        covariance += diagonal.real.T @ diagonal.real
    transition /= count
    covariance /= count
    assert max_diagonal_imaginary < 1e-12
    assert max_projected_hermitian_error < 1e-12
    assert np.max(np.abs(np.diag(covariance) - np.diag(transition))) < 1e-12
    assert np.max(np.abs(transition - transition.T)) < 1e-12

    radial = np.outer(energy, energy) / (count * radius_squared)
    angular = covariance - radial
    assert np.linalg.eigvalsh(angular).min() > -1e-12

    level = [
        {
            "index_zero_based": int(central[i]),
            "energy": float(energy[i]),
            "D_K_ii": float(dimension * covariance[i, i]),
            "D_K_ii_angular": float(dimension * angular[i, i]),
            "D_K_ii_radial": float(dimension * radial[i, i]),
        }
        for i in range(central_count)
    ]
    pair = []
    for i in range(central_count - 1):
        j = i + 1
        diagonal_average = (covariance[i, i] + covariance[j, j]) / 2
        angular_average = (angular[i, i] + angular[j, j]) / 2
        gap_diffusion = diagonal_average - covariance[i, j]
        angular_gap_diffusion = angular_average - angular[i, j]
        pair.append({
            "left_index_zero_based": int(central[i]),
            "right_index_zero_based": int(central[j]),
            "midpoint": float((energy[i] + energy[j]) / 2),
            "gap": float(energy[j] - energy[i]),
            "D_T_ij": float(dimension * transition[i, j]),
            "D_K_diagonal_average": float(dimension * diagonal_average),
            "D_K_ij": float(dimension * covariance[i, j]),
            "diagonal_noise_correlation": float(covariance[i, j] / np.sqrt(covariance[i, i] * covariance[j, j])),
            "T_over_diagonal_average": float(transition[i, j] / diagonal_average),
            "T_over_angular_diagonal_average": float(transition[i, j] / angular_average),
            "D_gap_diffusion": float(dimension * gap_diffusion),
            "T_over_gap_diffusion": float(transition[i, j] / gap_diffusion),
            "T_over_angular_gap_diffusion": float(transition[i, j] / angular_gap_diffusion),
        })

    return {
        "seed": seed,
        "radius_squared": radius_squared,
        "check": {
            "hamiltonian_hermitian_max_error": hermitian_error,
            "hamiltonian_trace_absolute_error": trace_error,
            "second_moment_absolute_error": second_moment_error,
            "central_eigenvector_max_residual": eigen_residual,
            "projected_quartic_hermitian_max_error": max_projected_hermitian_error,
            "projected_diagonal_max_imaginary_part": max_diagonal_imaginary,
        },
        "level": level,
        "pair": pair,
    }


def aggregate(sample):
    result = {}
    for group, keys in (
        ("level", ("D_K_ii", "D_K_ii_angular", "D_K_ii_radial")),
        ("pair", (
            "D_T_ij", "D_K_diagonal_average", "D_K_ij",
            "diagonal_noise_correlation", "T_over_diagonal_average",
            "T_over_angular_diagonal_average", "D_gap_diffusion",
            "T_over_gap_diffusion", "T_over_angular_gap_diffusion",
        )),
    ):
        for key in keys:
            pooled = [record[key] for seed in sample for record in seed[group]]
            independent_seed_mean = [np.mean([record[key] for record in seed[group]]) for seed in sample]
            result[key] = {
                "pooled_descriptive": describe(pooled),
                "independent_seed_mean": describe(independent_seed_mean),
                "standard_error_of_seed_mean": float(np.std(independent_seed_mean, ddof=1) / np.sqrt(len(sample))),
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed-count", type=int, choices=(8, 12, 16), default=16)
    parser.add_argument("--seed-base", type=int, default=20261115)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    arguments = parser.parse_args()
    started = time.perf_counter()
    result = {
        "purpose": "Finite-N diagnostic of a common local covariance mobility; not a universality test.",
        "configuration": {
            "N": [10, 18],
            "seed_count_per_N": arguments.seed_count,
            "seed_base": arguments.seed_base,
            "seed_rule": "seed_base + 1000 * N + sample_index",
            "central_level_count": 4,
            "central_level_selection": "Four eigenvalues of smallest absolute value, then sorted by energy; three adjacent pairs.",
            "normalization": "H = -binom(N,4)^(-1/2) sum J_A gamma_A, positive parity.",
            "thread_cap": 1,
            "thread_environment": {variable: os.environ[variable] for variable in THREAD_VARIABLES},
        },
        "environment": {"python": sys.version, "numpy": np.__version__, "platform": platform.platform()},
        "model": [],
    }
    for n_majorana in (10, 18):
        permutation, phase, check = build_action(n_majorana)
        sample = []
        for index in range(arguments.seed_count):
            seed = arguments.seed_base + 1000 * n_majorana + index
            sample.append(one_seed(n_majorana, seed, permutation, phase))
        model = {
            "N": n_majorana,
            "D": permutation.shape[1],
            "M": permutation.shape[0],
            "representation_check": check,
            "sample": sample,
            "aggregate": aggregate(sample),
        }
        result["model"].append(model)
        print(json.dumps({
            "N": n_majorana,
            "seed_count": len(sample),
            "D_K_ii_mean": model["aggregate"]["D_K_ii"]["pooled_descriptive"]["mean"],
            "D_T_ij_mean": model["aggregate"]["D_T_ij"]["pooled_descriptive"]["mean"],
            "T_over_diagonal_average_mean": model["aggregate"]["T_over_diagonal_average"]["pooled_descriptive"]["mean"],
            "T_over_gap_diffusion_mean": model["aggregate"]["T_over_gap_diffusion"]["pooled_descriptive"]["mean"],
        }), flush=True)
    peak_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["resource"] = {
        "wall_seconds": time.perf_counter() - started,
        "peak_rss_MiB": peak_rss / (1024**2 if sys.platform == "darwin" else 1024),
    }
    assert result["resource"]["peak_rss_MiB"] < 1024
    arguments.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(arguments.output), **result["resource"]}), flush=True)


if __name__ == "__main__":
    main()
