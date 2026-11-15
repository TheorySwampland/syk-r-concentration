"""Exact Clifford contraction diagnostic for grade-12 fourth Gaussian chaos of Q3."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from math import comb
from pathlib import Path
from functools import reduce
from operator import or_, xor
import argparse
import json


def sign_product(a, b):
    parity = 0
    while a:
        bit = a & -a
        parity ^= (b & (bit - 1)).bit_count() & 1
        a ^= bit
    return -1 if parity else 1


@lru_cache(None)
def current(triple):
    union = reduce(or_, triple)
    answer = {}
    for i in range(union.bit_length()):
        if not (union >> i) & 1:
            continue
        coefficient = 0
        for ordering in set(permutations(triple)):
            support = 1 << i
            scalar = -(2 ** (len(triple) - 1))
            for quartet in reversed(ordering):
                if (quartet & support).bit_count() % 2 == 0:
                    scalar = 0
                    break
                scalar *= sign_product(quartet, support)
                support ^= quartet
            coefficient += scalar
        if coefficient:
            answer[i] = (coefficient, reduce(xor, triple) ^ (1 << i))
    return answer


def coefficient_q3(residual, contracted):
    counts = Counter(residual)
    counts[contracted] += 2
    keys = sorted(counts)
    total = 0
    for triple in combinations_with_replacement(keys, 3):
        take = Counter(triple)
        if any(take[k] > counts[k] for k in take):
            continue
        rest = tuple(sorted(k for k in keys for _ in range(counts[k] - take[k])))
        left, right = current(tuple(triple)), current(rest)
        for i in left.keys() & right.keys():
            a, ma = left[i]
            b, mb = right[i]
            total -= a * b * sign_product(ma, mb)
    # Wick-contracting g_I^3 contributes three times g_I.
    return total * (3 if contracted in residual else 1)


def support_from_shared(shared):
    supports = [set() for _ in range(4)]
    label = 0
    for vertices in shared:
        for vertex in vertices:
            supports[vertex].add(label)
        label += 1
    for vertex in range(4):
        while len(supports[vertex]) < 4:
            supports[vertex].add(label)
            label += 1
    return tuple(sum(1 << i for i in s) for s in supports), label


def basis_coefficient(residual):
    g4 = rgg = gv8 = 0
    for word in permutations(residual):
        mask = 0
        sign = 1
        for a in word:
            sign *= sign_product(mask, a)
            mask ^= a
        g4 += sign
        if (word[0] ^ word[1]).bit_count() == 4:
            rgg += sign
    for exterior in range(4):
        g = residual[exterior]
        triple = tuple(residual[j] for j in range(4) if j != exterior)
        for d_index in range(3):
            d = current((triple[d_index],))
            x = current(tuple(sorted(triple[j] for j in range(3) if j != d_index)))
            for i in d.keys() & x.keys():
                dc, dm = d[i]
                xc, xm = x[i]
                vmask = dm ^ xm
                if vmask.bit_count() == 8 and (g ^ vmask).bit_count() == 12:
                    gv8 += dc * xc * sign_product(dm, xm) * sign_product(g, vmask)
    return g4, rgg, gv8


def graph_probe(name, shared):
    residual, union_size = support_from_shared(shared)
    outmask = residual[0] ^ residual[1] ^ residual[2] ^ residual[3]
    result = Counter()
    nonzero = Counter()
    sample = {}
    for retained_size in range(5):
        fresh = 4 - retained_size
        for retained in combinations(range(union_size), retained_size):
            quartet = sum(1 << i for i in retained)
            quartet |= sum(1 << (union_size + j) for j in range(fresh))
            value = coefficient_q3(residual, quartet)
            result[fresh] += value
            if value:
                nonzero[fresh] += 1
                sample.setdefault(fresh, {"retained": retained, "value": value})
    output = {
        "name": name,
        "shared_label_incidence": shared,
        "union_size": union_size,
        "output_degree": outmask.bit_count(),
        "coefficient_in_binomial_basis": {str(k): result[k] for k in range(5)},
        "nonzero_pattern_count": {str(k): nonzero[k] for k in range(5)},
        "first_nonzero_pattern": sample,
        "interpretation": "Sum_k coefficient[k] * binom(L-union_size,k), before M^(-3)",
    }
    g4, rgg, gv8 = basis_coefficient(residual)
    output.update({"basis_G4_coefficient": g4,
                   "basis_R4G2_coefficient": rgg,
                   "basis_GV8_coefficient": gv8,
                   "degree_identity_check": (g4 == 6 * rgg - 2 * gv8) if outmask.bit_count() == 12 else None})
    current.cache_clear()
    print(json.dumps(output), flush=True)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--grade8", action="store_true")
    args = parser.parse_args()
    cases = [
        ("two_disjoint_edges", [(0, 1), (2, 3)]),
        ("two_edge_path_isolated", [(0, 1), (1, 2)]),
        ("double_edge_two_isolated", [(0, 1), (0, 1)]),
        ("triple_label_internal_pair", [(0, 1, 2), (0, 1)]),
        ("triple_label_pendant_pair", [(0, 1, 2), (2, 3)]),
        ("fourfold_label", [(0, 1, 2, 3)]),
        ("triple_label_only_degree14", [(0, 1, 2)]),
    ]
    if args.grade8:
        cases = [
            ("grade8_four_cycle", [(0, 1), (1, 2), (2, 3), (3, 0)]),
            ("grade8_triangle_pendant", [(0, 1), (1, 2), (2, 0), (0, 3)]),
            ("grade8_double_opposite_pendant", [(0, 1), (0, 1), (0, 2), (1, 3)]),
            ("grade8_double_same_pendant", [(0, 1), (0, 1), (0, 2), (0, 3)]),
            ("grade8_double_chain", [(0, 1), (0, 1), (0, 2), (2, 3)]),
        ]
    data = [graph_probe(name, shared) for name, shared in cases]
    filename = "sixth-fourth-grade8-probe.json" if args.grade8 else "sixth-fourth-grade-probe.json"
    Path(__file__).with_name(filename).write_text(
        json.dumps({"purpose": "Exact new fourth-chaos contraction diagnostic", "case": data}, indent=2) + "\n"
    )
