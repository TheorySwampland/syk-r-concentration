from itertools import combinations, product
from random import Random


def mul(a, b):
    c = {}
    for x, v in a.items():
        for y, w in b.items():
            sign = 1
            z = x
            while z:
                bit = z & -z
                if (y & (bit - 1)).bit_count() % 2:
                    sign = -sign
                z -= bit
            k = x ^ y
            c[k] = c.get(k, 0) + sign * v * w
    return {k: v for k, v in c.items() if v}


def add(*args):
    c = {}
    for a in args:
        for k, v in a.items():
            c[k] = c.get(k, 0) + v
    return {k: v for k, v in c.items() if v}


def scale(c, a):
    return {k: c * v for k, v in a.items()}


def comm(a, b):
    return add(mul(a, b), scale(-1, mul(b, a)))


def proj(a, degree):
    return {k: v for k, v in a.items() if k.bit_count() == degree}


def der(a, i):
    bit = 1 << i
    return {k ^ bit: (-1) ** (k & (bit - 1)).bit_count() * v for k, v in a.items() if k & bit}


def calc(g, n):
    d = [der(g, i) for i in range(n)]
    h = [[der(d[i], j) for j in range(n)] for i in range(n)]
    h2 = [[add(*(mul(h[i][k], h[k][j]) for k in range(n))) for j in range(n)] for i in range(n)]
    trace4 = add(*(mul(h2[i][j], h2[j][i]) for i in range(n) for j in range(n)))
    x = [comm(g, di) for di in d]
    j = add(*(mul(xi, xi) for xi in x))
    r = proj(mul(g, g), 4)
    adr = comm(g, comm(g, r))
    return {"j": j, "t": trace4, "a": adr}


if __name__ == "__main__":
    patterns = {
        "cycle": [[0,3,4,5],[0,1,6,7],[1,2,8,9],[2,3,10,11]],
        "double_pendant": [[0,1,2,4],[0,1,3,5],[2,6,7,8],[3,9,10,11]],
        "double_both_same": [[0,1,2,3],[0,1,4,5],[2,6,7,8],[3,9,10,11]],
        "double_chain": [[0,1,2,4],[0,1,5,6],[2,3,7,8],[3,9,10,11]],
        "triple_pendant": [[0,1,2,3],[0,1,2,4],[3,5,6,7],[8,9,10,11]],
        "double_matching": [[0,1,4,5],[0,1,6,7],[2,3,8,9],[2,3,10,11]],
    }
    for label, supp in patterns.items():
        masks = [sum(1 << i for i in inds) for inds in supp]
        accum = {name: {} for name in ["j","t","a"]}
        for signs in product([-1,1], repeat=4):
            out = calc(dict(zip(masks,signs)), 12)
            multiplier = signs[0]*signs[1]*signs[2]*signs[3]
            for name in accum:
                accum[name] = add(accum[name],scale(multiplier,proj(out[name],8)))
        print(label, {name: {k: v//16 for k,v in val.items()} for name,val in accum.items()})
