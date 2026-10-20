"""Character pairing and exact coordinate-star sizes for the selected quotient.

Only exterior character dimensions are used. No physical matrix is constructed.
"""

from collections import Counter
import importlib.util
import json
from math import comb
from pathlib import Path
import time


DIRECTORY = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "mixed_census", DIRECTORY / "nonic-mixed-grading-census.py"
)
census = importlib.util.module_from_spec(spec)
spec.loader.exec_module(census)
RELATION = (1, 1, 0, 0, 1)
RELATION_INTEGER = 1033
CHARGES = (
    list(range(1, 8))
    + [x << 3 for x in range(1, 8)]
    + [(x & 3) << 6 for x in range(1, 8)]
    + [(x & 3) << 8 for x in range(1, 8)]
    + [1024, 1024, 0]
)


def parts(value):
    return value & 7, (value >> 3) & 7, (value >> 6) & 3, (value >> 8) & 3, value >> 10


def encode(x):
    return x[0] | x[1] << 3 | x[2] << 6 | x[3] << 8 | x[4] << 10


def quotient(value):
    return value ^ RELATION_INTEGER if value >> 10 else value


def dimension(degree, character):
    return sum(
        census.BASE[parts(character ^ shift)][degree]
        for shift in (0, RELATION_INTEGER)
    )


def star_dimension(character, charge):
    return sum(
        (-1) ** (k - 1) * dimension(11 - k, character ^ (charge if k % 2 else 0))
        for k in range(1, 12)
    )


