"""Exact support gate for the 48 refinements with certified incoming injection."""

from collections import Counter
from math import comb
from pathlib import Path
import json


DEGREE_MASK = (1 << 10) - 1
REGION_CHARGE = [
    list(range(1, 8)),
    list(range(1, 8)),
    [value & 3 for value in range(1, 8)],
    [value & 3 for value in range(1, 8)],
    [1, 1, 0],
]
REGION_START = (0, 7, 14, 21, 28)


def degree_sum(a, b):
    result = 0
    while b:
        bit = b & -b
        result |= a << (bit.bit_length() - 1)
        b -= bit
    return result & DEGREE_MASK


def local_profile(charges, extra_mask):
    invariant = []
    for subset in range(1 << len(charges)):
        base_charge = 0
        for index, charge in enumerate(charges):
            if subset >> index & 1:
                base_charge ^= charge
        if base_charge == 0:
            invariant.append((subset, (subset & extra_mask).bit_count() % 2))
    profiles = Counter()
    for available in range(1 << len(charges)):
        attainable = [0, 0]
        for subset, extra_charge in invariant:
            if subset & available == subset:
                attainable[extra_charge] |= 1 << subset.bit_count()
        profiles[available.bit_count(), *attainable] += 1
    return profiles


def gate(extra_row_mask):
    states = {(0, 1, 0): 1}
    stage = []
    for start, charges in zip(REGION_START, REGION_CHARGE):
        profiles = local_profile(charges, extra_row_mask >> start)
        following = Counter()
        for (degree, even, odd), count in states.items():
            for (local_degree, local_even, local_odd), local_count in profiles.items():
                if degree + local_degree > 20:
                    continue
                new_even = degree_sum(even, local_even) | degree_sum(odd, local_odd)
                new_odd = degree_sum(even, local_odd) | degree_sum(odd, local_even)
                following[degree + local_degree, new_even, new_odd] += count * local_count
        states = following
        stage.append(len(states))
    total = sum(count for (degree, _, _), count in states.items() if degree == 20)
    bad = sum(count for (degree, even, _), count in states.items()
              if degree == 20 and not even >> 9 & 1)
    assert total == comb(31, 20)
    return {
        "source_monomial_count": total,
        "common_annihilator_dimension": bad,
        "combined_profile_count_by_stage": stage,
    }


directory = Path(__file__).parent
census = json.loads((directory / "nonic-finite-cross-refinement-census.json").read_text())
candidates = [
    record for record in census["record"]
    if record["incoming_product_certificate"] is not None
    and record["raw_bound_if_incoming_injective"] <= 920
]
records = []
for record in candidates:
    result = dict(record)
    result["support_gate"] = gate(record["extra_row_mask"])
    annihilator = result["support_gate"]["common_annihilator_dimension"]
    profile = (
        tuple(record["full_type"]), tuple(record["partial_type"]),
        record["spectator_pair_mixed"], record["neutral_extra_one_count"],
    )
    additional_obstruction = None
    if annihilator > 920:
        additional_obstruction = {
            "mechanism": "common annihilator in the raw wall source",
            "raw_kernel_lower_bound": annihilator,
        }
    elif profile == (("F0", "F0"), ("P0", "P1"), 0, 0):
        additional_obstruction = {
            "mechanism": "three independent charged pairs force SL2^3 multiplicity parity",
            "h11_lower_bound": 614,
            "raw_kernel_lower_bound": 1079,
        }
    elif profile == (("F0", "F0"), ("P0", "P0"), 1, 1):
        additional_obstruction = {
            "mechanism": "spectator refinement: disjoint common annihilator and parity",
            "h11_lower_bound": 670,
            "raw_kernel_lower_bound": 1135,
        }
    elif record["extra_row_mask"] == (1 << 7) + (1 << 28):
        additional_obstruction = {
            "mechanism": "combined parity forces a three-variable volume factor",
            "forced_triple_coordinate_one_based": [8, 29, 30],
            "h11_lower_bound": 18648546,
            "raw_kernel_lower_bound": 18648546,
        }
    result["additional_obstruction"] = additional_obstruction
    result["excluded_by_completed_gate"] = additional_obstruction is not None
    records.append(result)
    print(json.dumps({
        "full": record["full_type"],
        "partial": record["partial_type"],
        "spectator_mixed": record["spectator_pair_mixed"],
        "neutral_count": record["neutral_extra_one_count"],
        "coefficient_dimension": record["invariant_nine_form_dimension"],
        "maximum_source": record["maximum_source_dimension"],
        "raw_parity_bound": record["raw_bound_if_incoming_injective"],
        **result["support_gate"],
    }), flush=True)
output = {
    "status": "exact bounded support screen, not a wall rank certificate",
    "tested_candidate_count": len(records),
    "zero_common_annihilator_count": sum(
        record["support_gate"]["common_annihilator_dimension"] == 0 for record in records
    ),
    "excluded_after_support_and_additional_obstruction": sum(
        record["excluded_by_completed_gate"] for record in records
    ),
    "not_excluded_by_completed_gate": sum(
        not record["excluded_by_completed_gate"] for record in records
    ),
    "additional_obstruction_proof": "nonic-finite-cross-refinement-route.md",
    "record": records,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
