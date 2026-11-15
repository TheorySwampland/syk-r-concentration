"""Exact three-quartet coefficient certificate for the degree-eight current.

Run with uv run --no-project python research/syk-strong-subsystem-eth/work/odd_current_trace.py.
The coefficient convention uses G=sum g_I gamma_I; the SYK minus sign reverses
every cubic coefficient and leaves the squared trace formula unchanged.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
import json
from math import factorial
from pathlib import Path


def clifford_sign(left, right):
    parity = 0
    while left:
        bit = left & -left
        left -= bit
        parity ^= (right & (bit - 1)).bit_count() % 2
    return -1 if parity else 1


def cubic_coefficient(quartets):
    coefficient = 0
    for left, middle, right in permutations(quartets):
        roots = left & right
        while roots:
            root = roots & -roots
            roots -= root
            left_derivative = left ^ root
            right_derivative = right ^ root
            factor = clifford_sign(root, left) * clifford_sign(root, right)
            factor *= (clifford_sign(middle, right_derivative)
                       - clifford_sign(right_derivative, middle))
            coefficient += factor * clifford_sign(left_derivative, middle ^ right_derivative)
    return coefficient


def main():
    total = defaultdict(Fraction)
    records = []
    for ab, ac, bc, abc in product(range(5), repeat=4):
        a, b, c = 4 - ab - ac - abc, 4 - ab - bc - abc, 4 - ac - bc - abc
        if min(a, b, c) < 0 or a + b + c + abc != 8:
            continue
        cells = [a, b, c, ab, ac, bc, abc]
        quartets = [0, 0, 0]
        label = 0
        for mask, count in zip([1, 2, 4, 3, 5, 6, 7], cells):
            for _ in range(count):
                for index in range(3):
                    if mask >> index & 1:
                        quartets[index] |= 1 << label
                label += 1
        if len(set(quartets)) != 3:
            continue
        coefficient = cubic_coefficient(quartets)
        denominator = 6
        for count in cells:
            denominator *= factorial(count)
        term = Fraction(coefficient**2, denominator)
        total[label] += term
        records.append({"venn_cell": cells, "union_size": label,
                        "coefficient": coefficient, "falling_factorial_weight": str(term)})
    assert len(records) == 10
    assert dict(total) == {8: Fraction(6), 9: Fraction(4, 3), 10: Fraction(1, 9)}
    result = {
        "cell_order": ["a", "b", "c", "ab", "ac", "bc", "abc"],
        "normalization": "Multiply coefficient by binom(N,4)^(-3/2)",
        "expected_trace_square": "(N)_8*(N*N-5*N+30)/(9*binom(N,4)^3)",
        "falling_factorial_coefficient": {str(key): str(value) for key, value in sorted(total.items())},
        "case": records,
    }
    Path(__file__).with_name("odd-current-trace.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
