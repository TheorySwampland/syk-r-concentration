"""Exact character orbit census for a four-charge five-block family.

This enumerates 8192 quotient characters, never exterior monomial bases.
Each invocation handles one w representative and stops after 28 seconds.
"""

from __future__ import annotations

import argparse
import json
import resource
import signal
import sys
import time
from collections import deque
from itertools import permutations, product
from pathlib import Path


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
V = (1, 1, 1, 1, 3)
IDENTITY = tuple(range(8))


def linear_map(columns: tuple[int, int, int]) -> tuple[int, ...]:
    return tuple(
        (columns[0] if x & 1 else 0)
        ^ (columns[1] if x & 2 else 0)
        ^ (columns[2] if x & 4 else 0)
        for x in range(8)
    )


GL = sorted({
    mapping
    for columns in product(range(1, 8), repeat=3)
    if len(set(mapping := linear_map(columns))) == 8
})
PARTIAL_GROUP = [mapping for mapping in GL if {mapping[1], mapping[2]} == {1, 2}]
GL2 = [
    (a, b, c, d) for a, b, c, d in product((0, 1), repeat=4)
    if (a * d) ^ (b * c)
]
assert len(GL) == 168 and len(PARTIAL_GROUP) == 8 and len(GL2) == 6


def pack(vector: tuple[int, ...]) -> int:
    return sum(value << (3 * index) for index, value in enumerate(vector))


def unpack(value: int) -> tuple[int, ...]:
    return tuple((value >> (3 * index)) & 7 for index in range(5))


