"""Bounded exact screen of one-extra-row refinements of the viable G11 grading.

No exterior multiplication matrix is constructed. Walsh transforms recover
character dimensions from the 2048 codewords of the original sign group.
The 1200 listed profiles use local coordinate normalizers and permutations of
the three initially neutral coordinates.
"""

from itertools import combinations, combinations_with_replacement, product
from math import comb
from pathlib import Path
import json

import numpy as np


FULL_TYPE = {
    "F0": {"mask": 0, "parity": 0, "cubic_charge": 0},
    "F1": {"mask": 1, "parity": 1, "cubic_charge": None},
    "F6": {"mask": 126, "parity": 0, "cubic_charge": None},
    "F7": {"mask": 127, "parity": 1, "cubic_charge": 1},
}
PARTIAL_TYPE = {
    "P0": {"mask": 0, "parity": 0},
    "P1": {"mask": 17, "parity": 0},
    "M1": {"mask": 1, "parity": 1},
    "M2": {"mask": 3, "parity": 0},
    "M3": {"mask": 7, "parity": 1},
}
NEUTRAL = (17, 24, 30)


def charges():
    return (
        list(range(1, 8))
        + [value << 3 for value in range(1, 8)]
        + [(value & 3) << 6 for value in range(1, 8)]
        + [(value & 3) << 8 for value in range(1, 8)]
        + [1 << 10, 1 << 10, 0]
    )


BASE_CHARGE = charges()
BASE_ROW = [
    sum(1 << index for index, charge in enumerate(BASE_CHARGE) if charge >> bit & 1)
    for bit in range(11)
]
BASE_CODE = [0]
for row in BASE_ROW:
    BASE_CODE += [value ^ row for value in BASE_CODE]


def krawtchouk(degree, negative_count):
    return sum(
        (-1) ** selected_negative
        * comb(negative_count, selected_negative)
        * comb(31 - negative_count, degree - selected_negative)
        for selected_negative in range(max(0, degree - (31 - negative_count)),
                                       min(degree, negative_count) + 1)
    )


KRAWTCHOUK = {
    degree: np.array([krawtchouk(degree, negative_count)
                      for negative_count in range(32)], dtype=np.int64)
    for degree in (2, 9, 11)
}


def walsh(values):
    result = values.copy()
    step = 1
    while step < len(result):
        block = result.reshape((-1, 2 * step))
        left = block[:, :step].copy()
        right = block[:, step:].copy()
        block[:, :step] = left + right
        block[:, step:] = left - right
        step *= 2
    return result


base_weight = np.array([value.bit_count() for value in BASE_CODE])
BASE_DIMENSION = {
    degree: walsh(KRAWTCHOUK[degree][base_weight]) // len(BASE_CODE)
    for degree in KRAWTCHOUK
}
assert int(BASE_DIMENSION[11].sum()) == comb(31, 11)
assert int(BASE_DIMENSION[2].sum()) == comb(31, 2)
assert int(BASE_DIMENSION[9][0]) == 11485


def extra_mask(full_type, partial_type, spectator_mixed, neutral_count):
    result = 0
    for index, name in enumerate(full_type):
        result |= FULL_TYPE[name]["mask"] << (7 * index)
    for index, name in enumerate(partial_type):
        result |= PARTIAL_TYPE[name]["mask"] << (14 + 7 * index)
    if spectator_mixed:
        result |= 1 << 28
    for index in NEUTRAL[:neutral_count]:
        result |= 1 << index
    return result


def incoming_certificate(full_type, partial_type, neutral_count):
    """Sufficient product-of-three-cubics criterion from the local classification."""
    for neutral_bits in product(range(2), repeat=3):
        if sum(neutral_bits) != neutral_count:
            continue
        cubic_charges = [FULL_TYPE[name]["cubic_charge"] for name in full_type]
        for name, neutral_bit in zip(partial_type, neutral_bits[:2]):
            charge = None
            if name == "P0" and neutral_bit == 0:
                charge = 0
            elif name == "P1" and neutral_bit == 1:
                charge = 1
            elif name == "M3":
                charge = 1 - neutral_bit
            cubic_charges.append(charge)
        for selected in combinations(range(4), 3):
            if all(cubic_charges[index] is not None for index in selected):
                if sum(cubic_charges[index] for index in selected) % 2 == 0:
                    return {
                        "neutral_bits": list(neutral_bits),
                        "selected_cubic_block": list(selected),
                        "cubic_extra_charge": [cubic_charges[index] for index in selected],
                    }
    return None