def run():
    started = time.monotonic()
    batch = json.loads((DIRECTORY / "nonic-finite-batch.json").read_text())
    current_path = Path(__file__).with_suffix(".json")
    current = json.loads(current_path.read_text()) if current_path.exists() else {}
    if any(record.get("validation_hold", {}).get("active") for record in (batch, current)):
        raise SystemExit(
            "Numerical evidence is on validation hold. Preserve historical reports; "
            "do not regenerate accepted upper bounds before the affected backend "
            "scope and supporting evidence are restored."
        )
    old = {record["case"]: record for record in batch["case"]}
    partial = {record["case"]: record for record in batch.get("partial_case", [])}
    # The current literal 101 minor diagnosis is unresolved. Retain its stored
    # values as history without allowing them to become a new mixed upper bound.
    old["101"] = {
        "status": "historical stored kernel; literal 101 minor diagnosis pending",
        "raw_nullity_upper_bound_generic": None,
        "cohomology_upper_bound_generic": None,
        "historical_stored_raw_nullity": 714,
        "historical_stored_h11_upper_bound": 712,
    }
    new_020_path = DIRECTORY / "nonic-mixed-second-order-020-schur.json"
    if new_020_path.exists():
        new_020 = json.loads(new_020_path.read_text())
        old["020"] = {
            "status": f"new production certificate {new_020_path.name}",
            "raw_nullity_upper_bound_generic": new_020["residual_nullity"],
            "cohomology_upper_bound_generic": new_020["residual_nullity"] - 4,
        }
    new_210_path = DIRECTORY / "nonic-mixed-chi91-schur.json"
    if new_210_path.exists():
        new_210 = json.loads(new_210_path.read_text())
        old["210"] = {
            "status": f"new literal character 91 certificate {new_210_path.name}",
            "raw_nullity_upper_bound_generic": new_210["residual_nullity"],
            "cohomology_upper_bound_generic": new_210["residual_nullity"],
            "source_record": new_210_path.name,
            "literal_old_character": 91,
        }
    new_120_path = DIRECTORY / "nonic-mixed-chi344-schur.json"
    if new_120_path.exists():
        new_120 = json.loads(new_120_path.read_text())
        old["120"] = {
            "status": f"new literal character 344 certificate {new_120_path.name}",
            "raw_nullity_upper_bound_generic": new_120["residual_nullity"],
            "cohomology_upper_bound_generic": new_120["residual_nullity"],
            "source_record": new_120_path.name,
            "literal_old_character": 344,
        }
    new_110_path = DIRECTORY / "nonic-mixed-chi88-schur.json"
    if new_110_path.exists():
        new_110 = json.loads(new_110_path.read_text())
        old["110"] = {
            "status": f"new literal character 88 certificate {new_110_path.name}",
            "raw_nullity_upper_bound_generic": new_110["residual_nullity"],
            "cohomology_upper_bound_generic": new_110["residual_nullity"] - 2,
            "source_record": new_110_path.name,
            "literal_old_character": 88,
        }
    new_200_path = DIRECTORY / "nonic-mixed-chi27-schur.json"
    if new_200_path.exists():
        new_200 = json.loads(new_200_path.read_text())
        old["200"] = {
            "status": f"new literal character 27 certificate {new_200_path.name}",
            "raw_nullity_upper_bound_generic": new_200["residual_nullity"],
            "cohomology_upper_bound_generic": new_200["residual_nullity"] - 1,
            "source_record": new_200_path.name,
            "incoming_record": "nonic-mixed-incoming-27.json",
            "literal_old_character": 27,
        }
    new_100_path = DIRECTORY / "nonic-mixed-chi24-schur.json"
    if new_100_path.exists():
        new_100 = json.loads(new_100_path.read_text())
        old["100"] = {
            "status": f"new literal character 24 certificate {new_100_path.name}",
            "raw_nullity_upper_bound_generic": new_100["residual_nullity"],
            "cohomology_upper_bound_generic": new_100["residual_nullity"] - 6,
            "source_record": new_100_path.name,
            "literal_old_character": 24,
        }
    mixed_paths = {
        ("00", 1): DIRECTORY / "nonic-mixed-second-order-coupling.json",
        ("00", 2): DIRECTORY / "nonic-mixed-second-order-020-coupling.json",
        ("1O", 1): DIRECTORY / "nonic-mixed-second-order-111-coupling.json",
        ("0O", 2): DIRECTORY / "nonic-mixed-second-order-344-coupling.json",
        ("01", 2): DIRECTORY / "nonic-mixed-two-kernel-344-coupling.json",
        ("1O", 2): DIRECTORY / "nonic-mixed-second-order-1346-coupling.json",
        ("0O", 1): DIRECTORY / "nonic-mixed-second-order-88-coupling.json",
        ("01", 1): DIRECTORY / "nonic-mixed-two-kernel-88-coupling.json",
        ("0O", 0): DIRECTORY / "nonic-mixed-second-order-24-coupling.json",
    }
    records = []
    for full_type, first, second, full_weight in (
        ("00", 0, 0, 1),
        ("01", 0, 1, 2),
        ("0O", 0, 2, 12),
        ("11", 1, 1, 1),
        ("1O", 1, 2, 12),
        ("OO", 2, 2, 36),
    ):
        for b in range(3):
            character = encode((first, second, int(b > 0), int(b > 1), 0))
            a = int(first != 0) + int(second != 0)
            aprime = int(first != 1) + int(second != 1)
            cases = [f"{a}{b}0", f"{aprime}{b}1"]
            source = dimension(11, character)
            incoming = dimension(2, character)
            coordinates = []
            for coordinate, charge in enumerate(CHARGES):
                rows = star_dimension(character, charge)
                columns = source - rows
                partners = [
                    j for j, other_charge in enumerate(CHARGES)
                    if j != coordinate and quotient(charge ^ other_charge) == character
                ]
                coordinates.append({
                    "coordinate": coordinate,
                    "old_charge": charge,
                    "quotient_charge": quotient(charge),
                    "row_count": rows,
                    "column_count": columns,
                    "residual_dimension_if_full_row_rank": columns - rows,
                    "float_matrix_bytes": 4 * rows * columns,
                    "float_matrix_gib": 4 * rows * columns / 2**30,
                    "float_residual_bytes": 4 * (columns - rows) ** 2,
                    "incoming_gate_passed": not partners,
                    "forced_incoming_partner_coordinate": partners,
                })
            assert sum(r["row_count"] for r in coordinates) == 11 * source
            eligible = [
                r for r in coordinates
                if r["incoming_gate_passed"] and r["row_count"] <= r["column_count"]
            ]
            assert eligible
            selected = max(eligible, key=lambda r: (r["row_count"], -r["coordinate"]))
            inheritance = []
            for case in cases:
                evidence = old.get(case, partial.get(case, {}))
                raw_upper = evidence.get("raw_nullity_upper_bound_generic")
                if raw_upper is None and "physical_wall_rank_lower_bound" in evidence:
                    raw_upper = evidence["source_dimension"] - evidence["physical_wall_rank_lower_bound"]
                inheritance.append({
                    "old_case": case,
                    "evidence_status": evidence.get("status", "uncomputed"),
                    "raw_nullity_upper_bound_generic": raw_upper,
                    "h11_upper_bound_generic": evidence.get("cohomology_upper_bound_generic"),
                    **{key: evidence[key] for key in (
                        "source_record", "incoming_record", "literal_old_character",
                        "historical_stored_raw_nullity", "historical_stored_h11_upper_bound",
                    ) if key in evidence},
                })
            both_zero = all(r["h11_upper_bound_generic"] == 0 for r in inheritance)
            pilot_path = mixed_paths.get((full_type, b))
            pilot = (
                json.loads(pilot_path.read_text())
                if pilot_path is not None and pilot_path.exists() else None
            )
            first_order_path = {
                ("01", 2): DIRECTORY / "nonic-mixed-two-kernel-344-residual.json",
                ("01", 1): DIRECTORY / "nonic-mixed-two-kernel-88-residual.json",
            }.get((full_type, b))
            first_order = (
                json.loads(first_order_path.read_text())
                if first_order_path is not None and pilot is not None else None
            )
            old_kernel_dimension = (
                first_order["a_cols"] if first_order is not None
                else pilot.get("kernel_cols", pilot.get("rhs_width")) if pilot is not None else None
            )
            new_raw_upper = (
                pilot.get("formal_wall_nullity_upper_bound", old_kernel_dimension - pilot["rank"])
                if pilot is not None else None
            )
            mixed_certificate = (
                {
                    "record": pilot_path.name,
                    "method": "first-order kernel pairing and second-order residual form" if first_order is not None else "second-order kernel form",
                    "old_character_pair": [character, character ^ RELATION_INTEGER],
                    "literal_old_character_pair": {("1O", 1): [91, 1089], ("0O", 2): [344, 1353], ("01", 2): [344, 1345], ("1O", 2): [329, 1346], ("0O", 1): [88, 1097], ("01", 1): [88, 1089], ("0O", 0): [24, 1033]}.get((full_type, b), [character, character ^ RELATION_INTEGER]),
                    "perturbation_old_character": {("1O", 1): 1050, ("0O", 2): 1041, ("01", 2): 1049, ("1O", 2): 1035, ("0O", 1): 1041, ("01", 1): 1049, ("0O", 0): 1041}.get((full_type, b), 1033),
                    "transported_perturbation_old_character": 1033,
                    "old_kernel_dimension": old_kernel_dimension,
                    "second_order_rank": pilot["rank"],
                    "raw_nullity_upper_bound_generic": new_raw_upper,
                    "h11_upper_bound_generic": max(0, new_raw_upper - incoming),
                    **({
                        "old_kernel_character": 1346,
                        "old_kernel_record": "nonic-mixed-second-order-1346-kernel.json",
                        "literal_old_rank_record": "nonic-mixed-chi1346-rank.json",
                    } if (full_type, b) == ("1O", 2) else {}),
                    **({
                        "right_old_kernel_dimension": first_order["d_cols"],
                        "first_order_record": first_order_path.name,
                        "first_order_rank": first_order["rank"],
                        "first_order_residual_dimension": first_order["residual_dimension"],
                    } if first_order is not None else {}),
                }
                if pilot is not None
                else None
            )
            pair_raw_upper = (
                sum(r["raw_nullity_upper_bound_generic"] for r in inheritance)
                if all(r["raw_nullity_upper_bound_generic"] is not None for r in inheritance)
                else None
            )
            if mixed_certificate is not None:
                pair_raw_upper = min(
                    pair_raw_upper if pair_raw_upper is not None else source,
                    mixed_certificate["raw_nullity_upper_bound_generic"],
                )
            pair_h_upper = (
                max(0, pair_raw_upper - incoming) if pair_raw_upper is not None else None
            )
            records.append({
                "full_type": full_type,
                "nonzero_partial_count": b,
                "old_representative_character": character,
                "old_mate_character": character ^ RELATION_INTEGER,
                "old_representative_parts": parts(character),
                "old_mate_parts": parts(character ^ RELATION_INTEGER),
                "old_case_pair": cases,
                "character_orbit_size": full_weight * comb(2, b) * 3**b,
                "source_dimension": source,
                "incoming_degree_two_dimension": incoming,
                "ordinary_h11_parity": (source - incoming) % 2,
                "inherited_generic_h11_zero": both_zero,
                "mixed_certificate": mixed_certificate,
                "generic_raw_nullity_upper_bound": pair_raw_upper,
                "generic_h11_upper_bound": pair_h_upper,
                "generic_h11_zero_certified": pair_h_upper == 0,
                "generic_h11_bound_certified": pair_h_upper is not None,
                "old_evidence": inheritance,
                "selected": selected,
                "coordinate": coordinates,
            })
    result = {
        "status": "exact character/star planning census; no physical matrix or rank",
        "relation_parts": RELATION,
        "relation_integer": RELATION_INTEGER,
        "quotient_representative_rule": "toggle relation1033 when old spectator bit is1; representative is in0..1023",
        "old_coordinate_charge": CHARGES,
        "quotient_coordinate_charge": [quotient(x) for x in CHARGES],
        "canonical_case_count": 18,
        "character_count": sum(r["character_orbit_size"] for r in records),
        "selection_rule": "maximize rows among stars without forced incoming vectors and with rows<=columns; smallest coordinate breaks ties; no byte cap imposed in planning",
        "total_incoming_dimension": sum(r["character_orbit_size"] * r["incoming_degree_two_dimension"] for r in records),
        "total_ordinary_h11_parity": sum(r["character_orbit_size"] * r["ordinary_h11_parity"] for r in records),
        "inherited_h11_zero_orbit_count": sum(r["inherited_generic_h11_zero"] for r in records),
        "inherited_h11_zero_character_count": sum(r["character_orbit_size"] for r in records if r["inherited_generic_h11_zero"]),
        "generic_h11_zero_orbit_count": sum(r["generic_h11_zero_certified"] for r in records),
        "generic_h11_zero_character_count": sum(r["character_orbit_size"] for r in records if r["generic_h11_zero_certified"]),
        "remaining_orbit_count": sum(r["generic_h11_upper_bound"] is None for r in records),
        "remaining_character_count": sum(r["character_orbit_size"] for r in records if r["generic_h11_upper_bound"] is None),
        "remaining_orbit_count_definition": "orbits without a current certified cohomology upper bound",
        "global_target_h11_upper_bound": 454,
        "global_target_raw_nullity_upper_bound": 919,
        "orbit_count_with_some_certified_upper_bound": sum(r["generic_h11_upper_bound"] is not None for r in records),
        "character_count_with_some_certified_upper_bound": sum(r["character_orbit_size"] for r in records if r["generic_h11_upper_bound"] is not None),
        "weighted_h11_upper_bound_in_covered_sectors": sum(
            r["character_orbit_size"] * r["generic_h11_upper_bound"]
            for r in records if r["generic_h11_upper_bound"] is not None
        ),
        "global_h11_upper_bound": (
            sum(r["character_orbit_size"] * r["generic_h11_upper_bound"] for r in records)
            if all(r["generic_h11_upper_bound"] is not None for r in records) else None
        ),
        "maximum_selected_rows": max(r["selected"]["row_count"] for r in records),
        "maximum_selected_residual": max(r["selected"]["residual_dimension_if_full_row_rank"] for r in records),
        "maximum_selected_float_matrix_bytes": max(r["selected"]["float_matrix_bytes"] for r in records),
        "maximum_selected_float_residual_bytes": max(r["selected"]["float_residual_bytes"] for r in records),
        "all_selected_float_matrices_exceed_two_gib": all(r["selected"]["float_matrix_bytes"] > 2**31 for r in records),
        "time_seconds": time.monotonic() - started,
        "record": records,
    }
    assert result["character_count"] == 1024
    assert result["total_incoming_dimension"] == 465
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    ledger = {
        "status": "generic upper-bound ledger using completed physical mixed certificates",
        "target_h11": 454,
        "target_raw": 919,
        "generic_incoming_dimension": 465,
        "closed_h11_zero_orbit_count": result["generic_h11_zero_orbit_count"],
        "closed_h11_zero_character_count": result["generic_h11_zero_character_count"],
        "bounded_h11_orbit_count": result["orbit_count_with_some_certified_upper_bound"],
        "bounded_h11_character_count": result["character_count_with_some_certified_upper_bound"],
        "weighted_h11_upper_bound_in_covered_sectors": result["weighted_h11_upper_bound_in_covered_sectors"],
        "global_h11_upper_bound": result["global_h11_upper_bound"],
        "unbounded_orbit_count": sum(r["generic_h11_upper_bound"] is None for r in records),
        "record": [{
            k: r[k] for k in (
                "full_type", "nonzero_partial_count", "character_orbit_size",
                "source_dimension", "incoming_degree_two_dimension", "ordinary_h11_parity",
                "generic_raw_nullity_upper_bound", "generic_h11_upper_bound",
                "generic_h11_zero_certified", "generic_h11_bound_certified",
                "old_case_pair", "mixed_certificate", "old_evidence",
            )
        } for r in records],
    }
    (DIRECTORY / "nonic-mixed-grading-ledger.json").write_text(json.dumps(ledger, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("record", "old_coordinate_charge", "quotient_coordinate_charge")}, indent=2))
    for r in records:
        selected = r["selected"]
        print(r["full_type"], r["nonzero_partial_count"], r["old_case_pair"],
              r["character_orbit_size"], r["source_dimension"],
              r["incoming_degree_two_dimension"], r["inherited_generic_h11_zero"],
              selected["coordinate"], selected["row_count"], selected["column_count"],
              selected["residual_dimension_if_full_row_rank"],
              selected["float_matrix_bytes"])


if __name__ == "__main__":
    run()
