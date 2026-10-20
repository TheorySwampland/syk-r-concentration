"""Exact weight census for corank-one symmetry breaking of coupled nonics.

Run from the repository root with:
    uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-corank-one-census.py

This program performs finite weight arithmetic only. It builds no wall matrix
and computes no ranks. The proof and precise coefficient scope are recorded in
nonic-corank-one-route.md beside this file.
"""

import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from pathlib import Path
import json


SHORT = ((1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1))
LONG = ((1, -1), (2, 1), (1, 2), (-1, 1), (-2, -1), (-1, -2))
DOUBLE = tuple((2 * x, 2 * y) for x, y in SHORT)
LOCAL_TYPE = {(0, 0): 0, **{w: 1 for w in SHORT},
              **{w: 2 for w in LONG}, **{w: 3 for w in DOUBLE}}
TYPE_NAME = ("zero", "short", "long", "double_short")
REPRESENTATIVE = ((0, 0), (1, 0), (1, -1), (2, 0))


def flatten(local, spectator):
    return tuple(x for pair in local for x in pair) + (spectator,)


def split(weight):
    return tuple((weight[2 * i], weight[2 * i + 1]) for i in range(4)), weight[8]


def minimum_degree(weight):
    local, spectator = split(weight)
    if abs(spectator) > 1 or any(w not in LOCAL_TYPE for w in local):
        return None
    return sum(LOCAL_TYPE[w] for w in local) + abs(spectator)


def occurs(weight, degree):
    minimum = minimum_degree(weight)
    return minimum is not None and minimum <= degree <= 31 - minimum


def scaled(weight, factor):
    return tuple(factor * value for value in weight)


def shifted(weight, delta, factor):
    return tuple(value + factor * change for value, change in zip(weight, delta))


def canonical_type(weight):
    local, spectator = split(weight)
    return tuple(sorted(LOCAL_TYPE[w] for w in local)), abs(spectator)


def local_support_certificate():
    """Derive the complete 19-weight support from seven actual coordinates."""
    coordinate = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1))
    degree_support = {}
    for mask in range(1 << 7):
        weight = tuple(sum(coordinate[i][j] for i in range(7) if mask >> i & 1)
                       for j in range(2))
        degree_support.setdefault(weight, set()).add(mask.bit_count())
    assert set(degree_support) == set(LOCAL_TYPE)
    for weight, degrees in degree_support.items():
        minimum = LOCAL_TYPE[weight]
        assert degrees == set(range(minimum, 8 - minimum))
    return [
        {"weight": list(weight), "type": TYPE_NAME[LOCAL_TYPE[weight]],
         "degree_support": sorted(degree_support[weight])}
        for weight in sorted(degree_support)
    ]


def canonical_direction_certificate():
    """Enumerate every occurring six-form weight and its primitive direction."""
    observed = set()
    gcd_count = Counter()
    nonzero_weight_count = 0
    for local in product(LOCAL_TYPE, repeat=4):
        cost = sum(LOCAL_TYPE[w] for w in local)
        if cost > 6:
            continue
        for spectator in (-1, 0, 1):
            if cost + abs(spectator) > 6:
                continue
            eta = flatten(local, spectator)
            divisor = gcd(*eta)
            if not divisor:
                continue
            nonzero_weight_count += 1
            gcd_count[divisor] += 1
            assert divisor in (1, 2)
            delta = tuple(value // divisor for value in eta)
            assert occurs(delta, 6)
            observed.add(canonical_type(delta))
    expected = set()
    for local_type in combinations_with_replacement(range(4), 4):
        for spectator in (0, 1):
            if not 1 <= sum(local_type) + spectator <= 6:
                continue
            delta = flatten(tuple(REPRESENTATIVE[t] for t in local_type), spectator)
            if gcd(*delta) == 1:
                expected.add((local_type, spectator))
    assert observed == expected
    assert len(observed) == 32
    return sorted(observed), nonzero_weight_count, dict(sorted(gcd_count.items()))


def bad_weight_list():
    answer = []
    for long_position in combinations(range(4), 2):
        choices = [LONG if i in long_position else DOUBLE for i in range(4)]
        for local in product(*choices):
            weight = flatten(local, 0)
            assert minimum_degree(weight) == 10
            answer.append(weight)
    assert len(answer) == len(set(answer)) == 7776
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    local_record = local_support_certificate()
    canonical, weight_count, gcd_count = canonical_direction_certificate()
    bad = bad_weight_list()
    record = []
    for local_type, spectator in canonical:
        delta = flatten(tuple(REPRESENTATIVE[t] for t in local_type), spectator)
        step = [k for k in (-2, -1, 1, 2) if occurs(scaled(delta, k), 6)]
        assert -1 in step and 1 in step
        isolated = [w for w in bad if not any(occurs(shifted(w, delta, k), 11) for k in step)]
        local_count = sum(t != 0 for t in local_type)
        record.append({
            "local_type": [TYPE_NAME[t] for t in local_type],
            "nonzero_local_count": local_count,
            "spectator": spectator,
            "delta": list(delta),
            "minimum_degree": sum(local_type) + spectator,
            "allowed_nonzero_step": step,
            "isolated_bad_weight_count": len(isolated),
            "proof": "isolated old weight" if local_count >= 2 else "retained three-local-torus obstruction",
            "cohomology_lower_bound": len(isolated) if local_count >= 2 else 648,
        })
    multiple = [row for row in record if row["nonzero_local_count"] >= 2]
    assert len(multiple) == 26
    minimum = min(row["isolated_bad_weight_count"] for row in multiple)
    assert minimum == 2808
    result = {
        "status": "exact finite weight census; no matrix or rank calculation",
        "scope": "C=sum_i a_i b_i with fixed T9-invariant cubics a_i and b_i in (Lambda^6 V)^(ker delta)",
        "dimension": 31,
        "local_weight_support": local_record,
        "nonzero_E6_weight_count": weight_count,
        "E6_weight_coordinate_gcd_count": gcd_count,
        "primitive_canonical_direction_count": len(record),
        "multiple_local_direction_count": len(multiple),
        "zero_or_one_local_direction_count": len(record) - len(multiple),
        "old_bad_weight_count": len(bad),
        "minimum_isolated_multiple_local_weight_count": minimum,
        "minimum_multiple_local_direction": [row for row in multiple if row["isolated_bad_weight_count"] == minimum],
        "universal_corank_one_cohomology_lower_bound": 648,
        "generic_incoming_rank_from_separate_certificate": 465,
        "uniform_raw_kernel_lower_bound": 1113,
        "required_raw_kernel_upper_bound": 920,
        "direction": record,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "nonzero_E6_weight_count", "E6_weight_coordinate_gcd_count",
        "primitive_canonical_direction_count", "multiple_local_direction_count",
        "minimum_isolated_multiple_local_weight_count",
        "universal_corank_one_cohomology_lower_bound", "uniform_raw_kernel_lower_bound")}, indent=2))


if __name__ == "__main__":
    main()
