"""Exact region-degree support Hall gate, using permutation-orbit compression."""

from collections import Counter, deque
from functools import lru_cache
from itertools import product
from json import dumps
from math import factorial
from pathlib import Path


def charge(mask):
    value = 0
    for i in range(7):
        if mask >> i & 1:
            value ^= i + 1
    return value


LOCAL = Counter((charge(mask), mask.bit_count()) for mask in range(128))
ADJACENCY = {
    (charge(left), charge(right), left.bit_count(), right.bit_count())
    for left in range(128)
    for right in range(128)
    if not (left & right)
}


@lru_cache(None)
def group_configuration(count, local_charge):
    degree = [i for i in range(8) if LOCAL[local_charge, i]]
    result = []

    def build(position, remaining, histogram):
        if position == len(degree):
            if remaining:
                return
            total = sum(i * histogram[i] for i in range(8))
            if total > 12:
                return
            weight = factorial(count)
            for i in range(8):
                weight //= factorial(histogram[i])
            for i in degree:
                weight *= LOCAL[local_charge, i] ** histogram[i]
            result.append((tuple(histogram), total, weight))
            return
        i = degree[position]
        for number in range(remaining + 1):
            histogram[i] = number
            build(position + 1, remaining - number, histogram)
        histogram[i] = 0

    build(0, count, [0] * 8)
    return tuple(result)


@lru_cache(None)
def group_adjacent(left, right, left_charge, right_charge):
    """Existence of a degree matching within one coordinate-permutation group."""
    left_degree = tuple(i for i, count in enumerate(left) for _ in range(count))
    right_degree = tuple(i for i, count in enumerate(right) for _ in range(count))
    if len(left_degree) != len(right_degree):
        return False
    # At most five blocks: exact bitmask matching is tiny.
    reachable = {0}
    for i in left_degree:
        following = set()
        for mask in reachable:
            for j, value in enumerate(right_degree):
                if not (mask >> j & 1) and (left_charge, right_charge, i, value) in ADJACENCY:
                    following.add(mask | (1 << j))
        reachable = following
        if not reachable:
            return False
    return bool(reachable)


class Dinic:
    def __init__(self, size):
        self.graph = [[] for _ in range(size)]

    def add(self, source, target, capacity):
        self.graph[source].append([target, capacity, len(self.graph[target])])
        self.graph[target].append([source, 0, len(self.graph[source]) - 1])

    def flow(self, source, sink):
        value = 0
        while True:
            distance = [-1] * len(self.graph)
            distance[source] = 0
            queue = deque([source])
            while queue:
                node = queue.popleft()
                for target, capacity, _ in self.graph[node]:
                    if capacity and distance[target] < 0:
                        distance[target] = distance[node] + 1
                        queue.append(target)
            if distance[sink] < 0:
                return value
            position = [0] * len(self.graph)

            def push(node, amount):
                if node == sink:
                    return amount
                while position[node] < len(self.graph[node]):
                    edge = self.graph[node][position[node]]
                    target, capacity, reverse = edge
                    if capacity and distance[target] == distance[node] + 1:
                        sent = push(target, min(amount, capacity))
                        if sent:
                            edge[1] -= sent
                            self.graph[target][reverse][1] += sent
                            return sent
                    position[node] += 1
                return 0

            while sent := push(source, 10**30):
                value += sent

    def reachable(self, source):
        result = {source}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            for target, capacity, _ in self.graph[node]:
                if capacity and target not in result:
                    result.add(target)
                    queue.append(target)
        return result


def cells(pattern, halves=(0, 1)):
    result = []
    for half in halves:
        local_charge = tuple(value ^ half for value in (0, 1, 2))
        for config in product(*(
            group_configuration(count, value)
            for count, value in zip(pattern, local_charge)
        )):
            if sum(item[1] for item in config) != 12:
                continue
            weight = 1
            for item in config:
                weight *= item[2]
            result.append({
                "half": half,
                "degree_histogram": tuple(item[0] for item in config),
                "weight": weight,
            })
    return result


def adjacent(left, right):
    for index, value in enumerate((0, 1, 2)):
        if not group_adjacent(
            left["degree_histogram"][index],
            right["degree_histogram"][index],
            value ^ left["half"],
            value ^ right["half"],
        ):
            return False
    return True


def one_case(pattern, halves=(0, 1)):
    cell = cells(pattern, halves)
    number = len(cell)
    total = sum(item["weight"] for item in cell)
    source, sink = 2 * number, 2 * number + 1
    network = Dinic(2 * number + 2)
    neighbor = []
    for i, item in enumerate(cell):
        network.add(source, i, item["weight"])
        network.add(number + i, sink, item["weight"])
        row = []
        for j, other in enumerate(cell):
            if adjacent(item, other):
                row.append(j)
                network.add(i, number + j, total + 1)
        neighbor.append(row)
    maximum = network.flow(source, sink)
    result = {
        "pattern_n0_n1_nO": pattern,
        "old_character_halves": halves,
        "permutation_cell_count": number,
        "source_dimension": total,
        "support_edge_count": sum(map(len, neighbor)),
        "maximum_support_rank": maximum,
        "forced_raw_nullity": total - maximum,
    }
    if maximum != total:
        reached = network.reachable(source)
        cut = [i for i in range(number) if i in reached]
        near = sorted({j for i in cut for j in neighbor[i]})
        result["cut_source_dimension"] = sum(cell[i]["weight"] for i in cut)
        result["cut_neighbor_dimension"] = sum(cell[i]["weight"] for i in near)
        result["cut_source_cell"] = [cell[i] for i in cut]
        result["cut_neighbor_cell"] = [cell[i] for i in near]
    print(dumps({k: v for k, v in result.items() if not k.endswith("_cell")}), flush=True)
    return result


def main():
    result = []
    for number_zero in range(6):
        for number_one in range(number_zero, 6 - number_zero):
            number_other = 5 - number_zero - number_one
            if number_other < 0:
                continue
            result.append(one_case((number_zero, number_one, number_other)))
    output = {
        "q": 11,
        "n": 35,
        "p": 12,
        "pairing": "symmetric",
        "scope": "Exact Hall gate for region-degree cells, not physical matrix rank.",
        "permutation_compression": "Average over permutations preserving the 0/1/O positions.",
        "case": result,
        "unmixed_old_G15_case": [
            one_case((5 - number_nonzero, number_nonzero, 0), (0,))
            for number_nonzero in range(6)
        ],
    }
    Path(__file__).with_suffix(".json").write_text(dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
