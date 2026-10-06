"""Independent certificate audit: active vertices, permutation sign, tail graph."""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def inversion_parity(sequence):
    if len(sequence) < 2:
        return list(sequence), 0
    middle = len(sequence) // 2
    left, p = inversion_parity(sequence[:middle])
    right, r = inversion_parity(sequence[middle:])
    result = []
    i = j = 0
    p ^= r
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            p ^= (len(left) - i) % 2
    return result + left[i:] + right[j:], p


def tail_summary(active, full, prefix_colors):
    vertex = sorted(active)
    edge = []
    adjacency = {v: set() for v in vertex}
    colors = Counter()
    for index, first in enumerate(vertex):
        for second in vertex[index + 1:]:
            if first & second:
                continue
            color = full ^ (first | second)
            edge.append((first, second, color))
            adjacency[first].add(second)
            adjacency[second].add(first)
            colors[color] += 1
    assert not (set(colors) & set(prefix_colors))
    assert max(colors.values(), default=0) <= 1
    unseen = set(vertex)
    components = []
    while unseen:
        todo = [unseen.pop()]
        size = 0
        while todo:
            first = todo.pop()
            size += 1
            new = adjacency[first] & unseen
            unseen.difference_update(new)
            todo.extend(new)
        components.append(size)
    components.sort()
    return {
        "vertex_count": len(vertex),
        "edge_count": len(edge),
        "color_count": len(colors),
        "maximum_color_multiplicity": max(colors.values(), default=0),
        "component_size": components,
        "matching_size_upper_bound": sum(size // 2 for size in components),
    }


def audit(filename):
    raw = (ROOT / filename).read_bytes()
    record = json.loads(raw)
    q = record["q"]
    n = 3 * q
    full = (1 << n) - 1
    support = list(combinations(range(n), q))
    mask = [sum(1 << bit for bit in item) for item in support]
    position = {item: index for index, item in enumerate(mask)}
    tuples = dict(zip(mask, support))
    active = set(mask)
    omitted = set(record["remaining"])
    colors = record["colors"]
    counts = record["counts"]
    assert len(colors) == len(counts) == len(set(colors))
    assert len(omitted) == len(record["remaining"])
    assert omitted <= active
    assert set(colors) <= active
    assert all(type(count) is int and count > 0 for count in counts)
    tail_start = next(index for index, count in enumerate(counts) if count == 1)
    assert all(count == 1 for count in counts[tail_start:])
    selected = []
    omitted_edge_count = 0
    for step, (color, claimed) in enumerate(zip(colors, counts)):
        if step == tail_start:
            tail = tail_summary(active, full, colors[:step])
        current = []
        # This scans active vertices, unlike the author's complement-partition
        # enumeration; the bitwise complement identifies the only candidate.
        for first in active:
            if first & color:
                continue
            second = full ^ (first | color)
            if second in active and first < second:
                current.append((first, second, color))
        assert len(current) == claimed, (step, len(current), claimed)
        endpoints = [value for first, second, _ in current for value in (first, second)]
        assert len(endpoints) == len(set(endpoints))
        omitted_edge_count += sum(first in omitted or second in omitted for first, second, _ in current)
        # Every available edge also belongs to the final principal minor.
        assert set(endpoints).isdisjoint(omitted)
        active.difference_update(endpoints)
        selected.extend(current)
    assert active == omitted
    assert 2 * len(selected) + len(omitted) == len(mask)
    oriented = []
    exterior_parity = 0
    for first, second, color in selected:
        if position[first] > position[second]:
            first, second = second, first
        oriented.append((position[first], position[second]))
        word = tuples[color] + tuples[first] + tuples[second]
        assert len(set(word)) == n
        exterior_parity ^= sum(word[i] > word[j] for i in range(n) for j in range(i + 1, n)) % 2
    oriented.sort()
    flattened = [value for pair in oriented for value in pair]
    ordered, pfaffian_parity = inversion_parity(flattened)
    assert ordered == [i for i, vertex in enumerate(mask) if vertex not in omitted]
    tail_matching_count = len(colors) - tail_start
    assert tail_matching_count == tail["matching_size_upper_bound"]
    return {
        "certificate": filename,
        "sha256": sha256(raw).hexdigest(),
        "q": q,
        "vertex_count": len(mask),
        "minor_size": 2 * len(selected),
        "color_count": len(colors),
        "matching_count": len(selected),
        "omitted_vertex": sorted(omitted),
        "omitted_color_exponent": {str(vertex): counts[colors.index(vertex)] if vertex in colors else 0 for vertex in sorted(omitted)},
        "available_edge_incident_to_omitted_vertex": omitted_edge_count,
        "pfaffian_permutation_sign": (-1) ** pfaffian_parity,
        "exterior_entry_sign_product": (-1) ** exterior_parity,
        "unique_monomial_coefficient": (-1) ** (pfaffian_parity ^ exterior_parity),
        "prefix_color_count": tail_start,
        "tail": tail,
        "tail_matching_count": tail_matching_count,
    }


if __name__ == "__main__":
    report = [audit(name) for name in (
        "critical-pfaffian-color-certificate.json",
        "critical-pfaffian-septic-certificate.json",
    )]
    print(json.dumps(report, indent=2, sort_keys=True))
