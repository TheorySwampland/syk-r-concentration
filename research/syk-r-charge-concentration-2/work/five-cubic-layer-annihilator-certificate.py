"""Exact local certificate for the five-cubic annihilator pairing.

Dependencies: numpy, sympy.  From the repository root, run:
    uv run --with numpy --with sympy python \
        research/syk-r-charge-concentration-2/work/five-cubic-layer-annihilator-certificate.py

No full 35-variable exterior matrix is constructed.  The largest matrix is
729 by 729.  The integer basis uses SymPy's deterministic rational nullspace,
clearing each column's denominators.  A nonzero determinant modulo 101 proves
that the same integer determinant is nonzero in characteristic zero.
"""

import itertools
import json
from pathlib import Path

import numpy as np
import sympy as sp


PHI_TERMS = [
    ((0, 1, 2), 1),
    ((0, 3, 4), 1),
    ((0, 5, 6), 1),
    ((1, 3, 5), 1),
    ((1, 4, 6), -1),
    ((2, 3, 6), -1),
    ((2, 4, 5), -1),
]


def wedge_sign(left, right):
    if set(left) & set(right):
        return 0
    return (-1) ** sum(i > j for i in left for j in right)


def construct():
    triples = list(itertools.combinations(range(7), 3))
    sixes = list(itertools.combinations(range(7), 6))
    phi = np.array(
        [dict(PHI_TERMS).get(triple, 0) for triple in triples], dtype=np.int64
    )
    differential = np.zeros((7, 35), dtype=np.int64)
    for term, coefficient in PHI_TERMS:
        for column, triple in enumerate(triples):
            sign = wedge_sign(term, triple)
            if sign:
                row = sixes.index(tuple(sorted(term + triple)))
                differential[row, column] += coefficient * sign
    constraints = sp.Matrix(np.vstack([differential, phi]))
    nullspace = constraints.nullspace()
    basis = np.array(
        sp.Matrix.hstack(
            *[vector * sp.ilcm(*(entry.q for entry in vector)) for vector in nullspace]
        ),
        dtype=np.int64,
    )
    assert basis.shape == (35, 27)
    assert np.all(differential @ basis == 0)
    assert np.all(phi @ basis == 0)
    pairing = []
    for index in range(7):
        ambient = np.zeros((35, 35), dtype=np.int64)
        for row, left in enumerate(triples):
            for column, right in enumerate(triples):
                sign = wedge_sign(left, right)
                if sign:
                    ambient[row, column] = sign * wedge_sign(
                        tuple(sorted(left + right)), (index,)
                    )
        assert np.all(ambient.T == -ambient)
        assert np.all(phi @ ambient @ basis == 0)
        pairing.append(basis.T @ ambient @ basis)
    tensor_square = sum(np.kron(matrix, matrix) for matrix in pairing)
    assert tensor_square.shape == (729, 729)
    assert np.all(tensor_square == tensor_square.T)
    return triples, basis, tensor_square


def rank_and_determinant_mod(matrix, prime):
    matrix = matrix.copy() % prime
    rows, columns = matrix.shape
    rank = 0
    determinant = 1
    for column in range(columns):
        nonzero = np.flatnonzero(matrix[rank:, column])
        if not len(nonzero):
            continue
        pivot = rank + nonzero[0]
        if pivot != rank:
            matrix[[pivot, rank]] = matrix[[rank, pivot]]
            determinant = -determinant
        value = int(matrix[rank, column])
        determinant = determinant * value % prime
        matrix[rank, column:] = matrix[rank, column:] * pow(value, -1, prime) % prime
        matrix[rank + 1 :, column:] = (
            matrix[rank + 1 :, column:]
            - matrix[rank + 1 :, column, None] * matrix[rank, column:]
        ) % prime
        rank += 1
        if rank == rows:
            break
    return rank, determinant % prime if rank == rows == columns else 0


def certificate(triples, basis, rank, determinant):
    return {
        "description": "Invertible member of the tensor square of the local skew pairing pencil.",
        "local_dimension": 7,
        "index_base": 0,
        "phi_terms": PHI_TERMS,
        "degree_3_basis_order": triples,
        "H_definition": "ker(phi wedge - : Lambda^3 -> Lambda^6) intersect phi-perp",
        "H_basis_construction": "SymPy rational nullspace of [L_phi; phi^T], with column denominators cleared.",
        "H_basis_columns": basis.T.tolist(),
        "pairing_definition": "B_i(x,y) = coefficient of e_0 wedge ... wedge e_6 in x wedge y wedge e_i.",
        "tensor_square_definition": "T = sum_{i=0}^6 B_i tensor B_i",
        "tensor_square_dimension": 729,
        "prime": 101,
        "rank_mod_prime": int(rank),
        "determinant_mod_prime": int(determinant),
        "characteristic_zero_conclusion": "T is invertible because its integer determinant is nonzero modulo 101.",
        "four_factor_conclusion": "T tensor T is a nondegenerate pairing on H tensor H tensor H tensor H.",
    }


def main():
    triples, basis, tensor_square = construct()
    rank, determinant = rank_and_determinant_mod(tensor_square, 101)
    assert (rank, determinant) == (729, 12)
    result = certificate(triples, basis, rank, determinant)
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "tensor_square_dimension", "prime", "rank_mod_prime", "determinant_mod_prime"
    )}, indent=2))
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
