"""Prepare the two final chi24 couplings using existing gamma1041/1049 files."""

import importlib.util
import json
from pathlib import Path
import time


WORK = Path(__file__).resolve().parent


def main():
    helper_path = WORK / "nonic-mixed-second-order-111-prepare-snapshot.py"
    spec = importlib.util.spec_from_file_location("chi24_coupling_helper", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    reference = json.loads((WORK / "nonic-mixed-second-order-111-manifest.json").read_text())
    assert helper.digest(helper_path) == reference["preparation_source"]["sha256"]
    c0_json = WORK / "nonic-finite-star-coefficient.json"
    c0_binary = WORK / "nonic-finite-star-coefficient.bin"
    assert helper.digest(c0_json) == "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
    assert helper.digest(c0_binary) == "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
    charges = json.loads(c0_json.read_text())["coordinate_charges"]
    configurations = [
        {
            "prefix": "nonic-mixed-second-order-24",
            "mixed_orbit": "0O,b=0",
            "column_case": "201",
            "column_character": 1033,
            "columns": 37806,
            "column_kernel": 0,
            "column_incoming": 0,
            "column_B_rank": 18903,
            "gamma_prefix": "nonic-mixed-second-order-344",
            "gamma_character": 1041,
            "gamma_binary_sha256": "6fdfefe9460e7e10d2dd760a9988c75490c6d2bed278abead789694aa6f813df",
        },
        {
            "prefix": "nonic-mixed-two-kernel-24",
            "mixed_orbit": "01,b=0",
            "column_case": "101",
            "column_character": 1025,
            "columns": 35604,
            "column_kernel": 714,
            "column_incoming": 2,
            "column_B_rank": 17445,
            "gamma_prefix": "nonic-mixed-two-kernel-344",
            "gamma_character": 1049,
            "gamma_binary_sha256": "fdd502ec94d6b91f8934e7967d724164922d2335b302c10c268fc556a737447b",
        },
    ]
    for config in configurations:
        started = time.monotonic()
        prefix = config["prefix"]
        helper.PREFIX = prefix
        manifest_path = WORK / f"{prefix}-manifest.json"
        if manifest_path.exists():
            raise SystemExit(f"{prefix} already exists; no overwrite")
        gamma_json = WORK / f"{config['gamma_prefix']}-coefficient.json"
        gamma_binary = WORK / f"{config['gamma_prefix']}-coefficient.bin"
        assert helper.digest(gamma_binary) == config["gamma_binary_sha256"]
        gamma = json.loads(gamma_json.read_text())
        assert gamma["old_character"] == config["gamma_character"] == 24 ^ config["column_character"]
        assert gamma["old_coordinate_charges"] == charges
        assert gamma["transport"]["signed_round_trip_to_original_gamma_exact"]
        row_basis = helper.combined_basis("nonic-mixed-chi24", "row", 40365, 24, charges)
        column_basis = helper.combined_basis(
            f"nonic-finite-case-{config['column_case']}", "column",
            config["columns"], config["column_character"], charges,
        )
        row_rank = WORK / "nonic-mixed-chi24-rank.json"
        column_rank = WORK / f"nonic-finite-case-{config['column_case']}-rank.json"
        assert json.loads(column_rank.read_text())["rank"] == config["column_B_rank"]
        assert config["columns"] - 2 * config["column_B_rank"] == config["column_kernel"]
        snapshot = WORK / f"{prefix}-prepare-snapshot.py"
        with snapshot.open("xb") as handle:
            handle.write(Path(__file__).read_bytes())
        result = {
            "status": "literal chi24 coupling inputs prepared; actual chi24 kernel remains pending",
            "prime": 251,
            "seed": gamma["seed"],
            "coefficient_resampled": False,
            "existing_transported_coefficient_files_reused": True,
            "mixed_orbit": config["mixed_orbit"],
            "perturbation_degree": 9,
            "perturbation_old_character": config["gamma_character"],
            "perturbation_space_dimension": 8568,
            "nonzero_perturbation_term_count": 8544,
            "row_old_character": 24,
            "column_old_character": config["column_character"],
            "row_case": "new literal chi24, old type 100",
            "column_case": config["column_case"],
            "rows": 40365,
            "columns": config["columns"],
            "merged_source_dimension": 40365 + config["columns"],
            "row_old_wall_nullity": None,
            "row_old_wall_nullity_symbol": "k24, from the future actual literal chi24 Schur certificate",
            "column_old_wall_nullity": config["column_kernel"],
            "row_incoming_degree_two_dimension": 6,
            "column_incoming_degree_two_dimension": config["column_incoming"],
            "incoming_degree_two_dimension": 6 + config["column_incoming"],
            "ordinary_cohomology_parity": 1,
            "incoming_plus_parity_raw_minimum": 7 + config["column_incoming"],
            "target_second_order_rank": None,
            "target_second_order_rank_formula": "k24 - 7" if config["column_kernel"] == 0 else None,
            "target_scope": "incoming plus ordinary parity minimum is an orientation target, not an observed coupling rank",
            "projected_first_order_rows": None,
            "projected_first_order_columns": config["column_kernel"],
            "first_order_rank_is_not_assumed": True,
            "pairing": f"G(row,column)=top(row wedge gamma{config['gamma_character']} wedge column)",
            "old_coefficient_preserved": True,
            "old_coefficient_json": helper.describe(c0_json),
            "old_coefficient_binary": helper.describe(c0_binary),
            "perturbation_json": helper.describe(gamma_json),
            "perturbation_binary": helper.describe(gamma_binary),
            "coefficient_transport": gamma["transport"],
            "row_basis": row_basis,
            "column_basis": column_basis,
            "old_row_rank_certificate": helper.describe(row_rank) if row_rank.exists() else None,
            "planned_old_row_rank_certificate": "work/nonic-mixed-chi24-rank.json",
            "planned_old_row_schur_certificate": "work/nonic-mixed-chi24-schur.json",
            "old_column_rank_certificate": helper.describe(column_rank),
            "old_column_wall_result": helper.describe(WORK / f"nonic-finite-case-{config['column_case']}-result.json"),
            "old_row_manifest": helper.describe(WORK / "nonic-mixed-chi24-manifest.json"),
            "old_column_manifest": helper.describe(WORK / f"nonic-finite-case-{config['column_case']}-manifest.json"),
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
                "--output", f"tmp/{prefix}-cross-block.bin",
            ],
            "stream_format": "packed little-endian uint32 row, uint32 column, uint16 residue",
            "elapsed_seconds": time.monotonic() - started,
        }
        if config["column_case"] == "101":
            incoming_path = WORK / "nonic-mixed-incoming-101.json"
            assert json.loads(incoming_path.read_text())["incoming_rank"] == 2
            result["old_column_actual_incoming_certificate"] = helper.describe(incoming_path)
            result["maximum_first_order_cross_rank_from_column_incoming"] = 712
            result["old_column_kernel_materialization_not_asserted"] = True
        helper.save_json(manifest_path, result)
        print(json.dumps({
            "manifest": helper.describe(manifest_path),
            "row_basis": row_basis["combined_basis"],
            "column_basis": column_basis["combined_basis"],
            "perturbation_binary": helper.describe(gamma_binary),
        }, indent=2))


if __name__ == "__main__":
    main()
