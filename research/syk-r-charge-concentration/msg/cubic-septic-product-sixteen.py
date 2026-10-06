"""One bounded exact modular product-pairing test on sixteen variables.

Run with uv run --with python-flint python <this-file>.
Only the 560-dimensional alternating cubic pairing is constructed.
"""

import hashlib
import itertools
import json

from flint import nmod_mat


PRIME = 65521
DIMENSION = 16
FULL = (1 << DIMENSION) - 1


def masks(degree):
    return [sum(1 << i for i in indices) for indices in itertools.combinations(range(DIMENSION), degree)]


def sign(left, right):
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if parity else 1


def form(degree):
    result = {}
    for mask in masks(degree):
        digest = hashlib.sha256(f"cubic-septic-product-sixteen:1:{degree}:{mask}".encode()).digest()
        value = int.from_bytes(digest[:4], "big") % 7 - 3
        if value:
            result[mask] = value
    return result


def wedge(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if a & b:
                continue
            key = a | b
            result[key] = result.get(key, 0) + sign(a, b) * ca * cb
    return {mask: value for mask, value in result.items() if value}


def main():
    psi, sigma = form(3), form(7)
    product = wedge(psi, sigma)
    basis = masks(3)
    size = len(basis)
    entries = [0] * (size * size)
    for i, a in enumerate(basis):
        for j in range(i + 1, size):
            b = basis[j]
            if a & b:
                continue
            complement = FULL ^ (a | b)
            value = product.get(complement, 0) * sign(complement, a) * sign(complement | a, b) % PRIME
            entries[i * size + j] = value
            entries[j * size + i] = -value % PRIME
    matrix = nmod_mat(size, size, entries, PRIME)
    cubic_vector = nmod_mat(size, 1, [psi.get(mask, 0) % PRIME for mask in basis], PRIME)
    assert matrix * cubic_vector == nmod_mat(size, 1, [0] * size, PRIME)
    rank = int(matrix.rank())
    reduced, reduced_rank = matrix.rref()
    assert reduced_rank == rank
    principal_indices = [next(column for column in range(size) if reduced[row, column]) for row in range(rank)]
    minor = nmod_mat(rank, rank, [int(matrix[i, j]) for i in principal_indices for j in principal_indices], PRIME)
    determinant = int(minor.det())
    assert determinant
    print(json.dumps({
        "dimension": DIMENSION,
        "prime": PRIME,
        "seed": 1,
        "coefficient_rule": "SHA256 cubic-septic-product-sixteen:1:degree:mask, first four bytes big endian modulo 7 minus 3",
        "psi": [[mask, value] for mask, value in sorted(psi.items())],
        "sigma": [[mask, value] for mask, value in sorted(sigma.items())],
        "product_support": len(product),
        "matrix_dimension": size,
        "rank": rank,
        "corank": size - rank,
        "cubic_kernel_checked": True,
        "principal_minor_indices": principal_indices,
        "principal_minor_determinant": determinant,
    }, indent=2))


if __name__ == "__main__":
    main()
