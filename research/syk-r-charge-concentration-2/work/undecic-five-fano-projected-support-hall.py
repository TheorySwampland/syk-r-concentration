"""Exact orbit-weighted Hall gate for five-Fano monomial disjointness."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import time
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path


WORK = Path(__file__).resolve().parent
SOURCE_DEGREE = 12
HALF_FIBER = ((0, 1, 2), (1, 0, 3))
LOCAL_PATH = WORK / "undecic-five-fano-local-support-orbit.json"
LOCAL = json.loads(LOCAL_PATH.read_text())["fiber"]
FLOW_PATH = WORK / "undecic-five-fano-support-hall.py"
SPEC = importlib.util.spec_from_file_location("five_fano_region_hall", FLOW_PATH)
assert SPEC is not None and SPEC.loader is not None
FLOW_MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FLOW_MODULE)
Dinic = FLOW_MODULE.Dinic

LOCAL_ADJACENCY = {
    (left_fiber, left_index, right_fiber, right_index): any(
        not (left_mask & right_mask)
        for left_mask in left["members_mask"]
        for right_mask in right["members_mask"]
    )
    for left_fiber, left_record in enumerate(LOCAL)
    for right_fiber, right_record in enumerate(LOCAL)
    for left_index, left in enumerate(left_record["orbit"])
    for right_index, right in enumerate(right_record["orbit"])
}


@lru_cache(None)
def region_configuration(count: int, fiber: int) -> tuple:
    result = []
    orbit = LOCAL[fiber]["orbit"]
    for choice in combinations_with_replacement(range(len(orbit)), count):
        degree = sum(orbit[index]["degree"] for index in choice)
        if degree > SOURCE_DEGREE:
            continue
        weight = math.factorial(count)
        for multiplicity in Counter(choice).values():
            weight //= math.factorial(multiplicity)
        weight *= math.prod(orbit[index]["size"] for index in choice)
        result.append((choice, degree, weight))
    return tuple(result)


@lru_cache(None)
def region_adjacent(
    left_fiber: int, left: tuple[int, ...],
    right_fiber: int, right: tuple[int, ...],
) -> bool:
    """Match at most five blocks, using actual local-orbit disjointness."""
    if len(left) != len(right):
        return False
    reachable = {0}
    for left_index in left:
        following = set()
        for used in reachable:
            for position, right_index in enumerate(right):
                if not (used >> position & 1) and LOCAL_ADJACENCY[
                    left_fiber, left_index, right_fiber, right_index
                ]:
                    following.add(used | (1 << position))
        reachable = following
        if not reachable:
            return False
    return bool(reachable)


def cells(pattern: tuple[int, int, int]) -> list[dict]:
    result = []
    for half, fiber in enumerate(HALF_FIBER):
        for config in product(*(
            region_configuration(count, local_fiber)
            for count, local_fiber in zip(pattern, fiber, strict=True)
        )):
            if sum(item[1] for item in config) != SOURCE_DEGREE:
                continue
            result.append({
                "half": half,
                "local_orbit_multiset_by_region": [item[0] for item in config],
                "weight": math.prod(item[2] for item in config),
            })
    return result


def adjacent(left: dict, right: dict) -> bool:
    return all(
        region_adjacent(
            HALF_FIBER[left["half"]][region],
            left["local_orbit_multiset_by_region"][region],
            HALF_FIBER[right["half"]][region],
            right["local_orbit_multiset_by_region"][region],
        )
        for region in range(3)
    )


def one_case(pattern: tuple[int, int, int], expected: dict) -> dict:
    start = time.perf_counter()
    cell = cells(pattern)
    number = len(cell)
    total = sum(item["weight"] for item in cell)
    assert number == expected["merged_projected_orbit_count"]
    assert total == expected["merged_monomial_count"]
    neighbor = [[] for _ in cell]
    for left in range(number):
        for right in range(left, number):
            if adjacent(cell[left], cell[right]):
                neighbor[left].append(right)
                if right != left:
                    neighbor[right].append(left)
    for row in neighbor:
        row.sort()
    adjacency_seconds = time.perf_counter() - start
    graph_digest = hashlib.sha256(
        json.dumps(neighbor, separators=(",", ":")).encode()
    ).hexdigest()
    source, sink = 2 * number, 2 * number + 1
    network = Dinic(2 * number + 2)
    edge_reference = []
    for left, item in enumerate(cell):
        network.add(source, left, item["weight"])
        network.add(number + left, sink, item["weight"])
        for right in neighbor[left]:
            edge_reference.append((left, right, len(network.graph[left])))
            network.add(left, number + right, total + 1)
    flow_start = time.perf_counter()
    maximum = network.flow(source, sink)
    flow_seconds = time.perf_counter() - flow_start
    positive_flow = []
    row_flow = [0] * number
    column_flow = [0] * number
    for left, right, edge_index in edge_reference:
        target, _, reverse = network.graph[left][edge_index]
        amount = network.graph[target][reverse][1]
        if amount:
            positive_flow.append([left, right, amount])
            row_flow[left] += amount
            column_flow[right] += amount
    assert sum(row_flow) == maximum == sum(column_flow)
    assert all(value <= cell[i]["weight"] for i, value in enumerate(row_flow))
    assert all(value <= cell[i]["weight"] for i, value in enumerate(column_flow))
    result = {
        "type": list(pattern),
        "orbit_count": number,
        "source_dimension": total,
        "directed_orbit_edge_count": sum(map(len, neighbor)),
        "orbit_adjacency_sha256": graph_digest,
        "maximum_support_matching_size": maximum,
        "forced_support_nullity": total - maximum,
        "adjacency_seconds": adjacency_seconds,
        "flow_seconds": flow_seconds,
        "cell": cell,
        "positive_flow_triple": positive_flow,
    }
    if maximum < total:
        reachable = network.reachable(source)
        cut = [index for index in range(number) if index in reachable]
        near = sorted({target for index in cut for target in neighbor[index]})
        source_weight = sum(cell[index]["weight"] for index in cut)
        neighbor_weight = sum(cell[index]["weight"] for index in near)
        assert source_weight - neighbor_weight == total - maximum
        result["cut_certificate"] = {
            "source_orbit_index": cut,
            "neighbor_orbit_index": near,
            "source_weight": source_weight,
            "neighbor_weight": neighbor_weight,
            "deficiency": source_weight - neighbor_weight,
        }
    print(json.dumps({
        key: value for key, value in result.items()
        if key not in {"cell", "positive_flow_triple", "cut_certificate"}
    }), flush=True)
    return result


def main() -> None:
    count_path = WORK / "undecic-five-fano-projected-support-orbit.json"
    census = json.loads(count_path.read_text())
    result = {
        "scope": (
            "Exact monomial disjointness support Hall gate via group orbits; "
            "no physical coefficient matrix or physical rank."
        ),
        "q": 11,
        "n": 35,
        "source_degree": SOURCE_DEGREE,
        "local_orbit_source": LOCAL_PATH.name,
        "local_orbit_source_sha256": hashlib.sha256(LOCAL_PATH.read_bytes()).hexdigest(),
        "orbit_count_source": count_path.name,
        "dinic_source": FLOW_PATH.name,
        "dinic_source_sha256": hashlib.sha256(FLOW_PATH.read_bytes()).hexdigest(),
        "group_action": (
            "Independent Stab(1) in 0/1 blocks and Stab(1,2) in O blocks, "
            "with arbitrary block permutations within each 0/1/O region."
        ),
        "half_action": "The old-character halves remain separate; no global swap.",
        "adjacency_rule": (
            "A local orbit pair is adjacent iff actual 7-bit members are disjoint. "
            "Two global orbits are adjacent iff their local orbit multisets admit "
            "a perfect matching separately in each region."
        ),
        "exactness_argument": (
            "The group preserves disjointness and is transitive on each cell. "
            "Every nonempty graph between two cells is biregular. A quotient "
            "flow f_ij lifts by assigning f_ij/E_ij to each expanded edge, where "
            "E_ij is the number of edges between the cells. Vertex loads become "
            "sum_j f_ij/|L_i| and sum_i f_ij/|R_j|. Thus a saturated weighted "
            "flow gives a fractional perfect matching; bipartite matching "
            "integrality gives an expanded perfect matching. Conversely an "
            "expanded matching aggregates to a weighted quotient flow. The "
            "same argument preserves the maximum matching cardinality."
        ),
        "certificate_encoding": (
            "Cell indices are zero-based in each case. Local orbit indices refer "
            "to the saved local fiber records, ordered zero, one, other, "
            "other_mate; the half chooses fibers (0,1,2) or (1,0,3). "
            "Each positive_flow_triple is [source_cell,target_cell,integer_flow]. "
            "Adjacency is reproducible from the local members and rule; its "
            "SHA256 hashes compact JSON of the sorted adjacency rows."
        ),
        "case": [],
    }
    output = Path(__file__).with_suffix(".json")
    start = time.perf_counter()
    for expected in census["case"]:
        result["case"].append(one_case(tuple(expected["type"]), expected))
        result["completed_case_count"] = len(result["case"])
        result["elapsed_seconds"] = time.perf_counter() - start
        output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    result["all_case_support_perfect_matching"] = all(
        entry["forced_support_nullity"] == 0 for entry in result["case"]
    )
    result["status"] = "complete"
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(json.dumps({
        "status": result["status"],
        "case_count": result["completed_case_count"],
        "all_case_support_perfect_matching": result["all_case_support_perfect_matching"],
        "elapsed_seconds": result["elapsed_seconds"],
        "certificate_bytes": output.stat().st_size,
    }), flush=True)


if __name__ == "__main__":
    main()
