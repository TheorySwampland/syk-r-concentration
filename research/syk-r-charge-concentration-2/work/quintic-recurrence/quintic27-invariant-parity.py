"""Exact character obstruction to a strong SL2-invariant quintic on Sym^26.

Run with:
    uv run --no-project python <path-to-this-file>

This counts characters only. It constructs no exterior matrix.
"""

from collections import defaultdict
from math import comb
import json


def main():
    n = 27
    character = [defaultdict(int) for _ in range(12)]
    character[0][0] = 1
    for i in range(n):
        weight = 2 * i - (n - 1)
        for degree in range(min(11, i + 1), 0, -1):
            for total_weight, count in list(character[degree - 1].items()):
                character[degree][total_weight + weight] += count

    def multiplicity(degree, spin):
        return (
            character[degree].get(2 * spin, 0)
            - character[degree].get(2 * spin + 2, 0)
        )

    critical = [
        (spin, multiplicity(11, spin) - multiplicity(6, spin) + multiplicity(1, spin))
        for spin in range(89)
    ]
    odd = [(spin, count) for spin, count in critical if count % 2]
    outgoing = comb(n, 11) - comb(n, 6) + n
    assert all(count >= 0 for _, count in critical)
    assert sum((2 * spin + 1) * count for spin, count in critical) == outgoing
    print(
        json.dumps(
            {
                "representation": "Sym^26 C^2",
                "quintic_invariant_dimension": multiplicity(5, 0),
                "degree_11_source": comb(n, 11),
                "incoming_rank_under_lower_exactness": comb(n, 6) - n,
                "required_degree_11_rank": outgoing,
                "critical_quotient": "Lambda^11 - Lambda^6 + Lambda^1",
                "odd_multiplicity": [{"spin": s, "multiplicity": m} for s, m in odd],
                "forced_h11_under_lower_exactness": sum(2 * s + 1 for s, _ in odd),
                "scope": (
                    "Every SL2-invariant quintic on Sym^26 fails strongness: "
                    "if lower exactness holds, the alternating degree-11 pairing "
                    "has an odd-dimensional multiplicity space at each listed spin. "
                    "Every integer-spin irreducible has a symmetric invariant form. "
                    "Otherwise lower exactness itself already fails. "
                    "No claim about unrestricted quintics is made."
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