def local_generators(group: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    """Greedy exact generation of a local group of order at most 24."""
    result = []
    closure = {IDENTITY}
    for mapping in group:
        if mapping in closure:
            continue
        result.append(mapping)
        queue = deque(closure)
        while queue:
            old = queue.popleft()
            for generator in result:
                new = tuple(generator[old[x]] for x in range(8))
                if new not in closure:
                    closure.add(new)
                    queue.append(new)
    assert closure == set(group)
    return result


def normalizer_generators(w: tuple[int, ...]) -> tuple[list[dict], list[dict], list[int]]:
    """Generate the full W-normalizer in the specified block coordinate group."""
    generator = []
    local_order = []
    for block in range(5):
        allowed = GL if block < 4 else PARTIAL_GROUP
        group = [
            mapping for mapping in allowed
            if mapping[V[block]] == V[block] and mapping[w[block]] == w[block]
        ]
        local_order.append(len(group))
        for mapping in local_generators(group):
            local = [IDENTITY] * 5
            local[block] = mapping
            generator.append({
                "kind": "local_pointwise_stabilizer",
                "source_block_by_target": list(range(5)),
                "local_label_map_by_target": local,
            })

    # Kernel block permutations are products of permutations among equal pairs.
    for value in sorted(set(w[:4])):
        block = [index for index in range(4) if w[index] == value]
        for first, second in zip(block, block[1:]):
            source = list(range(5))
            source[first], source[second] = source[second], source[first]
            generator.append({
                "kind": "equal_pair_block_transposition",
                "source_block_by_target": source,
                "local_label_map_by_target": [IDENTITY] * 5,
            })

    # A chosen lift of every admissible A, together with the kernel above,
    # generates the complete inverse image of the GL(2,2) action on W.
    admissible = []
    for a, b, c, d in GL2:
        target_v = tuple((a * V[i]) ^ (b * w[i]) for i in range(5))
        target_w = tuple((c * V[i]) ^ (d * w[i]) for i in range(5))
        partial = next((
            mapping for mapping in PARTIAL_GROUP
            if mapping[V[4]] == target_v[4] and mapping[w[4]] == target_w[4]
        ), None)
        if partial is None:
            continue
        lift = None
        for permutation in permutations(range(4)):
            local = []
            for target, source in enumerate(permutation):
                mapping = next((
                    candidate for candidate in GL
                    if candidate[V[source]] == target_v[target]
                    and candidate[w[source]] == target_w[target]
                ), None)
                if mapping is None:
                    break
                local.append(mapping)
            if len(local) == 4:
                lift = {
                    "kind": "generator_change_lift",
                    "generator_change_matrix": [[a, b], [c, d]],
                    "source_block_by_target": list(permutation) + [4],
                    "local_label_map_by_target": local + [partial],
                }
                break
        if lift is not None:
            admissible.append(lift)
            if (a, b, c, d) != (1, 0, 0, 1):
                generator.append(lift)
    assert 1 <= len(admissible) <= 2
    return generator, admissible, local_order


class DisjointSet:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.size = [1] * size

    def find(self, node: int) -> int:
        root = node
        while root != self.parent[root]:
            root = self.parent[root]
        while node != root:
            following = self.parent[node]
            self.parent[node] = root
            node = following
        return root

    def union(self, first: int, second: int) -> None:
        first, second = self.find(first), self.find(second)
        if first == second:
            return
        if self.size[first] < self.size[second]:
            first, second = second, first
        self.parent[second] = first
        self.size[first] += self.size[second]


def census(w: tuple[int, ...]) -> dict:
    start = time.perf_counter()
    zero = (0, 0, 0, 0, 0)
    span = (zero, V, w, tuple(a ^ b for a, b in zip(V, w, strict=True)))
    assert len(set(span)) == 4
    packed_span = tuple(map(pack, span))
    representative = []
    quotient_index = [-1] * (1 << 15)
    for value in range(1 << 15):
        if quotient_index[value] >= 0:
            continue
        index = len(representative)
        representative.append(value)
        for offset in packed_span:
            quotient_index[value ^ offset] = index
    assert len(representative) == 8192
    generator, admissible, local_order = normalizer_generators(w)
    orbit = DisjointSet(len(representative))
    for action in generator:
        source = action["source_block_by_target"]
        maps = action["local_label_map_by_target"]
        lookup = [[maps[target][x] << (3 * target) for x in range(8)] for target in range(5)]
        shift = [3 * index for index in source]
        for index, value in enumerate(representative):
            image = (
                lookup[0][(value >> shift[0]) & 7]
                | lookup[1][(value >> shift[1]) & 7]
                | lookup[2][(value >> shift[2]) & 7]
                | lookup[3][(value >> shift[3]) & 7]
                | lookup[4][(value >> shift[4]) & 7]
            )
            orbit.union(index, quotient_index[image])
    record = {}
    for index, value in enumerate(representative):
        root = orbit.find(index)
        if root not in record:
            record[root] = {"representative": unpack(value), "multiplicity": 0}
        record[root]["multiplicity"] += 1
    records = sorted(record.values(), key=lambda item: pack(item["representative"]))
    assert sum(item["multiplicity"] for item in records) == 8192
    return {
        "scope": "Exact quotient-character orbit count; no exterior basis, wall dimensions, star arrays, Hall graph, coefficient matrix, or physical rank.",
        "q": 9,
        "n": 33,
        "p": 12,
        "v": V,
        "w": w,
        "span": span,
        "top_old_character": [0, 0, 0, 0, 3],
        "coefficient_coset": "top_old_character + span",
        "coordinate_group": "GL(3,2)^4 semidirect S4 on four full Fano blocks, times the order-eight GL(3,2) stabilizer of the unordered deleted pair {1,2} on the partial block.",
        "normalizer": "Full stabilizer of span{v,w} inside the stated coordinate group. The top old character is fixed by that entire coordinate group, so this normalizer preserves the coefficient coset.",
        "generator_proof": "The kernel of the action on span{v,w} is generated by the five local pointwise stabilizers and transpositions of full blocks having identical ordered generator pairs. Every possible GL(2,2) action is tested against all full-block permutations and all local maps. One lift of each admissible action, together with the kernel, generates the complete normalizer.",
        "quotient_action": "A character is represented by the least packed integer in its four-element span coset. The orbits are the exact equivalence closure under the displayed normalizer generators.",
        "packing": "Five three-bit labels, block zero in the least significant bits.",
        "local_pointwise_stabilizer_order": local_order,
        "admissible_generator_change": [
            action["generator_change_matrix"] for action in admissible
        ],
        "normalizer_generator": generator,
        "quotient_character_count": 8192,
        "orbit_count": len(records),
        "orbit": records,
        "elapsed_seconds": time.perf_counter() - start,
        "max_rss_bytes": (
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            * (1 if sys.platform == "darwin" else 1024)
        ),
        "status": "complete",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--w", required=True, help="Five comma-separated labels; first four in {0,1,2}, last in {0,1,3,4}.")
    parser.add_argument("--output", required=True, type=Path)
    argument = parser.parse_args()
    w = tuple(map(int, argument.w.split(",")))
    assert len(w) == 5 and all(value in (0, 1, 2) for value in w[:4]) and w[4] in (0, 1, 3, 4)
    output = argument.output.resolve()
    assert output.parent == WORK and output.name.startswith("nonic-five-fano-33-four-charge-orbit")
    signal.alarm(28)
    # RSS, rather than virtual address space, is the stated memory budget.
    # All arrays below have fewer than 32769 small entries.
    result = census(w)
    assert result["max_rss_bytes"] < 256 * 1024**2
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        key: result[key]
        for key in (
            "w", "orbit_count", "quotient_character_count",
            "admissible_generator_change", "elapsed_seconds", "max_rss_bytes", "status",
        )
    }), flush=True)


if __name__ == "__main__":
    main()
