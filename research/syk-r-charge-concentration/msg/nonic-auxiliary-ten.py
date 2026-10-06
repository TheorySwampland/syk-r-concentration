"""Exact small-matrix certificate for the ten-variable nonic auxiliary model.

Run with uv run --with python-flint python <this-file>.
No old seed matrix or full nonic multiplication matrix is constructed.
"""

import argparse
import hashlib
import itertools
import json

from flint import nmod_mat


def subsets(degree):
    if not 0 <= degree <= 10:
        return []
    return [sum(1 << i for i in indices) for indices in itertools.combinations(range(10), degree)]


def wedge_sign(left, right):
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if parity else 1


def coefficient_tuple(seed):
    forms = {}
    for degree in (3, 5, 7):
        form = {}
        for mask in subsets(degree):
            digest = hashlib.sha256(f"nonic-auxiliary-ten:{seed}:{degree}:{mask}".encode()).digest()
            value = int.from_bytes(digest[:4], "big") % 7 - 3
            if value:
                form[mask] = value
        forms[degree] = form
    forms[9] = {(1 << 9) - 1: 1}
    return forms


def basis(length, total_degree):
    return [(power, mask) for power in range(length) for mask in subsets(total_degree - 2 * power)]


def matrix(length, offset, forms, prime):
    domain = basis(length, offset)
    codomain = basis(length, offset + 9)
    row = {entry: index for index, entry in enumerate(codomain)}
    entries = [0] * (len(domain) * len(codomain))
    for column, (power, mask) in enumerate(domain):
        for extra_power in range(4):
            new_power = power + extra_power
            if new_power >= length:
                continue
            degree = 9 - 2 * extra_power
            for coefficient_mask, value in forms[degree].items():
                if coefficient_mask & mask:
                    continue
                key = (new_power, coefficient_mask | mask)
                target = row[key]
                entries[target * len(domain) + column] += wedge_sign(coefficient_mask, mask) * value
    entries = [value % prime for value in entries]
    return nmod_mat(len(codomain), len(domain), entries, prime), domain, codomain


def verify(seed, prime):
    forms = coefficient_tuple(seed)
    checks = []
    success = True
    for length in range(1, 5):
        for offset in range(length):
            current, domain, codomain = matrix(length, offset, forms, prime)
            rank = int(current.rank())
            check = {
                "length": length,
                "offset": offset,
                "rows": len(codomain),
                "columns": len(domain),
                "rank": rank,
                "injective": rank == len(domain),
            }
            if rank == len(domain):
                reduced, reduced_rank = current.transpose().rref()
                assert reduced_rank == rank
                pivot_rows = [next(column for column in range(len(codomain)) if reduced[row, column]) for row in range(rank)]
                minor = nmod_mat(rank, rank, [int(current[row, column]) for row in pivot_rows for column in range(rank)], prime)
                determinant = int(minor.det())
                assert determinant
                check["minor_rows"] = pivot_rows
                check["minor_determinant"] = determinant
            checks.append(check)
            success = success and rank == len(domain)
    return {
        "prime": prime,
        "seed": seed,
        "auxiliary_dimension": 10,
        "coefficient_rule": "SHA256 nonic-auxiliary-ten:seed:degree:mask, first four bytes big endian, modulo 7 minus 3; tau=e0...e8",
        "forms": {str(degree): [[mask, value] for mask, value in sorted(form.items())] for degree, form in sorted(forms.items())},
        "checks": checks,
        "all_injective": success,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--prime", type=int, default=65521)
    args = parser.parse_args()
    print(json.dumps(verify(args.seed, args.prime), indent=2))


if __name__ == "__main__":
    main()