records = []
for full_type in combinations_with_replacement(FULL_TYPE, 2):
    for partial_type in combinations_with_replacement(PARTIAL_TYPE, 2):
        for spectator_mixed, neutral_count in product(range(2), range(4)):
            mask = extra_mask(full_type, partial_type, spectator_mixed, neutral_count)
            if mask == 0:
                continue
            extra_weight = np.array([(value ^ mask).bit_count() for value in BASE_CODE])
            dimensions = {}
            for degree in (2, 11):
                transformed = walsh(KRAWTCHOUK[degree][extra_weight])
                assert np.all(transformed % len(BASE_CODE) == 0)
                difference = transformed // len(BASE_CODE)
                assert np.all((BASE_DIMENSION[degree] + difference) % 2 == 0)
                dimensions[degree] = (
                    (BASE_DIMENSION[degree] + difference) // 2,
                    (BASE_DIMENSION[degree] - difference) // 2,
                )
            d0, d1 = dimensions[11]
            i0, i1 = dimensions[2]
            determinant_nontrivial = mask.bit_count() % 2 == 1
            if determinant_nontrivial:
                raw_without_incoming = int(np.abs(d0 - d1).sum())
                h_with_incoming = int(np.abs((d0 - i0) - (d1 - i1)).sum())
            else:
                raw_without_incoming = int((d0 % 2).sum() + (d1 % 2).sum())
                h_with_incoming = int(((d0 - i0) % 2).sum() + ((d1 - i1) % 2).sum())
            coefficient_dimension = (
                int(BASE_DIMENSION[9][0])
                + int(KRAWTCHOUK[9][extra_weight].sum()) // len(BASE_CODE)
            ) // 2
            certificate = incoming_certificate(full_type, partial_type, neutral_count)
            records.append({
                "full_type": list(full_type),
                "partial_type": list(partial_type),
                "spectator_pair_mixed": spectator_mixed,
                "neutral_extra_one_count": neutral_count,
                "extra_row_mask": mask,
                "extra_row_coordinate": [index + 1 for index in range(31) if mask >> index & 1],
                "determinant_character_nontrivial": determinant_nontrivial,
                "invariant_nine_form_dimension": coefficient_dimension,
                "minimum_source_dimension": int(min(d0.min(), d1.min())),
                "maximum_source_dimension": int(max(d0.max(), d1.max())),
                "raw_dimension_or_parity_bound_without_incoming": raw_without_incoming,
                "h11_bound_if_incoming_injective": h_with_incoming,
                "raw_bound_if_incoming_injective": 465 + h_with_incoming,
                "incoming_product_certificate": certificate,
                "excluded_by_proved_character_bound": (
                    raw_without_incoming > 920
                    or (certificate is not None and 465 + h_with_incoming > 920)
                ),
            })

records.sort(key=lambda record: (
    record["excluded_by_proved_character_bound"],
    record["raw_bound_if_incoming_injective"],
    record["maximum_source_dimension"],
))
result = {
    "status": "exact bounded one-row character screen; no wall rank certificate",
    "base_character_group": "F2^11",
    "refined_character_group": "F2^12",
    "coefficient_space": "all invariant physical nine-forms",
    "canonical_profile_count_excluding_zero": len(records),
    "determinant_trivial_count": sum(not record["determinant_character_nontrivial"] for record in records),
    "incoming_product_certificate_count": sum(record["incoming_product_certificate"] is not None for record in records),
    "excluded_by_proved_character_bound_count": sum(record["excluded_by_proved_character_bound"] for record in records),
    "not_excluded_by_character_bound_count": sum(not record["excluded_by_proved_character_bound"] for record in records),
    "not_excluded_even_if_incoming_injective_count": sum(record["raw_bound_if_incoming_injective"] <= 920 for record in records),
    "full_type": FULL_TYPE,
    "partial_charged_type": PARTIAL_TYPE,
    "record": records,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items()
                  if key not in ("record", "full_type", "partial_charged_type")}, indent=2))
print(json.dumps(records[:12], indent=2))
