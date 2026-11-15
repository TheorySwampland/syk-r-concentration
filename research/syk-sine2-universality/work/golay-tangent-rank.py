"""Compute the real quartic-error rank at the N=26 Golay stabilizer state.

Run with:
    uv run research/syk-sine2-universality/work/golay-tangent-rank.py
"""

from collections import Counter
from itertools import combinations


def main() -> None:
    polynomial = sum(1 << exponent for exponent in (11, 9, 7, 6, 5, 1, 0))
    generators = []
    for shift in range(12):
        word = polynomial << shift
        generators.append(word | ((word.bit_count() & 1) << 23))
    generators.append((1 << 24) | (1 << 25))
    assert all(
        (left & right).bit_count() % 2 == 0
        for left in generators
        for right in generators
    )
    code = [0]
    for generator in generators:
        code += [word ^ generator for word in code]
    assert len(set(code)) == 8192
    weight_enumerator = Counter(word.bit_count() for word in code)
    assert weight_enumerator[4] == 0

    groups: dict[int, list[int]] = {}
    for support in combinations(range(26), 4):
        word = sum(1 << index for index in support)
        syndrome = sum(
            ((word & generator).bit_count() & 1) << index
            for index, generator in enumerate(generators)
        )
        groups.setdefault(syndrome, []).append(word)

    rank_group: Counter[int] = Counter()
    joint_count: Counter[tuple[int, int]] = Counter()
    for group in groups.values():
        has_imaginary_direction = any(
            (group[0] & word).bit_count() % 2 for word in group
        )
        real_rank = 2 if has_imaginary_direction else 1
        rank_group[real_rank] += 1
        joint_count[len(group), real_rank] += 1

    total_rank = sum(rank * count for rank, count in rank_group.items())
    print("Weight enumerator:", dict(sorted(weight_enumerator.items())))
    print("(Syndrome size, real rank):", dict(sorted(joint_count.items())))
    print("Real tangent rank:", total_rank)
    print("Real annihilator dimension:", 14950 - total_rank)
    print("Conditional simple-zero Hessian rank lower bound:", 2 * total_rank - 8190)


if __name__ == "__main__":
    main()
