"""New connected six-vertex residual graph certificate for Pi6 Q4.

Classify connected loopless six-vertex, six-edge multigraphs of maximum
degree four.  Optimize the ordinary and pendant-C scores only for this new
family.  For classes still below score six, compute the exact coefficient
of the leading one-Wick-pair term, using one retained and three fresh labels.
No earlier certificate main routine is called.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path

from eighth_current_grouped_frame import eligible_pair, grouped_optimum
from eighth_sixth_tree_coefficient import mask_of, q4_coefficient


VERTEX = tuple(range(6))
PAIR = tuple(combinations(VERTEX, 2))


def connected(edge):
    seen = {0}
    while True:
        enlarged = seen | {y for x, y in edge if x in seen} | {x for x, y in edge if y in seen}
        if enlarged == seen:
            return len(seen) == 6
        seen = enlarged


def canonical(edge, degree):
    group = [[v for v in VERTEX if degree[v] == d] for d in sorted(set(degree))]
    best = None
    for choice in product(*(permutations(vertices) for vertices in group)):
        order = sum(choice, ())
        mapping = {old: new for new, old in enumerate(order)}
        candidate = tuple(sorted(tuple(sorted((mapping[x], mapping[y]))) for x, y in edge))
        if best is None or candidate < best:
            best = candidate
    return best


def ordinary_score(edge, degree):
    adjacency = [[0] * 6 for _ in VERTEX]
    for x, y in edge:
        adjacency[x][y] += 1
        adjacency[y][x] += 1
    value = [0] * 64
    order = [()] * 64
    for mask in range(1, 64):
        best = -1
        for v in VERTEX:
            if not mask & (1 << v):
                continue
            previous = mask ^ (1 << v)
            incoming = sum(adjacency[v][j] for j in VERTEX if previous & (1 << j))
            candidate = value[previous] + min(incoming, degree[v] - incoming)
            if candidate > best:
                best = candidate
                value[mask] = candidate
                order[mask] = order[previous] + (v,)
    score = [degree[v] + value[63 ^ (1 << v)] for v in VERTEX]
    outer = max(VERTEX, key=score.__getitem__)
    return {
        "score": score[outer], "per_outer_score": score,
        "outer_vertex": outer,
        "remaining_group_order": [[v] for v in order[63 ^ (1 << outer)]],
    }


def quartet_support(edge):
    support = [[] for _ in VERTEX]
    label = 0
    for x, y in edge:
        support[x].append(label)
        support[y].append(label)
        label += 1
    for vertex in VERTEX:
        while len(support[vertex]) < 4:
            support[vertex].append(label)
            label += 1
    assert label == 18
    return support


def main():
    graph = Counter()
    for edge in combinations_with_replacement(PAIR, 6):
        degree = [sum(v in pair for pair in edge) for v in VERTEX]
        if min(degree) == 0 or max(degree) > 4 or not connected(edge):
            continue
        graph[canonical(edge, degree)] += 1
    records = []
    for edge, labeled_count in sorted(graph.items()):
        degree = [sum(v in pair for pair in edge) for v in VERTEX]
        case = {"edge": edge, "degree": degree}
        ordinary = ordinary_score(edge, degree)
        best = {key: value for key, value in ordinary.items() if key != "per_outer_score"}
        selected = []
        possible = eligible_pair(case)
        grouped_count = 0
        if best["score"] < 6:
            for count in range(1, len(possible) + 1):
                for pair in combinations(possible, count):
                    used = [v for group in pair for v in group]
                    if len(used) != len(set(used)) or len(used) == 6:
                        continue
                    candidate = grouped_optimum(case, pair)
                    grouped_count += 1
                    if candidate["score"] > best["score"]:
                        best = candidate
                        selected = list(pair)
        record = {
            "class_index_zero_based": len(records), "edge": edge, "degree": degree,
            "labeled_graph_count": labeled_count,
            "ordinary": ordinary, "grouped": best,
            "eligible_branch_leaf_pair": possible,
            "selected_branch_leaf_pair": selected,
            "grouped_optimization_count": grouped_count,
        }
        if best["score"] < 6:
            support = quartet_support(edge)
            residual = [mask_of(row) for row in support]
            coefficient = []
            for retained in range(18):
                paired = mask_of((retained, 18, 19, 20))
                value, root = q4_coefficient(residual + [paired, paired])
                coefficient.append({"retained_label": retained,
                                    "coefficient_before_M_minus_4": value,
                                    "root_contribution": root})
            record.update({
                "quartet_support": support,
                "fresh_label": [18, 19, 20],
                "leading_coefficient_of_binomial_L_minus_18_choose_3_before_M_minus_4":
                    sum(row["coefficient_before_M_minus_4"] for row in coefficient),
                "retained_label_case": coefficient,
            })
        records.append(record)
    count = Counter((case["ordinary"]["score"], case["grouped"]["score"]) for case in records)
    deficient = [case for case in records if case["grouped"]["score"] < 6]
    summary = {
        "purpose": "Connected Clifford-degree-twelve graph family of Pi6 Q4: new score and leading one-pair coefficient certificate",
        "vertex_count": 6, "edge_count": 6, "maximum_degree": 4,
        "isomorphism_class_count": len(records),
        "labeled_graph_count": sum(graph.values()),
        "target_score": 6,
        "score_class_count": [{"ordinary_score": key[0], "grouped_score": key[1], "count": value}
                              for key, value in sorted(count.items())],
        "deficient_class_count": len(deficient),
        "deficient_class_index_zero_based": [case["class_index_zero_based"] for case in deficient],
        "deficient_nonzero_leading_class_index_zero_based": [case["class_index_zero_based"] for case in deficient
            if case["leading_coefficient_of_binomial_L_minus_18_choose_3_before_M_minus_4"] != 0],
        "old_certificate_rerun": False,
        "coefficient_scope": "Only score-deficient classes; exactly one retained and three fresh paired-quartet labels, no lower fresh-label count",
    }
    output = Path(__file__).with_name("eighth-sixth-connected-graph.json")
    output.write_text(json.dumps(dict(summary, case=records), separators=(",", ":")) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
