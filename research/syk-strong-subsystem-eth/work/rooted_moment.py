"""Enumerate leading rooted Wick paths for fixed-q=4 SYK dynamics.

Each first-seen quartet attaches at one currently active index and introduces
three fresh indices. The output is the coefficient of 16**r in the limiting
2r-th moment of ad_(sqrt(N) H) for an initial degree-s Clifford monomial.
This is a finite combinatorial calculation, not a finite-N simulation.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter


def pair_words(pair_count: int):
    word = [-1] * (2 * pair_count)

    def generate(label: int):
        try:
            first = word.index(-1)
        except ValueError:
            yield tuple(word)
            return
        word[first] = label
        for second in range(first + 1, len(word)):
            if word[second] == -1:
                word[second] = label
                yield from generate(label + 1)
                word[second] = -1
        word[first] = -1

    yield from generate(0)


def word_weight(word: tuple[int, ...], initial_size: int) -> Counter:
    result = Counter()

    def visit(position, active, edge, opened, next_index, sign):
        if position == len(word):
            assert active == frozenset(range(initial_size))
            result[sign] += 1
            return
        label = word[position]
        if label not in edge:
            fresh = frozenset(range(next_index, next_index + 3))
            for parent in sorted(active):
                quartet = fresh | {parent}
                visit(
                    position + 1,
                    active ^ quartet,
                    {**edge, label: quartet},
                    (*opened, label),
                    next_index + 3,
                    sign,
                )
        else:
            quartet = edge[label]
            if len(active & quartet) % 2 == 0:
                return
            start = opened.index(label)
            crossing_parity = sum(
                len(quartet & edge[other]) for other in opened[start + 1 :]
            ) % 2
            visit(
                position + 1,
                active ^ quartet,
                edge,
                tuple(other for other in opened if other != label),
                next_index,
                sign * (-1) ** crossing_parity,
            )

    visit(0, frozenset(range(initial_size)), {}, (), initial_size, 1)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-pair", type=int, default=4)
    parser.add_argument("--size", type=int, nargs="+", default=[1, 2])
    args = parser.parse_args()
    output = []
    for size in args.size:
        for pair_count in range(1, args.max_pair + 1):
            total = Counter()
            pieces = []
            for word in pair_words(pair_count):
                counts = word_weight(word, size)
                total.update(counts)
                pieces.append(
                    {
                        "word": "".join(map(str, word)),
                        "positive": counts[1],
                        "negative": counts[-1],
                    }
                )
            output.append(
                {
                    "initial_size": size,
                    "moment_order": 2 * pair_count,
                    "coefficient": total[1] - total[-1],
                    "positive": total[1],
                    "negative": total[-1],
                    "pieces": pieces,
                }
            )
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
