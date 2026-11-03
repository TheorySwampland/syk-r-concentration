"""Exact leading-overlap count for the fourth Gaussian chaos of J.

Run with: uv run fourth_chaos_count.py
No third-party package is required.
"""

from fractions import Fraction
from itertools import combinations
import json
from math import factorial
from pathlib import Path


def product(left, right):
    sign = (-1) ** sum(a > b for a in left for b in right)
    return tuple(sorted(set(left) ^ set(right))), sign


def current_coefficient(root, left, right):
    overlap = len(set(left) & set(right))
    if overlap % 2:
        weight = int(root in right) - int(root in left)
    else:
        weight = -2 * int(root in left and root in right)
    if not weight:
        return (), 0
    output, sign = product(left, right)
    output, root_sign = product((root,), output)
    return output, weight * sign * root_sign


def fourth_coefficient(support):
    result = 0
    partitions = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    for first, second in partitions:
        for root in set().union(*map(set, support)):
            left, a = current_coefficient(root, support[first[0]], support[first[1]])
            right, b = current_coefficient(root, support[second[0]], support[second[1]])
            if a and b:
                _, sign = product(left, right)
                _, reverse = product(right, left)
                result += 4 * a * b * (sign + reverse)
    return result


def main():
    edge = list(combinations(range(4), 2))
    total = Fraction(0)
    nonzero = []

    def visit(position, remaining, capacity, multiplicity):
        nonlocal total
        if position == len(edge):
            if remaining:
                return
            support = [[] for _ in range(4)]
            denominator = 1
            label = 0
            for pair, count in zip(edge, multiplicity):
                denominator *= factorial(count)
                for _ in range(count):
                    for vertex in pair:
                        support[vertex].append(label)
                    label += 1
            for vertex, count in enumerate(capacity):
                denominator *= factorial(count)
                for _ in range(count):
                    support[vertex].append(label)
                    label += 1
            support = list(map(tuple, support))
            if len(set(support)) < 4:
                return
            value = fourth_coefficient(support)
            if value:
                total += Fraction(value * value, denominator)
                nonzero.append({
                    "edge_multiplicity": list(multiplicity),
                    "absolute_coefficient": abs(value),
                    "label_denominator": denominator,
                })
            return
        a, b = edge[position]
        for count in range(min(remaining, capacity[a], capacity[b]) + 1):
            next_capacity = capacity.copy()
            next_capacity[a] -= count
            next_capacity[b] -= count
            visit(position + 1, remaining - count, next_capacity, multiplicity + [count])

    visit(0, 4, [4] * 4, [])
    result = {
        "edge_order": edge,
        "nonzero_pattern_count": len(nonzero),
        "labeled_weight_sum": str(total),
        "asymptotic_N4_variance_constant": str(total * 24**3),
        "nonzero_pattern": nonzero,
    }
    assert len(nonzero) == 15
    assert total == Fraction(704, 3)
    assert total * 24**3 == 3244032
    Path(__file__).with_name("fourth-chaos-count.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "nonzero_pattern"}, indent=2))


if __name__ == "__main__":
    main()
