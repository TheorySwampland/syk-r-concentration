"""Literal partner and common-transport plan; no matrix or rank computation."""

import importlib.util
import json
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
star = json.loads((DIRECTORY / "nonic-mixed-grading-star.json").read_text())
if star.get("validation_hold", {}).get("active"):
    raise SystemExit(
        "Numerical evidence is on validation hold. Keep the historical continuation "
        "record and its analytic transports; accepted rank-bound regeneration "
        "requires evidence restoration first."
    )
spec = importlib.util.spec_from_file_location("mixed_census", DIRECTORY / "nonic-mixed-grading-census.py")
census = importlib.util.module_from_spec(spec)
spec.loader.exec_module(census)
orbits = {(r["full_type"], r["nonzero_partial_count"]): r for r in star["record"]}
chi91_path = DIRECTORY / "nonic-mixed-chi91-schur.json"
chi91 = json.loads(chi91_path.read_text()) if chi91_path.exists() else None
chi344_path = DIRECTORY / "nonic-mixed-chi344-schur.json"
chi344 = json.loads(chi344_path.read_text()) if chi344_path.exists() else None
chi1346_path = DIRECTORY / "nonic-mixed-second-order-1346-kernel.json"
chi1346 = json.loads(chi1346_path.read_text()) if chi1346_path.exists() else None
chi88_path = DIRECTORY / "nonic-mixed-chi88-schur.json"
chi88 = json.loads(chi88_path.read_text()) if chi88_path.exists() else None
chi27_path = DIRECTORY / "nonic-mixed-chi27-schur.json"
chi27 = json.loads(chi27_path.read_text()) if chi27_path.exists() else None
chi24_path = DIRECTORY / "nonic-mixed-chi24-schur.json"
chi24 = json.loads(chi24_path.read_text()) if chi24_path.exists() else None

I = list(range(8))
T = [0, 3, 1, 2, 4, 7, 5, 6]
U = [0, 2, 3, 1, 4, 6, 7, 5]
MAPS = {"I": I, "T": T, "U": U}


def parts(value):
    return value & 7, value >> 3 & 7, value >> 6 & 3, value >> 8 & 3, value >> 10


def encode(x):
    return x[0] | x[1] << 3 | x[2] << 6 | x[3] << 8 | x[4] << 10


def transform(value, first, second, swap):
    x = list(parts(value))
    x[0], x[1] = MAPS[first][x[0]], MAPS[second][x[1]]
    if swap:
        x[0], x[1] = x[1], x[0]
    return encode(x)


def coordinate_permutation(first, second, swap):
    result = list(range(31))
    for region, name in enumerate((first, second)):
        target_region = 1 - region if swap else region
        for label in range(1, 8):
            result[7 * region + label - 1] = 7 * target_region + MAPS[name][label] - 1
    return result


# Priorities are planning priorities, not an instruction to launch production.
# The two old characters always refer to one unchanged literal C0.
jobs = [
    (1, "00", 2, 320, 1353, "I", "I", False, "finish existing 020 production"),
    (2, "OO", 1, 91, 1097, "T", "T", False, "new literal 210 block, shared with next two"),
    (2, "11", 1, 91, 1088, "U", "U", False, "reuse the same new literal 210 block"),
    (2, "1O", 1, 91, 1089, "T", "U", True, "reuse the same new literal 210 block"),
    (3, "0O", 2, 344, 1353, "I", "T", False, "new literal 120 kernel; reuse 221 solve"),
    (4, "1O", 2, 329, 1346, "U", "I", True, "completed literal1346 kernel and second-order coupling against220"),
    (5, "0O", 1, 88, 1097, "I", "T", False, "completed literal110 kernel second-order coupling against211"),
    (6, "01", 2, 344, 1345, "I", "U", False, "reuse literal 120; first and higher order"),
    (6, "01", 1, 88, 1089, "I", "U", False, "completed literal110/111 first-order pairing and second-order residual"),
    (7, "OO", 0, 27, 1033, "T", "T", False, "completed literal200 and old201 generic open intersection"),
    (7, "11", 0, 27, 1024, "U", "U", False, "completed literal200 and old001 generic open intersection"),
    (7, "1O", 0, 27, 1025, "T", "U", True, "literal200 complete; compatible101 calculation pending"),
    (8, "0O", 0, 24, 1033, "I", "T", False, "completed literal100 second-order bound H<=1 against201"),
    (8, "01", 0, 24, 1025, "I", "U", False, "reuse literal 100; retain a bounded defect if budget allows"),
]
known_literal_right_raw = {1353: 0, 1097: 0, 1088: 4, 1089: 312, 1345: 1128,
                           1033: 0, 1024: 6}
if chi1346 is not None:
    known_literal_right_raw[1346] = chi1346["kernel_dimension"]
