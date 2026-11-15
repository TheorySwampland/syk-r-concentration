"""Exact eighth-current coefficients and single-slot tensor-order scores.

Run with uv run --no-project python research/syk-strong-subsystem-eth/work/eighth_current_frame.py.
The 225 labelled cases come from two rooted four-vertex trees joined by a root
edge and one more cross edge. This checks one proposed norm proof mechanism;
it does not compute a large-size spectral norm or refute concentration.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path


def clifford_sign(left, right):
    parity = 0
    while left:
        bit = left & -left
        left -= bit
        parity ^= (right & (bit - 1)).bit_count() % 2
    return -1 if parity else 1


def analyze(edges, current_order=4):
    size = 2 * current_order
    degree = [sum(vertex in edge for edge in edges) for vertex in range(size)]
    support = [[] for _ in range(size)]
    for label, (left, right) in enumerate(edges):
        support[left].append(label)
        support[right].append(label)
    next_label = len(edges)
    for vertex in range(size):
        while len(support[vertex]) < 4:
            support[vertex].append(next_label)
            next_label += 1
    quartets = [sum(1 << label for label in row) for row in support]
    xor = [0] * (1 << size)
    for mask in range(1, 1 << size):
        bit = mask & -mask
        xor[mask] = xor[mask ^ bit] ^ quartets[bit.bit_length() - 1]
    middle = [sum(1 << vertex for vertex in row)
              for row in combinations(range(size), current_order)]
    full = (1 << size) - 1
    coefficient = 0
    root_contribution = []
    # A root appearing at only one quartet cannot occur in both current factors.
    for root in range(len(edges)):
        @lru_cache(None)
        def commutator_coefficient(mask):
            if mask == 0:
                return 1
            total = 0
            remaining = mask
            while remaining:
                bit = remaining & -remaining
                remaining -= bit
                vertex = bit.bit_length() - 1
                rest = mask ^ bit
                output = xor[rest] ^ (1 << root)
                if (quartets[vertex] & output).bit_count() % 2:
                    total += (2 * clifford_sign(quartets[vertex], output)
                              * commutator_coefficient(rest))
            return total

        value = 0
        for mask in middle:
            rest = full ^ mask
            product_value = (commutator_coefficient(mask)
                             * commutator_coefficient(rest))
            assert product_value % 4 == 0
            value += ((-1) ** current_order * (product_value // 4)
                      * clifford_sign(xor[mask] ^ (1 << root),
                                      xor[rest] ^ (1 << root)))
        coefficient += value
        root_contribution.append(value)

    adjacency = [[0] * size for _ in range(size)]
    for left, right in edges:
        adjacency[left][right] += 1
        adjacency[right][left] += 1
    best = (-1, None, None)
    per_vertex = []
    for removed in range(size):
        allowed = full ^ (1 << removed)
        dynamic = {0: (degree[removed], ())}
        for mask in range(1 << size):
            if mask not in dynamic:
                continue
            for vertex in range(size):
                bit = 1 << vertex
                if allowed & bit and not mask & bit:
                    incoming = sum(adjacency[vertex][other] for other in range(size)
                                   if mask & (1 << other))
                    value, order = dynamic[mask]
                    candidate = (value + min(incoming, degree[vertex] - incoming),
                                 order + (vertex,))
                    target = mask | bit
                    if target not in dynamic or candidate[0] > dynamic[target][0]:
                        dynamic[target] = candidate
        value, order = dynamic[allowed]
        per_vertex.append(value)
        if value > best[0]:
            best = (value, removed, order)
    return {
        "edge": edges, "degree": degree, "quartet_support": support,
        "label_count": next_label, "output_degree": xor[full].bit_count(),
        "current_order": current_order,
        "distinct_gaussian_coefficient_before_M_power": coefficient,
        "coefficient_normalization": "M^(-current_order), G quartic variance one",
        "root_contribution": root_contribution,
        "best_score_per_removed_vertex": per_vertex,
        "best_score": best[0], "outer_vertex": best[1], "remaining_order": best[2],
    }


def main():
    shapes = [
        ("path_endpoint", [(0, 1), (1, 2), (2, 3)], 0),
        ("path_internal", [(0, 1), (1, 2), (2, 3)], 1),
        ("star_center", [(0, 1), (0, 2), (0, 3)], 0),
        ("star_leaf", [(0, 1), (0, 2), (0, 3)], 1),
    ]
    counts = Counter()
    records = []
    for left, right, cross in product(shapes, shapes, product(range(4), range(4, 8))):
        left_name, left_tree, left_root = left
        right_name, right_tree, right_root = right
        edges = (left_tree + [(a + 4, b + 4) for a, b in right_tree]
                 + [(left_root, right_root + 4), cross])
        if max(sum(vertex in edge for edge in edges) for vertex in range(8)) > 4:
            continue
        record = analyze(edges)
        record["left_rooted_tree"] = left_name
        record["right_rooted_tree"] = right_name
        record["extra_cross_edge"] = cross
        records.append(record)
        nonzero = record["distinct_gaussian_coefficient_before_M_power"] != 0
        counts[(nonzero, record["best_score"])] += 1
    assert len(records) == 225
    failures = [record for record in records
                if record["distinct_gaussian_coefficient_before_M_power"]
                and record["best_score"] < 8]
    witness_edges = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (0, 5), (1, 6)]
    witness = analyze(witness_edges)
    assert witness["distinct_gaussian_coefficient_before_M_power"] == 1536
    assert witness["best_score"] == 7
    result = {
        "purpose": "Exact diagnostic of the higher-current single-slot product-frame criterion",
        "case_count": len(records),
        "class_count": [{"nonzero_coefficient": key[0], "best_score": key[1], "count": value}
                        for key, value in sorted(counts.items())],
        "nonzero_case_below_required_score": len(failures),
        "representative_witness": witness, "case": records,
    }
    output = Path(__file__).with_name("eighth-current-frame.json")
    output.write_text(serialize_certificate(result))
    print(json.dumps({key: value for key, value in result.items() if key != "case"}, indent=2))


def serialize_certificate(result):
    header = {key: value for key, value in result.items() if key != "case"}
    lines = [json.dumps(header, indent=2)[:-2] + ',\n  "case": [']
    records = result["case"]
    for index, record in enumerate(records):
        comma = "," if index + 1 < len(records) else ""
        lines.append("    " + json.dumps(record, separators=(",", ":")) + comma)
    return "\n".join(lines) + "\n  ]\n}\n"


if __name__ == "__main__":
    main()
