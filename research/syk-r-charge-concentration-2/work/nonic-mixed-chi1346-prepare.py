"""Prepare the new literal spectator character 1346; launch no native work."""

import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-chi1346"


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("literal preparation exists; do not overwrite")
    helper_path = WORK / "nonic-finite-star-prepare.py"
    assert describe(helper_path)["sha256"] == "aa1813d54ebb384ecad10a0509339929bdd1cd05c93fc0f36a0559723c4844dd"
    spec = importlib.util.spec_from_file_location("literal_spectator_basis", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    assert describe(c0_json)["sha256"] == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert describe(c0_binary)["sha256"] == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    c0 = json.loads(c0_json.read_text())
    assert c0["coordinate_charges"] == helper.CHARGES
    assert helper.CHARGES[28] == 1024
    left = helper.half_basis(helper.CHARGES[:15], 0)
    right = helper.half_basis(helper.CHARGES[15:], 15)
    source = helper.basis(left, right, 11, 1346)
    incoming = helper.basis(left, right, 2, 1346)
    rows = [mask for mask in source if mask & (1 << 28)]
    columns = [mask for mask in source if not mask & (1 << 28)]
    assert (len(source), len(rows), len(columns), len(incoming)) == (37864, 18932, 18932, 0)
    assert all(not mask & (1 << 29) for mask in rows)
    assert all(mask & (1 << 29) for mask in columns)
    paths = {}
    for label, masks in (("source", source), ("row", rows), ("column", columns)):
        path = WORK / f"{PREFIX}-{label}-mask.bin"
        with path.open("xb") as handle:
            handle.write(b"".join(struct.pack("<I", mask) for mask in masks))
        paths[label] = path
    snapshot_path = WORK / f"{PREFIX}-prepare-snapshot.py"
    with snapshot_path.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    plan_bytes = (WORK / "nonic-mixed-grading-next.json").read_bytes()
    selected = next(item for item in json.loads(plan_bytes)["record"] if (
        item["full_type"] == "1O" and item["nonzero_partial_count"] == 2
    ))
    assert selected["literal_right_character"] == 1346
    assert selected["right_source_dimension"] == 37864
    plan_snapshot = WORK / f"{PREFIX}-plan-snapshot.json"
    with plan_snapshot.open("xb") as handle:
        handle.write(plan_bytes)
    star_source = WORK / "nonic-wall-star-stream.cpp"
    assert describe(star_source)["sha256"] == "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e"
    result = {
        "status": "new literal spectator basis prepared; no physical rank or kernel size assumed",
        "literal_character": 1346,
        "literal_character_components": [2, 0, 1, 1, 1],
        "orbit_type": "121",
        "uses_canonical_character_basis": False,
        "canonical_orbit_character_for_comparison_only": 1345,
        "coordinate_charges": helper.CHARGES,
        "source_degree": 11,
        "source_dimension": 37864,
        "incoming_degree_two_dimension": 0,
        "coordinate": 28,
        "coordinate_charge": 1024,
        "row_count": 18932,
        "column_count": 18932,
        "residual_dimension_if_full_row_rank": 0,
        "two_isotropic_spectator_halves": True,
        "D_identically_zero": True,
        "physical_wall_rank_identity": "rank(A) = 2 rank(B), including when B is deficient",
        "physical_wall_nullity_identity": "37864 - 2 rank(B)",
        "expected_cross_block_nullity_from_incoming": 0,
        "observed_cross_block_nullity": None,
        "prime": 251,
        "coefficient_seed": c0["seed"],
        "coefficient_resampled": False,
        "same_literal_coefficient_as_historical_character_329": True,
        "basis_order": "increasing unsigned 31-bit support mask within each piece",
        "mask_binary_format": "little-endian uint32, no header",
        "pairing": "top(row wedge coefficient wedge column)",
        "dense_float_bytes": 4 * 18932**2,
        "planned_stage_cap_seconds": 300,
        "planned_rank_array_limit_bytes": 2 * 1024**3,
        "planned_peak_process_limit_bytes": 6 * 1024**3,
        "perturbation_prepared": False,
        "row_basis": describe(paths["row"]),
        "column_basis": describe(paths["column"]),
        "source_basis": describe(paths["source"]),
        "old_coefficient_binary": describe(c0_binary),
        "old_coefficient_json": describe(c0_json),
        "file": {
            "coefficient_binary": describe(c0_binary),
            "coefficient_json": describe(c0_json),
            "source_mask": describe(paths["source"]),
            "row_mask": describe(paths["row"]),
            "column_mask": describe(paths["column"]),
            "basis_helper_source": describe(helper_path),
            "preparation_source": describe(snapshot_path),
            "planning_record": describe(plan_snapshot),
            "constructor_source": describe(star_source),
        },
        "planned_B_argv": [
            "/tmp/nonic-wall-star-stream",
            "--row-basis", str(paths["row"].relative_to(UNIT)),
            "--column-basis", str(paths["column"].relative_to(UNIT)),
            "--coeff", str(c0_binary.relative_to(UNIT)),
            "--prime", "251",
            "--coordinate", "28",
            "--output", f"tmp/{PREFIX}-cross-block.bin",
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
        "dense_float_bytes": result["dense_float_bytes"],
        "elapsed_seconds": result["elapsed_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