records = []
for priority, name, b, left, right, first, second, swap, purpose in jobs:
    orbit = orbits[name, b]
    relation = left ^ right
    mapped_left = transform(left, first, second, swap)
    mapped_right = transform(right, first, second, swap)
    assert transform(relation, first, second, swap) == 1033
    assert mapped_left == orbit["old_representative_character"]
    assert mapped_right == orbit["old_mate_character"]
    left_poly, right_poly = census.BASE[parts(left)], census.BASE[parts(right)]
    assert left_poly[11] + right_poly[11] == orbit["source_dimension"]
    assert left_poly[2] + right_poly[2] == orbit["incoming_degree_two_dimension"]
    records.append({
        "priority": priority,
        "full_type": name,
        "nonzero_partial_count": b,
        "character_orbit_size": orbit["character_orbit_size"],
        "currently_generic_h11_zero_certified": orbit["generic_h11_zero_certified"],
        "currently_generic_h11_bound_certified": orbit["generic_h11_upper_bound"] is not None,
        "current_generic_h11_upper_bound": orbit["generic_h11_upper_bound"],
        "current_mixed_certificate": orbit["mixed_certificate"],
        "purpose": purpose,
        "literal_left_character": left,
        "literal_right_character": right,
        "literal_left_parts": parts(left),
        "literal_right_parts": parts(right),
        "perturbation_character": relation,
        "perturbation_parts": parts(relation),
        "left_source_dimension": left_poly[11],
        "right_source_dimension": right_poly[11],
        "left_incoming_dimension": left_poly[2],
        "right_incoming_dimension": right_poly[2],
        "total_incoming_dimension": orbit["incoming_degree_two_dimension"],
        "ordinary_h11_parity": orbit["ordinary_h11_parity"],
        "minimum_raw_target_if_optimizing_this_orbit": orbit["incoming_degree_two_dimension"] + orbit["ordinary_h11_parity"],
        "cost_of_two_extra_h11_dimensions": 2 * orbit["character_orbit_size"],
        "known_literal_right_raw_nullity": known_literal_right_raw.get(right),
        **({
            "historical_stored_right_raw_nullity": 714,
            "right_literal_evidence_status": "literal 101 minor diagnosis pending; no current upper bound",
        } if right == 1025 else {}),
        "literal_right_new_evidence": (
            chi1346_path.name if right == 1346 and chi1346 is not None else None
        ),
        "known_literal_left_raw_nullity": (
            chi91["residual_nullity"] if left == 91 and chi91 is not None
            else chi344["residual_nullity"] if left == 344 and chi344 is not None
            else chi88["residual_nullity"] if left == 88 and chi88 is not None
            else chi27["residual_nullity"] if left == 27 and chi27 is not None
            else chi24["residual_nullity"] if left == 24 and chi24 is not None else None
        ),
        "literal_left_new_evidence": (
            chi91_path.name if left == 91 and chi91 is not None
            else chi344_path.name if left == 344 and chi344 is not None
            else chi88_path.name if left == 88 and chi88 is not None
            else chi27_path.name if left == 27 and chi27 is not None
            else chi24_path.name if left == 24 and chi24 is not None else None
        ),
        "whole_coordinate_transport": {
            "first_full_label_map": first,
            "second_full_label_map": second,
            "exchange_full_regions_after_label_maps": swap,
            "coordinate_image_zero_based": coordinate_permutation(first, second, swap),
            "top_orientation_sign": -1 if swap else 1,
            "mapped_left_character": mapped_left,
            "mapped_right_character": mapped_right,
            "mapped_perturbation_character": 1033,
            "scope": "transport whole C0+gamma and both bases with exterior monomial signs",
        },
    })

cut = []
for b, old_right_raw, old_right_incoming in ((0, 714, 2), (1, 312, 0), (2, 1128, 0)):
    rest = census.multiply(census.F[1], census.REST[(int(b > 0), int(b > 1), 0)])
    raw_lower = 7 * rest[8] + rest[4] - rest[11] - 7 * rest[7]
    old_left_incoming = census.BASE[(0, 3, int(b > 0), int(b > 1), 0)][2]
    h_difference = (raw_lower - old_left_incoming) - (old_right_raw - old_right_incoming)
    orbit = orbits["01", b]
    cut.append({
        "nonzero_partial_count": b,
        "old_left_raw_lower_bound": raw_lower,
        "old_left_incoming_dimension": old_left_incoming,
        "old_right_stored_raw_nullity": old_right_raw,
        "old_right_generic_h11_upper_bound": old_right_raw - old_right_incoming,
        "minimum_h11_left_after_first_order_only": h_difference,
        "minimum_weighted_h11_left_after_first_order_only": h_difference * orbit["character_orbit_size"],
        **({
            "scope": "historical conditional estimate; old101 literal minor diagnosis pending; not used in current ledger",
        } if b == 0 else {}),
    })

result = {
    "status": "theoretical production order and literal transport; no ranks launched by this script",
    "global_h11_target": 454,
    "ordinary_global_h11_parity": 14,
    "surplus_h11_budget_above_parity": 440,
    "remaining_orbit_count_after_first_pilot": len(records),
    "remaining_character_count_after_first_pilot": sum(r["character_orbit_size"] for r in records),
    "current_remaining_orbit_count": sum(r["current_generic_h11_upper_bound"] is None for r in records),
    "current_remaining_character_count": sum(r["character_orbit_size"] for r in records if r["current_generic_h11_upper_bound"] is None),
    "current_remaining_count_definition": "orbits without a current certified cohomology upper bound",
    "current_total_bounded_orbit_count": star["orbit_count_with_some_certified_upper_bound"],
    "current_total_bounded_character_count": star["character_count_with_some_certified_upper_bound"],
    "label_map": MAPS,
    "record": records,
    "first_order_obstruction": cut,
}
assert result["remaining_character_count_after_first_pilot"] == 684
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k not in ("record", "label_map")}, indent=2))
