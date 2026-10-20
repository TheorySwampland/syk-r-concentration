"""Exact common-annihilator support gate for four Fano7 and one Fano5 block.

Enumerate at most 128 subsets in a local block, then combine Boolean degree
signatures.  No exterior multiplication matrix, rank calculation, or random
coefficient is formed.
"""

from collections import Counter
from json import dumps
from math import comb
from pathlib import Path
from resource import RLIMIT_CPU, RUSAGE_SELF, getrusage, setrlimit
from sys import platform
from time import perf_counter


Q = 9
N = 33
P = 12
COMPLEMENT_DEGREE = N - P
DEGREE_MASK = (1 << (Q + 1)) - 1
FULL_LABEL = tuple(range(1, 8))
PARTIAL_LABEL = (3, 4, 5, 6, 7)


def charge(mask, labels):
    value = 0
    for index, label in enumerate(labels):
        if mask >> index & 1:
            value ^= label
    return value


def local_signature(mask, labels, target):
    bits = [0, 0]
    subset = mask
    while True:
        value = charge(subset, labels)
        degree_bit = 1 << subset.bit_count()
        for index, wanted in enumerate(target):
            if value == wanted:
                bits[index] |= degree_bit
        if not subset:
            break
        subset = (subset - 1) & mask
    return mask.bit_count(), *bits


def convolution(left, right):
    result = 0
    while right:
        bit = right & -right
        result |= left << (bit.bit_length() - 1)
        right ^= bit
    return result & DEGREE_MASK


def run_case(w):
    full_local = Counter(
        local_signature(mask, FULL_LABEL, (0, 1)) for mask in range(128)
    )
    current = Counter({(0, 1, 1): 1})
    stage_state_count = []
    for step in range(4):
        remaining_capacity = (3 - step) * 7 + 5
        following = Counter()
        for (degree, zero, one), count in current.items():
            for (local_degree, local_zero, local_one), local_count in full_local.items():
                new_degree = degree + local_degree
                if (
                    new_degree > COMPLEMENT_DEGREE
                    or new_degree + remaining_capacity < COMPLEMENT_DEGREE
                ):
                    continue
                key = (
                    new_degree,
                    convolution(zero, local_zero),
                    convolution(one, local_one),
                )
                following[key] += count * local_count
        current = following
        stage_state_count.append(len(current))

    following = Counter()
    bad_by_partial_mask = []
    for mask in range(1 << len(PARTIAL_LABEL)):
        local_degree, local_zero, local_one = local_signature(
            mask, PARTIAL_LABEL, (3, 3 ^ w)
        )
        bad_count = 0
        for (degree, zero, one), count in current.items():
            if degree + local_degree != COMPLEMENT_DEGREE:
                continue
            new_zero = convolution(zero, local_zero)
            new_one = convolution(one, local_one)
            following[COMPLEMENT_DEGREE, new_zero, new_one] += count
            if not ((new_zero | new_one) >> Q & 1):
                bad_count += count
        if bad_count:
            bad_by_partial_mask.append(
                {
                    "partial_complement_mask": mask,
                    "partial_complement_label": [
                        label
                        for index, label in enumerate(PARTIAL_LABEL)
                        if mask >> index & 1
                    ],
                    "partial_complement_degree": local_degree,
                    "monomial_count": bad_count,
                }
            )
    current = following
    stage_state_count.append(len(current))
    total = sum(current.values())
    if total != comb(N, P):
        raise AssertionError((total, comb(N, P)))
    bad = [
        {
            "tau_degree_bits": zero,
            "tau_plus_v_degree_bits": one,
            "monomial_count": count,
        }
        for (_, zero, one), count in sorted(current.items())
        if not ((zero | one) >> Q & 1)
    ]
    return {
        "w": w,
        "v": [1, 1, 1, 1, w],
        "coefficient_old_character": [
            [0, 0, 0, 0, 3],
            [1, 1, 1, 1, 3 ^ w],
        ],
        "full_block_signature_count": len(full_local),
        "partial_block_signature_count": len(
            {
                local_signature(mask, PARTIAL_LABEL, (3, 3 ^ w))
                for mask in range(32)
            }
        ),
        "stage_state_count": stage_state_count,
        "total_source_monomial_count": total,
        "common_annihilator_dimension": sum(item["monomial_count"] for item in bad),
        "tau_only_common_annihilator_dimension": sum(
            count for (_, zero, _), count in current.items()
            if not (zero >> Q & 1)
        ),
        "tau_plus_v_only_common_annihilator_dimension": sum(
            count for (_, _, one), count in current.items()
            if not (one >> Q & 1)
        ),
        "bad_degree_bitset_type": bad,
        "bad_partial_complement": bad_by_partial_mask,
    }


def main():
    setrlimit(RLIMIT_CPU, (25, 25))
    start = perf_counter()
    result = {
        "q": Q,
        "n": N,
        "p": P,
        "complement_degree": COMPLEMENT_DEGREE,
        "block_label": [list(FULL_LABEL)] * 4 + [list(PARTIAL_LABEL)],
        "top_character": [0, 0, 0, 0, 3],
        "case": [run_case(w) for w in (3, 1, 4)],
        "method": "Exact local-subset signature enumeration and Boolean degree convolution.",
        "no_physical_matrix": True,
        "no_rank_calculation": True,
        "no_randomness": True,
    }
    result["elapsed_seconds"] = perf_counter() - start
    peak_rss = getrusage(RUSAGE_SELF).ru_maxrss
    result["peak_resident_bytes"] = peak_rss if platform == "darwin" else peak_rss * 1024
    if result["peak_resident_bytes"] >= 256 * 1024 * 1024:
        raise RuntimeError("Resident memory exceeds the authorized 256 MiB bound.")
    if result["elapsed_seconds"] >= 30:
        raise RuntimeError("Elapsed time exceeds the authorized 30-second bound.")
    output = Path(__file__).with_suffix(".json")
    output.write_text(dumps(result, indent=2) + "\n")
    print(
        dumps(
            {
                "case": [
                    {
                        "w": case["w"],
                        "common_annihilator_dimension": case["common_annihilator_dimension"],
                        "stage_state_count": case["stage_state_count"],
                    }
                    for case in result["case"]
                ],
                "elapsed_seconds": result["elapsed_seconds"],
                "peak_resident_bytes": result["peak_resident_bytes"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
