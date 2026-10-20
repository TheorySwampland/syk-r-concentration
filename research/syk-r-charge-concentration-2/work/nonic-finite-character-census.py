"""Finite diagonal-character census and universal support-annihilator gate.

The coefficient space consists of all invariant physical nine-forms. No wall
matrix is built. The complement dynamic program is an exact support test.
"""

from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def character(charge):
    result = {}
    for mask in range(1 << len(charge)):
        weight = 0
        for index, local_charge in enumerate(charge):
            if mask >> index & 1:
                weight ^= local_charge
        result.setdefault(weight, [0] * (len(charge) + 1))[mask.bit_count()] += 1
    return result


FULL_CHARGE = [1, 2, 3, 4, 5, 6, 7]
PARTIAL_CHARGE = [charge & 3 for charge in FULL_CHARGE]
SPECTATOR_CHARGE = [1, 1, 0]
full = character(FULL_CHARGE)
partial = character(PARTIAL_CHARGE)
spectator = character(SPECTATOR_CHARGE)
assert all(full[weight] == full[1] for weight in range(1, 8))
assert all(partial[weight] == partial[1] for weight in range(1, 4))

records = []
for nonzero_full, nonzero_partial, spectator_weight in product(range(3), range(3), range(2)):
    polynomial = spectator[spectator_weight]
    for index in range(2):
        polynomial = multiply(polynomial, full[int(index < nonzero_full)])
    for index in range(2):
        polynomial = multiply(polynomial, partial[int(index < nonzero_partial)])
    orbit = comb(2, nonzero_full) * 7**nonzero_full
    orbit *= comb(2, nonzero_partial) * 3**nonzero_partial
    records.append({
        "nonzero_full_block_count": nonzero_full,
        "nonzero_partial_block_count": nonzero_partial,
        "spectator_weight": spectator_weight,
        "orbit_weight_count": orbit,
        "E2": polynomial[2],
        "E9": polynomial[9],
        "E11": polynomial[11],
        "E20": polynomial[20],
        "dimension_after_incoming": polynomial[11] - polynomial[2],
        "forced_h11_parity": (polynomial[11] - polynomial[2]) % 2,
    })
    assert polynomial[11] == polynomial[20]


def local_available_profile(charges):
    """Count available coordinate sets by size and attainable invariant degrees."""
    profiles = Counter()
    zero_masks = []
    for mask in range(1 << len(charges)):
        charge = 0
        for index, item in enumerate(charges):
            if mask >> index & 1:
                charge ^= item
        if charge == 0:
            zero_masks.append(mask)
    for available in range(1 << len(charges)):
        attainable = 0
        for mask in zero_masks:
            if mask & available == mask:
                attainable |= 1 << mask.bit_count()
        profiles[available.bit_count(), attainable] += 1
    return profiles


def degree_sum_profile(a, b):
    """Boolean convolution of nonnegative degree sets encoded as bit masks."""
    result = 0
    while b:
        bit = b & -b
        result |= a << (bit.bit_length() - 1)
        b -= bit
    return result


def complement_gate(region_charges, available_degree=20, coefficient_degree=9):
    states = {(0, 1): 1}
    stage = []
    for charges in region_charges:
        profiles = local_available_profile(charges)
        following = Counter()
        for (degree, attainable), count in states.items():
            for (local_degree, local_attainable), local_count in profiles.items():
                if degree + local_degree <= available_degree:
                    following[
                        degree + local_degree,
                        degree_sum_profile(attainable, local_attainable),
                    ] += count * local_count
        states = following
        stage.append({
            "region_size": len(charges),
            "local_profile_count": len(profiles),
            "combined_profile_count": len(states),
        })
    total = sum(count for (degree, _), count in states.items() if degree == available_degree)
    annihilator = sum(
        count for (degree, attainable), count in states.items()
        if degree == available_degree and not (attainable >> coefficient_degree & 1)
    )
    return {
        "available_degree": available_degree,
        "coefficient_degree": coefficient_degree,
        "available_subset_count": total,
        "common_annihilator_monomial_count": annihilator,
        "stage": stage,
        "failing_profile": [
            {"attainable_invariant_degree": [
                k for k in range(available_degree + 1) if attainable >> k & 1
            ], "count": count}
            for (degree, attainable), count in states.items()
            if degree == available_degree and not (attainable >> coefficient_degree & 1)
        ],
    }


gate = complement_gate([
    FULL_CHARGE, FULL_CHARGE, PARTIAL_CHARGE, PARTIAL_CHARGE, SPECTATOR_CHARGE
])
assert gate["available_subset_count"] == comb(31, 20)
total = {
    key: sum(record["orbit_weight_count"] * record[key] for record in records)
    for key in ("E2", "E11", "dimension_after_incoming", "forced_h11_parity")
}
assert total["E2"] == comb(31, 2)
assert total["E11"] == comb(31, 11)
result = {
    "status": "exact character and universal support gate, not a wall rank certificate",
    "character_group": "F2^11",
    "local_character": {"full": full, "partial": partial, "spectator": spectator},
    "canonical_case_count": len(records),
    "weight_count": sum(record["orbit_weight_count"] for record in records),
    "invariant_nine_form_dimension": records[0]["E9"],
    "total": total,
    "maximum_source_dimension": max(record["E11"] for record in records),
    "minimum_source_dimension": min(record["E11"] for record in records),
    "uniform_raw_nullity_lower_bound_from_incoming_and_parity": total["E2"] + total["forced_h11_parity"],
    "complement_support_gate": gate,
    "record": records,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items()
                  if key not in ("record", "local_character")}, indent=2))
