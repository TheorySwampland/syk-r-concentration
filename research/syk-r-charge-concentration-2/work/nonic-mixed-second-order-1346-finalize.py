"""Attach the newly observed literal chi1346 kernel size to its coupling manifest."""

import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-second-order-1346"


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
    rank_path = WORK / "nonic-mixed-chi1346-rank.json"
    rank = json.loads(rank_path.read_text())
    assert rank["rank"] == 18368
    assert manifest["rows"] == 37864
    assert manifest["columns"] == 44564
    assert manifest["rows"] - 2 * rank["rank"] == 1128
    assert manifest["incoming_degree_two_dimension"] == 0
    snapshot = WORK / f"{PREFIX}-manifest-pre-rank-snapshot.json"
    with snapshot.open("xb") as handle:
        handle.write(original)
    manifest["status"] = "prepared literal coupling with observed chi1346 kernel dimension 1128; no coupling rank claimed"
    manifest["row_old_wall_nullity"] = 1128
    manifest["row_old_wall_nullity_symbol"] = "k = 1128, from the new literal chi1346 rank certificate"
    manifest["row_old_physical_wall_rank"] = 36736
    manifest["merged_source_dimension"] = 82428
    manifest["target_second_order_rank"] = 1128
    manifest["target_second_order_rank_formula"] = "k = 1128"
    manifest["old_row_rank_certificate"] = describe(rank_path)
    manifest["actual_kernel_finalization"] = {
        "pre_rank_manifest": describe(snapshot),
        "source": describe(Path(__file__).resolve()),
        "wall_rank_identity": "rank(A1346) = 2 rank(B1346), since both spectator halves are isotropic",
        "reason": "the new literal rank certificate supplies k; the old chi1345 certificate is not substituted",
    }
    path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(describe(path), indent=2))


if __name__ == "__main__":
    main()
