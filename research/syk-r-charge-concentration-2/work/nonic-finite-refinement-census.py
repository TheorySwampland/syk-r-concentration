"""Exact support and parity obstruction to the spectator F2^2 refinement.

Run:
    uv run --no-project python <this file>

No wall matrix is constructed.
"""

from collections import Counter, defaultdict
from itertools import product
import json
from math import comb
from pathlib import Path


REGION_CHARGE = (
    (1, 2, 3, 4, 5, 6, 7),
    (1, 2, 3, 4, 5, 6, 7),
    (1, 2, 3, 0, 1, 2, 3),
    (1, 2, 3, 0, 1, 2, 3),
    (1, 2, 3),
)
CHARGE_OFFSET = (0, 3, 6, 8, 10)
COORDINATE_OFFSET = (0, 7, 14, 21, 28)
FULL_MASK = (1 << 31) - 1


def local_data(charges):
    weight = {}
    character = {}
    zero_mask = []
    for mask in range(1 << len(charges)):
        charge = 0
        for index, local_charge in enumerate(charges):
            if mask >> index & 1:
                charge ^= local_charge
        weight[mask] = charge
        character.setdefault(charge, [0] * (len(charges) + 1))[
            mask.bit_count()
        ] += 1
        if not charge:
            zero_mask.append(mask)
    profile = defaultdict(list)
    for available in range(1 << len(charges)):
        attainable = 0
        for mask in zero_mask:
            if available & mask == mask:
                attainable |= 1 << mask.bit_count()
        profile[available.bit_count(), attainable].append(
            (available, weight[available])
        )
    return character, profile


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def attainable_sum(left, right):
    result = 0
    while right:
        bit = right & -right
        result |= left << (bit.bit_length() - 1)
        right -= bit
    return result


def main():
    local = [local_data(charges) for charges in REGION_CHARGE]
    profile = [item[1] for item in local]
    annihilator = Counter()
    source_mask = []
    bad_profile = []
    for keys in product(*(list(item) for item in profile)):
        if sum(key[0] for key in keys) != 20:
            continue
        attainable = 1
        for _, local_attainable in keys:
            attainable = attainable_sum(attainable, local_attainable)
        if attainable >> 9 & 1:
            continue
        bad_profile.append(
            {
                "local_available_degree": [key[0] for key in keys],
                "local_attainable_invariant_degree": [
                    [d for d in range(8) if key[1] >> d & 1]
                    for key in keys
                ],
                "local_available_mask_count": [
                    len(item[key]) for item, key in zip(profile, keys)
                ],
                "global_attainable_invariant_degree": [
                    d for d in range(21) if attainable >> d & 1
                ],
            }
        )
        for atoms in product(
            *(item[key] for item, key in zip(profile, keys))
        ):
            character = sum(
                atom[1] << offset
                for atom, offset in zip(atoms, CHARGE_OFFSET)
            )
            available = sum(
                atom[0] << offset
                for atom, offset in zip(atoms, COORDINATE_OFFSET)
            )
            annihilator[character] += 1
            source_mask.append(FULL_MASK ^ available)
    records = []
    total = Counter()
    for character in range(4096):
        local_weight = (
            character & 7,
            character >> 3 & 7,
            character >> 6 & 3,
            character >> 8 & 3,
            character >> 10 & 3,
        )
        polynomial = [1]
        for item, weight in zip(local, local_weight):
            polynomial = multiply(polynomial, item[0][weight])
        incoming = polynomial[2]
        source = polynomial[11]
        common_kernel = annihilator[character]
        parity = (source - incoming) % 2
        assert not (common_kernel and incoming)
        assert not (common_kernel and parity)
        cohomology = common_kernel + parity
        total["E2"] += incoming
        total["E11"] += source
        total["parity_h11"] += parity
        total["common_annihilator"] += common_kernel
        total["combined_h11_lower_bound"] += cohomology
        if common_kernel or parity:
            records.append(
                {
                    "character": character,
                    "local_character": local_weight,
                    "E2": incoming,
                    "E11": source,
                    "parity_h11": parity,
                    "common_annihilator": common_kernel,
                    "combined_h11_lower_bound": cohomology,
                }
            )
    assert total["E2"] == comb(31, 2)
    assert total["E11"] == comb(31, 11)
    assert total["common_annihilator"] == 432
    assert total["parity_h11"] == 238
    assert total["combined_h11_lower_bound"] == 670
    result = {
        "status": "exact support and parity obstruction; no wall rank test",
        "character_group": "F2^12",
        "region_charge": REGION_CHARGE,
        "charge_bit_offset": CHARGE_OFFSET,
        "coordinate_bit_offset": COORDINATE_OFFSET,
        "coefficient_space": "all invariant physical nine-forms",
        "invariant_nine_form_dimension": multiply(
            multiply(
                multiply(local[0][0][0], local[1][0][0]),
                multiply(local[2][0][0], local[3][0][0]),
            ),
            local[4][0][0],
        )[9],
        "bad_profile": bad_profile,
        "common_annihilator_character_count": len(annihilator),
        "common_annihilator_source_mask": sorted(source_mask),
        "common_annihilator_by_character": dict(sorted(annihilator.items())),
        "common_annihilator_and_parity_character_support_disjoint": True,
        "common_annihilator_character_has_no_incoming_E2": True,
        "total": dict(total),
        "universal_raw_kernel_lower_bound": (
            total["E2"] + total["combined_h11_lower_bound"]
        ),
        "record": records,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "invariant_nine_form_dimension": result[
                    "invariant_nine_form_dimension"
                ],
                "common_annihilator": total["common_annihilator"],
                "common_annihilator_character_count": len(annihilator),
                "parity_h11": total["parity_h11"],
                "combined_h11_lower_bound": total[
                    "combined_h11_lower_bound"
                ],
                "universal_raw_kernel_lower_bound": result[
                    "universal_raw_kernel_lower_bound"
                ],
                "bad_profile": bad_profile,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
