"""New q=3 cross-contraction score certificate, without Clifford enumeration.

Two rooted four-vertex trees are joined by their root edge and a multiset of
three additional cross edges.  Only maximum-degree-four graphs are retained.
Run with uv run python research/syk-strong-subsystem-eth/work/
eighth_current_q3_frame.py.  No previous q=1 certificate is recomputed.
"""

from collections import Counter
from itertools import combinations_with_replacement, product
import json
from pathlib import Path


SHAPE = [
    ("path_endpoint", [(0, 1), (1, 2), (2, 3)], 0),
    ("path_internal", [(0, 1), (1, 2), (2, 3)], 1),
    ("star_center", [(0, 1), (0, 2), (0, 3)], 0),
    ("star_leaf", [(0, 1), (0, 2), (0, 3)], 1),
]


def score_certificate(edge, degree):
    adjacency = [[0] * 8 for _ in range(8)]
    for x, y in edge:
        adjacency[x][y] += 1
        adjacency[y][x] += 1
    incoming = [[0] * 256 for _ in range(8)]
    for vertex in range(8):
        for mask in range(1, 256):
            bit = mask & -mask
            incoming[vertex][mask] = (
                incoming[vertex][mask ^ bit]
                + adjacency[vertex][bit.bit_length() - 1]
            )
    # A single subset recurrence serves every choice of the excluded vertex.
    value = [0] * 256
    last = [-1] * 256
    for mask in range(1, 256):
        candidate = mask
        best = -1
        while candidate:
            bit = candidate & -candidate
            candidate ^= bit
            vertex = bit.bit_length() - 1
            previous = mask ^ bit
            count = incoming[vertex][previous]
            total = value[previous] + min(count, degree[vertex] - count)
            if total > best:
                best = total
                last[mask] = vertex
        value[mask] = best
    per_vertex = [degree[v] + value[255 ^ (1 << v)] for v in range(8)]
    outer = max(range(8), key=per_vertex.__getitem__)
    mask = 255 ^ (1 << outer)
    reverse_order = []
    while mask:
        vertex = last[mask]
        reverse_order.append(vertex)
        mask ^= 1 << vertex
    order = list(reversed(reverse_order))
    previous = 0
    contribution = []
    for vertex in order:
        count = incoming[vertex][previous]
        contribution.append(min(count, degree[vertex] - count))
        previous |= 1 << vertex
    assert degree[outer] + sum(contribution) == per_vertex[outer]
    return {
        "degree": degree,
        "best_score": per_vertex[outer],
        "best_score_per_removed_vertex": per_vertex,
        "outer_vertex": outer,
        "remaining_order": order,
        "order_contribution": contribution,
    }


def main():
    cross = list(product(range(4), range(4, 8)))
    cache = {}
    record = []
    for left, right in product(SHAPE, repeat=2):
        base = (
            left[1]
            + [(x + 4, y + 4) for x, y in right[1]]
            + [(left[2], right[2] + 4)]
        )
        for extra in combinations_with_replacement(cross, 3):
            edge = base + list(extra)
            degree = [sum(v in pair for pair in edge) for v in range(8)]
            if max(degree) > 4:
                continue
            key = tuple(sorted(edge))
            if key not in cache:
                cache[key] = score_certificate(edge, degree)
            record.append({
                "case_index_zero_based": len(record),
                "left_rooted_tree": left[0],
                "right_rooted_tree": right[0],
                "extra_cross_edge": extra,
                "edge": edge,
                **cache[key],
            })
    count = Counter(case["best_score"] for case in record)
    summary = {
        "purpose": "New q=3 cross-contraction family: two rooted four-vertex trees, root cross edge, and three additional cross edges",
        "scope": "Topology and tensor-order score only; no Clifford coefficient or full-current completeness claim",
        "vertex_count": 8,
        "edge_count": 10,
        "clifford_output_degree_under_pairwise_incidence": 12,
        "target_score": 8,
        "additional_cross_edges_are_multisets": True,
        "maximum_degree": 4,
        "case_count": len(record),
        "unique_labeled_graph_count": len(cache),
        "old_q1_certificate_rerun": False,
        "coefficient_computed": False,
        "class_count": [{"best_score": score, "count": n} for score, n in sorted(count.items())],
        "case_below_target": [case["case_index_zero_based"] for case in record if case["best_score"] < 8],
    }
    output = Path(__file__).with_name("eighth-current-q3-frame.json")
    header = json.dumps(summary, indent=2)
    with output.open("w") as stream:
        stream.write(header[:-2] + ',\n  "case": [\n')
        for j, case in enumerate(record):
            stream.write("    " + json.dumps(case, separators=(",", ":")))
            stream.write(",\n" if j + 1 < len(record) else "\n")
        stream.write("  ]\n}\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
