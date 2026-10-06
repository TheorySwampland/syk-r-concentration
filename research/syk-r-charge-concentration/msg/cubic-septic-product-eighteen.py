"""One bounded exact modular product test on eighteen variables.

The principal minor omits an invertible coordinate projection of the actual
incoming cubic-times-linear kernel. Run with uv run --with python-flint python.
"""

import hashlib
import itertools
import json
import sys
import time

from flint import nmod_mat


PRIME = 65521
DIMENSION = 18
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
        digest = hashlib.sha256(f"cubic-septic-product-eighteen:1:{degree}:{mask}".encode()).digest()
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
    started = time.monotonic()
    psi, sigma = form(3), form(7)
    product = wedge(psi, sigma)
    basis = masks(4)
    index = {mask: i for i, mask in enumerate(basis)}
    incoming_entries = [0] * (len(basis) * DIMENSION)
    for column in range(DIMENSION):
        bit = 1 << column
        for mask, value in psi.items():
            if not mask & bit:
                incoming_entries[index[mask | bit] * DIMENSION + column] = sign(mask, bit) * value % PRIME
    incoming = nmod_mat(len(basis), DIMENSION, incoming_entries, PRIME)
    reduced, incoming_rank = incoming.transpose().rref()
    assert incoming_rank == DIMENSION
    omitted = [next(column for column in range(len(basis)) if reduced[row, column]) for row in range(DIMENSION)]
    incoming_minor = nmod_mat(DIMENSION, DIMENSION, [int(incoming[i, j]) for i in omitted for j in range(DIMENSION)], PRIME)
    incoming_determinant = int(incoming_minor.det())
    assert incoming_determinant
    omitted_set = set(omitted)
    kept = [i for i in range(len(basis)) if i not in omitted_set]
    size = len(kept)
    entries = [0] * (size * size)
    for i, old_i in enumerate(kept):
        a = basis[old_i]
        for j in range(i + 1, size):
            b = basis[kept[j]]
            if a & b:
                continue
            complement = FULL ^ (a | b)
            value = product.get(complement, 0) * sign(complement, a) * sign(complement | a, b) % PRIME
            entries[i * size + j] = value
            entries[j * size + i] = value
    minor = nmod_mat(size, size, entries, PRIME)
    del entries
    print(f"Constructed actual {size}-dimensional principal minor in {time.monotonic() - started:.3f}s", file=sys.stderr, flush=True)
    determinant = int(minor.det())
    print(f"Determinant {determinant} modulo {PRIME}; total {time.monotonic() - started:.3f}s", file=sys.stderr, flush=True)
    print(json.dumps({
        "dimension": DIMENSION,
        "prime": PRIME,
        "seed": 1,
        "coefficient_rule": "SHA256 cubic-septic-product-eighteen:1:degree:mask, first four bytes big endian modulo 7 minus 3",
        "psi": [[mask, value] for mask, value in sorted(psi.items())],
        "sigma": [[mask, value] for mask, value in sorted(sigma.items())],
        "product_support": len(product),
        "full_pairing_dimension": len(basis),
        "incoming_rank": int(incoming_rank),
        "omitted_incoming_pivot_indices": omitted,
        "omitted_incoming_pivot_masks": [basis[i] for i in omitted],
        "incoming_pivot_determinant": incoming_determinant,
        "principal_minor_dimension": size,
        "principal_minor_determinant": determinant,
        "certified_rank": size if determinant else None,
    }, separators=(",", ":")))


if __name__ == "__main__":
    main()
