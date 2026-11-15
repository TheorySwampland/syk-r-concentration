"""Exact coefficient-pattern certificate for the mixed Gaussian frame.

This is a new finite Clifford calculation. It does not rerun a trace or
exact-state diagnostic. Execute with uv run --no-project python <this file>.
"""
from itertools import permutations
from math import comb
from pathlib import Path
import json


def mask(labels):
    return sum(1 << x for x in labels)


def mul(a, b):
    sign = 1
    for i in range(a.bit_length()):
        if a >> i & 1 and (b & ((1 << i) - 1)).bit_count() % 2:
            sign = -sign
    return sign, a ^ b


def v_coefficient(a, b, c):
    out = a ^ b ^ c
    if out.bit_count() != 8:
        return 0
    value = 0
    for x, y, z in permutations((a, b, c)):
        s1, xy = mul(x, y)
        s2, xyz = mul(xy, z)
        value += s1 * s2 * (6 * (xy.bit_count() == 4) - 2)
    return value


record = []
for r in range(5):
    common = list(range(r))
    left = list(range(r, 4))
    right = list(range(4, 8-r))
    a, b = mask(common + left), mask(common + right)
    sab, output = mul(a, b)
    patterns = []
    for i in range(len(left)+1):
        for j in range(len(right)+1):
            for k in range(r+1):
                d = 4-i-j-k
                if d < 0 or d > 4:
                    continue
                c = mask(left[:i] + right[:j] + common[:k] + list(range(8-r, 8-r+d)))
                cv = v_coefficient(a, b, c)
                sm, target = mul(c, a ^ b ^ c)
                assert target == output
                rel = cv * sm * sab
                multiplicity = comb(4-r, i)*comb(4-r, j)*comb(r, k)
                if rel:
                    patterns.append({"left_only": i, "right_only": j, "common": k,
                                     "fresh": d, "relative_coefficient": rel,
                                     "fixed_label_multiplicity": multiplicity})
    record.append({"residual_overlap": r, "nonzero_pattern": patterns})

# Direct finite checks of the predicted coefficient sums, without matrix ED.
check = []
for n in (10, 12, 16):
    sums = []
    for row in record:
        r = row["residual_overlap"]
        total = sum(p["relative_coefficient"]*p["fixed_label_multiplicity"]*comb(n-(8-r), p["fresh"])
                    for p in row["nonzero_pattern"] if n-(8-r) >= p["fresh"])
        sums.append(total)
    check.append({"L": n, "relative_sum_by_overlap": sums})
result = {"purpose": "Exact mixed Gaussian frame Pi2(G V8)",
          "formula_convention": "V8=6 P8(P4(G^2)G)-2 P8(G^3)",
          "pattern": record, "finite_size_coefficient_sum": check}
out = Path(__file__).with_name("odd-current-mixed-frame.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
