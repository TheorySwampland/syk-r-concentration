"""New direct mixed z5/z9 graph-family score certificate.

The left four vertices form any connected loopless five-edge multigraph;
the chosen root has internal degree at most three.  The right four vertices
form a rooted tree.  Join the two roots and add one further cross edge, keeping
only total degrees at most four.  This is a topology superset certificate:
no nested-commutator feasibility test or Clifford coefficient is computed.

Run with uv run python research/syk-strong-subsystem-eth/work/
eighth_current_mixed59_frame.py.  Imported routines optimize only the NEW
graphs generated here; neither earlier script's main routine is executed.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

from eighth_current_grouped_frame import eligible_pair, grouped_optimum
from eighth_current_q3_frame import SHAPE, score_certificate


def connected(edge):
    reached = {0}
    while True:
        enlarged = (
            reached
            | {y for x, y in edge if x in reached}
            | {x for x, y in edge if y in reached}
        )
        if enlarged == reached:
            return len(reached) == 4
        reached = enlarged


def rooted_left_graph():
    pair = list(combinations(range(4), 2))
    graph = []
    rooted = []
    for edge in combinations_with_replacement(pair, 5):
        degree = [sum(v in endpoints for endpoints in edge) for v in range(4)]
        if max(degree) > 4 or not connected(edge):
            continue
        graph.append(edge)
        for root in range(4):
            if degree[root] <= 3:
                rooted.append((edge, root))
    return graph, rooted


def certify(edge, degree):
    ordinary = score_certificate(edge, degree)
    result = {
        "ordinary_best_score": ordinary["best_score"],
        "ordinary_best_score_per_removed_vertex": ordinary["best_score_per_removed_vertex"],
        "certified_score": ordinary["best_score"],
        "outer_vertex": ordinary["outer_vertex"],
        "remaining_group_order": [[v] for v in ordinary["remaining_order"]],
        "selected_branch_leaf_pair": [],
        "new_grouped_optimization_count": 0,
    }
    if result["certified_score"] >= 8:
        return result
    case = {"edge": edge, "degree": degree}
    eligible = eligible_pair(case)
    for count in range(1, len(eligible) + 1):
        for selected in combinations(eligible, count):
            used = [x for pair in selected for x in pair]
            if len(set(used)) != len(used):
                continue
            result["new_grouped_optimization_count"] += 1
            candidate = grouped_optimum(case, selected)
            if candidate["score"] > result["certified_score"]:
                result.update({
                    "certified_score": candidate["score"],
                    "outer_vertex": candidate["outer_vertex"],
                    "remaining_group_order": candidate["remaining_group_order"],
                    "selected_branch_leaf_pair": selected,
                })
            if result["certified_score"] >= 8:
                return result
    return result


def main():
    left_graph, rooted_left = rooted_left_graph()
    cross = list(product(range(4), range(4, 8)))
    cache = {}
    record = []
    for (left_edge, root), right, extra in product(rooted_left, SHAPE, cross):
        edge = (
            list(left_edge)
            + [(x + 4, y + 4) for x, y in right[1]]
            + [(root, right[2] + 4), extra]
        )
        degree = [sum(v in pair for pair in edge) for v in range(8)]
        if max(degree) > 4:
            continue
        key = tuple(sorted(edge))
        if key not in cache:
            cache[key] = certify(edge, degree)
        record.append({
            "case_index_zero_based": len(record),
            "left_edge": left_edge,
            "left_root": root,
            "right_rooted_tree": right[0],
            "root_cross_edge": (root, right[2] + 4),
            "extra_cross_edge": extra,
            "edge": edge,
            "degree": degree,
            **cache[key],
        })
    count = Counter(
        (case["ordinary_best_score"], case["certified_score"], len(case["selected_branch_leaf_pair"]))
        for case in record
    )
    summary = {
        "purpose": "Direct P12 mixed z5/z9 pairwise-incidence graph-family score certificate",
        "scope": "All connected loopless four-vertex five-edge left multigraphs with one root leg, paired with a rooted four-vertex tree, a root cross edge and one additional cross edge; final maximum degree four",
        "coverage_limit": "No nested-commutator feasibility or coefficient calculation; only this pairwise-incidence topology family is claimed",
        "vertex_count": 8,
        "edge_count": 10,
        "clifford_output_degree_under_pairwise_incidence": 12,
        "target_score": 8,
        "left_connected_graph_count": len(left_graph),
        "left_rooted_graph_count": len(rooted_left),
        "case_count": len(record),
        "unique_labeled_graph_count": len(cache),
        "earlier_q1_and_q3_certificate_rerun": False,
        "coefficient_computed": False,
        "new_grouped_optimization_count": sum(case["new_grouped_optimization_count"] for case in cache.values()),
        "class_count": [
            {"ordinary_best_score": key[0], "certified_score": key[1], "group_count": key[2], "count": n}
            for key, n in sorted(count.items())
        ],
        "case_below_target": [case["case_index_zero_based"] for case in record if case["certified_score"] < 8],
    }
    output = Path(__file__).with_name("eighth-current-mixed59-frame.json")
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
