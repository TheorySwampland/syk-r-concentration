"""Exact stabilizer screen for the nonproduct self-dual [26,13,6] code.

Run with: uv run research/syk-sine2-universality/work/nonproduct-critical-probe.py

This computes no eigenvalues and makes no claim that a simple-zero quartic
annihilator exists. It tests the real tangent rank and the weight-eight
generation obstruction for one actual quartic-flat stabilizer state.
"""
from collections import Counter, defaultdict
from itertools import combinations
import json


def binary_rank(words):
    basis = {}
    for word in words:
        while word:
            pivot = word.bit_length() - 1
            if pivot in basis:
                word ^= basis[pivot]
            else:
                basis[pivot] = word
                break
    return len(basis)


def main():
    n = 26
    half = 13
    row = int("0010111110111", 2)
    mask = (1 << half) - 1
    generators = [
        (1 << i)
        | ((((row << i) | (row >> (half - i))) & mask) << half)
        for i in range(half)
    ]
    assert binary_rank(generators) == half
    assert all(
        (a & b).bit_count() % 2 == 0
        for a in generators
        for b in generators
    )
    words = [0]
    for generator in generators:
        words += [word ^ generator for word in words]
    weight_enumerator = Counter(word.bit_count() for word in words)
    assert weight_enumerator[4] == 0
    assert min(weight for weight in weight_enumerator if weight) == 6

    groups = defaultdict(list)
    for support in combinations(range(n), 4):
        word = sum(1 << i for i in support)
        syndrome = sum(
            ((word & generator).bit_count() % 2) << i
            for i, generator in enumerate(generators)
        )
        groups[syndrome].append(word)

    distribution = Counter()
    real_rank = 0
    for group in groups.values():
        rank = 2 if any(
            (group[0] & word).bit_count() % 2 for word in group
        ) else 1
        distribution[len(group), rank] += 1
        real_rank += rank

    result = {
        "N": n,
        "generator_hex": [hex(g) for g in generators],
        "weight_enumerator": dict(sorted(weight_enumerator.items())),
        "weight_eight_span_dimension": binary_rank(
            word for word in words if word.bit_count() == 8
        ),
        "doubly_even_dimension": binary_rank(
            word for word in words if word.bit_count() % 4 == 0
        ),
        "syndrome_distribution": [
            {"size": size, "real_rank": rank, "number": count}
            for (size, rank), count in sorted(distribution.items())
        ],
        "quartic_tangent_real_rank": real_rank,
        "quartic_annihilator_dimension": 14950 - real_rank,
        "conditional_hessian_rank_lower_bound": max(0, 2 * real_rank - 8190),
    }
    assert real_rank == 6643
    assert result["weight_eight_span_dimension"] == 12
    assert result["doubly_even_dimension"] == 12
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
