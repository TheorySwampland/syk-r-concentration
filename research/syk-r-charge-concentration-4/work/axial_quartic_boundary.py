"""Exact fourth-order structural central-star boundary, symbolic in h.

Run with: uv run --with sympy python axial_quartic_boundary.py
The indices ±1, ±2, ±3 are structural auxiliary boundaries. No physical h
value is substituted, and no finite physical rank is computed.
"""

from collections import defaultdict

import sympy as sp

from axial_quartic_bulk import quartic_coefficient


if __name__ == "__main__":
    for index in (1, 2, 3, -1, -2, -3):
        print(f"Source p_{index}")
        result = quartic_coefficient(
            {(sp.S.Zero, sp.Integer(index), ()): sp.S.One}
        )
        grouped = defaultdict(dict)
        for (first, second, word), coefficient in result.items():
            if first == 0:
                destination = second
            else:
                destination, coefficient = first, -coefficient
            grouped[destination]["".join(word)] = coefficient
        for destination in sorted(grouped):
            print(f"  Destination p_{destination}")
            for word, coefficient in sorted(grouped[destination].items()):
                print(f"    {word}: {coefficient}")
