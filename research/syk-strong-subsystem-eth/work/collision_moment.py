"""Leading size-weighted rooted moments for the first CAR collision term.

Physical time is t for K=sqrt(N) H. Coefficients are printed in u=4t.
The root is flavor 0. Every fresh interaction attaches to one active vertex
and creates three new vertices. The trace-closing words are Wick paired.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from rooted_moment import pair_words


def weighted_word(word):
    size = [0] * (len(word) + 1)
    root = [0] * (len(word) + 1)
    count = 0

    def visit(position, active, edge, opened, next_index, sign, history):
        nonlocal count
        if position == len(word):
            assert active == frozenset({0})
            count += sign
            for j, support in enumerate(history):
                size[j] += sign * len(support)
                root[j] += sign * int(0 in support)
            return
        label = word[position]
        if label not in edge:
            fresh = frozenset(range(next_index, next_index + 3))
            for parent in sorted(active):
                quartet = fresh | {parent}
                updated = active ^ quartet
                visit(
                    position + 1,
                    updated,
                    {**edge, label: quartet},
                    (*opened, label),
                    next_index + 3,
                    sign,
                    (*history, updated),
                )
        else:
            quartet = edge[label]
            if len(active & quartet) % 2 == 0:
                return
            start = opened.index(label)
            parity = sum(len(quartet & edge[x]) for x in opened[start + 1 :]) % 2
            updated = active ^ quartet
            visit(
                position + 1,
                updated,
                edge,
                tuple(x for x in opened if x != label),
                next_index,
                sign * (-1) ** parity,
                (*history, updated),
            )

    initial = frozenset({0})
    visit(0, initial, {}, (), 1, 1, (initial,))
    return count, size, root


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-pair", type=int, default=5)
    args = parser.parse_args()
    output = []
    for r in range(1, args.max_pair + 1):
        sizes = [0] * (2 * r + 1)
        roots = [0] * (2 * r + 1)
        total = 0
        for word in pair_words(r):
            count, size, root = weighted_word(word)
            total += count
            sizes = [a + b for a, b in zip(sizes, size)]
            roots = [a + b for a, b in zip(roots, root)]
        size_sum = sum((-1) ** a * math.comb(2 * r, a) * sizes[a] for a in range(2 * r + 1))
        root_sum = sum((-1) ** a * math.comb(2 * r, a) * roots[a] for a in range(2 * r + 1))
        size_coefficient = Fraction((-1) ** r * size_sum, math.factorial(2 * r))
        root_coefficient = Fraction((-1) ** r * root_sum, math.factorial(2 * r))
        output.append(
            {
                "power_of_u": 2 * r,
                "rooted_count": total,
                "size_weighted_count": sizes,
                "root_weighted_count": roots,
                "size_coefficient": str(size_coefficient),
                "root_mass_coefficient": str(root_coefficient),
                "off_flavor_coefficient": str(size_coefficient - root_coefficient),
            }
        )
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
