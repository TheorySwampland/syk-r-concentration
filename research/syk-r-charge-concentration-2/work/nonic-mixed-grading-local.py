"""Exact degree-support gate for the coupled rank-five Fano subgroup.

Two seven-coordinate full Fano gradings are coupled by (v, v), v=1.
All remaining seventeen coordinates are unrestricted.  This is a larger
coefficient family than each proposed mixed rank-ten quotient.
No exterior multiplication matrix or numerical rank is constructed.
"""

from collections import deque
from itertools import product
from math import comb
import json


class Dinic:
    def __init__(self, size):
        self.graph = [[] for _ in range(size)]

    def add(self, u, v, capacity):
        forward = [v, capacity, len(self.graph[v])]
        reverse = [u, 0, len(self.graph[u])]
        self.graph[u].append(forward)
        self.graph[v].append(reverse)

    def flow(self, source, sink):
        result = 0
        size = len(self.graph)
        while True:
            level = [-1] * size
            level[source] = 0
            queue = deque([source])
            while queue:
                u = queue.popleft()
                for v, capacity, _ in self.graph[u]:
                    if capacity and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[sink] < 0:
                return result
            cursor = [0] * size

            def send(u, amount):
                if u == sink:
                    return amount
                while cursor[u] < len(self.graph[u]):
                    edge = self.graph[u][cursor[u]]
                    v, capacity, reverse_index = edge
                    if capacity and level[v] == level[u] + 1:
                        pushed = send(v, min(amount, capacity))
                        if pushed:
                            edge[1] -= pushed
                            self.graph[v][reverse_index][1] += pushed
                            return pushed
                    cursor[u] += 1
                return 0

            while pushed := send(source, 10**30):
                result += pushed

    def reachable(self, source):
        reached = {source}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v, capacity, _ in self.graph[u]:
                if capacity and v not in reached:
                    reached.add(v)
                    queue.append(v)
        return reached


def local_data():
    weight = []
    count = [[0] * 8 for _ in range(8)]
    for mask in range(128):
        character = 0
        for bit in range(7):
            if mask & (1 << bit):
                character ^= bit + 1
        weight.append(character)
        count[character][mask.bit_count()] += 1
    possible = set()
    for source in range(128):
        rest = 127 ^ source
        actor = rest
        while True:
            if weight[actor] in (0, 1):
                target = source | actor
                possible.add(
                    (
                        weight[source],
                        source.bit_count(),
                        weight[target],
                        target.bit_count(),
                    )
                )
            if actor == 0:
                break
            actor = (actor - 1) & rest
    return count, possible


def gate(representative, multiplicity, count, possible):
    sectors = [
        tuple(representative),
        (representative[0] ^ 1, representative[1] ^ 1),
    ]

    def states(total_degree):
        result = []
        for sector, (w1, w2) in enumerate(sectors):
            for d1, d2 in product(range(8), repeat=2):
                free_degree = total_degree - d1 - d2
                if 0 <= free_degree <= 17:
                    dimension = (
                        count[w1][d1]
                        * count[w2][d2]
                        * comb(17, free_degree)
                    )
                    if dimension:
                        result.append(
                            ((sector, d1, d2, free_degree), dimension)
                        )
        return result

    left = states(11)
    right = states(20)
    total = sum(dimension for _, dimension in left)
    assert total == sum(dimension for _, dimension in right)
    left_start, right_start = 1, 1 + len(left)
    sink = right_start + len(right)
    graph = Dinic(sink + 1)
    for i, (_, dimension) in enumerate(left):
        graph.add(0, left_start + i, dimension)
    for j, (_, dimension) in enumerate(right):
        graph.add(right_start + j, sink, dimension)
    edge_count = 0
    for i, ((s, a1, a2, free_in), _) in enumerate(left):
        w1, w2 = sectors[s]
        for j, ((t, b1, b2, free_out), _) in enumerate(right):
            z1, z2 = sectors[t]
            if (
                free_out >= free_in
                and (w1, a1, z1, b1) in possible
                and (w2, a2, z2, b2) in possible
            ):
                graph.add(left_start + i, right_start + j, total + 1)
                edge_count += 1
    matching = graph.flow(0, sink)
    reached = graph.reachable(0)
    cut_left = [
        [list(state), dimension]
        for i, (state, dimension) in enumerate(left)
        if left_start + i in reached
    ]
    cut_right = [
        [list(state), dimension]
        for j, (state, dimension) in enumerate(right)
        if right_start + j in reached
    ]
    assert total - matching == (
        sum(row[1] for row in cut_left)
        - sum(row[1] for row in cut_right)
    )
    return {
        "representative": list(representative),
        "character_orbit_size": multiplicity,
        "source_dimension": total,
        "degree_nodes": [len(left), len(right)],
        "support_edges": edge_count,
        "weighted_matching": matching,
        "forced_kernel": total - matching,
        "cut_source": cut_left,
        "cut_target": cut_right,
    }


if __name__ == "__main__":
    counts, allowed = local_data()
    representatives = [
        ((0, 0), 1),
        ((0, 1), 1),
        ((0, 2), 12),
        ((2, 2), 18),
    ]
    record = {
        "retained_group_rank": 5,
        "free_coordinate_count": 17,
        "method": "integer capacitated matching on exact local degree support",
        "case": [
            gate(rep, multiplicity, counts, allowed)
            for rep, multiplicity in representatives
        ],
    }
    assert sum(row["character_orbit_size"] for row in record["case"]) == 32
    print(json.dumps(record, indent=2))
