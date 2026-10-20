"""Prepare new literal chi1346 against full chi329 using signed gamma1035."""

import importlib.util
import json
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
PREFIX = "nonic-mixed-second-order-1346"


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("preparation exists; no overwrite or resampling")
    helper_path = WORK / "nonic-mixed-second-order-111-prepare-snapshot.py"
    spec = importlib.util.spec_from_file_location("signed_1346_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    reference = json.loads((WORK / "nonic-mixed-second-order-111-manifest.json").read_text())
    assert helper.digest(helper_path) == reference["preparation_source"]["sha256"]
    helper.PREFIX = PREFIX
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    pilot_json = WORK / "nonic-mixed-second-order-coefficient.json"
    pilot_binary = WORK / "nonic-mixed-second-order-coefficient.bin"
    assert helper.digest(c0_json) == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert helper.digest(c0_binary) == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    assert helper.digest(pilot_json) == "c83ea7b22985f3f1e7d5ce29262388771fbe2f03f729f85f55be74011bdd5151"
    assert helper.digest(pilot_binary) == "12c60660d7188048b0a59c2b3d94bdf95dbb9379d8f74b0a8352e8483ac22579"
    c0 = json.loads(c0_json.read_text())
    pilot = json.loads(pilot_json.read_text())
    charges = c0["coordinate_charges"]
    assert pilot["old_coordinate_charges"] == charges
    plan_bytes = (WORK / "nonic-mixed-grading-next.json").read_bytes()
    selected = next(record for record in json.loads(plan_bytes)["record"] if (
        record["full_type"] == "1O" and record["nonzero_partial_count"] == 2
    ))
    assert (selected["literal_left_character"], selected["literal_right_character"]) == (329, 1346)
    assert selected["perturbation_character"] == 1035
    forward = selected["whole_coordinate_transport"]["coordinate_image_zero_based"]
    assert sorted(forward) == list(range(31))
    inverse = [0] * 31
    for old, new in enumerate(forward):
        inverse[new] = old
    assert helper.signed_transport((1 << 31) - 1, forward)[1] == -1
    assert helper.signed_transport((1 << 31) - 1, inverse)[1] == -1
    original_terms = {term["mask"]: term["coefficient"] for term in pilot["term"]}
    transported_terms = {}
    negative_count = 0
    for mask, coefficient in original_terms.items():
        new_mask, sign = helper.signed_transport(mask, inverse)
        assert new_mask not in transported_terms
        assert new_mask.bit_count() == 9
        assert helper.charge(new_mask, charges) == 1035
        transported_terms[new_mask] = sign * coefficient % 251
        negative_count += sign < 0
    assert len(transported_terms) == 8568
    assert sum(value != 0 for value in transported_terms.values()) == 8544
    round_trip = {}
    for mask, coefficient in transported_terms.items():
        old_mask, sign = helper.signed_transport(mask, forward)
        round_trip[old_mask] = sign * coefficient % 251
    assert round_trip == original_terms
    transport = {
        "source_perturbation_json": helper.describe(pilot_json),
        "source_perturbation_binary": helper.describe(pilot_binary),
        "transport_applied_to_gamma": "inverse of the recorded whole-family map",
        "coordinate_image_1035_to_1033": forward,
        "coordinate_image_1033_to_1035": inverse,
        "whole_family_label_operation_1035_to_1033": "(U,I), then exchange the two full seven-coordinate regions",
        "top_orientation_sign_both_directions": -1,
        "exterior_monomial_sign": "parity of inversions in the coordinate-image list of the increasing original support",
        "negative_monomial_sign_count": negative_count,
        "signed_round_trip_to_original_gamma_exact": True,
        "C0_transformed_for_this_literal_probe": False,
        "whole_family_scope": "the forward map sends unchanged C0 plus transported gamma to forward(C0) plus the original gamma, inside the character-1033 family",
    }
    gamma_json = WORK / f"{PREFIX}-coefficient.json"
    gamma_binary = WORK / f"{PREFIX}-coefficient.bin"
    helper.save_json(gamma_json, {
        "status": "exact signed coordinate transport of original pilot gamma; no resampling",
        "prime": 251,
        "seed": pilot["seed"],
        "coefficient_resampled": False,
        "degree": 9,
        "old_character": 1035,
        "old_coordinate_charges": charges,
        "term_count_including_zero": 8568,
        "nonzero_term_count": 8544,
        "transport": transport,
        "term": [
            {"mask": mask, "coefficient": transported_terms[mask]}
            for mask in sorted(transported_terms)
        ],
    })
    with gamma_binary.open("xb") as handle:
        handle.write(b"".join(
            struct.pack("<IH", mask, transported_terms[mask])
            for mask in sorted(transported_terms)
        ))
    row_basis = helper.combined_basis("nonic-mixed-chi1346", "row", 37864, 1346, charges)
    column_basis = helper.combined_basis("nonic-finite-star", "column", 44564, 329, charges)
    row_rank = WORK / "nonic-mixed-chi1346-rank.json"
    column_rank = WORK / "nonic-finite-star-rank.json"
    column_schur = WORK / "nonic-finite-star-schur-rank.json"
    assert json.loads(column_rank.read_text())["rank"] == 15808
    column_schur_record = json.loads(column_schur.read_text())
    assert column_schur_record["physical_wall_rank"] == 44564
    assert column_schur_record["residual_nullity"] == 0
    plan_snapshot = WORK / f"{PREFIX}-transport-plan-snapshot.json"
    with plan_snapshot.open("xb") as handle:
        handle.write(plan_bytes)
    source_snapshot = WORK / f"{PREFIX}-prepare-snapshot.py"
    with source_snapshot.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    result = {
        "status": "new literal chi1346 and full chi329 prepared with signed gamma1035; actual chi1346 kernel is pending",
        "prime": 251,
        "seed": pilot["seed"],
        "coefficient_resampled": False,
        "mixed_orbit": "1O,b=2",
        "perturbation_degree": 9,
        "perturbation_old_character": 1035,
        "perturbation_space_dimension": 8568,
        "nonzero_perturbation_term_count": 8544,
        "row_old_character": 1346,
        "column_old_character": 329,
        "row_case": "new literal chi1346, old type 121",
        "column_case": "historical literal chi329, old type 220",
        "rows": 37864,
        "columns": 44564,
        "row_old_wall_nullity": None,
        "row_old_wall_nullity_symbol": "k, to be established from the new literal chi1346 square cross rank",
        "column_old_wall_nullity": 0,
        "incoming_degree_two_dimension": 0,
        "target_second_order_rank": None,
        "target_second_order_rank_formula": "k",
        "pairing": "G(row,column)=top(row wedge gamma1035 wedge column)",
        "old_coefficient_preserved": True,
        "old_coefficient_json": helper.describe(c0_json),
        "old_coefficient_binary": helper.describe(c0_binary),
        "perturbation_json": helper.describe(gamma_json),
        "perturbation_binary": helper.describe(gamma_binary),
        "coefficient_transport": transport,
        "transport_plan": helper.describe(plan_snapshot),
        "row_basis": row_basis,
        "column_basis": column_basis,
        "old_row_rank_certificate": helper.describe(row_rank) if row_rank.exists() else None,
        "planned_old_row_rank_certificate": "work/nonic-mixed-chi1346-rank.json",
        "old_column_rank_certificate": helper.describe(column_rank),
        "old_column_schur_certificate": helper.describe(column_schur),
        "old_row_manifest": helper.describe(WORK / "nonic-mixed-chi1346-manifest.json"),
        "old_column_manifest": helper.describe(WORK / "nonic-finite-star-manifest.json"),
        "preparation_source": helper.describe(source_snapshot),
        "transport_helper_source": helper.describe(helper_path),
        "cross_generator_source": helper.describe(WORK / "nonic-mixed-cross-stream.cpp"),
        "included_generator_source": helper.describe(WORK / "nonic-wall-star-stream.cpp"),
        "planned_cross_argv": [
            "/tmp/nonic-mixed-cross-stream",
            "--row-basis", row_basis["combined_basis"]["path"],
            "--column-basis", column_basis["combined_basis"]["path"],
            "--coeff", str(gamma_binary.relative_to(helper.UNIT)),
            "--prime", "251",
            "--output", f"tmp/{PREFIX}-cross-block.bin",
        ],
        "stream_format": "packed little-endian uint32 row, uint32 column, uint16 residue",
        "elapsed_seconds": time.monotonic() - started,
    }
    helper.save_json(manifest_path, result)
    print(json.dumps({
        "manifest": helper.describe(manifest_path),
        "perturbation_binary": helper.describe(gamma_binary),
        "row_basis": row_basis["combined_basis"],
        "column_basis": column_basis["combined_basis"],
        "negative_monomial_sign_count": negative_count,
        "elapsed_seconds": result["elapsed_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
