"""Prepare exactly one selected finite-character star, reusing the saved C.

Example:
    uv run --no-project python work/nonic-finite-case-prepare.py --case 221

This creates bases and a sparse cross block. It never launches a rank job.
Raw matrix streams go into the research unit's ignored temporary directory.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import subprocess
import time


DIRECTORY = Path(__file__).resolve().parent
UNIT = DIRECTORY.parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, choices=[
        f"{a}{b}{s}" for a in range(3) for b in range(3) for s in range(2)
    ])
    parser.add_argument("--coordinate", type=int, choices=range(31))
    parser.add_argument("--generator", type=Path, default=Path("/tmp/nonic-wall-star-stream"))
    args = parser.parse_args()
    started = time.monotonic()
    census_path = DIRECTORY / "nonic-finite-star-census.json"
    census = json.loads(census_path.read_text())
    a, b, s = map(int, args.case)
    case = next(record for record in census["record"] if (
        record["nonzero_full_block_count"],
        record["nonzero_partial_block_count"],
        record["spectator_character"],
    ) == (a, b, s))
    preferred = case.get("preferred", case["selected"])
    coordinate = preferred["coordinate"] if args.coordinate is None else args.coordinate
    choice = case["coordinate"][coordinate]
    two_isotropic_halves = bool(s and coordinate == 28)
    if not choice["admissible"] and not two_isotropic_halves:
        raise SystemExit(f"coordinate excluded: {choice['exclusion_reason']}")
    if args.case == "220" and coordinate == 0:
        raise SystemExit("historical character-329 coordinate-0 certificate already exists")
    prefix = DIRECTORY / f"nonic-finite-case-{args.case}"
    manifest_path = prefix.with_name(prefix.name + "-manifest.json")
    stream_path = UNIT / "tmp" / f"{prefix.name}-cross-block.bin"
    if manifest_path.exists() or stream_path.exists():
        raise SystemExit("case already prepared; reuse existing files")
    module_path = DIRECTORY / "nonic-finite-star-prepare.py"
    spec = importlib.util.spec_from_file_location("finite_star_prepare", module_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    left = helper.half_basis(helper.CHARGES[:15], 0)
    right = helper.half_basis(helper.CHARGES[15:], 15)
    source = helper.basis(left, right, 11, case["canonical_character"])
    rows = [mask for mask in source if mask & (1 << coordinate)]
    columns = [mask for mask in source if not mask & (1 << coordinate)]
    assert len(source) == case["source_dimension"]
    assert (len(rows), len(columns)) == (choice["row_count"], choice["column_count"])
    paths = {}
    for label, masks in (("source", source), ("row", rows), ("column", columns)):
        path = prefix.with_name(prefix.name + f"-{label}-mask.bin")
        with path.open("xb") as handle:
            handle.write(b"".join(struct.pack("<I", mask) for mask in masks))
        paths[label] = path
    coefficient = DIRECTORY / "nonic-finite-star-coefficient.bin"
    coefficient_json = coefficient.with_suffix(".json")
    command = [
        str(args.generator),
        "--row-basis", str(paths["row"]),
        "--column-basis", str(paths["column"]),
        "--coeff", str(coefficient),
        "--prime", "251",
        "--coordinate", str(coordinate),
        "--output", str(stream_path),
    ]
    generated = subprocess.run(command, check=True, capture_output=True, text=True)
    construction = json.loads(generated.stdout)
    assert construction["rows"] == len(rows)
    assert construction["columns"] == len(columns)
    preparation_snapshot = prefix.with_name(prefix.name + "-prepare-snapshot.py")
    census_snapshot = prefix.with_name(prefix.name + "-census-snapshot.json")
    for original, snapshot in (
        (Path(__file__).resolve(), preparation_snapshot),
        (census_path, census_snapshot),
    ):
        with snapshot.open("xb") as handle:
            handle.write(original.read_bytes())
    result = {
        "status": "one physical finite-character star prepared; no rank launched",
        "case": args.case,
        "canonical_character": case["canonical_character"],
        "character_orbit_size": case["character_orbit_size"],
        "source_dimension": len(source),
        "incoming_degree_two_dimension": case["incoming_degree_two_dimension"],
        "coordinate": coordinate,
        "row_count": len(rows),
        "column_count": len(columns),
        "residual_dimension_if_full_row_rank": len(columns) - len(rows),
        "two_isotropic_spectator_halves": two_isotropic_halves,
        "expected_cross_block_nullity_from_incoming": (
            case["incoming_degree_two_dimension"] // 2 if two_isotropic_halves else 0
        ),
        "prime": 251,
        "coefficient_seed": helper.SEED,
        "same_coefficient_as_historical_character_329": True,
        "basis_order": "increasing unsigned 31-bit support mask within each piece",
        "pairing": "top(row wedge coefficient wedge column)",
        "dense_float_bytes": 4 * len(rows) * len(columns),
        "construction": construction,
        "file": {
            "coefficient_binary": describe(coefficient),
            "coefficient_json": describe(coefficient_json),
            "source_mask": describe(paths["source"]),
            "row_mask": describe(paths["row"]),
            "column_mask": describe(paths["column"]),
            "cross_block": describe(stream_path),
            "constructor_source": describe(DIRECTORY / "nonic-wall-star-stream.cpp"),
            "basis_helper_source": describe(module_path),
            "preparation_source": describe(preparation_snapshot),
            "selection_census": describe(census_snapshot),
        },
        "elapsed_seconds": time.monotonic() - started,
    }
    manifest_path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
