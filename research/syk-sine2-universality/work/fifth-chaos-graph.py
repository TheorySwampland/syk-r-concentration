"""Exact five-vertex contraction count; run with uv run <this-file>."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial


EDGES = tuple(combinations(range(5), 2))
PERMUTATIONS = tuple(permutations(range(5)))


@lru_cache(maxsize=None)
def symmetrization(odd_edge_mask: int) -> Fraction:
    signed_sum = 0
    for permutation in PERMUTATIONS:
        position = {vertex: index for index, vertex in enumerate(permutation)}
        inversions = sum(
            bool((odd_edge_mask >> index) & 1) and position[left] > position[right]
            for index, (left, right) in enumerate(EDGES)
        )
        signed_sum += (-1) ** inversions
    return Fraction(signed_sum, factorial(5))


def is_connected(multiplicity: tuple[int, ...]) -> bool:
    reached = {0}
    while True:
        enlarged = reached.copy()
        for (left, right), count in zip(EDGES, multiplicity):
            if count and left in reached:
                enlarged.add(right)
            if count and right in reached:
                enlarged.add(left)
        if enlarged == reached:
            return len(reached) == 5
        reached = enlarged


def enumerate_graphs(edge_index=0, remaining=(4,) * 5, multiplicity=()):
    if edge_index == len(EDGES):
        if not any(remaining):
            yield multiplicity
        return
    left, right = EDGES[edge_index]
    for count in range(min(remaining[left], remaining[right]) + 1):
        updated = list(remaining)
        updated[left] -= count
        updated[right] -= count
        if any(
            degree and not any(vertex in edge for edge in EDGES[edge_index + 1 :])
            for vertex, degree in enumerate(updated)
        ):
            continue
        yield from enumerate_graphs(
            edge_index + 1, tuple(updated), multiplicity + (count,)
        )


def main() -> None:
    grouped = {}
    graph_count = 0
    for multiplicity in enumerate_graphs():
        graph_count += 1
        mask = sum((count % 2) << index for index, count in enumerate(multiplicity))
        signed_coefficient = symmetrization(mask)
        denominator = 1
        for count in multiplicity:
            denominator *= factorial(count)
        key = (is_connected(multiplicity), signed_coefficient)
        count, weight = grouped.get(key, (0, Fraction(0)))
        grouped[key] = (
            count + 1,
            weight + signed_coefficient**2 / denominator,
        )
    print("graph_count", graph_count)
    for key, value in sorted(grouped.items()):
        print(key, value)
    total = sum(value[1] for value in grouped.values())
    connected = sum(value[1] for key, value in grouped.items() if key[0])
    disconnected = total - connected
    print("weighted total", total)
    print("weighted connected", connected)
    print("weighted disconnected", disconnected)
    print("N^-6 total constant", 24**5 * total)
    print("N^-6 connected constant", 24**5 * connected)
    print("N^-6 disconnected constant", 24**5 * disconnected)


if __name__ == "__main__":
    main()
