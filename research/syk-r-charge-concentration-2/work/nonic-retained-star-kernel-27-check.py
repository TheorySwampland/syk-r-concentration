"""Check the saved one-column physical K27 with the frozen generic star oracle.

This adapter does not change the frozen K24 adapter, native checker or manifests.
It reuses their build and resource helpers while binding this adapter in the
executable-cache material. It does not rerun the accepted incoming-image proof.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import struct
import sys


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
RUNNER = WORK / "nonic-retained-star-kernel-check.py"
RUNNER_SHA = "fa0a243d39424eccd5822e0244cc38d1cbdebe04702d6ce242e32681565c2d75"
KERNEL_METADATA = WORK / "nonic-mixed-chi27-kernel.json"
KERNEL_METADATA_SHA = "a012785e59ee7bb822ebf2f3eb9160df6bd1fabfac6d63e8cb4e9641fb17cbb2"
STAR_MANIFEST = WORK / "nonic-star-provenance-27-manifest.json"


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


if sha(RUNNER) != RUNNER_SHA:
    raise RuntimeError("frozen K24 build helper changed")
_spec = importlib.util.spec_from_file_location("frozen_star_kernel_runner", RUNNER)
runner = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(runner)
require, record, fresh = runner.require, runner.record, runner.fresh
read_json, unit_path = runner.read_json, runner.unit_path
publish, publish_bytes = runner.publish, runner.publish_bytes


def paths():
    prefix = "nonic-retained-star-kernel-27"
    return {
        "manifest": WORK / f"{prefix}-manifest.json",
        "result": WORK / f"{prefix}-residual.json",
        "report": WORK / f"{prefix}-report.json",
        "identity_rows": TMP / f"{prefix}-identity-row.u32",
        "residual": TMP / f"{prefix}-residual.bin",
        "stdout": TMP / f"{prefix}.stdout",
        "stderr": TMP / f"{prefix}.stderr",
    }


def expected():
    require(sha(KERNEL_METADATA) == KERNEL_METADATA_SHA, "frozen K27 metadata changed")
    kernel, star = read_json(KERNEL_METADATA), read_json(STAR_MANIFEST)
    m, n, k, wall = 15580, 26975, 1, 42555
    require(star["status"] == "star_provenance_prepared_not_certified"
            and (star["rows"], star["cols"], star["prime"], star["symmetry"])
            == (m, n, 251, "alternating"), "unexpected physical-star manifest")
    source = kernel["kernel"]
    require(source["format"] == "float32-le-row-major"
            and source["rows"] == wall and source["cols"] == k
            and source["byte_count"] == 4 * wall * k
            and source["row_order"] == "original W row-mask order followed by original U column-mask order"
            and kernel["prime"] == 251 and kernel["pivot_size"] == m
            and kernel["free_size"] == n - m and kernel["kernel_dimension"] == k,
            "saved K is not the expected physical W-then-U column")
    require(kernel["base_schur_certificate"] == star["source_metadata"]["schur_certificate"]
            and kernel["old_rank_certificate"] == star["source_metadata"]["rank_certificate"]
            and kernel["old_solve_certificate"] == star["source_metadata"]["solve_certificate"]
            and kernel["input_sha256"]["x"] == star["X"]["sha256"]
            and kernel["input_sha256"]["d"] == star["D"]["sha256"]
            and kernel["input_sha256"]["schur"] == star["S"]["sha256"],
            "K's source metadata differs from the bound physical star")
    sources = {"kernel_certificate": record(KERNEL_METADATA),
               "star_provenance_manifest": record(STAR_MANIFEST)}
    for key, value in star["source_metadata"].items():
        path = unit_path(value["path"])
        read_json(path)
        require(record(path) == value, f"physical source metadata changed: {key}")
        sources[key] = value
    data = {"B": star["B"], "D": star["D"],
            "K": {"path": str(unit_path(source["path"])), "bytes": source["byte_count"],
                  "sha256": source["sha256"], "hash_checked_by_prepare": False}}
    for value in data.values():
        path = unit_path(value["path"])
        require(path.is_file() and path.stat().st_size == value["bytes"], "retained data size changed")
    require(kernel["kernel_file"] == {
        "path": data["K"]["path"], "sha256": data["K"]["sha256"], "bytes": data["K"]["bytes"],
    }, "saved kernel file descriptors disagree")
    rows = kernel["kernel_coordinate_rows"]
    require(rows == [42554], "recorded physical coordinate for K27 changed")
    raw = struct.pack("<I", *rows)
    basis = read_json(sources["rank_certificate"]["path"])["metadata"]
    return {
        "case": "27", "prime": 251, "rows": m, "cols": n, "wall_rows": wall,
        "kernel_cols": k, "symmetry": "alternating",
        "physical_wall": "[[0,B],[-B^T,D]] in original W order followed by original U order",
        "source_metadata": sources, **data,
        "basis_sha256": {"W": basis["row_basis_sha256"], "U": basis["column_basis_sha256"]},
        "identity_row": {
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "source": "kernel_certificate.kernel_coordinate_rows",
            "meaning": "physical row 42554 must equal [1] modulo 251",
            "order_preserved": True, "row_count": k,
        },
        "separate_completeness_premise": {
            "required_wall_rank_lower_bound": 42554,
            "decomposition": "2*15580+11394=42554",
            "not_certified_by_this_adapter": True,
        },
    }, raw


def bound_toolchain():
    require(sha(RUNNER) == RUNNER_SHA, "frozen build helper changed")
    return {**runner.toolchain(), "invoking_adapter": record(__file__)}


def prepare():
    p = paths()
    fresh(*p.values())
    d, _ = expected()
    chain = bound_toolchain()
    binary = runner.build(chain)
    manifest = {
        "status": "physical_star_kernel_prepared_not_certified", **d,
        "build_material": runner.material(chain), "binary": binary,
        "resource": runner.resource_plan(d), "environment": runner.ENV,
        "time_limit_seconds": runner.TIME_CAP, "single_array_byte_cap": runner.ARRAY_CAP,
        "measured_resident_byte_cap": runner.RSS_CAP,
        "output": {key: str(value) for key, value in p.items()},
        "scope": "Physical saved K27 byte identity and normalization; no incoming proof or mixed coupling recheck.",
        "large_input_hashes_checked": False, "identity_row_file_written": False,
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(p["manifest"]),
                      "resource": manifest["resource"], "native_run_started": False}, indent=2))


def run():
    p = paths()
    fresh(*(value for key, value in p.items() if key != "manifest"))
    d, rows = expected()
    manifest = read_json(p["manifest"])
    require(manifest["status"] == "physical_star_kernel_prepared_not_certified"
            and all(manifest[key] == value for key, value in d.items()), "prepared inputs changed")
    require(manifest["build_material"] == runner.material(bound_toolchain()),
            "prepared source or toolchain changed")
    binary = manifest["binary"]
    require({k: binary[k] for k in ("path", "bytes", "sha256")} == record(binary["path"])
            and binary["receipt"] == record(binary["receipt"]["path"]), "cached binary changed")
    receipt = runner.helper.read(binary["receipt"]["path"])
    require(receipt["material"] == manifest["build_material"]
            and receipt["build_key_sha256"] == binary["build_key_sha256"], "build provenance changed")
    require(manifest["resource"] == runner.resource_plan(d), "resource plan changed")
    lock = TMP / "nonic-retained-star-kernel-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": "27"}) + "\n")
    try:
        publish_bytes(p["identity_rows"], rows)
        command = [
            binary["path"], "--rows", d["rows"], "--cols", d["cols"],
            "--kernel-cols", d["kernel_cols"], "--prime", 251,
            "--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"],
            "--d-input", d["D"]["path"], "--d-sha256", d["D"]["sha256"],
            "--kernel-input", d["K"]["path"], "--kernel-sha256", d["K"]["sha256"],
            "--identity-rows", p["identity_rows"], "--identity-rows-sha256", d["identity_row"]["sha256"],
            "--symmetry", d["symmetry"], "--residual-output", p["residual"], "--output", p["result"],
        ]
        execution = runner.helper.bounded_run(command, p)
        result = read_json(p["result"])
        require(result["prime"] == 251 and result["rows"] == d["rows"] and result["cols"] == d["cols"]
                and result["kernel_cols"] == 1 and result["checked_entries"] == d["wall_rows"]
                and result["all_entries_checked"] is True and result["all_input_hashes_verified"] is True
                and result["input_sha256"] == d["B"]["sha256"] and result["d_sha256"] == d["D"]["sha256"]
                and result["kernel_sha256"] == d["K"]["sha256"]
                and result["identity_rows_sha256"] == d["identity_row"]["sha256"]
                and unit_path(result["input_path"]) == unit_path(d["B"]["path"])
                and unit_path(result["d_input_path"]) == unit_path(d["D"]["path"])
                and unit_path(result["kernel_input"]) == unit_path(d["K"]["path"])
                and unit_path(result["identity_rows_path"]) == p["identity_rows"]
                and result["symmetry"] == d["symmetry"]
                and result["peak_resident_bytes"] < runner.RSS_CAP
                and result["single_array_byte_cap"] == runner.ARRAY_CAP
                and result["resident_byte_cap"] == runner.RSS_CAP
                and result["planned_base_array_bytes"] == manifest["resource"]["base_bytes"]
                and result["planned_peak_with_workspace_reserve_bytes"] == manifest["resource"]["planned_peak_bytes"],
                "native result does not match the prepared complete comparison")
        verified = (result["annihilation_verified"] is True and result["identity_submatrix_verified"] is True
                    and result["kernel_columns_independent"] is True
                    and result["nonzero_residual_count"] == 0 and result["d_closure_verified"] is True)
        publish(p["report"], {
            "status": "physical_star_kernel_verified" if verified else "physical_star_kernel_failed",
            "case": "27", "preparation_manifest": record(p["manifest"]),
            "native_result": record(p["result"]), "execution": execution,
            "command": list(map(str, command)), "independent_kernel_columns_certified": 1 if verified else None,
            "nonzero_residual_count": result["nonzero_residual_count"], "checked_entries": result["checked_entries"],
            "complete_kernel_certified": False, "separate_completeness_premise": d["separate_completeness_premise"],
            "incoming_proof_rechecked": False, "rank_recomputed": False,
            "ledger_changed": False, "scope": manifest["scope"],
        })
        print(json.dumps({"status": "verified" if verified else "failed", "case": "27",
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p["report"])}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    argument = parser.parse_args()
    {"prepare": prepare, "run": run}[argument.stage]()
