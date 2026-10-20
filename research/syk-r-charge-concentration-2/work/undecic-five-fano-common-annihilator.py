"""Exact monomial common-annihilator gate for five Fano blocks.

Only small local subsets and degree-bitset convolutions are used.
"""

from collections import Counter
from json import dumps
from pathlib import Path


def charge(mask):
    value = 0
    for i in range(7):
        if mask >> i & 1:
            value ^= i + 1
    return value


def local_type(mask):
    bits = [0, 0]
    sub = mask
    while True:
        ch = charge(sub)
        if ch <= 1:
            bits[ch] |= 1 << sub.bit_count()
        if not sub:
            break
        sub = (sub - 1) & mask
    return mask.bit_count(), *bits


def convolution(left, right, cutoff=11):
    result = 0
    while right:
        bit = right & -right
        result |= left << (bit.bit_length() - 1)
        right ^= bit
    return result & ((1 << (cutoff + 1)) - 1)


def main():
    local = Counter(local_type(mask) for mask in range(128))
    current = Counter({(0, 1, 1): 1})
    size = []
    for step in range(5):
        following = Counter()
        for (degree, zero, one), count in current.items():
            for (local_degree, local_zero, local_one), local_count in local.items():
                new_degree = degree + local_degree
                if new_degree > 23 or new_degree + (4 - step) * 7 < 23:
                    continue
                key = (
                    new_degree,
                    convolution(zero, local_zero),
                    convolution(one, local_one),
                )
                following[key] += count * local_count
        current = following
        size.append(len(current))
    bad = [
        {"complement_degree": degree, "zero_degree_bits": zero,
         "one_degree_bits": one, "monomial_count": count}
        for (degree, zero, one), count in sorted(current.items())
        if not ((zero | one) >> 11 & 1)
    ]
    result = {
        "q": 11,
        "n": 35,
        "p": 12,
        "coefficient_old_character": ["0", "(1,1,1,1,1)"],
        "local_type_count": len(local),
        "stage_state_count": size,
        "total_source_monomial_count": sum(current.values()),
        "common_annihilator_dimension": sum(item["monomial_count"] for item in bad),
        "old_zero_only_common_annihilator_dimension": sum(
            count for (_, zero, _), count in current.items()
            if not (zero >> 11 & 1)
        ),
        "bad_degree_bitset_type": bad,
        "method": "Exact subset enumeration locally, then Boolean degree convolution.",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(dumps(result, indent=2) + "\n")
    print(dumps(result, indent=2))


if __name__ == "__main__":
    main()
