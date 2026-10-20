"""Attach the actual chi27 kernel and incoming ranks to compatible27 metadata."""

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-compatible-27"


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def main():
    path = WORK / f"{PREFIX}-manifest.json"
    original = path.read_bytes()
    manifest = json.loads(original)
    assert manifest["column_old_wall_nullity"] is None
    assert manifest["row_old_wall_nullity"] == 714
    schur_path = WORK / "nonic-mixed-chi27-schur.json"
    schur = json.loads(schur_path.read_text())
    assert schur["residual_rank"] == 11394
    assert schur["residual_nullity"] == 1
    assert schur["physical_wall_rank"] == 42554
    incoming_row_path = WORK / "nonic-mixed-incoming-101.json"
    incoming_column_path = WORK / "nonic-mixed-incoming-27.json"
    incoming_row = json.loads(incoming_row_path.read_text())
    incoming_column = json.loads(incoming_column_path.read_text())
    assert incoming_row["incoming_rank"] == 2
    assert incoming_column["incoming_rank"] == 1
    assert incoming_row["basis"]["sha256"] == manifest["row_basis"]["combined_basis"]["sha256"]
    assert incoming_column["basis"]["sha256"] == manifest["column_basis"]["combined_basis"]["sha256"]
    snapshot = WORK / f"{PREFIX}-manifest-pre-schur-snapshot.json"
    with snapshot.open("xb") as handle:
        handle.write(original)
    manifest["status"] = "actual chi27 kernel dimension 1 and both incoming ranks recorded; projected coupling remains uncomputed"
    manifest["column_old_wall_nullity"] = 1
    manifest["column_old_wall_nullity_symbol"] = "k27 = 1 from the new physical Schur certificate"
    manifest["column_old_physical_wall_rank"] = 42554
    manifest["old_column_kernel_is_incoming_only"] = True
    manifest["actual_row_incoming_rank"] = 2
    manifest["actual_column_incoming_rank"] = 1
    manifest["projected_first_order_columns"] = 1
    manifest["first_order_rank_is_not_assumed"] = True
    manifest["first_order_zero_requires_actual_check"] = True
    manifest["target_second_order_rank"] = 712
    manifest["target_second_order_rank_scope"] = "row-side target 714 - 2, after checking the projected first-order coupling is zero"
    manifest["merged_source_dimension"] = 78159
    manifest["old_column_rank_certificate"] = describe(WORK / "nonic-mixed-chi27-rank.json")
    manifest["old_column_schur_certificate"] = describe(schur_path)
    manifest["row_actual_incoming_certificate"] = describe(incoming_row_path)
    manifest["column_actual_incoming_certificate"] = describe(incoming_column_path)
    manifest["actual_kernel_finalization"] = {
        "pre_schur_manifest": describe(snapshot),
        "source": describe(Path(__file__).resolve()),
        "scope": "metadata only; no old101 kernel-materialization, projected T, or second-order rank is asserted",
    }
    path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(describe(path), indent=2))


if __name__ == "__main__":
    main()
