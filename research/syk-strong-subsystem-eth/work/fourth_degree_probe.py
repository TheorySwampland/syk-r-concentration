"""Small Clifford-matrix diagnostic of the exact second-degree identity.

Run: uv run --with numpy python research/syk-strong-subsystem-eth/work/fourth_degree_probe.py
The numerical check is not an input to the proof.
"""

import json
from itertools import combinations
from pathlib import Path

import numpy as np


def majorana(length):
    identity = np.eye(2, dtype=complex)
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    z = np.diag([1, -1]).astype(complex)
    result = []
    for site in range(length // 2):
        for local in (x, y):
            matrix = np.ones((1, 1), dtype=complex)
            for position in range(length // 2):
                factor = z if position < site else local if position == site else identity
                matrix = np.kron(matrix, factor)
            result.append(matrix)
    return result


def probe(length, seed):
    gamma = majorana(length)
    dimension = gamma[0].shape[0]
    identity = np.eye(dimension)
    zero = np.zeros((dimension, dimension), dtype=complex)
    rng = np.random.default_rng(seed)
    support = list(combinations(range(length), 4))
    g = zero.copy()
    for indices, coefficient in zip(support, rng.standard_normal(len(support))):
        term = np.eye(dimension, dtype=complex)
        for index in indices:
            term = term @ gamma[index]
        g -= coefficient * term / np.sqrt(len(support))
    d = [(a @ g - g @ a) / 2 for a in gamma]
    h = [[(b @ a + a @ b) / 2 for b in gamma] for a in d]
    current = [g @ a - a @ g for a in d]
    j = sum((a @ a for a in current), zero.copy())

    def degree_even(matrix):
        return sum((matrix - a @ matrix @ a for a in gamma), zero.copy()) / 2

    energy, vector = np.linalg.eigh(g)
    max_error = 0.0
    max_first_error = 0.0
    for index, e in enumerate(energy):
        # Check the whole degenerate eigenspace, not a chosen diagonal entry.
        if index and abs(e - energy[index - 1]) < 1e-9:
            continue
        eigenspace = vector[:, np.abs(energy - e) < 1e-9]
        a = g - e * identity
        a2 = a @ a
        a4 = a2 @ a2
        first = degree_even(a4)
        second = degree_even(first)
        rhs = -60 * j + 64 * e * sum((b @ a @ b for b in d), zero.copy())
        for i in range(length):
            for k in range(length):
                di, dk, hik = d[i], d[k], h[i][k]
                rhs += 8 * (di @ di @ dk @ dk - di @ dk @ di @ dk + di @ dk @ dk @ di)
                rhs += 8 * (
                    hik @ di @ a @ dk - di @ hik @ a @ dk
                    + hik @ a @ di @ dk - di @ a @ hik @ dk
                    + di @ dk @ a @ hik + di @ a @ dk @ hik
                )
                rhs -= 4 * hik @ a2 @ hik
        error = np.linalg.norm(eigenspace.conj().T @ (second - rhs) @ eigenspace, 2)
        first_error = np.linalg.norm(eigenspace.conj().T @ (first + 2 * j) @ eigenspace, 2)
        max_error = max(max_error, float(error))
        max_first_error = max(max_first_error, float(first_error))
    return {
        "majorana_count": length,
        "seed": seed,
        "max_first_identity_error": max_first_error,
        "max_second_identity_error": max_error,
    }


if __name__ == "__main__":
    result = {"purpose": "Exact finite-dimensional sign diagnostic, not asymptotic evidence",
              "sample": [probe(6, 20261115), probe(10, 20261116)]}
    destination = Path(__file__).with_name("fourth-degree-probe.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
