"""Shared small basis preparation for explicitly authorized literal characters."""

import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def prepare(config, caller_path):
    started = time.monotonic()
    prefix = config["prefix"]
    manifest_path = WORK / f"{prefix}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("literal preparation exists; no overwrite")
    helper_path = WORK / "nonic-finite-star-prepare.py"
    assert describe(helper_path)["sha256"] == "aa1813d54ebb384ecad10a0509339929bdd1cd05c93fc0f36a0559723c4844dd"
    spec = importlib.util.spec_from_file_location("original_charge_basis", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    assert describe(c0_json)["sha256"] == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert describe(c0_binary)["sha256"] == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    c0 = json.loads(c0_json.read_text())
    assert c0["coordinate_charges"] == helper.CHARGES
    character = config["literal_character"]
    coordinate = config["coordinate"]
    left = helper.half_basis(helper.CHARGES[:15], 0)
    right = helper.half_basis(helper.CHARGES[15:], 15)
    source = helper.basis(left, right, 11, character)
    incoming = helper.basis(left, right, 2, character)
    gate = helper.basis(left, right, 1, character ^ helper.CHARGES[coordinate])
    rows = [mask for mask in source if mask & (1 << coordinate)]
    columns = [mask for mask in source if not mask & (1 << coordinate)]
    assert (len(source), len(rows), len(columns), len(incoming)) == (
        config["source_dimension"], config["row_count"],
        config["column_count"], config["incoming_degree_two_dimension"],
    )
    assert len(gate) == config["star_incoming_partner_degree_one_dimension"]
    paths = {}
    for label, masks in (("source", source), ("row", rows), ("column", columns)):
        path = WORK / f"{prefix}-{label}-mask.bin"
        with path.open("xb") as handle:
            handle.write(b"".join(struct.pack("<I", mask) for mask in masks))
        paths[label] = path
    snapshot = WORK / f"{prefix}-prepare-snapshot.py"
    helper_snapshot = WORK / f"{prefix}-prepare-helper-snapshot.py"
    plan_snapshot = WORK / f"{prefix}-plan-snapshot.json"
    for destination, original in (
        (snapshot, caller_path),
        (helper_snapshot, Path(__file__).resolve()),
        (plan_snapshot, WORK / "nonic-mixed-grading-next.json"),
    ):
        with destination.open("xb") as handle:
            handle.write(original.read_bytes())
    star_source = WORK / "nonic-wall-star-stream.cpp"
    d_source = WORK / "nonic-wall-D-stream.cpp"
    assert describe(star_source)["sha256"] == "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e"
    assert describe(d_source)["sha256"] == "6d316f88a34a5e5942065b9f57ee154cb38a858c01b5472deaef0c66566f7c8f"
    result = {
        **config,
        "status": "literal basis and metadata prepared; no native stream, solve, or rank launched",
        "coordinate_charges": helper.CHARGES,
        "coordinate_charge": helper.CHARGES[coordinate],
        "source_degree": 11,
        "residual_dimension_if_full_row_rank": len(columns) - len(rows),
        "star_incoming_partner_character": character ^ helper.CHARGES[coordinate],
        "uses_canonical_character_basis": False,
        "two_isotropic_spectator_halves": False,
        "prime": 251,
        "coefficient_seed": c0["seed"],
        "coefficient_resampled": False,
        "same_literal_coefficient_as_historical_character_329": True,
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
        "old_coefficient_binary": describe(c0_binary),
        "old_coefficient_json": describe(c0_json),
        "file": {
            "coefficient_binary": describe(c0_binary),
            "coefficient_json": describe(c0_json),
            "source_mask": describe(paths["source"]),
            "row_mask": describe(paths["row"]),
            "column_mask": describe(paths["column"]),
            "basis_helper_source": describe(helper_path),
            "preparation_source": describe(snapshot),
            "preparation_helper_source": describe(helper_snapshot),
            "planning_record": describe(plan_snapshot),
            "constructor_source": describe(star_source),
            "D_constructor_source": describe(d_source),
        },
        "planned_B_argv": [
            "/tmp/nonic-wall-star-stream",
            "--row-basis", str(paths["row"].relative_to(UNIT)),
            "--column-basis", str(paths["column"].relative_to(UNIT)),
            "--coeff", str(c0_binary.relative_to(UNIT)),
            "--prime", "251", "--coordinate", str(coordinate),
            "--output", f"tmp/{prefix}-cross-block.bin",
        ],
        "planned_D_argv": [
            "/tmp/nonic-wall-D-stream",
            "--basis", str(paths["column"].relative_to(UNIT)),
            "--coeff", str(c0_binary.relative_to(UNIT)),
            "--prime", "251", "--coordinate", str(coordinate),
            "--output", f"tmp/{prefix}-D.bin",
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
