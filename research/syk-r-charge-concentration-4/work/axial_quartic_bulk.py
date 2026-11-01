"""Exact symbolic bulk coefficient of the fourth axial Schur order.

Run with: uv run --with sympy python axial_quartic_bulk.py
Both h and the generic bulk auxiliary index m remain symbolic. The displayed
formula applies away from the structural central-star boundary, |m| > 3.
"""

from collections import defaultdict

import sympy as sp

from axial_cubic_normal import (
    act,
    central_projection,
    complementary_inverse,
    h,
    m,
)


def quartic_coefficient(vector):
    inverse = complementary_inverse
    project = central_projection
    terms = [
        (-1, project(act(inverse(act(vector, "V")), "V"))),
        (1, project(act(inverse(act(inverse(act(vector, "T")), "T")), "V"))),
        (1, project(act(inverse(act(inverse(act(vector, "T")), "V")), "T"))),
        (1, project(act(inverse(act(inverse(act(vector, "V")), "T")), "T"))),
        (
            -1,
            project(
                act(
                    inverse(act(inverse(act(inverse(act(vector, "T")), "T")), "T")),
                    "T",
                )
            ),
        ),
    ]
    output = defaultdict(lambda: sp.S.Zero)
    for sign, term in terms:
        for key, value in term.items():
            output[key] += sign * value
    return {
        key: sp.factor(value)
        for key, value in output.items()
        if sp.factor(value) != 0
    }


if __name__ == "__main__":
    result = quartic_coefficient({(sp.S.Zero, m, ()): sp.S.One})
    grouped = defaultdict(dict)
    for (first, second, word), coefficient in result.items():
        if first == 0:
            destination = second
        else:
            destination, coefficient = first, -coefficient
        grouped[destination]["".join(word)] = coefficient
    for destination in sorted(grouped, key=sp.default_sort_key):
        print(f"Destination p_({destination})")
        for word, coefficient in sorted(grouped[destination].items()):
            print(f"  {word}: {coefficient}")
