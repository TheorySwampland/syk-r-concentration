"""Exact rational checks of the paper's constants and exterior products."""

from fractions import Fraction as Q
from math import comb, prod


def small_log(y):
    """Bounds from (A.1) on the interval [1, 2]."""
    assert 1 <= y <= 2
    w = (y - 1) / (y + 1)
    lower = 2 * sum(w**j / j for j in range(1, 25, 2))
    return lower, lower + 2 * w**25 / (25 * (1 - w**2))


def logarithm(x):
    x = Q(x)
    assert x >= 1
    m = x.numerator.bit_length() - x.denominator.bit_length()
    if 2**m > x:
        m -= 1
    a, b = small_log(Q(2))
    c, d = small_log(x / 2**m)
    return m * a + c, m * b + d


def check_constant():
    entries = {
        2: 693147, Q(201, 101): 688184, Q(1510, 109): 2628517,
        Q(27, 4): 1909542, 240: 5480638, 302: 5710427,
        Q("2.02"): 703097, 11: 2397895, 906: 6809039,
        3775: 8236155, 10: 2302585, 11 * 32**5: 19726574,
    }
    for x, b in entries.items():
        lo, hi = logarithm(x)
        assert b < 10**6 * lo <= 10**6 * hi < b + 1
    # Spectrum and the geometric bound on consecutive levels.
    u, c, d = Q("0.218"), Q("0.687"), Q("0.246")
    v = Q("3.02")
    assert Q(1) / (Q("1.01") * Q("2.01")) > 2 * d
    assert c * u + d * u**2 > Q("0.16145")
    assert d * u < Q("0.054") < (Q("0.16145") - Q("0.16")) * 300
    assert (u / (3 - u))**2 * (1 + 1 / (1 - u)) < Q(1, 2)
    assert 2 * Q("2.628") - 2 * u / v - c - 2 * d * u > 4
    assert 2 * u * (1 + Q("2.6286")) - u**2 / v - c * u - d * u**2 < Q("1.405")
    assert Q("1.405") + 3 * Q("0.16") - Q("1.909") == -Q("0.024")
    assert logarithm(240)[1] + Q("0.054") < 300 * Q("0.024")
    assert Q(1, 600) < Q("0.024")
    # Correlation, the two-point inequality and the fixed-size comparison.
    assert Q(101, 201) < Q("0.503") < Q("0.53")
    assert Q(2, 3)**5 > Q("0.53")**5 * v
    assert Q("0.057")**4 > Q(1, 10**5) and Q("1.415")**2 > 2
    assert 3 * Q(1, 10**5) + Q("2.415") * (
        Q("2.55") * Q("0.057") + Q("0.51")**2
    ) < Q("0.98")
    # The comparisons at 300 and 1250, and their derivatives thereafter.
    assert (1 + logarithm(302)[1]) / 100 < Q("0.068")
    assert 2 * logarithm(2)[0] > Q("1.38")
    assert logarithm(11)[1] + 4 * logarithm(906)[1] - 48 < -18 < -5 * logarithm(10)[1]
    assert Q(4, 300) < Q("0.16")
    slope = Q("0.068") + Q("0.03") * Q("0.703098") - Q("0.16")
    assert Q("19.726575") + 8 * Q("8.236156") + 1250 * slope < -3
    assert Q(8, 1250) + slope < -Q("0.064")
    print("Appendix A, spectral estimate and rank comparisons passed.")


def comparison(q, s):
    p, n = q + s, 3 * q + 2 * s
    ratio = prod((Q(2 * q + 2 * s - i + 1, q + i) for i in range(1, s + 1)), start=Q(1))
    assert ratio == Q(comb(n, p), comb(n, q))
    assert 1 <= ratio <= Q("2.02")**s
    a = 11 * 32**5 * n**8 * comb(n, s) * ratio**3
    lo, hi = logarithm(a)
    return lo - Q("0.16") * q, hi - Q("0.16") * q


