"""Root-column criterion for the fourth current at Clifford degree five.

Run: uv run --no-project python research/syk-strong-subsystem-eth/work/eighth_current_low_column.py
This new four-vertex, five-edge family is separate from the old eighth-current
certificate. The accompanying proof uses unrestricted derivative contractions.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
import json
from pathlib import Path

VERTICES = range(4)
PAIRS = list(combinations(VERTICES, 2))


def connected(edges):
    reached = {0}
    while True:
        expanded = reached | {v for edge in edges if reached.intersection(edge) for v in edge}
        if expanded == reached:
            return len(reached) == 4
        reached = expanded


def clifford_sign(left, right):
    parity = 0
    while left:
        bit = left & -left
        left -= bit
        parity ^= (right & (bit - 1)).bit_count() % 2
    return 1 - 2 * parity


def coefficient(edges, root):
    support = [[] for _ in VERTICES]
    for label, edge in enumerate(edges):
        for vertex in edge:
            support[vertex].append(label)
    root_label = 5
    support[root].append(root_label)
    next_label = 6
    for row in support:
        while len(row) < 4:
            row.append(next_label)
            next_label += 1
    quartet = [sum(1 << label for label in row) for row in support]
    xor = [0] * 16
    for mask in range(1, 16):
        bit = mask & -mask
        xor[mask] = xor[mask ^ bit] ^ quartet[bit.bit_length() - 1]

    @lru_cache(None)
    def nested(mask):
        if mask == 0:
            return 1
        total = 0
        for vertex in VERTICES:
            bit = 1 << vertex
            if not mask & bit:
                continue
            rest = mask ^ bit
            output = xor[rest] ^ (1 << root_label)
            if (quartet[vertex] & output).bit_count() % 2:
                total += 2 * clifford_sign(quartet[vertex], output) * nested(rest)
        return total

    assert (xor[15] ^ (1 << root_label)).bit_count() == 5
    assert next_label == 11
    return -nested(15) // 2, support


def analyze(edges, root):
    multiplicity = Counter(edges)
    degree = [sum(vertex in edge for edge in edges) for vertex in VERTICES]
    derivative_degree = [degree[v] + (v == root) for v in VERTICES]
    outer = []
    for exposed in VERTICES:
        order_scores = []
        for order in permutations(v for v in VERTICES if v != exposed):
            column_score = matrix_score = 0
            for position, vertex in enumerate(order):
                incoming = sum(multiplicity[tuple(sorted((vertex, prior)))]
                               for prior in order[:position])
                matrix_incoming = incoming + multiplicity[tuple(sorted((vertex, exposed)))]
                h = derivative_degree[vertex]
                column_score += min(incoming, h - incoming)
                matrix_score += min(matrix_incoming, h - matrix_incoming)
            order_scores.append((order, column_score, matrix_score))
        column = max(order_scores, key=lambda item: item[1])
        matrix = max(order_scores, key=lambda item: item[2])
        h = derivative_degree[exposed]
        effective_score = (h + column[1] - 1 if exposed == root
                           else h + min(column[1], matrix[2]))
        outer.append({
            "vertex": exposed, "derivative_degree": h,
            "column_score": column[1], "column_order": column[0],
            "matrix_score": None if exposed == root else matrix[2],
            "matrix_order": None if exposed == root else matrix[0],
            "effective_score": effective_score,
        })
    exact, support = coefficient(edges, root)
    odd_edges = [edge for edge, count in multiplicity.items() if count % 2]
    return {
        "edge": edges, "root": root, "internal_degree": degree,
        "derivative_degree": derivative_degree, "quartet_support": support,
        "distinct_gaussian_coefficient_before_M_minus_2": exact,
        "odd_overlap_connected": connected(odd_edges),
        "best_effective_score": max(item["effective_score"] for item in outer),
        "root_effective_score": outer[root]["effective_score"],
        "exposure": outer,
    }


def rooted_canonical(edges, root):
    return min((tuple(sorted(tuple(sorted((permutation[a], permutation[b])))
                             for a, b in edges)), permutation[root])
               for permutation in permutations(VERTICES))


def main():
    records = []
    for edges in combinations_with_replacement(PAIRS, 5):
        degree = [sum(vertex in edge for edge in edges) for vertex in VERTICES]
        if min(degree) == 0 or max(degree) > 4 or not connected(edges):
            continue
        for root in VERTICES:
            if degree[root] <= 3:
                records.append(analyze(edges, root))
    assert len(records) == 444
    failures = [record for record in records if record["best_effective_score"] < 5]
    assert len(failures) == 48
    assert all(not record["odd_overlap_connected"] for record in failures)
    assert all(record["distinct_gaussian_coefficient_before_M_minus_2"] == 0
               for record in failures)
    for record in failures:
        counts = Counter(map(tuple, record["edge"]))
        assert sorted(counts.values()) == [1, 2, 2]
        doubled = [set(edge) for edge, count in counts.items() if count == 2]
        assert not doubled[0].intersection(doubled[1])
    classes = {}
    for record in records:
        key = rooted_canonical(record["edge"], record["root"])
        classes.setdefault(key, {"multiplicity": 0, "representative": record})["multiplicity"] += 1
    counts = Counter((bool(record["distinct_gaussian_coefficient_before_M_minus_2"]),
                      record["root_effective_score"] + 1,
                      record["best_effective_score"]) for record in records)
    summary = {
        "purpose": "Degree-five fourth-current column via two genuine variance flattenings",
        "case_count": len(records), "rooted_isomorphism_class_count": len(classes),
        "adequate_effective_score": 5,
        "class_count": [{"nonzero_current_coefficient": key[0],
                         "root_h_plus_S": key[1], "best_effective_score": key[2],
                         "count": count} for key, count in sorted(counts.items())],
        "below_criterion_count": len(failures),
        "below_criterion_odd_connected_count": sum(r["odd_overlap_connected"] for r in failures),
        "nonzero_below_criterion_count": sum(bool(r["distinct_gaussian_coefficient_before_M_minus_2"])
                                              for r in failures),
        "rooted_class": list(classes.values()),
    }
    result = dict(summary, case=records)
    output = Path(__file__).with_name("eighth-current-low-column.json")
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(json.dumps({key: value for key, value in summary.items() if key != "rooted_class"}, indent=2))


if __name__ == "__main__":
    main()
