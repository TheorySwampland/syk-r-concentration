"""Prepare old101 against new literal chi27 using the preserved gamma1050."""

import importlib.util
import json
from pathlib import Path
import time


WORK = Path(__file__).resolve().parent
PREFIX = "nonic-mixed-compatible-27"


def main():
    started = time.monotonic()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    if manifest_path.exists():
        raise SystemExit("preparation exists; do not overwrite")
    helper_path = WORK / "nonic-mixed-second-order-111-prepare-snapshot.py"
    spec = importlib.util.spec_from_file_location("compatible_27_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    reference = json.loads((WORK / "nonic-mixed-second-order-111-manifest.json").read_text())
    assert helper.digest(helper_path) == reference["preparation_source"]["sha256"]
    helper.PREFIX = PREFIX
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    assert helper.digest(c0_json) == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert helper.digest(c0_binary) == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    charges = json.loads(c0_json.read_text())["coordinate_charges"]
    gamma_json = WORK / "nonic-mixed-second-order-111-coefficient.json"
    gamma_binary = WORK / "nonic-mixed-second-order-111-coefficient.bin"
    assert helper.digest(gamma_binary) == "05d072b8dbf9e79d12bab18dd7f6b6681d0a3be56a19d5930de591f978a41883"
    gamma = json.loads(gamma_json.read_text())
    assert gamma["old_character"] == 1050 == 1025 ^ 27
    assert gamma["old_coordinate_charges"] == charges
    assert gamma["transport"]["signed_round_trip_to_original_gamma_exact"]
    row_basis = helper.combined_basis("nonic-finite-case-101", "row", 35604, 1025, charges)
    column_basis = helper.combined_basis("nonic-mixed-chi27", "column", 42555, 27, charges)
    row_rank = WORK / "nonic-finite-case-101-rank.json"
    row_result = WORK / "nonic-finite-case-101-result.json"
    column_rank = WORK / "nonic-mixed-chi27-rank.json"
    assert json.loads(row_rank.read_text())["rank"] == 17445
    assert 35604 - 2 * 17445 == 714
    assert json.loads(row_result.read_text())["incoming_degree_two_dimension"] == 2
    assert json.loads((WORK / "nonic-mixed-chi27-manifest.json").read_text())["incoming_degree_two_dimension"] == 1
    snapshot = WORK / f"{PREFIX}-prepare-snapshot.py"
    with snapshot.open("xb") as handle:
        handle.write(Path(__file__).read_bytes())
    result = {
        "status": "compatible old101/new chi27 inputs prepared; actual chi27 kernel remains pending",
        "prime": 251,
        "seed": gamma["seed"],
        "coefficient_resampled": False,
        "existing_transported_coefficient_files_reused": True,
        "mixed_orbit": "1O,b=0",
        "perturbation_degree": 9,
        "perturbation_old_character": 1050,
        "perturbation_space_dimension": 8568,
        "nonzero_perturbation_term_count": 8544,
        "row_old_character": 1025,
        "column_old_character": 27,
        "row_case": "101",
        "column_case": "new literal chi27, old type 200",
        "rows": 35604,
        "columns": 42555,
        "merged_source_dimension": 78159,
        "row_old_wall_nullity": 714,
        "column_old_wall_nullity": None,
        "column_old_wall_nullity_symbol": "k27, to be obtained from the new literal chi27 Schur certificate",
        "row_incoming_degree_two_dimension": 2,
        "column_incoming_degree_two_dimension": 1,
        "incoming_degree_two_dimension": 3,
        "projected_first_order_rows": 714,
        "projected_first_order_columns": None,
        "first_order_rank_is_not_assumed": True,
        "target_second_order_rank": None,
        "pairing": "G(row,column)=top(row wedge gamma1050 wedge column)",
        "projection_orientation": "U = G transpose times K101, in the original chi27 W+U coordinates",
        "old_coefficient_preserved": True,
        "old_coefficient_json": helper.describe(c0_json),
        "old_coefficient_binary": helper.describe(c0_binary),
        "perturbation_json": helper.describe(gamma_json),
        "perturbation_binary": helper.describe(gamma_binary),
        "coefficient_transport": gamma["transport"],
        "row_basis": row_basis,
        "column_basis": column_basis,
        "old_row_rank_certificate": helper.describe(row_rank),
        "old_row_wall_result": helper.describe(row_result),
        "old_column_rank_certificate": helper.describe(column_rank) if column_rank.exists() else None,
        "planned_old_column_rank_certificate": "work/nonic-mixed-chi27-rank.json",
        "planned_old_column_schur_certificate": "work/nonic-mixed-chi27-schur.json",
        "old_row_manifest": helper.describe(WORK / "nonic-finite-case-101-manifest.json"),
        "old_column_manifest": helper.describe(WORK / "nonic-mixed-chi27-manifest.json"),
        "preparation_source": helper.describe(snapshot),
        "basis_helper_source": helper.describe(helper_path),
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
        "row_basis": row_basis["combined_basis"],
        "column_basis": column_basis["combined_basis"],
        "perturbation_binary": helper.describe(gamma_binary),
    }, indent=2))


if __name__ == "__main__":
    main()
