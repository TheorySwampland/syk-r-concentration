"""Finalize both chi88 coupling inputs using its observed physical kernel."""

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent


def describe(path):
    return {
        "path": str(path.relative_to(UNIT)),
        "path_base": "research unit root",
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def main():
    schur_path = WORK / "nonic-mixed-chi88-schur.json"
    schur = json.loads(schur_path.read_text())
    assert schur["residual_rank"] == 9492
    assert schur["residual_nullity"] == 1400
    assert schur["physical_wall_rank"] == 40124
    for prefix in ("nonic-mixed-second-order-88", "nonic-mixed-two-kernel-88"):
        path = WORK / f"{prefix}-manifest.json"
        original = path.read_bytes()
        manifest = json.loads(original)
        assert manifest["row_old_wall_nullity"] is None
        assert manifest["rows"] - schur["physical_wall_rank"] == 1400
        assert manifest["incoming_degree_two_dimension"] == 2
        snapshot = WORK / f"{prefix}-manifest-pre-schur-snapshot.json"
        with snapshot.open("xb") as handle:
            handle.write(original)
        manifest["status"] = "prepared coupling with observed literal chi88 kernel dimension 1400; no coupling rank claimed"
        manifest["row_old_wall_nullity"] = 1400
        manifest["row_old_wall_nullity_symbol"] = "k = 1400 from the actual chi88 Schur certificate"
        manifest["row_old_physical_wall_rank"] = 40124
        manifest["merged_source_dimension"] = manifest["rows"] + manifest["columns"]
        manifest["projected_first_order_rows"] = 1400
        manifest["old_row_rank_certificate"] = describe(WORK / "nonic-mixed-chi88-rank.json")
        manifest["old_row_schur_certificate"] = describe(schur_path)
        if manifest["column_old_wall_nullity"] == 0:
            manifest["target_second_order_rank"] = 1398
            manifest["target_second_order_rank_formula"] = "1400 - 2 = 1398"
        else:
            assert manifest["column_old_wall_nullity"] == 312
            manifest["maximum_first_order_cross_rank"] = 312
            manifest["conditional_later_step"] = {
                "condition_not_yet_asserted": "the physical first-order cross rank is 312",
                "first_order_cross_rank": 312,
                "raw_remainder_dimension": 1088,
                "incoming_degree_two_dimension": 2,
                "later_full_rank_target": 1086,
                "scope": "conditional dimensions only; no first-order or later-order rank is claimed",
            }
        manifest["actual_kernel_finalization"] = {
            "pre_schur_manifest": describe(snapshot),
            "source": describe(Path(__file__).resolve()),
            "reason": "the observed kernel is 1400; the theoretical lower bound 1396 is not substituted",
        }
        path.write_text(json.dumps(manifest, indent=2) + "\n")
        print(json.dumps(describe(path), indent=2))


if __name__ == "__main__":
    main()
