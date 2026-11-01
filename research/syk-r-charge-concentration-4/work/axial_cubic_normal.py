"""Exact symbolic auxiliary path sum for the cubic axial Schur coefficient.

Run with: uv run --with sympy python axial_cubic_normal.py
The physical spin h remains symbolic. The four fixed indices are the
structural central-star boundary, not a list of physical parameter instances.
"""

from collections import defaultdict

import sympy as sp


h, m = sp.symbols("h m", integer=True)


def add_term(output, first, second, word, coefficient):
    first, second = sp.simplify(first), sp.simplify(second)
    if first == second or coefficient == 0:
        return
    if sp.default_sort_key(first) > sp.default_sort_key(second):
        first, second, coefficient = second, first, -coefficient
    output[(first, second, word)] += coefficient


def act(vector, kind):
    output = defaultdict(lambda: sp.S.Zero)
    for (i, j, word), amplitude in vector.items():
        if kind == "T":
            terms = [
                (i - 1, j, "A", 2 * j * (h + i)),
                (i, j - 1, "A", 2 * i * (h + j)),
                (i + 1, j, "B", -2 * j * (h - i)),
                (i, j + 1, "B", -2 * i * (h - j)),
            ]
        else:
            terms = [
                (i - 1, j - 1, "X", (h + i) * (h + j)),
                (i - 1, j + 1, "C", -(h + i) * (h - j)),
                (i + 1, j - 1, "C", -(h - i) * (h + j)),
                (i + 1, j + 1, "Z", (h - i) * (h - j)),
            ]
        for first, second, letter, coefficient in terms:
            add_term(
                output, first, second, (letter,) + word, amplitude * coefficient
            )
    return {key: sp.factor(value) for key, value in output.items() if value != 0}


def complementary_inverse(vector):
    return {
        key: sp.factor(value / (4 * key[0] * key[1]))
        for key, value in vector.items()
        if key[0] != 0 and key[1] != 0
    }


def central_projection(vector):
    return {
        key: value
        for key, value in vector.items()
        if key[0] == 0 or key[1] == 0
    }


def cubic_coefficient(vector):
    inverse = complementary_inverse
    project = central_projection
    terms = [
        (-1, project(act(inverse(act(vector, "T")), "V"))),
        (-1, project(act(inverse(act(vector, "V")), "T"))),
        (1, project(act(inverse(act(inverse(act(vector, "T")), "T")), "T"))),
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
    for index in (m, 2, 1, -1, -2):
        print(f"Source p_{index}")
        result = cubic_coefficient({(sp.S.Zero, sp.sympify(index), ()): sp.S.One})
        oriented = []
        for (first, second, word), coefficient in result.items():
            if first == 0:
                destination = second
            else:
                destination, coefficient = first, -coefficient
            oriented.append((destination, word, coefficient))
        for destination, word, coefficient in sorted(oriented, key=sp.default_sort_key):
            print(f"  p_{destination}: {''.join(word)} * ({coefficient})")
