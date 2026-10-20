"""Prepare the authorized 020+221 probe using the unchanged pilot perturbation."""

import importlib.util
import json
from pathlib import Path
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-second-order-020"
PILOT_SOURCE_HASH = "27841d60e5b1dfef0b6fe834c071708c46ddfd296e53a93d65b4423d27b8b61e"
GAMMA_JSON_HASH = "c83ea7b22985f3f1e7d5ce29262388771fbe2f03f729f85f55be74011bdd5151"
GAMMA_BINARY_HASH = "12c60660d7188048b0a59c2b3d94bdf95dbb9379d8f74b0a8352e8483ac22579"


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("preparation exists; no overwrite or resampling is permitted")
    helper_path = WORK / "nonic-mixed-second-order-prepare-snapshot.py"
    spec = importlib.util.spec_from_file_location("mixed_pilot_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    assert helper.digest(helper_path) == PILOT_SOURCE_HASH
    helper.PREFIX = PREFIX

    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    gamma_json = WORK / "nonic-mixed-second-order-coefficient.json"
    gamma_binary = WORK / "nonic-mixed-second-order-coefficient.bin"
    assert helper.digest(c0_json) == helper.C0_JSON_HASH
    assert helper.digest(c0_binary) == helper.C0_BINARY_HASH
    assert helper.digest(gamma_json) == GAMMA_JSON_HASH
    assert helper.digest(gamma_binary) == GAMMA_BINARY_HASH
    gamma = json.loads(gamma_json.read_text())
    assert gamma["old_character"] == 1033
    assert gamma["term_count_including_zero"] == 8568
    assert gamma["nonzero_term_count"] == 8544

    row_path, row_provenance = helper.combine_basis("020", "row", 40440)
    column_path, column_provenance = helper.combine_basis("221", "column", 40384)
    rank_020 = WORK / "nonic-finite-case-020-rank.json"
    rank_221 = WORK / "nonic-finite-case-221-rank.json"
    assert json.loads(rank_020.read_text())["rank"] == 14752
    assert json.loads(rank_221.read_text())["rank"] == 20192
    d_source = WORK / "nonic-wall-D-stream.cpp"
    cross_source = WORK / "nonic-mixed-cross-stream.cpp"
    star_source = WORK / "nonic-wall-star-stream.cpp"
    assert helper.digest(d_source) == "6d316f88a34a5e5942065b9f57ee154cb38a858c01b5472deaef0c66566f7c8f"
    assert helper.digest(cross_source) == "6f1e14dea6cb219aa962d84799d5e910e2cdb6216e17e7bcaac28f66be8d36a2"
    assert helper.digest(star_source) == "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e"

    snapshot_path = WORK / f"{PREFIX}-prepare-snapshot.py"
    with snapshot_path.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    d_argv = [
        "/tmp/nonic-wall-D-stream",
        "--basis", "work/nonic-finite-case-020-column-mask.bin",
        "--coeff", "work/nonic-finite-star-coefficient.bin",
        "--prime", "251",
        "--coordinate", "0",
        "--output", f"tmp/{PREFIX}-D.bin",
    ]
    cross_argv = [
        "/tmp/nonic-mixed-cross-stream",
        "--row-basis", str(row_path.relative_to(UNIT)),
        "--column-basis", str(column_path.relative_to(UNIT)),
        "--coeff", str(gamma_binary.relative_to(UNIT)),
        "--prime", "251",
        "--output", f"tmp/{PREFIX}-cross-block.bin",
    ]
    result = {
        "status": "exact pilot perturbation reused and original wall bases prepared; no stream, solve, or rank launched",
        "prime": 251,
        "seed": gamma["seed"],
        "coefficient_resampled": False,
        "perturbation_degree": 9,
        "perturbation_old_character": 1033,
        "perturbation_space_dimension": 8568,
        "nonzero_perturbation_term_count": 8544,
        "row_old_character": 320,
        "column_old_character": 1353,
        "row_case": "020",
        "column_case": "221",
        "rows": 40440,
        "columns": 40384,
        "row_old_wall_nullity": None,
        "row_old_wall_nullity_symbol": "k, to be established by the authorized missing Schur computation",
        "column_old_wall_nullity": 0,
        "incoming_degree_two_dimension": 4,
        "target_second_order_rank": None,
        "target_second_order_rank_formula": "k - 4",
        "pairing": "G(row,column)=top(row wedge gamma wedge column)",
        "old_coefficient_preserved": True,
        "old_coefficient_json": helper.describe(c0_json),
        "old_coefficient_binary": helper.describe(c0_binary),
        "perturbation_json": helper.describe(gamma_json),
        "perturbation_binary": helper.describe(gamma_binary),
        "pilot_preparation_manifest": helper.describe(WORK / "nonic-mixed-second-order-manifest.json"),
        "row_basis": row_provenance,
        "column_basis": column_provenance,
        "old_row_rank_certificate": helper.describe(rank_020),
        "old_column_rank_certificate": helper.describe(rank_221),
        "old_row_manifest": helper.describe(WORK / "nonic-finite-case-020-manifest.json"),
        "old_column_manifest": helper.describe(WORK / "nonic-finite-case-221-manifest.json"),
        "basis_preparation_helper": helper.describe(helper_path),
        "preparation_source": helper.describe(snapshot_path),
        "D_generator_source": helper.describe(d_source),
        "cross_generator_source": helper.describe(cross_source),
        "included_generator_source": helper.describe(star_source),
        "planned_D_argv": d_argv,
        "planned_cross_argv": cross_argv,
        "stream_format": "packed little-endian uint32 row, uint32 column, uint16 residue",
        "elapsed_seconds": time.monotonic() - started,
    }
    helper.save_json(manifest_path, result)
    print(json.dumps({
        "manifest": helper.describe(manifest_path),
        "row_basis": row_provenance["combined_basis"],
        "column_basis": column_provenance["combined_basis"],
        "rows": 40440,
        "columns": 40384,
        "target_second_order_rank_formula": "k - 4",
        "elapsed_seconds": result["elapsed_seconds"],
    }, indent=2))


if __name__ == "__main__":
    main()
