"""Exact character deficits for a coefficient of one exterior bidegree."""

from argparse import ArgumentParser
from math import comb
import json
from pathlib import Path


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def record(n, q, p, m, a):
    """The coefficient lies in exterior^a U tensor exterior^(q-a) W."""
    assert n == 2 * p + q
    dimensions = {
        k: choose(m, k) * choose(n - m, p - k)
        for k in range(p + 1)
    }
    deficit = 0
    parity = 0
    detail = []
    for k, source in dimensions.items():
        partner = m - a - k
        target = dimensions.get(partner, 0)
        contribution = max(0, source - target)
        if k == partner and p % 2:
            parity += source % 2
        deficit += contribution
        if contribution:
            detail.append([k, partner, source, target, contribution])
    assert sum(dimensions.values()) == comb(n, p)
    return {
        "m": m,
        "a": a,
        "character_deficit": deficit,
        "alternating_fixed_block_deficit": parity,
        "raw_corank_lower_bound": deficit + parity,
        "positive_block": detail,
    }


def census(n, q, p):
    rows = [
        record(n, q, p, m, a)
        for m in range(1, n)
        for a in range(q + 1)
        if a <= m and q - a <= n - m
    ]
    minimum = min(row["raw_corank_lower_bound"] for row in rows)
    return {
        "N": n,
        "q": q,
        "p": p,
        "source_dimension": comb(n, p),
        "incoming_dimension_upper_bound": comb(n, p - q),
        "family_count": len(rows),
        "minimum_raw_corank": minimum,
        "minimizer": [
            row for row in rows if row["raw_corank_lower_bound"] == minimum
        ],
        "family": rows,
    }


def main():
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {
        "meaning": "Exact dimension lower bounds, independent of coefficients.",
        "case": [census(31, 9, 11), census(35, 11, 12)],
    }
    assert result["case"][0]["minimum_raw_corank"] == 1621263
    assert result["case"][1]["minimum_raw_corank"] == 9398688
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    for case in result["case"]:
        print(
            f"N={case['N']} q={case['q']} p={case['p']}: "
            f"{case['family_count']} families, "
            f"minimum raw corank {case['minimum_raw_corank']}"
        )


if __name__ == "__main__":
    main()