def check_example():
    # Bounds in the final table are expressed in hundredths.
    rows = [(301, 1, 3491, 4313), (701, 3, -379, 457),
            (1001, 8, -617, 174), (1251, 12, -1068, None)]
    for q, s0, b, following in rows:
        accepted = []
        for s in range(q // 100 + 1):
            lo, hi = comparison(q, s)
            assert hi < 0 or lo > 0
            if s <= 1 or hi < 0:
                accepted.append(s)
            if s == s0 or s == s0 + 1:
                bound = b if s == s0 else following
                assert bound is not None and bound < 100 * lo <= 100 * hi < bound + 1
        assert accepted == list(range(s0 + 1))
        print(f"q = {q}, s0 = {s0}, additional N = {3*q+3} to {3*q+2*s0+2}.")
    # Direct integer Euler sums for the two sizes in the significance note.
    q = 301
    for n in (905, 906):
        degrees = list(range(1, n + 1, q))
        index = sum((-1)**i * comb(n, p) for i, p in enumerate(degrees))
        distance = min(abs(2*p - n) for p in degrees)
        center = [p for p in degrees if abs(2*p - n) == distance]
        if n == 905:
            assert center == [302, 603] and index == 0
        else:
            assert degrees == [1, 302, 603, 904] and center == [603]
            assert Q(2 * center[0] - n, 2 * q) == Q(150, 301)
            assert index == n - comb(n, 2) + Q(q, q + 2) * comb(n, 302) > 0
    print("The two example indices and nearest degrees passed.")


def check_projection():
    """Reproduce the small exterior-algebra tables of the three-block lemma."""
    from itertools import combinations, product

    def det(a, b, c):
        return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3] - b[(i+2)%3]*c[(i+1)%3])
                   for i in range(3))

    def wedge(a, b, c):
        # Coordinates efg, zef, zeg, zfg.
        columns = list(zip(a, b, c))
        return tuple(det(columns[i], columns[j], columns[k]) for i, j, k in
                     ((0, 1, 2), (3, 0, 1), (3, 0, 2), (3, 1, 2)))

    def rank(vectors):
        pivots = {}
        for vector in vectors:
            v = list(map(Q, vector))
            for i, x in enumerate(v):
                if not x:
                    continue
                if i not in pivots:
                    pivots[i] = [a/x for a in v]
                    break
                for j, y in enumerate(pivots[i]):
                    v[j] -= x*y
        return len(pivots)

    def position(row, coordinates):
        return (0,)*(4*row) + coordinates + (0,)*(8-4*row)

    e, f, g, z = basis = [tuple(int(i==j) for j in range(4)) for i in range(4)]
    pair = [(0, 1), (0, 2), (1, 2)]
    d = [[0, 3, 6], [3, 0, 1], [6, 1, 0]]

    def ell(i, j, signs=(1, 1, 1)):
        return tuple(signs[i]*a + signs[j]*b + d[i][j]*c
                     for a, b, c in zip(basis[i], basis[j], z))

    for signs in product((0, 1), repeat=3):
        assert rank([ell(i, j, signs) for i, j in pair]) == min(3, sum(signs)+1)
    principal = [sum((wedge(ell(i, j), u, v) for i, j in pair), ())
                 for u, v in combinations(basis, 2)]
    double = [position(h, wedge(z, basis[i], basis[j])) for h, (i, j) in enumerate(pair)]
    single = [position(0, wedge(z, e, ell(1, 2))),
              position(2, wedge(z, f, ell(0, 2))),
              position(1, wedge(z, g, ell(0, 1)))]
    assert rank(principal + single + double) == 12

    # The displayed functionals, doubled, in row order 12, 13, 23.
    functional = [(9, 0, -1), (-1, 0, 1), (1, 0, -1), (-2, 0, 0),
                  (3, 7, 0), (0, -2, 0), (1, 1, 0), (-1, -1, 0),
                  (0, 6, -4), (0, -1, 1), (0, 0, -2), (0, -1, 1)]

    def evaluate(column):
        return tuple(sum(x*y for x, y in zip(column, line)) for line in zip(*functional))

    assert all(evaluate(v) == (0, 0, 0) for v in principal + single)
    table = []
    for h, (i, j) in enumerate(pair):
        k = 3-i-j
        a, b, c = basis[i], basis[j], basis[k]
        cols = (wedge(a, b, c), wedge(a, ell(j, k), c), wedge(b, ell(i, k), c))
        table.append([evaluate(position(h, v)) for v in cols])
    assert table == [[(9, 0, -1), (8, 0, 0), (3, 0, 1)],
                     [(-3, -7, 0), (-3, -5, 0), (0, 4, 0)],
                     [(0, 6, -4), (0, 0, 2), (0, -6, -2)]]
    assert all(abs(det(*choice)) >= 24-18 for choice in product(*table))
    print("Three-block lemma, six independent classes and 27 determinants passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions to run these checks.")
    check_constant()
    check_example()
    check_projection()
