"""Bounded exact support Hall gate for the q=9, n=33 five-block family."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import resource
import signal
import sys
import time
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path


sys.dont_write_bytecode = True
signal.alarm(28)
resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
WORK = Path(__file__).resolve().parent
SOURCE_DEGREE = 12
LOCAL_PATH = WORK / "undecic-five-fano-local-support-orbit.json"
LOCAL = json.loads(LOCAL_PATH.read_text())["fiber"]
FLOW_PATH = WORK / "undecic-five-fano-support-hall.py"
SPEC = importlib.util.spec_from_file_location("five_fano_region_hall", FLOW_PATH)
assert SPEC is not None and SPEC.loader is not None
FLOW_MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FLOW_MODULE)
Dinic = FLOW_MODULE.Dinic
HALF_FIBER = ((0, 1, 2), (1, 0, 3))
PARTIAL_LABEL = (3, 4, 5, 6, 7)
PARTIAL_MASK = sum(1 << (i - 1) for i in PARTIAL_LABEL)
PARTIAL_TYPE = (0, 1, 3, 4)
PARTIAL_TYPE_SIZE = {0: 1, 1: 2, 3: 1, 4: 4}


def charge(mask: int) -> int:
    value = 0
    for i in range(7):
        if mask >> i & 1:
            value ^= i + 1
    return value


def linear_map(columns: tuple[int, int, int]) -> tuple[int, ...]:
    return tuple(
        (columns[0] if x & 1 else 0)
        ^ (columns[1] if x & 2 else 0)
        ^ (columns[2] if x & 4 else 0)
        for x in range(8)
    )


GL = [
    mapping
    for columns in product(range(1, 8), repeat=3)
    if len(set(mapping := linear_map(columns))) == 8
]
PARTIAL_GROUP = [mapping for mapping in GL if {mapping[1], mapping[2]} == {1, 2}]
assert len(GL) == 168 and len(PARTIAL_GROUP) == 8


def transform(mask: int, mapping: tuple[int, ...]) -> int:
    return sum(1 << (mapping[i + 1] - 1) for i in range(7) if mask >> i & 1)


def partial_orbit(char: int, half: int) -> list[dict]:
    group = [mapping for mapping in PARTIAL_GROUP if mapping[char] == char]
    wanted = char ^ (3 * half)
    remaining = {
        mask for mask in range(128)
        if mask & ~PARTIAL_MASK == 0 and charge(mask) == wanted
    }
    result = []
    while remaining:
        representative = min(remaining)
        members = sorted({transform(representative, mapping) for mapping in group})
        assert set(members) <= remaining
        remaining.difference_update(members)
        result.append({
            "degree": representative.bit_count(),
            "size": len(members),
            "members_mask": members,
        })
    return result


PARTIAL = {(char, half): partial_orbit(char, half) for char in PARTIAL_TYPE for half in (0, 1)}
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
PARTIAL_ADJACENCY = {
    (char, left_half, left_index, right_half, right_index): any(
        not (left_mask & right_mask)
        for left_mask in left["members_mask"]
        for right_mask in right["members_mask"]
    )
    for char in PARTIAL_TYPE
    for left_half, right_half in product((0, 1), repeat=2)
    for left_index, left in enumerate(PARTIAL[char, left_half])
    for right_index, right in enumerate(PARTIAL[char, right_half])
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
def region_adjacent(left_fiber: int, left: tuple, right_fiber: int, right: tuple) -> bool:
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


def cells(pattern: tuple[int, int, int], partial_char: int) -> list[dict]:
    result = []
    for half, fiber in enumerate(HALF_FIBER):
        for config in product(*(
            region_configuration(count, local_fiber)
            for count, local_fiber in zip(pattern, fiber, strict=True)
        )):
            degree = sum(item[1] for item in config)
            for local_index, local in enumerate(PARTIAL[partial_char, half]):
                if degree + local["degree"] != SOURCE_DEGREE:
                    continue
                result.append({
                    "half": half,
                    "full_block_orbit_multiset_by_region": [item[0] for item in config],
                    "partial_orbit_index": local_index,
                    "weight": math.prod(item[2] for item in config) * local["size"],
                })
    return result


def adjacent(left: dict, right: dict, partial_char: int) -> bool:
    return PARTIAL_ADJACENCY[
        partial_char, left["half"], left["partial_orbit_index"],
        right["half"], right["partial_orbit_index"]
    ] and all(
        region_adjacent(
            HALF_FIBER[left["half"]][region],
            left["full_block_orbit_multiset_by_region"][region],
            HALF_FIBER[right["half"]][region],
            right["full_block_orbit_multiset_by_region"][region],
        )
        for region in range(3)
    )


def flip_type(pattern: tuple[int, int, int], partial_char: int) -> tuple:
    return (pattern[1], pattern[0], pattern[2]), {0: 3, 3: 0, 1: 1, 4: 4}[partial_char]


def one_case(pattern: tuple[int, int, int], partial_char: int) -> dict:
    start = time.perf_counter()
    cell = cells(pattern, partial_char)
    number = len(cell)
    total = sum(item["weight"] for item in cell)
    neighbor = [[] for _ in cell]
    for left in range(number):
        for right in range(left, number):
            if adjacent(cell[left], cell[right], partial_char):
                neighbor[left].append(right)
                if right != left:
                    neighbor[right].append(left)
    for row in neighbor:
        row.sort()
    source, sink = 2 * number, 2 * number + 1
    network = Dinic(2 * number + 2)
    edge_reference = []
    for left, item in enumerate(cell):
        network.add(source, left, item["weight"])
        network.add(number + left, sink, item["weight"])
        for right in neighbor[left]:
            edge_reference.append((left, right, len(network.graph[left])))
            network.add(left, number + right, total + 1)
    maximum = network.flow(source, sink)
    positive_flow = []
    for left, right, edge_index in edge_reference:
        target, _, reverse = network.graph[left][edge_index]
        amount = network.graph[target][reverse][1]
        if amount:
            positive_flow.append([left, right, amount])
    assert sum(item[2] for item in positive_flow) == maximum
    multiplicity = math.factorial(4) * 6**pattern[2] * PARTIAL_TYPE_SIZE[partial_char]
    for value in pattern:
        multiplicity //= math.factorial(value)
    if (pattern, partial_char) == flip_type(pattern, partial_char):
        assert multiplicity % 2 == 0
        multiplicity //= 2
    result = {
        "type": [list(pattern), partial_char],
        "quotient_character_multiplicity": multiplicity,
        "orbit_count": number,
        "source_dimension": total,
        "directed_orbit_edge_count": sum(map(len, neighbor)),
        "orbit_adjacency_sha256": hashlib.sha256(
            json.dumps(neighbor, separators=(",", ":")).encode()
        ).hexdigest(),
        "maximum_support_matching_size": maximum,
        "forced_support_nullity": total - maximum,
        "elapsed_seconds": time.perf_counter() - start,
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
    start = time.perf_counter()
    result = {
        "scope": "Exact monomial support Hall gate; no physical basis, coefficient matrix, or physical rank.",
        "q": 9,
        "n": 33,
        "p": 12,
        "pairing": "symmetric",
        "top_old_character": [0, 0, 0, 0, 3],
        "quotient_vector": [1, 1, 1, 1, 3],
        "allowed_coefficient_old_character": [[0, 0, 0, 0, 3], [1, 1, 1, 1, 0]],
        "full_local_source": LOCAL_PATH.name,
        "full_local_source_sha256": hashlib.sha256(LOCAL_PATH.read_bytes()).hexdigest(),
        "flow_source": FLOW_PATH.name,
        "flow_source_sha256": hashlib.sha256(FLOW_PATH.read_bytes()).hexdigest(),
        "partial_label": PARTIAL_LABEL,
        "partial_local_orbit": [
            {"representative_character": char, "half": half, "orbit": orbit}
            for (char, half), orbit in PARTIAL.items()
        ],
        "group_action": "Full-block permutations within each 0/1/O region; independent Stab(1) or Stab(1,2) in full blocks; Stab({1,2}, partial_character) in the partial block. Old-character halves kept separate.",
        "exactness_argument": "Local members are actual disjointness orbits. The group is transitive on each global cell and preserves disjointness. Nonempty invariant edge graphs between cells are biregular, so capacitated quotient flow lifts uniformly to fractional matching on monomials; integrality gives the same maximum bipartite matching cardinality.",
        "case": [],
    }
    for zero in range(5):
        for one in range(5 - zero):
            pattern = (zero, one, 4 - zero - one)
            for partial_char in PARTIAL_TYPE:
                if (pattern, partial_char) > flip_type(pattern, partial_char):
                    continue
                result["case"].append(one_case(pattern, partial_char))
    result["case_count"] = len(result["case"])
    result["quotient_character_count"] = sum(item["quotient_character_multiplicity"] for item in result["case"])
    result["weighted_source_dimension"] = sum(
        item["quotient_character_multiplicity"] * item["source_dimension"] for item in result["case"]
    )
    assert result["case_count"] == 33
    assert result["quotient_character_count"] == 8**5 // 2
    assert result["weighted_source_dimension"] == math.comb(33, 12)
    result["weighted_forced_support_nullity"] = sum(
        item["quotient_character_multiplicity"] * item["forced_support_nullity"] for item in result["case"]
    )
    result["all_case_support_perfect_matching"] = all(item["forced_support_nullity"] == 0 for item in result["case"])
    result["elapsed_seconds"] = time.perf_counter() - start
    result["max_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["status"] = "complete"
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(json.dumps({
        key: value for key, value in result.items()
        if key in {
            "status", "case_count", "quotient_character_count", "weighted_source_dimension",
            "weighted_forced_support_nullity", "all_case_support_perfect_matching",
            "elapsed_seconds", "max_rss_bytes",
        }
    }), flush=True)


if __name__ == "__main__":
    main()
