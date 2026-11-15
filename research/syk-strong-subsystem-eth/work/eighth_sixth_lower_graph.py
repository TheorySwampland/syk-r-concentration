"""New score certificates for two residual graph families of Pi6 Q4.

Connected (n,m)=(5,6) graphs target score five; connected (6,8) graphs
target score six.  Maximum degree is four.  No Clifford coefficient is
computed, and no earlier certificate is rerun.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path


def connected(edge, n):
    seen = {0}
    while True:
        enlarged = seen | {y for x, y in edge if x in seen} | {x for x, y in edge if y in seen}
        if enlarged == seen:
            return len(seen) == n
        seen = enlarged


def canonical(edge, degree):
    vertex = range(len(degree))
    group = [[v for v in vertex if degree[v] == d] for d in sorted(set(degree))]
    best = None
    for choice in product(*(permutations(vertices) for vertices in group)):
        order = sum(choice, ())
        mapping = {old: new for new, old in enumerate(order)}
        candidate = tuple(sorted(tuple(sorted((mapping[x], mapping[y]))) for x, y in edge))
        if best is None or candidate < best:
            best = candidate
    return best


def score(edge, degree):
    n = len(degree)
    vertex = range(n)
    adjacency = [[0] * n for _ in vertex]
    for x, y in edge:
        adjacency[x][y] += 1
        adjacency[y][x] += 1
    size = 1 << n
    value = [0] * size
    order = [()] * size
    for mask in range(1, size):
        best = -1
        for v in vertex:
            if not mask & (1 << v):
                continue
            previous = mask ^ (1 << v)
            incoming = sum(adjacency[v][j] for j in vertex if previous & (1 << j))
            candidate = value[previous] + min(incoming, degree[v] - incoming)
            if candidate > best:
                best = candidate
                value[mask] = candidate
                order[mask] = order[previous] + (v,)
    per_outer = [degree[v] + value[(size - 1) ^ (1 << v)] for v in vertex]
    outer = max(vertex, key=per_outer.__getitem__)
    remaining = order[(size - 1) ^ (1 << outer)]
    earlier = []
    contribution = []
    for v in remaining:
        incoming = sum(adjacency[v][j] for j in earlier)
        contribution.append(min(incoming, degree[v] - incoming))
        earlier.append(v)
    assert degree[outer] + sum(contribution) == per_outer[outer]
    return {"best_score": per_outer[outer], "per_outer_score": per_outer,
            "outer_vertex": outer, "remaining_order": remaining,
            "order_contribution": contribution}


def family(n, m, target):
    vertex = range(n)
    pair = tuple(combinations(vertex, 2))
    graph = Counter()
    for edge in combinations_with_replacement(pair, m):
        degree = [sum(v in endpoints for endpoints in edge) for v in vertex]
        if min(degree) == 0 or max(degree) > 4 or not connected(edge, n):
            continue
        graph[canonical(edge, degree)] += 1
    record = []
    for edge, labeled_count in sorted(graph.items()):
        degree = [sum(v in endpoints for endpoints in edge) for v in vertex]
        record.append({"class_index_zero_based": len(record), "edge": edge,
                       "degree": degree, "labeled_graph_count": labeled_count,
                       **score(edge, degree)})
    count = Counter(row["best_score"] for row in record)
    return {"vertex_count": n, "edge_count": m, "target_score": target,
            "isomorphism_class_count": len(record), "labeled_graph_count": sum(graph.values()),
            "score_class_count": [{"score": key, "count": value} for key, value in sorted(count.items())],
            "deficient_class_index_zero_based": [row["class_index_zero_based"] for row in record
                                                if row["best_score"] < target],
            "case": record}


def main():
    result = {"purpose": "Two new connected residual graph score families for lower Clifford degree of Pi6 Q4",
              "maximum_degree": 4, "old_certificate_rerun": False,
              "coefficient_computed": False, "family": []}
    for parameter in [(5, 6, 5), (6, 8, 6)]:
        current = family(*parameter)
        result["family"].append(current)
        print(json.dumps({key: value for key, value in current.items() if key != "case"}, indent=2), flush=True)
    output = Path(__file__).with_name("eighth-sixth-lower-graph.json")
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
