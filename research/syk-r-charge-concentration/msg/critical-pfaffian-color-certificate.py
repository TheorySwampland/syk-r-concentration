"""Replay an exact color-exhaustion Pfaffian certificate, without rank arithmetic."""

from itertools import combinations
from pathlib import Path
import json
import sys


def wedge_sign(*masks):
    parity = 0
    used = 0
    for mask in masks:
        assert used & mask == 0
        for bit in range(mask.bit_length()):
            if mask & (1 << bit):
                parity ^= (used >> (bit + 1)).bit_count() & 1
        used |= mask
    return (-1) ** parity


def replay(record):
    q = record["q"]
    n = 3 * q
    vertex = [sum(1 << i for i in item) for item in combinations(range(n), q)]
    position = {mask: index for index, mask in enumerate(vertex)}
    remaining = set(vertex)
    full = (1 << n) - 1
    edge = []
    count = []
    assert len(set(record["colors"])) == len(record["colors"])
    for color in record["colors"]:
        assert color in position
        current = []
        outside = [i for i in range(n) if not color & (1 << i)]
        for item in combinations(outside, q):
            first = sum(1 << i for i in item)
            second = full ^ first ^ color
            if first in remaining and second in remaining and position[first] < position[second]:
                current.append((first, second, color))
        endpoint = [v for first, second, _ in current for v in (first, second)]
        assert len(endpoint) == len(set(endpoint))
        remaining.difference_update(endpoint)
        edge.extend(current)
        count.append(len(current))

    assert count == record["counts"]
    assert remaining == set(record["remaining"])
    partner = {}
    for first, second, color in edge:
        partner[first] = (second, color)
        partner[second] = (first, color)
    # Fenwick counts give the Pfaffian expansion sign in O(M log M).
    tree = [0] + [int(v not in remaining) for v in vertex]
    for index in range(1, len(tree)):
        parent = index + (index & -index)
        if parent < len(tree):
            tree[parent] += tree[index]

    def prefix(stop):
        total = 0
        while stop:
            total += tree[stop]
            stop -= stop & -stop
        return total

    def delete(index):
        index += 1
        while index < len(tree):
            tree[index] -= 1
            index += index & -index

    used = set()
    sign = 1
    for first in vertex:
        if first in remaining or first in used:
            continue
        second, color = partner[first]
        i, j = position[first], position[second]
        assert i < j
        between = prefix(j) - prefix(i + 1)
        sign *= (-1) ** between * wedge_sign(first, second, color)
        delete(i)
        delete(j)
        used.update((first, second))
    return {
        "q": q,
        "vertex_count": len(vertex),
        "color_count": len(count),
        "matching_count": len(edge),
        "minor_size": 2 * len(edge),
        "omitted_count": len(remaining),
        "unique_monomial_coefficient": sign,
        "endpoint_cohomology_upper_bound": len(remaining) - 1,
    }


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_suffix(".json")
    print(json.dumps(replay(json.loads(source.read_text())), sort_keys=True))
