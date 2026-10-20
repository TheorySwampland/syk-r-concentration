"""Exact cheap gates for six coupled rank-ten quotients of the old G11 grading.

No physical wall matrix is formed. The weighted Hall graph is a deliberately
coarse degree/charge support graph; its deficit is a valid universal lower
bound on wall nullity.
"""

from collections import Counter
from functools import cache
from itertools import product
from math import comb
from pathlib import Path
import json
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow


def local(charges):
    polynomials = [[0] * (len(charges) + 1) for _ in range(max(charges) + 1)]
    masks = [[] for _ in polynomials]
    for mask in range(1 << len(charges)):
        charge = 0
        for j, value in enumerate(charges):
            if mask >> j & 1:
                charge ^= value
        polynomials[charge][mask.bit_count()] += 1
        masks[charge].append(mask)
    return polynomials, masks


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


F, FM = local(list(range(1, 8)))
P, PM = local([value & 3 for value in range(1, 8)])
S, SM = local([1, 1, 0])
REST = {
    (p, q, s): multiply(multiply(P[p], P[q]), S[s])
    for p, q, s in product(range(4), range(4), range(2))
}
BASE = {
    x: multiply(multiply(F[x[0]], F[x[1]]), REST[x[2:]])
    for x in product(range(8), range(8), range(4), range(4), range(2))
}


@cache
def local_adjacency(a, b):
    """Existence of disjoint local source subsets of given charges/degrees."""
    pairs = set()
    for first in FM[a]:
        for second in FM[b]:
            if first & second == 0:
                pairs.add((first.bit_count(), second.bit_count()))
    return pairs


def xor(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def category(value, relation, full):
    if value == 0:
        return 0
    if relation and value == relation:
        return 1
    return 2 if relation else 1


def signature(x, v):
    # Stabilizers of a fixed nonzero Fano character act transitively on
    # its other six characters. The analogous partial orbit has size two.
    full = tuple(sorted(category(x[i], v[i], True) for i in range(2)))
    groups = []
    for relation in (0, 1):
        groups.append(tuple(sorted(
            category(x[i], v[i], False)
            for i in (2, 3) if v[i] == relation
        )))
    return full, tuple(groups), x[4]


def canonical_signature(x, v):
    return min(signature(x, v), signature(xor(x, v), v))


def hall_gate(x, v):
    """Weighted support deficiency using both full local degree coordinates."""
    sectors = [x, xor(x, v)]
    nodes = []
    for sector, character in enumerate(sectors):
        rest = REST[character[2:]]
        for first_degree, second_degree in product(range(8), repeat=2):
            remaining = 11 - first_degree - second_degree
            if not 0 <= remaining < len(rest):
                continue
            size = (
                F[character[0]][first_degree]
                * F[character[1]][second_degree]
                * rest[remaining]
            )
            if size:
                nodes.append((sector, first_degree, second_degree, remaining, size))
    n = len(nodes)
    total = sum(node[4] for node in nodes)
    row, column, capacity = [], [], []
    source, sink = 2 * n, 2 * n + 1
    for i, first in enumerate(nodes):
        row.extend((source, n + i))
        column.extend((i, sink))
        capacity.extend((first[4], first[4]))
        for j, second in enumerate(nodes):
            a, b = sectors[first[0]], sectors[second[0]]
            if (first[1], second[1]) not in local_adjacency(a[0], b[0]):
                continue
            if (first[2], second[2]) not in local_adjacency(a[1], b[1]):
                continue
            coefficient_degree = 17 - first[3] - second[3]
            if not 0 <= coefficient_degree <= 17:
                continue
            coefficient_rest = (0, 0, 0) if first[0] == second[0] else v[2:]
            if not REST[coefficient_rest][coefficient_degree]:
                continue
            row.append(i)
            column.append(n + j)
            capacity.append(total)
    network = csr_matrix(
        (np.array(capacity, dtype=np.int64), (row, column)),
        shape=(2 * n + 2, 2 * n + 2),
        dtype=np.int64,
    )
    flow = maximum_flow(network, source, sink)
    deficit = total - int(flow.flow_value)
    return {
        "source_node_count": n,
        "source_dimension": total,
        "hall_raw_nullity_lower_bound": deficit,
    }


def run():
    started = time.monotonic()
    candidates = []
    for partial_count, spectator in product(range(3), range(2)):
        v = (1, 1, int(partial_count > 0), int(partial_count > 1), spectator)
        orbits = {}
        for x in BASE:
            other = xor(x, v)
            if x > other:
                continue
            sig = canonical_signature(x, v)
            if sig not in orbits:
                orbits[sig] = {"representative": x, "character_count": 0}
            orbits[sig]["character_count"] += 1
        records = []
        for orbit in orbits.values():
            x = orbit["representative"]
            other = xor(x, v)
            dimensions = {
                f"E{degree}": BASE[x][degree] + BASE[other][degree]
                for degree in (2, 9, 11)
            }
            gate = hall_gate(x, v)
            assert gate["source_dimension"] == dimensions["E11"]
            parity = (dimensions["E11"] - dimensions["E2"]) % 2
            # The incoming-injection witness is inherited from the old family.
            # On its open, Hall nullity also has the incoming/parity lower bound.
            raw = max(gate["hall_raw_nullity_lower_bound"], dimensions["E2"] + parity)
            raw += (dimensions["E11"] - raw) % 2
            records.append({
                **orbit,
                **dimensions,
                **gate,
                "ordinary_h11_parity": parity,
                "combined_raw_lower_bound_on_incoming_open": raw,
            })
        total_hall = sum(r["character_count"] * r["hall_raw_nullity_lower_bound"] for r in records)
        total_parity = sum(r["character_count"] * r["ordinary_h11_parity"] for r in records)
        total_raw = sum(r["character_count"] * r["combined_raw_lower_bound_on_incoming_open"] for r in records)
        zero = (0, 0, 0, 0, 0)
        candidate = {
            "relation": v,
            "partial_nonzero_count": partial_count,
            "spectator_nonzero": spectator,
            "rank": 10,
            "character_count": sum(r["character_count"] for r in records),
            "canonical_orbit_count": len(records),
            "invariant_nine_form_dimension": BASE[zero][9] + BASE[v][9],
            "minimum_wall_block_dimension": min(r["E11"] for r in records),
            "maximum_wall_block_dimension": max(r["E11"] for r in records),
            "total_ordinary_h11_parity": total_parity,
            "total_hall_raw_nullity_lower_bound": total_hall,
            "universal_raw_nullity_lower_bound": total_raw,
            "universal_h11_lower_bound": total_raw - 465,
            "status": "excluded" if total_raw > 920 else "not excluded by these gates",
            "record": records,
        }
        assert candidate["character_count"] == 1024
        candidates.append(candidate)
        print(json.dumps({k: val for k, val in candidate.items() if k != "record"}), flush=True)
    result = {
        "status": "exact cheap degree/charge Hall gate, not a wall rank certificate",
        "incoming_injection": "inherited from the original G11-invariant subfamily",
        "time_seconds": time.monotonic() - started,
        "candidate": candidates,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    run()
