"""Exhaustive finite certificate for sixth-current degree-eight contractions.

Run with uv run --no-project python research/syk-strong-subsystem-eth/work/sixth_middle_graph.py.
No random sample or asymptotic numerical fit is used.
"""

import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path


def score(edges, degree, removed, order):
    assert set(order) == set(range(6)) - {removed}
    done = set()
    result = 0
    for vertex in order:
        incoming = sum(
            multiplicity
            for (left, right), multiplicity in edges.items()
            if (left == vertex and right in done)
            or (right == vertex and left in done)
        )
        result += min(incoming, degree[vertex] - incoming)
        done.add(vertex)
    return result


def certificate():
    cross_pair = [(left, right) for left in range(3) for right in range(3, 6)]
    records = []
    summary = defaultdict(lambda: {"count": 0, "minimum_degree_plus_score": 100})
    for root_left, root_right in itertools.product((0, 1), (3, 4)):
        base = Counter({(0, 1): 1, (1, 2): 1, (3, 4): 1, (4, 5): 1,
                        (root_left, root_right): 1})
        # Three additional cross contractions; equal pairs are permitted.
        for extra in itertools.combinations_with_replacement(range(9), 3):
            edges = base.copy()
            for index in extra:
                edges[cross_pair[index]] += 1
            degree = [
                sum(multiplicity for edge, multiplicity in edges.items() if vertex in edge)
                for vertex in range(6)
            ]
            # A quartic coefficient vanishes after more than four derivatives.
            if max(degree) > 4:
                continue
            winner = None
            for removed in range(6):
                if degree[removed] < 3:
                    continue
                for order in itertools.permutations(v for v in range(6) if v != removed):
                    value = degree[removed] + score(edges, degree, removed, order)
                    if winner is None or value > winner[0]:
                        winner = (value, removed, order)
            assert winner is not None and winner[0] >= 7
            value, removed, order = winner
            records.append({
                "root": [root_left, root_right],
                "extra_cross_pair": [list(cross_pair[i]) for i in extra],
                "degree": degree,
                "outer_vertex": removed,
                "remaining_order": list(order),
                "degree_plus_score": value,
            })
            key = ",".join(map(str, sorted(degree)))
            summary[key]["count"] += 1
            summary[key]["minimum_degree_plus_score"] = min(
                summary[key]["minimum_degree_plus_score"], value
            )
    assert len(records) == 425
    return {
        "graph_family": "two rooted three-vertex paths joined by root edge and three cross edges",
        "valid_labelled_case_count": len(records),
        "minimum_degree_plus_score": min(row["degree_plus_score"] for row in records),
        "degree_partition_summary": dict(sorted(summary.items())),
        "case": records,
    }


if __name__ == "__main__":
    result = certificate()
    path = Path(__file__).with_name("sixth-middle-graph.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "case"}, indent=2))
