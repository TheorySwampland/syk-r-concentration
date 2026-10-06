"""Small exact checks of new coefficient formulas; no multiplication matrices."""

from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial
import json
from pathlib import Path


def sign(left, right):
    return (-1) ** sum(a > b for a in left for b in right)


def wedge(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if set(a).isdisjoint(b):
                key = tuple(sorted(a + b))
                out[key] = out.get(key, Q(0)) + sign(a, b) * ca * cb
    return {a: c for a, c in out.items() if c}


def generator(form, n, raising):
    out = {}
    for indices, coefficient in form.items():
        for at, old in enumerate(indices):
            new = old + (1 if raising else -1)
            if not 0 <= new <= n or new in indices:
                continue
            factor = -(old + 1) if raising else -(n - old + 1)
            key = tuple(indices[:at]) + (new,) + tuple(indices[at + 1:])
            assert tuple(sorted(key)) == key
            out[key] = out.get(key, Q(0)) + coefficient * factor
    return {a: c for a, c in out.items() if c}


def projected_seed(n):
    raised = {(0, 1, n - 1, n): Q(1)}
    out = dict(raised)
    for j in range(1, 2 * n - 5):
        raised = generator(raised, n, True)
        returned = raised
        for _ in range(j):
            returned = generator(returned, n, False)
        factor = Q((-1) ** j, factorial(j) * factorial(j + 1))
        for a, c in returned.items():
            out[a] = out.get(a, Q(0)) + factor * c
    return {a: c for a, c in out.items() if c}


def correction_coefficient(n, indices):
    if sum(indices) != 2 * n:
        return Q(0)
    a, b, c, d = indices
    return Q(2, 2 * n - 1) * (
        Q((-1) ** (a + b + 1) * (b - a) * (d - c), comb(2 * n - 2, a + b - 1))
        - Q((-1) ** (a + c + 1) * (c - a) * (d - b), comb(2 * n - 2, a + c - 1))
        + Q((-1) ** (a + d + 1) * (d - a) * (c - b), comb(2 * n - 2, a + d - 1))
    )


def casimir(n):
    g = [Q((-1) ** i, comb(n, i)) for i in range(n + 1)]
    h = {(a, b): (n - 2 * a) * g[a] for a, b in combinations(range(n + 1), 2) if a + b == n}
    e = {(a, b): -(n - a + 1) * g[a] for a, b in combinations(range(n + 1), 2) if a + b == n + 1}
    f = {(a, b): -(a + 1) * g[a] for a, b in combinations(range(n + 1), 2) if a + b == n - 1}
    out = wedge(h, h)
    for a, c in wedge(e, f).items():
        out[a] = out.get(a, Q(0)) + 4 * c
    return {a: c for a, c in out.items() if c}


def laughlin_coefficient(target):
    q = len(target)
    out = {(0,) * q: 1}
    for a, b in combinations(range(q), 2):
        new = {}
        for exponent, coefficient in out.items():
            for r in range(4):
                key = list(exponent)
                key[a] += r
                key[b] += 3 - r
                if any(x > bound for x, bound in zip(key, target)):
                    continue
                key = tuple(key)
                new[key] = new.get(key, 0) + coefficient * (-1) ** r * comb(3, r)
        out = {a: c for a, c in new.items() if c}
    return out.get(tuple(target), 0)


def main():
    report = {"purpose": "Exact new coefficient formula checks only; no rank or determinant computation", "projector_checks": [], "laughlin_comparison": []}
    for n in (6, 12):
        direct = projected_seed(n)
        closed = {indices: correction_coefficient(n, indices) for indices in combinations(range(n + 1), 4)}
        closed = {a: c for a, c in closed.items() if c}
        assert direct == closed
        report["projector_checks"].append({"n": n, "coefficient_count": len(closed), "all_equal": True})
    for n, k, targets in (
        (6, 1, ((0, 3, 6), (1, 2, 6))),
        (12, 2, ((0, 3, 6, 9, 12), (0, 3, 7, 8, 12), (0, 4, 5, 9, 12), (1, 2, 6, 9, 12))),
    ):
        phi = casimir(n)
        power = {(): Q(1)}
        for _ in range(k):
            power = wedge(power, phi)
        for indices in targets:
            complement = tuple(i for i in range(n + 1) if i not in indices)
            dual = sign(indices, complement) * power.get(complement, Q(0))
            laughlin = laughlin_coefficient(indices)
            report["laughlin_comparison"].append({"n": n, "power": k, "index": indices, "casimir_dual_coefficient": str(dual), "laughlin_coefficient": laughlin, "ratio": str(dual / laughlin) if laughlin else None})
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
