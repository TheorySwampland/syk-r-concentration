"""Exact finite-size obstruction to using quadratic-charge absence alone.

Run with: uv run research/syk-strong-subsystem-eth/work/commutator-example.py
No third-party dependency is needed.
"""

import itertools
import json
import random


def clifford_product(left, right):
    sign = (-1) ** sum(a > b for a in left for b in right)
    return tuple(sorted(set(left) ^ set(right))), sign


def vacuum_action(indices):
    """Return the bit mask and exact phase of gamma_indices |vacuum>."""
    basis = 0
    phase = 1
    for index in reversed(indices):
        mode = index // 2
        occupied = (basis >> mode) & 1
        phase *= (-1) ** (basis & ((1 << mode) - 1)).bit_count()
        if index % 2:
            phase *= 1j * (-1) ** occupied
        basis ^= 1 << mode
    return basis, phase


def modular_rank(matrix, prime):
    matrix = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (row for row in range(rank, len(matrix)) if matrix[row][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [(entry * inverse) % prime for entry in matrix[rank]]
        for row in range(rank + 1, len(matrix)):
            coefficient = matrix[row][column]
            if coefficient:
                matrix[row] = [
                    (entry - coefficient * pivot_entry) % prime
                    for entry, pivot_entry in zip(matrix[row], matrix[rank])
                ]
        rank += 1
    return rank


def main():
    majorana_count = 10
    quartic = list(itertools.combinations(range(majorana_count), 4))
    bilinear = list(itertools.combinations(range(majorana_count), 2))
    quartic_index = {indices: index for index, indices in enumerate(quartic)}
    generator = random.Random(237)
    coefficient = [generator.randrange(-3, 4) for _ in quartic]
    group = {}
    for index, indices in enumerate(quartic):
        basis, phase = vacuum_action(indices)
        component = "real" if phase.real else "imaginary"
        sign = int(phase.real if phase.real else phase.imag)
        group.setdefault((basis, component), []).append((index, sign))

    # Each quartic maps the vacuum to one basis vector with phase +/-1 or +/-i.
    # The following integer adjustment cancels every resulting component.
    for entries in group.values():
        first_index, first_sign = entries[0]
        coefficient[first_index] = -first_sign * sum(
            sign * coefficient[index] for index, sign in entries[1:]
        )
    vacuum_annihilated = all(
        sum(sign * coefficient[index] for index, sign in entries) == 0
        for entries in group.values()
    )

    # Apart from a common phase, each column is [i gamma_a gamma_b, H]
    # in the quartic Clifford basis. All entries are exact integers.
    commutator = [[0] * len(bilinear) for _ in quartic]
    for column, pair in enumerate(bilinear):
        for index, indices in enumerate(quartic):
            if len(set(pair) & set(indices)) == 1:
                output, sign = clifford_product(pair, indices)
                commutator[quartic_index[output]][column] += (
                    2 * sign * coefficient[index]
                )
    prime = 1000003
    rank = modular_rank(commutator, prime)
    assert vacuum_annihilated
    assert rank == len(bilinear)
    print(json.dumps({
        "majorana_count": majorana_count,
        "quartic_dimension": len(quartic),
        "vacuum_constraint_count": len(group),
        "coefficient_squared_norm": sum(value * value for value in coefficient),
        "vacuum_annihilated_exactly": vacuum_annihilated,
        "rank_mod_prime": rank,
        "prime": prime,
        "bilinear_dimension": len(bilinear),
    }, indent=2))


if __name__ == "__main__":
    main()
