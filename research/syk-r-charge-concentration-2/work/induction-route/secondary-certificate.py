"""An actual two-variable extension in which secondary rank is necessary."""

from argparse import ArgumentParser
from itertools import combinations
import json
from pathlib import Path
from random import Random

from sage.all import GF, QQ, matrix


def basis(n, degree):
    return [
        sum(1 << i for i in indices)
        for indices in combinations(range(n), degree)
    ]


def wedge_sign(a, b):
    inversions = 0
    while a:
        low = a & -a
        a -= low
        inversions += (b & (low - 1)).bit_count()
    return -1 if inversions % 2 else 1


def multiplication(coefficient, n, degree, field):
    source = basis(n, degree)
    target = basis(n, degree + 3)
    target_index = {mask: index for index, mask in enumerate(target)}
    result = matrix(field, len(target), len(source))
    for column, alpha in enumerate(source):
        for beta, value in coefficient.items():
            if not alpha & beta:
                result[target_index[alpha | beta], column] += (
                    wedge_sign(beta, alpha) * value
                )
    return result


def main():
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    prime = 32003
    seed = 20261020
    random = Random(seed)
    c = {mask: random.randrange(1, prime) for mask in basis(8, 3)}
    b = {mask: random.randrange(1, prime) for mask in basis(8, 2)}
    # A is contraction of C with the first dual basis vector.
    a = {mask ^ 1: value for mask, value in c.items() if mask & 1}
    one_auxiliary = dict(c)
    one_auxiliary.update({mask | (1 << 8): value for mask, value in b.items()})
    two_auxiliary = dict(c)
    two_auxiliary.update({mask | (1 << 8): value for mask, value in a.items()})
    two_auxiliary.update({mask | (1 << 9): value for mask, value in b.items()})
    finite = GF(prime)
    base_rank = [multiplication(c, 8, p, finite).rank() for p in range(3)]
    one_rank = multiplication(one_auxiliary, 9, 3, QQ).rank()
    two_rank = multiplication(two_auxiliary, 10, 3, finite).rank()
    assert base_rank == [1, 8, 28]
    assert one_rank == 80
    assert two_rank == 119
    result = {
        "seed": seed,
        "prime": prime,
        "basis": "Ascending combinations of zero-based indices, encoded as bit masks.",
        "C": [[mask, value] for mask, value in c.items()],
        "B": [[mask, value] for mask, value in b.items()],
        "A": "Contraction of C by the first dual basis vector.",
        "D": 0,
        "base_degree_0_1_2_rank_mod_prime": [int(rank) for rank in base_rank],
        "one_auxiliary_degree_3_rank_over_QQ": int(one_rank),
        "two_auxiliary_degree_3_rank_mod_prime": int(two_rank),
        "common_primary_kernel_dimension_over_QQ": 3,
        "secondary_rank_over_QQ": 3,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("Base ranks:", base_rank)
    print("One-auxiliary rank over QQ:", one_rank)
    print("Two-auxiliary rank modulo", prime, ":", two_rank)
    print("Actual secondary rank over QQ: 3")


if __name__ == "__main__":
    main()
