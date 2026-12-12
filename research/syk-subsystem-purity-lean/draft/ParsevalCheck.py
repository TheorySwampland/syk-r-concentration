"""Finite sign check for the local X,L trace identities.

Run with uv run --no-project draft/ParsevalCheck.py from the unit root.
Every value in this small test is a Gaussian integer or a dyadic rational
of modest size, exactly representable in binary floating point. No randomness
or external package is used. This is a check of conventions, not a proof.
"""
from itertools import combinations, product


def add(a, b, sign=1):
    return [[x + sign*y for x, y in zip(r, t)] for r, t in zip(a, b)]


def scale(k, a):
    return [[k*x for x in r] for r in a]


def mul(a, b):
    cols = tuple(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def adj(a):
    return [[z.conjugate() for z in col] for col in zip(*a)]


def pair(a, b):
    return sum(x*y for r, t in zip(a, zip(*b)) for x, y in zip(r, t))


def test(m):
    d, n = 1 << m, 2*m
    words = list(product((0, 1), repeat=m))
    g = []
    for a in range(n):
        t, odd = divmod(a, 2)
        ga = [[0 for _ in words] for _ in words]
        for j, x in enumerate(words):
            y = list(x)
            y[t] = 1-x[t]
            ga[words.index(tuple(y))][j] = (-1)**sum(x[:t])*(1j*(-1)**x[t] if odd else 1)
        g.append(ga)
    # Positive semidefinite Gram matrix before parity averaging.
    a = [[complex((u*3+v*7+u*v) % 11-5, (u*7+v*5+u*v) % 13-6)
          for u in range(d)] for v in range(d)]
    b = mul(a, adj(a))
    for u, v in product(range(d), repeat=2):
        if (sum(words[u])-sum(words[v])) % 2:
            b[u][v] = 0
    c = [scale(0.5, add(mul(t, b), mul(b, t), -1)) for t in g]
    sset = [k for r in range(n+1) for k in combinations(range(n), r)]
    identity = [[int(i == j) for j in range(d)] for i in range(d)]
    w = {(): identity}
    for k in sset[1:]:
        w[k] = mul(g[k[0]], w[k[1:]])

    def f(k):
        if len(k) % 2 or len(set(k)) < len(k):
            return 0
        inversions = sum(x > y for t, x in enumerate(k) for y in k[t+1:])
        z = (1j ** (len(k)//2)) * (-1)**inversions * pair(b, w[tuple(sorted(k))])
        assert z.imag == 0
        return int(z.real)

    norm = sum(f(k)**2 for k in sset)
    assert norm == d*pair(b, b)
    for i in range(n):
        xi = sum(f(k)**2 for k in sset if i in k)
        assert norm - 2*xi == d*pair(b, mul(g[i], mul(b, g[i])))
        for j in range(n):
            x = sum(f((i,)+k)*f((j,)+k) for k in sset)
            ell = sum(f((j,i)+k)*f(k) for k in sset)
            nj = scale(0.5, add(mul(g[i], c[j]), mul(c[j], g[i])))
            assert x == d*pair(adj(c[i]), c[j])
            if i == j:
                assert x == xi
            assert 1j*ell == d*pair(b, nj)
    return n*n


if __name__ == "__main__":
    count = sum(test(m) for m in range(1, 4))
    print(f"m = 1, 2, 3 passed. {count} ordered entries for each of X and L.")
