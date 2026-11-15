"""New pendant-C grouping certificates, reusing the stored eighth-current data.

Run with ``uv run python research/syk-strong-subsystem-eth/work/
eighth_current_grouped_frame.py``.  This script neither computes Clifford
coefficients nor reruns the old ungrouped ordering optimization.  Empty-group
witnesses and all coefficients are imported from eighth-current-frame.json.
Only genuinely grouped graphs receive a new subset ordering optimization.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


def eligible_pair(case):
    degree = case["degree"]
    pair = []
    for x, y in case["edge"]:
        if degree[x] == 3 and degree[y] == 1:
            pair.append((x, y))
        if degree[y] == 3 and degree[x] == 1:
            pair.append((y, x))
    return sorted(pair)


def grouped_graph(case, pair):
    occupied = {x for group in pair for x in group}
    atom = sorted(
        [tuple(sorted(group)) for group in pair]
        + [(x,) for x in range(len(case["degree"])) if x not in occupied]
    )
    owner = {x: j for j, group in enumerate(atom) for x in group}
    adjacency = [[0] * len(atom) for _ in atom]
    for x, y in case["edge"]:
        j, k = owner[x], owner[y]
        if j != k:
            adjacency[j][k] += 1
            adjacency[k][j] += 1
    degree = [sum(row) for row in adjacency]
    assert all(degree[j] == 2 for j, group in enumerate(atom) if len(group) == 2)
    return atom, adjacency, degree


def grouped_optimum(case, pair):
    """Optimize only a nonempty grouping; the exposed atom must be a singleton."""
    assert pair
    atom, adjacency, degree = grouped_graph(case, pair)
    best = None
    for outer, group in enumerate(atom):
        if len(group) != 1:
            continue
        remaining = [j for j in range(len(atom)) if j != outer]
        count = len(remaining)
        value = [-1] * (1 << count)
        order = [None] * (1 << count)
        value[0] = degree[outer]
        order[0] = ()
        for mask in range(1 << count):
            for bit, j in enumerate(remaining):
                if mask & (1 << bit):
                    continue
                incoming = sum(
                    adjacency[j][k]
                    for previous, k in enumerate(remaining)
                    if mask & (1 << previous)
                )
                contribution = len(atom[j]) - 1 + min(incoming, degree[j] - incoming)
                target = mask | (1 << bit)
                candidate = value[mask] + contribution
                if candidate > value[target]:
                    value[target] = candidate
                    order[target] = order[mask] + (j,)
        candidate = {
            "score": value[-1],
            "outer_vertex": group[0],
            "remaining_group_order": [list(atom[j]) for j in order[-1]],
        }
        if best is None or candidate["score"] > best["score"]:
            best = candidate
    assert best is not None
    return best


def describe_witness(case, pair, witness):
    """Record direct arithmetic for the selected order, not a new optimization."""
    atom, adjacency, degree = grouped_graph(case, pair)
    index = {group: j for j, group in enumerate(atom)}
    earlier = []
    detail = []
    total = case["degree"][witness["outer_vertex"]]
    for group in witness["remaining_group_order"]:
        j = index[tuple(group)]
        incoming = sum(adjacency[j][k] for k in earlier)
        bonus = len(group) - 1
        contribution = bonus + min(incoming, degree[j] - incoming)
        detail.append({
            "group": group,
            "degree": degree[j],
            "incoming": incoming,
            "bonus": bonus,
            "contribution": contribution,
        })
        earlier.append(j)
        total += contribution
    assert total == witness["score"]
    return detail


def main():
    source = Path(__file__).with_name("eighth-current-frame.json")
    raw = source.read_bytes()
    stored = json.loads(raw)
    result = []
    grouped_optimization_count = 0
    for case_index, case in enumerate(stored["case"]):
        pair = []
        witness = {
            "score": case["best_score"],
            "outer_vertex": case["outer_vertex"],
            "remaining_group_order": [[x] for x in case["remaining_order"]],
        }
        origin = "stored ungrouped witness; no ungrouped optimization rerun"
        eligible = eligible_pair(case)
        if witness["score"] < 8:
            found = False
            for count in range(1, len(eligible) + 1):
                for selected in combinations(eligible, count):
                    used = [x for group in selected for x in group]
                    if len(used) != len(set(used)):
                        continue
                    grouped_optimization_count += 1
                    candidate = grouped_optimum(case, selected)
                    if candidate["score"] > witness["score"]:
                        witness = candidate
                        pair = list(selected)
                        origin = "new nonempty-group subset ordering optimization"
                    if witness["score"] == 8:
                        found = True
                        break
                if found:
                    break
        assert witness["score"] <= 8
        result.append({
            "source_case_index_zero_based": case_index,
            "edge": case["edge"],
            "coefficient_reused_from_source": case["distinct_gaussian_coefficient_before_M_power"],
            "ungrouped_score_reused_from_source": case["best_score"],
            "eligible_branch_leaf_pair": [list(group) for group in eligible],
            "selected_branch_leaf_pair": [list(group) for group in pair],
            "minimum_group_count": len(pair),
            "grouped_score": witness["score"],
            "witness_origin": origin,
            "outer_vertex": witness["outer_vertex"],
            "outer_degree": case["degree"][witness["outer_vertex"]],
            "remaining_group_order": witness["remaining_group_order"],
            "order_contribution": describe_witness(case, pair, witness),
        })
    frequency = Counter(
        (
            case["coefficient_reused_from_source"] != 0,
            case["ungrouped_score_reused_from_source"],
            case["grouped_score"],
            case["minimum_group_count"],
        )
        for case in result
    )
    certificate = {
        "purpose": "Finite score certificate for disjoint pendant C blocks with an original singleton exposed vertex",
        "source": source.name,
        "source_sha256": sha256(raw).hexdigest(),
        "target_score": 8,
        "coefficient_computation_rerun": False,
        "ungrouped_optimization_rerun": False,
        "grouped_optimization_count": grouped_optimization_count,
        "upper_bound": "For g groups, the reduced graph has 8-g edges and grouping bonus g; score = 8 - sum(max(2*incoming-degree,0)).",
        "minimality": "Nonempty groups are tried in increasing count; stored score-eight cases already attain the target with zero groups.",
        "case_count": len(result),
        "nonzero_coefficient_case_count": sum(case["coefficient_reused_from_source"] != 0 for case in result),
        "case_below_target": [case["source_case_index_zero_based"] for case in result if case["grouped_score"] < 8],
        "class_count": [
            {
                "nonzero_coefficient": key[0],
                "old_score": key[1],
                "grouped_score": key[2],
                "minimum_group_count": key[3],
                "count": count,
            }
            for key, count in sorted(frequency.items())
        ],
        "case": result,
    }
    output = source.with_name("eighth-current-grouped-frame.json")
    output.write_text(json.dumps(certificate, separators=(",", ":")) + "\n")
    print(json.dumps({key: value for key, value in certificate.items() if key != "case"}, indent=2))


if __name__ == "__main__":
    main()
