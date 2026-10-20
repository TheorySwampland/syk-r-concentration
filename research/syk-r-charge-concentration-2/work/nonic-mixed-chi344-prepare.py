"""Prepare the authorized literal character-344 star, with no native launch."""

import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-chi344"
CHARACTER = 344
COORDINATE = 0


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": digest(path),
    }


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("literal preparation exists; no overwrite is permitted")
    helper_path = WORK / "nonic-finite-star-prepare.py"
    assert digest(helper_path) == "aa1813d54ebb384ecad10a0509339929bdd1cd05c93fc0f36a0559723c4844dd"
    spec = importlib.util.spec_from_file_location("literal_finite_basis", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    coefficient_json = WORK / "nonic-finite-star-coefficient.json"
    coefficient_binary = WORK / "nonic-finite-star-coefficient.bin"
    assert digest(coefficient_json) == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert digest(coefficient_binary) == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    coefficient = json.loads(coefficient_json.read_text())
    assert coefficient["coordinate_charges"] == helper.CHARGES
    plan_path = WORK / "nonic-mixed-grading-next.json"
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    selected_plan = [
        item for item in plan["record"] if item["literal_left_character"] == CHARACTER
    ]
    assert {item["full_type"] for item in selected_plan} == {"0O", "01"}
    assert all(item["left_source_dimension"] == 42608 for item in selected_plan)
    census_path = WORK / "nonic-finite-star-census.json"
    census_bytes = census_path.read_bytes()
    census = json.loads(census_bytes)
    selected_census = next(item for item in census["record"] if (
        item["nonzero_full_block_count"],
        item["nonzero_partial_block_count"],
        item["spectator_character"],
    ) == (1, 2, 0))
    assert selected_census["canonical_character"] == 321
    preferred = selected_census["preferred"]
    assert preferred["coordinate"] == 7
    assert (preferred["row_count"], preferred["column_count"]) == (15880, 26728)

    left = helper.half_basis(helper.CHARGES[:15], 0)
    right = helper.half_basis(helper.CHARGES[15:], 15)
    source = helper.basis(left, right, 11, CHARACTER)
    incoming = helper.basis(left, right, 2, CHARACTER)
    star_incoming = helper.basis(
        left, right, 1, CHARACTER ^ helper.CHARGES[COORDINATE]
    )
    rows = [mask for mask in source if mask & (1 << COORDINATE)]
    columns = [mask for mask in source if not mask & (1 << COORDINATE)]
    assert (len(source), len(rows), len(columns)) == (42608, 15880, 26728)
    assert len(incoming) == len(star_incoming) == 0
    assert 4 * len(rows) * len(columns) == 1697762560
    paths = {}
    for label, masks in (("source", source), ("row", rows), ("column", columns)):
        path = WORK / f"{PREFIX}-{label}-mask.bin"
        with path.open("xb") as handle:
            handle.write(b"".join(struct.pack("<I", mask) for mask in masks))
        paths[label] = path
    source_snapshot = WORK / f"{PREFIX}-prepare-snapshot.py"
    plan_snapshot = WORK / f"{PREFIX}-plan-snapshot.json"
    census_snapshot = WORK / f"{PREFIX}-census-snapshot.json"
    for path, data in (
        (source_snapshot, Path(__file__).read_bytes()),
        (plan_snapshot, plan_bytes),
        (census_snapshot, census_bytes),
    ):
        with path.open("xb") as handle:
            handle.write(data)
    star_source = WORK / "nonic-wall-star-stream.cpp"
    d_source = WORK / "nonic-wall-D-stream.cpp"
    assert digest(star_source) == "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e"
    assert digest(d_source) == "6d316f88a34a5e5942065b9f57ee154cb38a858c01b5472deaef0c66566f7c8f"
    result = {
        "status": "literal bases and metadata prepared; no native stream, solve, or rank launched",
        "literal_character": CHARACTER,
        "literal_character_components": [0, 3, 1, 1, 0],
        "orbit_type": "120",
        "uses_canonical_character_basis": False,
        "canonical_orbit_character_for_comparison_only": 321,
        "coordinate_charges": helper.CHARGES,
        "source_degree": 11,
        "source_dimension": len(source),
        "incoming_degree_two_dimension": len(incoming),
        "coordinate": COORDINATE,
        "coordinate_charge": helper.CHARGES[COORDINATE],
        "star_incoming_partner_character": CHARACTER ^ helper.CHARGES[COORDINATE],
        "star_incoming_partner_degree_one_dimension": len(star_incoming),
        "row_count": len(rows),
        "column_count": len(columns),
        "residual_dimension_if_full_row_rank": len(columns) - len(rows),
        "star_selection": "canonical old120 preferred coordinate7 maps to literal coordinate0 under T on the first full region followed by full-region exchange; literal basis and counts independently enumerated from the original charges",
        "two_isotropic_spectator_halves": False,
        "prime": 251,
        "coefficient_seed": coefficient["seed"],
        "coefficient_resampled": False,
        "same_literal_coefficient_as_historical_character_329": True,
        "coefficient_space_dimension": coefficient["term_count_including_zero"],
        "nonzero_coefficient_count": coefficient["nonzero_term_count"],
        "basis_order": "increasing unsigned 31-bit support mask within each piece",
        "mask_binary_format": "little-endian uint32, no header",
        "pairing": "top(row wedge coefficient wedge column)",
        "dense_float_bytes": 4 * len(rows) * len(columns),
        "planned_stage_cap_seconds": 300,
        "planned_rank_array_limit_bytes": 2 * 1024**3,
        "planned_peak_process_limit_bytes": 6 * 1024**3,
        "perturbation_prepared": False,
        "row_basis": describe(paths["row"]),
        "column_basis": describe(paths["column"]),
        "source_basis": describe(paths["source"]),
        "old_coefficient_binary": describe(coefficient_binary),
        "old_coefficient_json": describe(coefficient_json),
        "file": {
            "coefficient_json": describe(coefficient_json),
            "coefficient_binary": describe(coefficient_binary),
            "source_mask": describe(paths["source"]),
            "row_mask": describe(paths["row"]),
            "column_mask": describe(paths["column"]),
            "basis_helper_source": describe(helper_path),
            "preparation_source": describe(source_snapshot),
            "planning_record": describe(plan_snapshot),
            "selection_census": describe(census_snapshot),
            "constructor_source": describe(star_source),
            "D_constructor_source": describe(d_source),
        },
        "planned_B_argv": [
            "/tmp/nonic-wall-star-stream",
            "--row-basis", str(paths["row"].relative_to(UNIT)),
            "--column-basis", str(paths["column"].relative_to(UNIT)),
            "--coeff", str(coefficient_binary.relative_to(UNIT)),
            "--prime", "251",
            "--coordinate", str(COORDINATE),
            "--output", f"tmp/{PREFIX}-cross-block.bin",
        ],
        "planned_D_argv": [
            "/tmp/nonic-wall-D-stream",
            "--basis", str(paths["column"].relative_to(UNIT)),
            "--coeff", str(coefficient_binary.relative_to(UNIT)),
            "--prime", "251",
            "--coordinate", str(COORDINATE),
            "--output", f"tmp/{PREFIX}-D.bin",
        ],
        "elapsed_seconds": time.monotonic() - started,
    }
    with manifest_path.open("x") as handle:
        handle.write(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "manifest": describe(manifest_path),
        "source": describe(paths["source"]),
        "row": describe(paths["row"]),
        "column": describe(paths["column"]),
        "elapsed_seconds": result["elapsed_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
