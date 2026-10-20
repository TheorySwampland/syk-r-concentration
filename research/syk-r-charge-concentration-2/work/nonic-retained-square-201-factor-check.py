"""Prepare or check the retained literal old-201 square B factor.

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
FACTOR_METADATA = WORK / "nonic-mixed-second-order-24-factor.json"
FACTOR_METADATA_SHA = "45728becf6a8e5d9b2f470c05de55bcbbc0a17110f44408006f5e44f58e3c20f"
ORIGINAL_METADATA = WORK / "nonic-finite-case-201-rank.json"
ORIGINAL_METADATA_SHA = "bdecc2850904ea5323da90678d5d5f3d379ca61929a4c21166e7bc28a8b6abc6"
B_SHA = "f7d57897d79d557a3d850993a7fd3713ecb0c7769d22968e4e03049adc4ad30c"
FACTOR_SHA = "653c7d3129552756413f0570fe8980e9bfc976d1c44ba6752b03fb88c788801f"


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


def paths():
    prefix = "nonic-retained-square-201"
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


def expected():
    require(sha(FACTOR_METADATA) == FACTOR_METADATA_SHA
            and sha(ORIGINAL_METADATA) == ORIGINAL_METADATA_SHA, "frozen 201 metadata changed")
    factor_record, original = read_json(FACTOR_METADATA), read_json(ORIGINAL_METADATA)
    m, n, r = 18903, 18903, 18903
    for d in (factor_record, original):
        require((d["rows"], d["cols"], d["rank"], d["prime"]) == (m, n, r, 251)
                and d["input_sha256"] == B_SHA and d["input_record_count"] == 1581486,
                "literal 201 shape or input descriptor changed")
    require(factor_record["old_rank_certificate_sha256"] == ORIGINAL_METADATA_SHA
            and factor_record["metadata"] == original["metadata"],
            "retained factor is not bound to the original physical 201 metadata")
    b = (TMP / "nonic-finite-case-201-cross-block.bin").resolve()
    f = (TMP / "nonic-mixed-second-order-24-factor.f32").resolve()
    factor = factor_record["factorization"]
    require(unit_path(factor_record["input_path"]) == b and unit_path(original["input_path"]) == b
            and unit_path(factor["path"]) == f and factor["sha256"] == FACTOR_SHA
            and factor["format"] == "float32-le-row-major"
            and factor["rows"] == m and factor["cols"] == n
            and factor["byte_count"] == 4 * m * n,
            "retained 201 factor descriptor changed")
    require(b.stat().st_size == 10 * factor_record["input_record_count"]
            and f.stat().st_size == 4 * m * n, "retained 201 data size changed")
    orders = {}
    for key, size in (("row_order", m), ("column_order", n)):
        values = factor[key]
        require(len(values) == size and all(type(v) is int for v in values)
                and sorted(values) == list(range(size)), f"incomplete mathematical {key}")
        orders[key] = struct.pack(f"<{size}I", *values)
    return {
        "case": "201", "literal_old_character": 1033, "prime": 251,
        "rows": m, "cols": n, "candidate_rank": r,
        "source_metadata": {"retained_factor": record(FACTOR_METADATA),
                            "original_B": record(ORIGINAL_METADATA)},
        "physical_metadata": original["metadata"],
        "original_B": {"path": str(b), "bytes": b.stat().st_size, "sha256": B_SHA,
                       "hash_checked_by_prepare": False},
        "retained_factor": {"path": str(f), "bytes": f.stat().st_size, "sha256": FACTOR_SHA,
                            "format": "float32-le-row-major", "hash_checked_by_prepare": False},
        "order": {key: {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                        "meaning": "factor index maps to original index; complete mathematical gather order"}
                  for key, raw in orders.items()},
        "raw_lapack_swap_arrays_required": False,
    }, orders


def toolchain():
    require(sha(RUNNER) == RUNNER_SHA, "frozen build helper changed")
    return {**runner.toolchain(), "invoking_adapter": record(__file__)}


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


def prepare():
    p = paths()
    fresh(*p.values())
    d, _ = expected()
    disk = disk_plan(d)
    free = shutil.disk_usage(UNIT).free
    require(free >= disk["minimum_free_before_run_bytes"], "insufficient disk for complete failure residual and reserve")
    chain = toolchain()
    binary = runner.build(chain)
    manifest = {
        "status": "retained_square_factor_prepared_not_certified", **d,
        "build_material": build_material(chain), "binary": binary,
        "resource": runner.resource_plan(d), "disk": disk, "free_bytes_at_prepare": free,
        "environment": runner.ENV, "row_panel": runner.PANEL, "column_tile": runner.TILE,
        "time_limit_seconds": runner.TIME_CAP, "single_array_byte_cap": runner.ARRAY_CAP,
        "measured_resident_byte_cap": runner.RSS_CAP,
        "output": {key: str(value) for key, value in p.items()},
        "scope": "Only literal old-201 retained sparse B factor identity and rank; no inverse action, H2 or orbit release.",
        "order_files_written": False, "large_input_hashes_checked": False,
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(p["manifest"]),
                      "resource": manifest["resource"], "disk": disk,
                      "native_run_started": False}, indent=2))


def run():
    p = paths()
    fresh(*(value for key, value in p.items() if key != "manifest"))
    d, orders = expected()
    manifest = read_json(p["manifest"])
    require(manifest["status"] == "retained_square_factor_prepared_not_certified"
            and all(manifest[key] == value for key, value in d.items()), "prepared 201 inputs changed")
    require(manifest["build_material"] == build_material(toolchain()), "source or toolchain changed")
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
        stream.write(json.dumps({"pid": os.getpid(), "case": "201"}) + "\n")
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
                "native result does not match the prepared full 201 comparison")
        verified = (result["factorization_verified"] is True
                    and result["rank_certified_by_full_identity"] is True
                    and result["certified_rank"] == d["candidate_rank"]
                    and result["nonzero_residual_count"] == 0)
        publish(p["report"], {
            "status": "retained_B_factor_identity_verified" if verified else "retained_B_factor_identity_failed",
            "case": "201", "literal_old_character": 1033,
            "rank": d["candidate_rank"] if verified else None, "candidate_rank": d["candidate_rank"],
            "preparation_manifest": record(p["manifest"]), "native_result": record(p["result"]),
            "execution": execution, "command": list(map(str, command)),
            "nonzero_residual_count": result["nonzero_residual_count"], "checked_entries": result["checked_entries"],
            "rank_recomputed": False, "new_pluq_executed": False,
            "scope": manifest["scope"], "ledger_changed": False,
        })
        print(json.dumps({"status": "verified" if verified else "failed", "case": "201",
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p["report"])}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    argument = parser.parse_args()
    {"prepare": prepare, "run": run}[argument.stage]()
