"""Exact finite word count for two disjoint degree contractions of (G-E)^6.

Run with uv run --no-project python research/syk-strong-subsystem-eth/work/sixth_second_degree_words.py.
This enumerates algebraic words; it does not approximate any large-L limit.
"""

import itertools
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def compress(word):
    """Move every interior A right using A z_r = z_r A + z_(r+1)."""
    if word and (word[0] is None or word[-1] is None):
        return {}
    if None not in word:
        return {word: 1}
    index = max(i for i, value in enumerate(word) if value is None)
    current = word[index + 1]
    swapped = word[:index] + (current, None) + word[index + 2:]
    differentiated = word[:index] + ((current[0], current[1] + 1),) + word[index + 2:]
    result = Counter()
    for branch in (swapped, differentiated):
        for new_word, coefficient in compress(branch).items():
            result[new_word] += coefficient
    return dict(result)


def relabel(word):
    swapped = tuple((1 - label, derivative) for label, derivative in word)
    return min(word, swapped)


def display(word):
    return " ".join("dxy"[derivative] + str(label) for label, derivative in word)


def count():
    compressed = Counter()
    for first in itertools.combinations(range(6), 2):
        remaining = [i for i in range(6) if i not in first]
        for second in itertools.combinations(remaining, 2):
            sign = (-1) ** sum(second[0] < i < second[1] for i in first)
            word = tuple((0, 0) if i in first else (1, 0) if i in second else None
                         for i in range(6))
            for new_word, coefficient in compress(word).items():
                compressed[relabel(new_word)] += 4 * sign * coefficient
    compressed = {word: coefficient for word, coefficient in compressed.items() if coefficient}
    grouped = Counter()
    for word, coefficient in compressed.items():
        crossings = sum(word[i][0] > word[j][0] for i in range(4) for j in range(i + 1, 4))
        pairs = tuple("".join("dxy"[derivative] for label, derivative in word if label == value)
                      for value in (0, 1))
        grouped[pairs] += coefficient * (-1) ** crossings
    expected = {("dd", "dy"): 120, ("dd", "xx"): 120,
                ("dx", "dx"): 160, ("dx", "xd"): 80,
                ("dy", "dd"): 80, ("dd", "yd"): 40}
    assert dict(grouped) == expected
    return {
        "purpose": "Exact disjoint-contraction word count; grouping uses anticommutators with separately bounded remainders",
        "ordered_disjoint_pair_count": 15 * 6,
        "compressed_word_count": len(compressed),
        "compressed_word": [{"word": display(word), "coefficient": coefficient}
                            for word, coefficient in sorted(compressed.items())],
        "grouped_word": [{"first_pair": pair[0], "second_pair": pair[1], "coefficient": coefficient}
                         for pair, coefficient in sorted(grouped.items())],
    }


if __name__ == "__main__":
    result = count()
    destination = Path(__file__).with_name("sixth-second-degree-words.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
