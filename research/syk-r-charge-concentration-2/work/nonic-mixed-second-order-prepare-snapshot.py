"""Preserve one mixed-character perturbation and the two existing wall bases.

No rank, solve, or dense matrix is constructed. The coefficient sample is made
once, with refusal to overwrite any existing preparation manifest.
"""

import hashlib
import importlib.util
import json
from pathlib import Path
import random
import struct
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-second-order"
SEED = 202610201033452442
PRIME = 251
PERTURBATION_CHARACTER = 1033
C0_JSON_HASH = "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
C0_BINARY_HASH = "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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


def combine_basis(case, label, expected):
    prefix = WORK / f"nonic-finite-case-{case}"
    row = prefix.with_name(prefix.name + "-row-mask.bin")
    column = prefix.with_name(prefix.name + "-column-mask.bin")
    source = prefix.with_name(prefix.name + "-source-mask.bin")
    data = row.read_bytes() + column.read_bytes()
    masks = [item[0] for item in struct.iter_unpack("<I", data)]
    source_masks = [item[0] for item in struct.iter_unpack("<I", source.read_bytes())]
    assert len(masks) == expected
    assert len(set(masks)) == expected
    assert sorted(masks) == source_masks
    assert all(mask.bit_count() == 11 for mask in masks)
    destination = WORK / f"{PREFIX}-{label}-mask.bin"
    with destination.open("xb") as handle:
        handle.write(data)
    return destination, {
        "case": case,
        "basis_order": "old coordinate-star W basis followed by old U basis",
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
        raise SystemExit("mixed preparation already exists; do not resample or overwrite")
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    assert digest(c0_json) == C0_JSON_HASH
    assert digest(c0_binary) == C0_BINARY_HASH
    helper_path = WORK / "nonic-finite-star-prepare.py"
    spec = importlib.util.spec_from_file_location("nonic_star_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    left = helper.half_basis(helper.CHARGES[:15], 0)
    right = helper.half_basis(helper.CHARGES[15:], 15)
    supports = helper.basis(left, right, 9, PERTURBATION_CHARACTER)
    assert len(supports) == 8568
    assert all(((mask >> 28) & 1) ^ ((mask >> 29) & 1) for mask in supports)
    rng = random.Random(SEED)
    values = [rng.randrange(PRIME) for _ in supports]
    coefficient_path = WORK / f"{PREFIX}-coefficient.bin"
    with coefficient_path.open("xb") as handle:
        handle.write(b"".join(
            struct.pack("<IH", mask, value) for mask, value in zip(supports, values)
        ))
    coefficient_json = WORK / f"{PREFIX}-coefficient.json"
    save_json(coefficient_json, {
        "status": "one literal physical perturbation gamma; no resampling",
        "prime": PRIME,
        "seed": SEED,
        "sampling": "Python random.Random(seed).randrange(prime), increasing support-mask order",
        "degree": 9,
        "old_character": PERTURBATION_CHARACTER,
        "projected_character": 0,
        "old_coordinate_charges": helper.CHARGES,
        "term_count_including_zero": len(supports),
        "nonzero_term_count": sum(value != 0 for value in values),
        "term": [
            {"mask": mask, "coefficient": value}
            for mask, value in zip(supports, values)
        ],
    })
    row_path, row_provenance = combine_basis("010", "row", 39206)
    column_path, column_provenance = combine_basis("211", "column", 39124)
    rank_010 = WORK / "nonic-finite-case-010-rank.json"
    schur_010 = WORK / "nonic-finite-case-010-schur-rank.json"
    rank_211 = WORK / "nonic-finite-case-211-rank.json"
    first_schur = json.loads(schur_010.read_text())
    second_rank = json.loads(rank_211.read_text())
    assert first_schur["physical_wall_rank"] == 38754
    assert first_schur["residual_nullity"] == 452
    assert second_rank["rank"] == 19562
    source_snapshot = WORK / f"{PREFIX}-prepare-snapshot.py"
    with source_snapshot.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    result = {
        "status": "one mixed coefficient and exact original wall bases prepared; no stream or rank yet",
        "prime": PRIME,
        "seed": SEED,
        "perturbation_degree": 9,
        "perturbation_old_character": PERTURBATION_CHARACTER,
        "perturbation_space_dimension": len(supports),
        "nonzero_perturbation_term_count": sum(value != 0 for value in values),
        "row_old_character": 64,
        "column_old_character": 1097,
        "row_case": "010",
        "column_case": "211",
        "rows": 39206,
        "columns": 39124,
        "row_old_wall_nullity": 452,
        "column_old_wall_nullity": 0,
        "target_second_order_rank": 442,
        "pairing": "G(row,column)=top(row wedge gamma wedge column)",
        "old_coefficient_preserved": True,
        "old_coefficient_json": describe(c0_json),
        "old_coefficient_binary": describe(c0_binary),
        "perturbation_json": describe(coefficient_json),
        "perturbation_binary": describe(coefficient_path),
        "row_basis": row_provenance,
        "column_basis": column_provenance,
        "old_row_rank_certificate": describe(rank_010),
        "old_row_schur_certificate": describe(schur_010),
        "old_column_rank_certificate": describe(rank_211),
        "basis_helper_source": describe(helper_path),
        "preparation_source": describe(source_snapshot),
        "planned_sparse_stream": f"tmp/{PREFIX}-cross-block.bin",
        "stream_format": "packed little-endian uint32 row, uint32 column, uint16 residue",
        "elapsed_seconds": time.monotonic() - started,
    }
    save_json(manifest_path, result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
