"""Prepare the literal 111/chi91 probe by signed transport of the pilot gamma."""

import hashlib
import json
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-second-order-111"
PRIME = 251


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": digest(path),
    }


def save_json(path, value):
    with path.open("x") as handle:
        handle.write(json.dumps(value, indent=2) + "\n")


def signed_transport(mask, permutation):
    images = [permutation[index] for index in range(31) if mask & (1 << index)]
    inversions = sum(
        images[i] > images[j]
        for i in range(len(images))
        for j in range(i + 1, len(images))
    )
    return sum(1 << index for index in images), (-1 if inversions % 2 else 1)


def charge(mask, charges):
    result = 0
    for index, value in enumerate(charges):
        if mask & (1 << index):
            result ^= value
    return result


def combined_basis(original_prefix, label, expected, original_character, charges):
    original = WORK / original_prefix
    row = original.with_name(original.name + "-row-mask.bin")
    column = original.with_name(original.name + "-column-mask.bin")
    source = original.with_name(original.name + "-source-mask.bin")
    data = row.read_bytes() + column.read_bytes()
    masks = [item[0] for item in struct.iter_unpack("<I", data)]
    source_masks = [item[0] for item in struct.iter_unpack("<I", source.read_bytes())]
    assert len(masks) == expected
    assert len(set(masks)) == expected
    assert sorted(masks) == source_masks
    assert all(mask.bit_count() == 11 for mask in masks)
    assert all(charge(mask, charges) == original_character for mask in masks)
    destination = WORK / f"{PREFIX}-{label}-mask.bin"
    with destination.open("xb") as handle:
        handle.write(data)
    return {
        "original_prefix": original_prefix,
        "old_character": original_character,
        "basis_order": "original physical W basis followed by original U basis",
        "W_dimension": row.stat().st_size // 4,
        "U_dimension": column.stat().st_size // 4,
        "original_W": describe(row),
        "original_U": describe(column),
        "original_sorted_source": describe(source),
        "combined_basis": describe(destination),
    }


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("preparation exists; do not overwrite or resample")
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    pilot_json = WORK / "nonic-mixed-second-order-coefficient.json"
    pilot_binary = WORK / "nonic-mixed-second-order-coefficient.bin"
    assert digest(c0_json) == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert digest(c0_binary) == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    assert digest(pilot_json) == "c83ea7b22985f3f1e7d5ce29262388771fbe2f03f729f85f55be74011bdd5151"
    assert digest(pilot_binary) == "12c60660d7188048b0a59c2b3d94bdf95dbb9379d8f74b0a8352e8483ac22579"
    c0 = json.loads(c0_json.read_text())
    pilot = json.loads(pilot_json.read_text())
    charges = c0["coordinate_charges"]
    assert pilot["old_coordinate_charges"] == charges
    assert pilot["old_character"] == 1033
    plan_path = WORK / "nonic-mixed-grading-next.json"
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    selected = next(record for record in plan["record"] if (
        record["full_type"] == "1O"
        and record["nonzero_partial_count"] == 1
    ))
    assert selected["literal_left_character"] == 91
    assert selected["literal_right_character"] == 1089
    assert selected["perturbation_character"] == 1050
    transport = selected["whole_coordinate_transport"]
    forward = transport["coordinate_image_zero_based"]
    assert sorted(forward) == list(range(31))
    inverse = [0] * 31
    for old, new in enumerate(forward):
        inverse[new] = old
    assert signed_transport((1 << 31) - 1, forward)[1] == -1
    assert signed_transport((1 << 31) - 1, inverse)[1] == -1

    original_terms = {term["mask"]: term["coefficient"] for term in pilot["term"]}
    transported_terms = {}
    negative_sign_count = 0
    for mask, value in original_terms.items():
        new_mask, sign = signed_transport(mask, inverse)
        assert new_mask not in transported_terms
        assert new_mask.bit_count() == 9
        assert charge(new_mask, charges) == 1050
        transported_terms[new_mask] = (sign * value) % PRIME
        negative_sign_count += sign < 0
    assert len(transported_terms) == 8568
    assert sum(value != 0 for value in transported_terms.values()) == 8544
    round_trip = {}
    for mask, value in transported_terms.items():
        original_mask, sign = signed_transport(mask, forward)
        round_trip[original_mask] = (sign * value) % PRIME
    assert round_trip == original_terms
    gamma_json = WORK / f"{PREFIX}-coefficient.json"
    gamma_binary = WORK / f"{PREFIX}-coefficient.bin"
    coefficient_transport = {
        "source_perturbation_json": describe(pilot_json),
        "source_perturbation_binary": describe(pilot_binary),
        "transport_applied_to_gamma": "inverse of the recorded whole-family map",
        "coordinate_image_1050_to_1033": forward,
        "coordinate_image_1033_to_1050": inverse,
        "whole_family_label_operation_1050_to_1033": "(T,U), then exchange the two full seven-coordinate regions",
        "top_orientation_sign_both_directions": -1,
        "exterior_monomial_sign": "parity of inversions in the coordinate-image list of the increasing original support",
        "negative_monomial_sign_count": negative_sign_count,
        "signed_round_trip_to_original_gamma_exact": True,
        "C0_transformed_for_this_literal_probe": False,
        "whole_family_scope": "the forward map sends unchanged C0 plus transported gamma to forward(C0) plus the original gamma, inside the character-1033 family",
    }
    save_json(gamma_json, {
        "status": "exact signed coordinate transport of the original pilot perturbation; no resampling",
        "prime": PRIME,
        "seed": pilot["seed"],
        "coefficient_resampled": False,
        "degree": 9,
        "old_character": 1050,
        "old_coordinate_charges": charges,
        "term_count_including_zero": len(transported_terms),
        "nonzero_term_count": 8544,
        "transport": coefficient_transport,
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
    row_basis = combined_basis("nonic-finite-case-111", "row", 36488, 1089, charges)
    column_basis = combined_basis("nonic-mixed-chi91", "column", 43586, 91, charges)
    row_rank = WORK / "nonic-finite-case-111-rank.json"
    column_rank = WORK / "nonic-mixed-chi91-rank.json"
    column_schur = WORK / "nonic-mixed-chi91-schur.json"
    assert json.loads(row_rank.read_text())["rank"] == 18088
    assert json.loads(column_rank.read_text())["rank"] == 16078
    column_schur_record = json.loads(column_schur.read_text())
    assert column_schur_record["physical_wall_rank"] == 43586
    assert column_schur_record["residual_nullity"] == 0
    plan_snapshot = WORK / f"{PREFIX}-transport-plan-snapshot.json"
    with plan_snapshot.open("xb") as handle:
        handle.write(plan_bytes)
    source_snapshot = WORK / f"{PREFIX}-prepare-snapshot.py"
    with source_snapshot.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    cross_source = WORK / "nonic-mixed-cross-stream.cpp"
    star_source = WORK / "nonic-wall-star-stream.cpp"
    result = {
        "status": "signed transported perturbation and exact physical bases prepared; no native stream, solve, or rank launched",
        "prime": PRIME,
        "seed": pilot["seed"],
        "coefficient_resampled": False,
        "perturbation_degree": 9,
        "perturbation_old_character": 1050,
        "perturbation_space_dimension": 8568,
        "nonzero_perturbation_term_count": 8544,
        "row_old_character": 1089,
        "column_old_character": 91,
        "row_case": "111",
        "column_case": "literal chi91, old type 210",
        "rows": 36488,
        "columns": 43586,
        "row_old_wall_nullity": 312,
        "column_old_wall_nullity": 0,
        "incoming_degree_two_dimension": 0,
        "target_second_order_rank": 312,
        "target_second_order_rank_formula": "312",
        "pairing": "G(row,column)=top(row wedge gamma1050 wedge column)",
        "old_coefficient_preserved": True,
        "old_coefficient_json": describe(c0_json),
        "old_coefficient_binary": describe(c0_binary),
        "perturbation_json": describe(gamma_json),
        "perturbation_binary": describe(gamma_binary),
        "coefficient_transport": coefficient_transport,
        "transport_plan": describe(plan_snapshot),
        "row_basis": row_basis,
        "column_basis": column_basis,
        "old_row_rank_certificate": describe(row_rank),
        "old_column_rank_certificate": describe(column_rank),
        "old_column_schur_certificate": describe(column_schur),
        "old_row_manifest": describe(WORK / "nonic-finite-case-111-manifest.json"),
        "old_column_manifest": describe(WORK / "nonic-mixed-chi91-manifest.json"),
        "preparation_source": describe(source_snapshot),
        "cross_generator_source": describe(cross_source),
        "included_generator_source": describe(star_source),
        "planned_cross_argv": [
            "/tmp/nonic-mixed-cross-stream",
            "--row-basis", row_basis["combined_basis"]["path"],
            "--column-basis", column_basis["combined_basis"]["path"],
            "--coeff", str(gamma_binary.relative_to(UNIT)),
            "--prime", "251",
            "--output", f"tmp/{PREFIX}-cross-block.bin",
        ],
        "stream_format": "packed little-endian uint32 row, uint32 column, uint16 residue",
        "elapsed_seconds": time.monotonic() - started,
    }
    save_json(manifest_path, result)
    print(json.dumps({
        "manifest": describe(manifest_path),
        "perturbation_binary": describe(gamma_binary),
        "row_basis": row_basis["combined_basis"],
        "column_basis": column_basis["combined_basis"],
        "negative_monomial_sign_count": negative_sign_count,
        "elapsed_seconds": result["elapsed_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
