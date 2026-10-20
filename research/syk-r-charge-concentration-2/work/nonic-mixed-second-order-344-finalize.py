"""Attach the observed chi344 kernel size to its prepared coupling manifest."""

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-second-order-344"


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
    assert manifest["row_old_wall_nullity"] is None
    schur_path = WORK / "nonic-mixed-chi344-schur.json"
    schur = json.loads(schur_path.read_text())
    assert schur["residual_rank"] == 9024
    assert schur["residual_nullity"] == 1824
    assert schur["physical_wall_rank"] == 40784
    assert manifest["rows"] - schur["physical_wall_rank"] == 1824
    assert manifest["incoming_degree_two_dimension"] == 0
    snapshot = WORK / f"{PREFIX}-manifest-pre-schur-snapshot.json"
    with snapshot.open("xb") as handle:
        handle.write(original)
    manifest["status"] = "prepared literal coupling with observed old kernel dimension 1824; no coupling rank claimed"
    manifest["row_old_wall_nullity"] = 1824
    manifest["row_old_wall_nullity_symbol"] = "k = 1824, observed in the physical chi344 Schur certificate"
    manifest["target_second_order_rank"] = 1824
    manifest["target_second_order_rank_formula"] = "k = 1824"
    manifest["old_row_rank_certificate"] = describe(WORK / "nonic-mixed-chi344-rank.json")
    manifest["old_row_schur_certificate"] = describe(schur_path)
    manifest["actual_kernel_finalization"] = {
        "pre_schur_manifest": describe(snapshot),
        "source": describe(Path(__file__).resolve()),
        "reason": "the physical Schur result now determines k; this is not a theoretical lower bound",
    }
    path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(describe(path), indent=2))


if __name__ == "__main__":
    main()
