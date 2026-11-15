"""Exact sparse-Clifford diagnostic for the new sixth-current Hessian identity."""

import json
from pathlib import Path

from hessian_identity import add, comm, der, mul, proj, scale


def matmul(a, b):
    n = len(a)
    return [[add(*(mul(a[i][k], b[k][j]) for k in range(n)))
             for j in range(n)] for i in range(n)]


def diagnose(support):
    n = max(max(s) for s in support) + 1
    g = {sum(1 << i for i in s): j + 1 for j, s in enumerate(support)}
    d = [der(g, i) for i in range(n)]
    h = [[der(d[i], j) for j in range(n)] for i in range(n)]
    c = [[comm(g, h[i][j]) for j in range(n)] for i in range(n)]
    e = [[comm(g, c[i][j]) for j in range(n)] for i in range(n)]
    x = [comm(g, a) for a in d]
    y = [comm(g, a) for a in x]
    jac = [[proj(der(y[i], j), 6) for j in range(n)] for i in range(n)]
    h3, hc, ch = matmul(matmul(h, h), h), matmul(h, c), matmul(c, h)
    expected = [[proj(add(e[i][j], scale(4, h3[i][j]),
                         scale(-4, ch[i][j]), scale(-2, hc[i][j])), 6)
                 for j in range(n)] for i in range(n)]
    jac_difference = sum(bool(add(jac[i][j], scale(-1, expected[i][j])))
                         for i in range(n) for j in range(n))
    q3 = proj(scale(-1, add(*(mul(a, a) for a in y))), 12)
    grad = proj(scale(-1, add(*(mul(jac[i][j], jac[i][j])
                              for i in range(n) for j in range(n)))), 12)
    f = [[proj(add(e[i][j], scale(4, h3[i][j]),
                   hc[i][j], scale(-1, ch[i][j])), 6)
          for j in range(n)] for i in range(n)]
    u = [[proj(add(hc[i][j], ch[i][j]), 6)
          for j in range(n)] for i in range(n)]
    rhs = proj(add(*(add(mul(f[i][j], f[j][i]),
                          scale(-9, mul(u[i][j], u[j][i])))
                     for i in range(n) for j in range(n))), 12)
    return {"support": support, "degree_six_jacobian_discrepancy": jac_difference,
            "gradient_square_discrepancy": add(q3, scale(-1, grad)),
            "trace_square_discrepancy": add(q3, scale(-1, rhs)),
            "nonzero_degree_twelve_coefficients": len(q3)}


if __name__ == "__main__":
    # Six quartets whose incidence graph is a six-cycle with two free labels per vertex.
    cycle = [[j, (j + 1) % 6, 6 + 2*j, 7 + 2*j] for j in range(6)]
    # Double edge plus four pendant edges, all vertex degrees at most four.
    double = [[0, 1, 2, 3], [0, 1, 4, 5], [2, 6, 7, 8],
              [3, 9, 10, 11], [4, 12, 13, 14], [5, 15, 16, 17]]
    # Triangle with a pendant on each vertex.
    triangle = [[0, 1, 3, 6], [1, 2, 4, 7], [2, 0, 5, 8],
                [3, 9, 10, 11], [4, 12, 13, 14], [5, 15, 16, 17]]
    data = [diagnose(s) for s in (cycle, double, triangle)]
    destination = Path(__file__).parents[1] / "work" / "sixth-hessian-probe.json"
    destination.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))
