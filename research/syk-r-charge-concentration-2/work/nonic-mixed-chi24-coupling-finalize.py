"""Finalize both chi24 inputs with observed kernel879 and actual incoming rank6."""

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
    schur_path = WORK / "nonic-mixed-chi24-schur.json"
    schur = json.loads(schur_path.read_text())
    assert schur["residual_rank"] == 10062
    assert schur["residual_nullity"] == 879
    assert schur["physical_wall_rank"] == 39486
    incoming_path = WORK / "nonic-mixed-incoming-24.json"
    incoming = json.loads(incoming_path.read_text())
    assert incoming["incoming_rank"] == 6
    for prefix in ("nonic-mixed-second-order-24", "nonic-mixed-two-kernel-24"):
        path = WORK / f"{prefix}-manifest.json"
        original = path.read_bytes()
        manifest = json.loads(original)
        assert manifest["row_old_wall_nullity"] is None
        assert manifest["rows"] - schur["physical_wall_rank"] == 879
        assert incoming["basis"]["sha256"] == manifest["row_basis"]["combined_basis"]["sha256"]
        snapshot = WORK / f"{prefix}-manifest-pre-schur-snapshot.json"
        with snapshot.open("xb") as handle:
            handle.write(original)
        manifest["status"] = "actual literal chi24 kernel879 and incoming rank6 recorded; coupling rank remains uncomputed"
        manifest["row_old_wall_nullity"] = 879
        manifest["row_old_wall_nullity_symbol"] = "k24 = 879 from the actual chi24 Schur certificate"
        manifest["row_old_physical_wall_rank"] = 39486
        manifest["actual_row_incoming_rank"] = 6
        manifest["projected_first_order_rows"] = 879
        manifest["old_row_rank_certificate"] = describe(WORK / "nonic-mixed-chi24-rank.json")
        manifest["old_row_schur_certificate"] = describe(schur_path)
        manifest["old_row_actual_incoming_certificate"] = describe(incoming_path)
        if manifest["column_old_wall_nullity"] == 0:
            manifest["target_second_order_rank"] = 872
            manifest["target_second_order_rank_formula"] = "879 - 6 - 1 = 872"
        else:
            assert manifest["column_old_wall_nullity"] == 714
            manifest["conditional_first_order_bound"] = {
                "assumption": "the old101 kernel dimension is certified as714 and its projected cross rank is r",
                "raw_initial_kernel_dimension": 1593,
                "actual_incoming_rank_total": 8,
                "cohomology_upper_bound_formula": "1585 - 2 r",
                "first_order_rank_is_not_assumed": True,
            }
            manifest["conditional_global_budget"] = {
                "other_required_bounds": "h(0O,b=0) <= 1 and h(1O,b=0) = 0, with all already closed orbit bounds retained",
                "required_first_order_cross_rank_at_least": 682,
                "then_this_orbit_h11_upper_bound": 221,
                "this_orbit_character_count": 2,
                "then_total_weighted_h11_upper_bound": 454,
                "scope": "conditional stopping budget, not an achieved rank or global bound",
            }
        manifest["actual_kernel_finalization"] = {
            "pre_schur_manifest": describe(snapshot),
            "source": describe(Path(__file__).resolve()),
            "scope": "metadata only; old101 materialization and all projected coupling ranks remain separate",
        }
        path.write_text(json.dumps(manifest, indent=2) + "\n")
        print(json.dumps(describe(path), indent=2))


if __name__ == "__main__":
    main()
