"""Prepare or check the retained literal old-211 or old-221 square B factor.

Only source, toolchain and bounded JSON are read during preparation; retained
matrix/factor contents are authenticated by the frozen checker during run.
The adapter preserves all old files and never performs a new PLUQ.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import sys


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
RUNNER = WORK / "nonic-retained-star-factor-check.py"
RUNNER_SHA = "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f"
CASE = {
    "211": {
        "literal": 1097, "size": 19562, "records": 1604856,
        "factor_metadata": "nonic-mixed-second-order-factor.json",
        "factor_metadata_sha256": "7f3eb644a85602b85070619a0078b6299aa2c1178f0e6dfb8cc566427d08c5a9",
        "original_metadata_sha256": "c2deb2d97a815eb8f2a6102c6cbee593c8e31a9b802c30b34c6c622e88555955",
        "family_manifest_sha256": "918a5452c9852569d1227c78aa41954386574157f0af556852b552aaefab34dc",
        "B_sha256": "3839a4601e1330535821cb997c36d30e63053377c5b4a4bce0dd51125ee84755",
        "factor_name": "nonic-mixed-second-order-211-factor.f32",
        "factor_sha256": "0cd37c9ee9890e1bd2d09ab5093c2c3982142735e5b7af723966be2ea8d336c3",
    },
    "221": {
        "literal": 1353, "size": 20192, "records": 1672304,
        "factor_metadata": "nonic-mixed-second-order-020-factor.json",
        "factor_metadata_sha256": "1dd08d87456b94041679f20bc7fa891352b784d73a6399d4f51713077af71406",
        "original_metadata_sha256": "5d71324b2875956eac6256a81d8589ea0fd096c9495278d70343a5abce54e8ef",
        "family_manifest_sha256": "fe0f8f8b420f855c7655780c96426ac828d60a4b233400f97bbf61cbd965a82c",
        "B_sha256": "15bbd39fe59cdf1eca76a901d569926473580d65bdf60a7d93325d2dcdd2114a",
        "factor_name": "nonic-mixed-second-order-020-221-factor.f32",
        "factor_sha256": "4fcf23bce75a887dfd8bae1b81bc110eb862aacbbc22dc9a3f4d0ba5c0e6ab34",
    },
}
C0_JSON_SHA = "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
C0_BINARY_SHA = "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"



def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


if sha(RUNNER) != RUNNER_SHA:
    raise RuntimeError("frozen sparse LU adapter helper changed")
_spec = importlib.util.spec_from_file_location("frozen_sparse_factor_runner", RUNNER)
runner = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(runner)
require, record, fresh = runner.require, runner.record, runner.fresh
publish, publish_bytes = runner.publish, runner.publish_bytes


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves the research unit: {path}")
    return path


def read_json(value):
    path = unit_path(value)
    require(path.suffix == ".json" and path.stat().st_size < (64 << 20),
            f"expected bounded JSON metadata: {path}")
    return json.loads(path.read_text())


def paths(case):
    prefix = f"nonic-retained-square-{case}"
    return {
        "manifest": WORK / f"{prefix}-manifest.json",
        "result": WORK / f"{prefix}-residual.json",
        "report": WORK / f"{prefix}-report.json",
        "row_order": TMP / f"{prefix}-row-order.u32",
        "column_order": TMP / f"{prefix}-column-order.u32",
        "residual": TMP / f"{prefix}-residual.bin",
        "stdout": TMP / f"{prefix}.stdout",
        "stderr": TMP / f"{prefix}.stderr",
    }


def described_input(node):
    path = unit_path(node["path"])
    length = node.get("bytes", node.get("byte_count"))
    require(type(length) is int and length >= 0 and path.stat().st_size == length,
            f"physical descriptor length changed: {path}")
    require(isinstance(node.get("sha256"), str) and len(node["sha256"]) == 64,
            "physical descriptor needs an expected SHA256")
    return {"path": str(path), "bytes": length, "sha256": node["sha256"],
            "content_hash_checked_by_prepare": False}


def expected(case):
    cfg = CASE[case]
    factor_path = WORK / cfg["factor_metadata"]
    original_path = WORK / f"nonic-finite-case-{case}-rank.json"
    family_path = WORK / f"nonic-finite-case-{case}-manifest.json"
    require(sha(factor_path) == cfg["factor_metadata_sha256"]
            and sha(original_path) == cfg["original_metadata_sha256"]
            and sha(family_path) == cfg["family_manifest_sha256"],
            f"frozen {case} metadata changed")
    factor_record, original, family = map(read_json, (factor_path, original_path, family_path))
    m = n = r = cfg["size"]
    for d in (factor_record, original):
        require((d["rows"], d["cols"], d["rank"], d["prime"]) == (m, n, r, 251)
                and d["input_sha256"] == cfg["B_sha256"]
                and d["input_record_count"] == cfg["records"]
                and d["input_format"] == "triplet-u32-u32-u16"
                and d["duplicate_triplet_rule"] == "addition_mod_prime",
                f"literal {case} shape or input descriptor changed")
    old = factor_record["old_rank_certificate"]
    require(unit_path(old["path"]) == original_path.resolve()
            and old["sha256"] == cfg["original_metadata_sha256"]
            and old["bytes"] == original_path.stat().st_size,
            "retained factor does not bind the original physical rank metadata")
    required_keys = ("coefficient_sha256", "row_basis_sha256", "column_basis_sha256", "engine_source_sha256")
    require(all(key in factor_record["metadata"] and key in original["metadata"] for key in required_keys)
            and all(original["metadata"].get(key) == value
                    for key, value in factor_record["metadata"].items()),
            "retained factor physical metadata is not a matching subset of the original")
    require(family["case"] == case and family["canonical_character"] == cfg["literal"]
            and family["coordinate"] == 28 and family["prime"] == 251
            and family["source_dimension"] == 2 * m
            and family["row_count"] == m and family["column_count"] == n
            and family["coefficient_seed"] == 202610213111485251
            and family["same_coefficient_as_historical_character_329"] is True,
            "literal square family dimensions or coefficient family changed")
    construction = family["construction"]
    require(construction["ambient_dimension"] == 31 and construction["basis_degree"] == 11
            and construction["coefficient_degree"] == 9 and construction["prime"] == 251
            and construction["coordinate"] == 28
            and construction["rows"] == m and construction["columns"] == n
            and construction["nonzero_records"] == cfg["records"],
            "physical construction metadata changed")
    files = family["file"]
    require(files["coefficient_json"]["sha256"] == C0_JSON_SHA
            == original["metadata"]["coefficient_sha256"]
            and files["coefficient_binary"]["sha256"] == C0_BINARY_SHA
            and files["row_mask"]["sha256"] == original["metadata"]["row_basis_sha256"]
            and files["column_mask"]["sha256"] == original["metadata"]["column_basis_sha256"]
            and files["constructor_source"]["sha256"] == original["metadata"]["constructor_sha256"]
            and original["metadata"]["coefficient_seed"] == str(family["coefficient_seed"]),
            "original B is not bound to the recorded C0 and physical bases")
    physical = {key: described_input(files[key]) for key in
                ("coefficient_binary", "coefficient_json", "source_mask", "row_mask", "column_mask")}
    require(physical["source_mask"]["bytes"] == 8 * m
            and physical["row_mask"]["bytes"] == 4 * m
            and physical["column_mask"]["bytes"] == 4 * n, "physical basis length changed")
    b = (TMP / f"nonic-finite-case-{case}-cross-block.bin").resolve()
    f = (TMP / cfg["factor_name"]).resolve()
    factor = factor_record["factorization"]
    require(unit_path(factor_record["input_path"]) == b and unit_path(original["input_path"]) == b
            and unit_path(files["cross_block"]["path"]) == b
            and files["cross_block"]["sha256"] == cfg["B_sha256"]
            and files["cross_block"]["bytes"] == 10 * cfg["records"]
            and unit_path(factor["path"]) == f and factor["sha256"] == cfg["factor_sha256"]
            and factor["format"] == "float32-le-row-major"
            and factor["rows"] == m and factor["cols"] == n
            and factor["byte_count"] == 4 * m * n,
            f"retained {case} factor descriptor changed")
    require(b.stat().st_size == 10 * cfg["records"] and f.stat().st_size == 4 * m * n,
            f"retained {case} data size changed")
    orders = {}
    for key, size in (("row_order", m), ("column_order", n)):
        values = factor[key]
        require(len(values) == size and all(type(v) is int for v in values)
                and sorted(values) == list(range(size)), f"incomplete mathematical {key}")
        orders[key] = struct.pack(f"<{size}I", *values)
    return {
        "case": case, "literal_old_character": cfg["literal"], "prime": 251,
        "rows": m, "cols": n, "candidate_rank": r,
        "source_metadata": {"retained_factor": record(factor_path),
                            "original_B": record(original_path), "family_manifest": record(family_path)},
        "physical_metadata": original["metadata"], "physical_family": physical,
        "family_binding": {"canonical_character": cfg["literal"], "coordinate": 28,
                           "wall_dimension": 2 * m, "coefficient_seed": family["coefficient_seed"],
                           "basis_order": family["basis_order"], "pairing": family["pairing"],
                           "metadata_only": True, "basis_bytes_not_recomputed": True},
        "original_B": {"path": str(b), "bytes": b.stat().st_size, "sha256": cfg["B_sha256"],
                       "hash_checked_by_prepare": False},
        "retained_factor": {"path": str(f), "bytes": f.stat().st_size, "sha256": cfg["factor_sha256"],
                            "format": "float32-le-row-major", "hash_checked_by_prepare": False},
        "order": {key: {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                        "meaning": "factor index maps to original index; complete mathematical gather order"}
                  for key, raw in orders.items()},
        "raw_lapack_swap_arrays_required": False,
    }, orders


def toolchain():
    require(sha(RUNNER) == RUNNER_SHA, "frozen build helper changed")
    return runner.toolchain()


def build_material(chain):
    require(sha(runner.SOURCE) == runner.SOURCE_SHA, "frozen sparse LU native changed")
    return {"source": record(runner.SOURCE), "adapter": record(RUNNER), "toolchain": chain}


def disk_plan(d):
    worst = 10 * d["rows"] * d["cols"]
    order = 4 * (d["rows"] + d["cols"])
    overhead, reserve = 64 << 20, 16 << 30
    return {
        "worst_complete_nonzero_residual_bytes": worst, "new_order_bytes": order,
        "text_build_overhead_allowance_bytes": overhead, "free_space_reserve_bytes": reserve,
        "minimum_free_before_run_bytes": worst + order + overhead + reserve,
        "new_rank_factor_bytes": 0,
    }


def prepare(case):
    p = paths(case)
    fresh(*p.values())
    d, _ = expected(case)
    disk = disk_plan(d)
    free = shutil.disk_usage(UNIT).free
    require(free >= disk["minimum_free_before_run_bytes"], "insufficient disk for complete failure residual and reserve")
    chain = toolchain()
    binary = runner.build(chain)
    manifest = {
        "status": "retained_square_factor_prepared_not_certified", **d,
        "adapter": record(__file__), "build_material": build_material(chain), "binary": binary,
        "resource": runner.resource_plan(d), "disk": disk, "free_bytes_at_prepare": free,
        "environment": runner.ENV, "row_panel": runner.PANEL, "column_tile": runner.TILE,
        "time_limit_seconds": runner.TIME_CAP, "single_array_byte_cap": runner.ARRAY_CAP,
        "measured_resident_byte_cap": runner.RSS_CAP,
        "output": {key: str(value) for key, value in p.items()},
        "scope": f"Only literal old-{case} retained sparse B factor identity and rank; no inverse action, H2 or orbit release.",
        "order_files_written": False, "large_input_hashes_checked": False,
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(p["manifest"]),
                      "resource": manifest["resource"], "disk": disk,
                      "native_run_started": False}, indent=2))


def run(case):
    p = paths(case)
    fresh(*(value for key, value in p.items() if key != "manifest"))
    d, orders = expected(case)
    manifest = read_json(p["manifest"])
    require(manifest["status"] == "retained_square_factor_prepared_not_certified"
            and all(manifest[key] == value for key, value in d.items()), f"prepared {case} inputs changed")
    require(manifest["adapter"] == record(__file__)
            and manifest["build_material"] == build_material(toolchain()), "adapter, source or toolchain changed")
    binary = manifest["binary"]
    require({k: binary[k] for k in ("path", "bytes", "sha256")} == record(binary["path"])
            and binary["receipt"] == record(binary["receipt"]["path"]), "cached binary changed")
    receipt = runner.read(binary["receipt"]["path"])
    require(receipt["material"] == manifest["build_material"]
            and receipt["build_key_sha256"] == binary["build_key_sha256"], "build provenance changed")
    require(manifest["resource"] == runner.resource_plan(d) and manifest["disk"] == disk_plan(d),
            "prepared resource plan changed")
    require(shutil.disk_usage(UNIT).free >= manifest["disk"]["minimum_free_before_run_bytes"],
            "insufficient disk for complete failure residual and reserve")
    lock = TMP / "nonic-retained-star-factor-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": case}) + "\n")
    try:
        for key, raw in orders.items():
            publish_bytes(p[key], raw)
        command = [
            binary["path"], "--rows", d["rows"], "--cols", d["cols"], "--rank", d["candidate_rank"], "--prime", 251,
            "--input", d["original_B"]["path"], "--input-sha256", d["original_B"]["sha256"],
            "--factor-input", d["retained_factor"]["path"], "--factor-sha256", d["retained_factor"]["sha256"],
            "--factor-format", "float32-le-row-major",
            "--row-order", p["row_order"], "--row-order-sha256", d["order"]["row_order"]["sha256"],
            "--column-order", p["column_order"], "--column-order-sha256", d["order"]["column_order"]["sha256"],
            "--row-panel", runner.PANEL, "--column-tile", runner.TILE,
            "--residual-output", p["residual"], "--output", p["result"],
        ]
        execution = runner.bounded_run(command, p)
        result = read_json(p["result"])
        require(result["prime"] == 251 and result["rows"] == d["rows"] and result["cols"] == d["cols"]
                and result["claimed_rank"] == d["candidate_rank"]
                and result["checked_entries"] == d["rows"] * d["cols"]
                and result["all_entries_checked"] is True
                and result["all_four_expected_sha256_verified"] is True
                and result["factor_sha256"] == d["retained_factor"]["sha256"]
                and result["input_sha256"] == d["original_B"]["sha256"]
                and result["row_order_sha256"] == d["order"]["row_order"]["sha256"]
                and result["column_order_sha256"] == d["order"]["column_order"]["sha256"]
                and unit_path(result["factor_input"]) == unit_path(d["retained_factor"]["path"])
                and unit_path(result["input_path"]) == unit_path(d["original_B"]["path"])
                and result["peak_resident_bytes"] < runner.RSS_CAP
                and result["single_array_byte_cap"] == runner.ARRAY_CAP
                and result["resident_byte_cap"] == runner.RSS_CAP
                and result["planned_base_array_bytes"] == manifest["resource"]["base_bytes"],
                f"native result does not match the prepared full {case} comparison")
        verified = (result["factorization_verified"] is True
                    and result["rank_certified_by_full_identity"] is True
                    and result["certified_rank"] == d["candidate_rank"]
                    and result["nonzero_residual_count"] == 0)
        publish(p["report"], {
            "status": "retained_B_factor_identity_verified" if verified else "retained_B_factor_identity_failed",
            "case": case, "literal_old_character": d["literal_old_character"],
            "rank": d["candidate_rank"] if verified else None, "candidate_rank": d["candidate_rank"],
            "preparation_manifest": record(p["manifest"]), "native_result": record(p["result"]),
            "execution": execution, "command": list(map(str, command)),
            "nonzero_residual_count": result["nonzero_residual_count"], "checked_entries": result["checked_entries"],
            "rank_recomputed": False, "new_pluq_executed": False,
            "scope": manifest["scope"], "ledger_changed": False,
        })
        print(json.dumps({"status": "verified" if verified else "failed", "case": case,
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p["report"])}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CASE), required=True)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    argument = parser.parse_args()
    {"prepare": prepare, "run": run}[argument.stage](argument.case)
