"""Prepare chi344/221 with signed gamma1041 transport and an unknown old kernel."""

import importlib.util
import json
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
PREFIX = "nonic-mixed-second-order-344"


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("preparation exists; do not overwrite or resample")
    helper_path = WORK / "nonic-mixed-second-order-111-prepare-snapshot.py"
    spec = importlib.util.spec_from_file_location("signed_perturbation_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    previous_manifest = json.loads(
        (WORK / "nonic-mixed-second-order-111-manifest.json").read_text()
    )
    assert helper.digest(helper_path) == previous_manifest["preparation_source"]["sha256"]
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
    plan_path = WORK / "nonic-mixed-grading-next.json"
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    selected = next(record for record in plan["record"] if (
        record["full_type"] == "0O"
        and record["nonzero_partial_count"] == 2
    ))
    assert selected["literal_left_character"] == 344
    assert selected["literal_right_character"] == 1353
    assert selected["perturbation_character"] == 1041
    forward = selected["whole_coordinate_transport"]["coordinate_image_zero_based"]
    assert sorted(forward) == list(range(31))
    inverse = [0] * 31
    for old, new in enumerate(forward):
        inverse[new] = old
    assert helper.signed_transport((1 << 31) - 1, forward)[1] == 1
    assert helper.signed_transport((1 << 31) - 1, inverse)[1] == 1
    original_terms = {term["mask"]: term["coefficient"] for term in pilot["term"]}
    transported_terms = {}
    negative_count = 0
    for mask, coefficient in original_terms.items():
        new_mask, sign = helper.signed_transport(mask, inverse)
        assert new_mask not in transported_terms
        assert helper.charge(new_mask, charges) == 1041
        assert new_mask.bit_count() == 9
        transported_terms[new_mask] = (sign * coefficient) % 251
        negative_count += sign < 0
    assert len(transported_terms) == 8568
    assert sum(value != 0 for value in transported_terms.values()) == 8544
    round_trip = {}
    for mask, coefficient in transported_terms.items():
        original_mask, sign = helper.signed_transport(mask, forward)
        round_trip[original_mask] = (sign * coefficient) % 251
    assert round_trip == original_terms
    transport = {
        "source_perturbation_json": helper.describe(pilot_json),
        "source_perturbation_binary": helper.describe(pilot_binary),
        "transport_applied_to_gamma": "inverse of the recorded whole-family map",
        "coordinate_image_1041_to_1033": forward,
        "coordinate_image_1033_to_1041": inverse,
        "whole_family_label_operation_1041_to_1033": "(I,T), with no full-region exchange",
        "top_orientation_sign_both_directions": 1,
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
        "old_character": 1041,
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
    row_basis = helper.combined_basis("nonic-mixed-chi344", "row", 42608, 344, charges)
    column_basis = helper.combined_basis("nonic-finite-case-221", "column", 40384, 1353, charges)
    row_rank = WORK / "nonic-mixed-chi344-rank.json"
    column_rank = WORK / "nonic-finite-case-221-rank.json"
    assert json.loads(column_rank.read_text())["rank"] == 20192
    plan_snapshot = WORK / f"{PREFIX}-transport-plan-snapshot.json"
    with plan_snapshot.open("xb") as handle:
        handle.write(plan_bytes)
    source_snapshot = WORK / f"{PREFIX}-prepare-snapshot.py"
    with source_snapshot.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    result = {
        "status": "signed transported perturbation and exact bases prepared; old chi344 kernel size is not assumed",
        "prime": 251,
        "seed": pilot["seed"],
        "coefficient_resampled": False,
        "perturbation_degree": 9,
        "perturbation_old_character": 1041,
        "perturbation_space_dimension": 8568,
        "nonzero_perturbation_term_count": 8544,
        "row_old_character": 344,
        "column_old_character": 1353,
        "row_case": "literal chi344, old type 120",
        "column_case": "221",
        "rows": 42608,
        "columns": 40384,
        "row_old_wall_nullity": None,
        "row_old_wall_nullity_symbol": "k, to be taken from the actual authorized chi344 Schur certificate",
        "column_old_wall_nullity": 0,
        "incoming_degree_two_dimension": 0,
        "target_second_order_rank": None,
        "target_second_order_rank_formula": "k",
        "pairing": "G(row,column)=top(row wedge gamma1041 wedge column)",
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
        "planned_old_row_rank_certificate": "work/nonic-mixed-chi344-rank.json",
        "planned_old_row_schur_certificate": "work/nonic-mixed-chi344-schur.json",
        "old_column_rank_certificate": helper.describe(column_rank),
        "old_row_manifest": helper.describe(WORK / "nonic-mixed-chi344-manifest.json"),
        "old_column_manifest": helper.describe(WORK / "nonic-finite-case-221-manifest.json"),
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
        "row_old_wall_nullity": None,
        "elapsed_seconds": result["elapsed_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
