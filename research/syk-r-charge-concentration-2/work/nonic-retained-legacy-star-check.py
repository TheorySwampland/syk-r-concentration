"""Bind and restore a retained legacy physical star through separate B/X/S gates.

Preparation reads bounded metadata and source files, stats retained artifacts,
and compiles frozen native checkers. It never reads a large matrix or launches
a numerical gate. Each later gate requires its actual predecessor certificates.
The separate specified-minor adapter supplies any Schur rank lower bound.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import struct
import subprocess
import sys
import tempfile


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
HELPER = WORK / "nonic-retained-invertible-star-check.py"
HELPER_SHA = "fb1b22ce0aa84765b4eda492ba324f7e9162fb8884371b51a515eb0ea770a4dc"
require_source = hashlib.sha256(HELPER.read_bytes()).hexdigest() == HELPER_SHA
if not require_source:
    raise RuntimeError("frozen star helper changed")
_spec = importlib.util.spec_from_file_location("legacy_star_frozen_helper", HELPER)
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
h, v = g.h, g.v
require, read, small_record = g.require, g.read, g.small_record
unit_path, descriptor, index = g.unit_path, g.descriptor, g.index
record, fresh, publish, publish_bytes = g.record, g.fresh, g.publish, g.publish_bytes
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
PANEL, TILE, DISK_RESERVE = 256, 1024, 16 << 30
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
STAGES = ("b", "x", "schur")
SOURCE = {key: g.SOURCE[key] for key in ("b", "provenance")}


def paths(name):
    require(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,100}", name) is not None,
            "invalid fresh output prefix")
    result = {"manifest": WORK / f"{name}-manifest.json",
              "b_row_order": TMP / f"{name}-b-row-order.u32",
              "b_column_order": TMP / f"{name}-b-column-order.u32",
              "column_order": TMP / f"{name}-column-order.u32"}
    for stage in STAGES:
        for key, suffix, base in (
            ("result", ".json", WORK), ("report", "-report.json", WORK),
            ("launch", "-launch.json", WORK), ("residual", "-residual.bin", TMP),
            ("stdout", ".stdout", TMP), ("stderr", ".stderr", TMP),
        ):
            result[f"{stage}_{key}"] = base / f"{name}-{stage}{suffix}"
    return result


def expected(spec_path):
    spec_path = unit_path(spec_path)
    spec = read(spec_path)
    keys = {"schema_version", "name", "case", "character", "coordinate", "rows", "cols",
            "rank_certificate", "solve_certificate", "schur_certificate",
            "physical_preparation", "physical_provenance"}
    require(set(spec) == keys and spec["schema_version"] == 1, "unsupported legacy-star spec")
    f = paths(spec["name"])
    m, n = spec["rows"], spec["cols"]
    require(type(m) is int and type(n) is int and 0 < m < n < (1 << 31),
            "invalid full-row star dimensions")
    q = n - m
    source = {key: small_record(spec[key]) for key in (
        "rank_certificate", "solve_certificate", "schur_certificate",
        "physical_preparation", "physical_provenance")}
    rank, solve, schur, preparation, provenance = (read(source[key]["path"]) for key in (
        "rank_certificate", "solve_certificate", "schur_certificate",
        "physical_preparation", "physical_provenance"))
    require(rank["rows"] == solve["rows"] == m and rank["cols"] == solve["cols"] == n
            and rank["rank"] == solve["rank"] == m
            and rank["prime"] == solve["prime"] == schur["prime"] == PRIME
            and solve["kernel_dimension"] == schur["residual_dimension"] == q
            and schur["pivot_size"] == m, "legacy candidate dimensions or field changed")
    for certificate, actual in (("rank_certificate", rank), ("solve_certificate", solve)):
        require(unit_path(schur[certificate]) == unit_path(source[certificate]["path"])
                and schur[f"{certificate}_sha256"] == source[certificate]["sha256"],
                "Schur is not bound to the supplied original certificate")
    require(unit_path(solve["factor_certificate"]) == unit_path(source["rank_certificate"]["path"])
            and solve["metadata"]["factor_certificate_sha256"] == source["rank_certificate"]["sha256"],
            "actual solve is not bound to the supplied original B certificate")
    b = descriptor({"path": rank["input_path"], "bytes": 10 * rank["input_record_count"],
                    "sha256": rank["input_sha256"]})
    bf = descriptor(rank["factorization"], m, n)
    x = descriptor(solve["kernel_coefficient"], m, q)
    s = descriptor(schur["matrix"], q, q)
    d = descriptor({"path": schur["d_input_path"], "bytes": 10 * schur["d_input_record_count"],
                    "sha256": schur["d_sha256"]})
    require(solve["physical_input_sha256"] == schur["physical_B_input_sha256"] == b["sha256"]
            and solve["factor_sha256"] == bf["sha256"]
            and unit_path(solve["factor_input"]) == unit_path(bf["path"])
            and schur["x_sha256"] == x["sha256"], "retained B/factor/X/S input binding changed")
    require(preparation["case"] == spec["case"]
            and preparation["canonical_character"] == spec["character"]
            and preparation["coordinate"] == spec["coordinate"]
            and preparation["row_count"] == m and preparation["column_count"] == n
            and preparation["source_dimension"] == m + n and preparation["prime"] == PRIME,
            "legacy physical preparation differs from the requested character or basis")
    physical = {}
    for key, old_key in (("row_basis", "row_mask"), ("column_basis", "column_mask"),
                         ("coefficient_json", "coefficient_json"),
                         ("coefficient_binary", "coefficient_binary")):
        item = preparation["file"][old_key]
        require(item["path_base"] == "research unit root", "unexpected preparation path base")
        physical[key] = descriptor(item)
    require(physical["row_basis"]["bytes"] == 4 * m
            and physical["column_basis"]["bytes"] == 4 * n
            and physical["row_basis"]["sha256"] == rank["metadata"]["row_basis_sha256"]
            and physical["column_basis"]["sha256"] == rank["metadata"]["column_basis_sha256"]
            and physical["coefficient_json"]["sha256"] == rank["metadata"]["coefficient_sha256"],
            "original B basis or coefficient differs from its construction metadata")
    cross = preparation["file"]["cross_block"]
    require(cross["path_base"] == "research unit root"
            and g.same(cross, b) and cross["bytes"] == b["bytes"],
            "retained B differs from the original physical preparation")
    bc = preparation["construction"]
    require(bc["prime"] == PRIME and bc["rows"] == m and bc["columns"] == n
            and bc["coordinate"] == spec["coordinate"]
            and bc["nonzero_records"] == rank["input_record_count"]
            and bc["matrix_bytes"] == b["bytes"], "original B construction dimensions changed")
    require(schur["physical_provenance"] == provenance
            and schur["physical_provenance_record_sha256"] == source["physical_provenance"]["sha256"],
            "saved S is not bound to the exact legacy physical provenance record")
    for key in ("coefficient_json", "coefficient_binary", "column_basis"):
        require(provenance[f"{key}_sha256"] == physical[key]["sha256"],
                "D differs from the physical coefficient or original U basis")
    dc = provenance["construction"]
    require(provenance["D_input_sha256"] == d["sha256"]
            and unit_path(provenance["D_input_path"]) == unit_path(d["path"])
            and dc["prime"] == PRIME and dc["rows"] == dc["columns"] == n
            and dc["coordinate"] == spec["coordinate"]
            and dc["nonzero_records"] == schur["d_input_record_count"]
            and dc["matrix_bytes"] == d["bytes"] and dc["both_skew_entries_emitted"] is True,
            "legacy physical alternating D descriptor changed")
    constructor = preparation["file"]["constructor_source"]
    require(constructor["path_base"] == "research unit root"
            and constructor["sha256"] == rank["metadata"]["constructor_sha256"]
            == provenance["included_B_constructor_sha256"],
            "legacy B/D constructor lineage changed")
    source["original_B_constructor"] = small_record(constructor["path"])
    require(source["original_B_constructor"]["sha256"] == constructor["sha256"],
            "original B constructor source changed")
    orders = {"b_row_order": index(rank["factorization"]["row_order"], m),
              "b_column_order": index(rank["factorization"]["column_order"], n),
              "column_order": index(solve["kernel_column_order"], n)}
    actual_order = orders["column_order"]
    layout = {
        "source": "solve_certificate.kernel_column_order",
        "source_certificate_sha256": source["solve_certificate"]["sha256"],
        "column_order_sha256": hashlib.sha256(actual_order).hexdigest(),
        "column_order_bytes": len(actual_order),
        "pivot_order_sha256": hashlib.sha256(actual_order[:4 * m]).hexdigest(),
        "pivot_order_bytes": 4 * m,
        "free_order_sha256": hashlib.sha256(actual_order[4 * m:]).hexdigest(),
        "free_order_bytes": 4 * q,
        "rank_factor_order_used_for_layout": False,
        "physical_order": "original W followed by original U; S axes follow actual solve free order",
    }
    return {
        "name": spec["name"], "case": spec["case"], "character": spec["character"],
        "coordinate": spec["coordinate"], "prime": PRIME, "rows": m, "cols": n, "free_size": q,
        "symmetry": "alternating", "spec": small_record(spec_path),
        "source_metadata": source, "physical_binding": physical,
        "B": b, "B_factor": bf, "X": x, "D": d, "S": s, "layout": layout,
        "order": {key: {"path": str(f[key]), "bytes": len(raw),
                        "sha256": hashlib.sha256(raw).hexdigest(),
                        "format": "uint32-le-mathematical-gather"}
                  for key, raw in orders.items()},
        "historical_rank_used_only_as_candidate": True,
        "large_input_hashes_checked_by_prepare": False,
    }, orders


def source_record():
    result = g.source_record()
    result["frozen_star_helper"] = small_record(HELPER)
    require(result["frozen_star_helper"]["sha256"] == HELPER_SHA, "frozen star helper changed")
    result["invoking_adapter"] = small_record(__file__)
    return result


def builds():
    sources, binaries = source_record(), {}
    common = h.toolchain()
    for kind, source in SOURCE.items():
        chain = dict(common)
        dep = h.output([chain["compiler"]["path"], *chain["flags"], "-M", "-MT", "legacy_star", source])
        require(dep.startswith("legacy_star:"), "unexpected compiler dependency output")
        names = shlex.split(dep.split(":", 1)[1].replace("\\\n", " "))
        headers = sorted({Path(name).resolve() for name in names if Path(name).resolve() != source})
        chain["resolved_header"] = [record(path) for path in headers]
        material = {"source": small_record(source), "adapter_and_helper": sources, "toolchain": chain}
        key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
        binary = Path(tempfile.gettempdir()) / f"nonic-legacy-star-{kind}-{key[:24]}"
        receipt = binary.with_name(binary.name + ".build.json")
        if binary.exists() or receipt.exists():
            require(binary.is_file() and receipt.is_file(), "incomplete native build cache")
            saved = json.loads(receipt.read_text())
            require(saved["material"] == material and saved["binary"] == record(binary)
                    and saved["build_key_sha256"] == key, "cached native build changed")
        else:
            temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
            fresh(binary, receipt, temporary)
            command = [chain["compiler"]["path"], source, "-o", temporary, *chain["flags"]]
            subprocess.run(list(map(str, command)), cwd=UNIT, env={**os.environ, **ENV},
                           timeout=180, check=True, capture_output=True, text=True)
            require(source_record() == sources, "source changed during checker compilation")
            os.link(temporary, binary)
            temporary.unlink()
            publish(receipt, {"material": material, "binary": record(binary),
                              "build_key_sha256": key, "command": list(map(str, command)),
                              "dynamic_link": h.output(["otool", "-L", binary])})
        binaries[kind] = {**record(binary), "receipt": record(receipt),
                          "build_key_sha256": key, "material": material}
    return sources, binaries


def resources(d):
    b = h.resource_plan({"rows": d["rows"], "cols": d["cols"],
                         "candidate_rank": d["rows"], "original_B": d["B"]})
    plans = {"b": b, **v.resource_plan(d)}
    for stage, plan in plans.items():
        require(max(plan["array_bytes"].values()) < ARRAY_CAP
                and plan["planned_peak_bytes"] < RSS_CAP, "stage memory reaches hard cap")
        selector_bytes = (4 * (d["rows"] + d["cols"]) if stage == "b"
                          else 4 * d["cols"] if stage == "x" else 0)
        plan.update(maximum_failure_stream_bytes=10 * plan["checked_entries"],
                    new_order_bytes=selector_bytes, disk_reserve_bytes=DISK_RESERVE,
                    metadata_and_log_allowance_bytes=64 << 20, time_limit_seconds=TIME_CAP)
        plan["minimum_free_disk_before_launch_bytes"] = (
            plan["maximum_failure_stream_bytes"] + selector_bytes + (64 << 20) + DISK_RESERVE)
    return plans


def prepare(spec_path):
    d, _ = expected(spec_path)
    f = paths(d["name"])
    fresh(*f.values())
    source, binary = builds()
    plan = resources(d)
    publish(f["manifest"], {
        "status": "retained_legacy_star_prepared_all_gates_pending",
        "binding": d, "source": source, "binary": binary, "resource": plan,
        "gate_order": list(STAGES), "gate_status_at_prepare": {stage: "pending" for stage in STAGES},
        "prior_full_gate_pass_required": True, "no_placeholder_identity_certificate": True,
        "row_panel": PANEL, "column_tile": TILE, "environment": ENV,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "time_limit_seconds_per_stage": TIME_CAP, "disk_reserve_bytes": DISK_RESERVE,
        "actual_free_disk_bytes_at_prepare": shutil.disk_usage(UNIT).free,
        "output": {key: str(value) for key, value in f.items()},
        "numerical_run_started": False, "large_input_hashes_checked": False,
        "scope": "Original physical B/X/S provenance only; separate specified minor supplies rank lower bound.",
        "kernel_constructed": False, "wall_rank_or_mixed_orbit_claimed": False,
    })
    print(json.dumps({"status": "prepared_all_gates_pending", "manifest": str(f["manifest"]),
                      "resource": plan, "native_run_started": False}, indent=2))


def prepared(spec_path):
    d, orders = expected(spec_path)
    manifest = read(paths(d["name"])["manifest"])
    require(manifest["status"] == "retained_legacy_star_prepared_all_gates_pending"
            and manifest["binding"] == d and manifest["resource"] == resources(d)
            and manifest["source"] == source_record() and manifest["environment"] == ENV,
            "prepared source or retained metadata changed")
    for info in manifest["binary"].values():
        require(record(info["path"]) == {key: info[key] for key in ("path", "bytes", "sha256")}
                and record(info["receipt"]["path"]) == info["receipt"], "cached executable changed")
        receipt = json.loads(Path(info["receipt"]["path"]).read_text())
        require(receipt["material"] == info["material"]
                and receipt["build_key_sha256"] == info["build_key_sha256"],
                "native build provenance changed")
    require(manifest["binary"]["b"]["material"]["toolchain"]["runtime_library"] == h.runtime_libraries(),
            "loaded numerical runtime library UUIDs changed")
    return manifest, d, orders


def validate(result, stage, d):
    return g.validate_factor(result, "b", d) if stage == "b" else v.validate_native(result, stage, d)


def predecessor(stage, d):
    f, prior = paths(d["name"]), {}
    for earlier in STAGES[:STAGES.index(stage)]:
        rp, np = f[f"{earlier}_report"], f[f"{earlier}_result"]
        report, native = read(rp), read(np)
        require(report["status"] == f"retained_legacy_star_{earlier}_verified"
                and report["verified"] is True
                and report["preparation_manifest"] == small_record(f["manifest"])
                and report["native_result"] == small_record(np)
                and report["predecessor"] == prior and validate(native, earlier, d),
                f"{stage} requires verified complete preceding gate {earlier}")
        prior[earlier] = {"report": small_record(rp), "native_result": small_record(np)}
    return prior


def run(spec_path, stage):
    manifest, d, orders = prepared(spec_path)
    f, prior = paths(d["name"]), predecessor(stage, d)
    fresh(*(f[f"{stage}_{key}"] for key in ("result", "report", "launch", "residual", "stdout", "stderr")))
    budget = manifest["resource"][stage]
    free_disk = shutil.disk_usage(UNIT).free
    require(free_disk > budget["minimum_free_disk_before_launch_bytes"],
            "insufficient actual free disk for all outputs plus 16 GiB reserve")
    written = ("b_row_order", "b_column_order") if stage == "b" else ("column_order",) if stage == "x" else ()
    for key in written:
        fresh(f[key])
    if stage == "schur":
        g.inspect_small(d["order"]["column_order"])
    if stage == "b":
        command = [manifest["binary"]["b"]["path"], "--rows", d["rows"], "--cols", d["cols"],
                   "--rank", d["rows"], "--prime", PRIME,
                   "--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"],
                   "--factor-input", d["B_factor"]["path"], "--factor-format", "float32-le-row-major",
                   "--factor-sha256", d["B_factor"]["sha256"],
                   "--row-order", f["b_row_order"], "--row-order-sha256", d["order"]["b_row_order"]["sha256"],
                   "--column-order", f["b_column_order"],
                   "--column-order-sha256", d["order"]["b_column_order"]["sha256"]]
    else:
        command = [manifest["binary"]["provenance"]["path"], "--stage", stage,
                   "--rows", d["rows"], "--cols", d["cols"], "--prime", PRIME,
                   "--column-order", f["column_order"], "--column-order-sha256", d["layout"]["column_order_sha256"],
                   "--x-input", d["X"]["path"], "--x-sha256", d["X"]["sha256"]]
        if stage == "x":
            command.extend(["--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"]])
        else:
            command.extend(["--d-input", d["D"]["path"], "--d-sha256", d["D"]["sha256"],
                            "--schur-input", d["S"]["path"], "--schur-sha256", d["S"]["sha256"],
                            "--symmetry", "alternating"])
    command.extend(["--row-panel", PANEL, "--column-tile", TILE,
                    "--residual-output", f[f"{stage}_residual"], "--output", f[f"{stage}_result"]])
    lock = TMP / "nonic-retained-legacy-star-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "name": d["name"], "stage": stage}) + "\n")
    try:
        publish(f[f"{stage}_launch"], {
            "status": "launch_requested", "case": d["case"], "stage": stage, "pid": os.getpid(),
            "preparation_manifest": small_record(f["manifest"]), "predecessor": prior,
            "command": list(map(str, command)), "time_limit_seconds": TIME_CAP,
            "resident_byte_cap": RSS_CAP, "actual_free_disk_bytes": free_disk,
            "disk_budget": budget, "partial_output_preserved": True})
        for key in written:
            publish_bytes(f[key], orders[key])
        execution = h.bounded_run(command, {"stdout": f[f"{stage}_stdout"], "stderr": f[f"{stage}_stderr"]})
        result = read(f[f"{stage}_result"])
        verified = validate(result, stage, d)
        residual = result["residual"]
        require(unit_path(residual["path"]) == f[f"{stage}_residual"]
                and residual["records"] == result["nonzero_residual_count"]
                and residual["byte_count"] == 10 * residual["records"]
                and residual["byte_count"] <= budget["maximum_failure_stream_bytes"]
                and f[f"{stage}_residual"].stat().st_size == residual["byte_count"],
                "complete failure stream descriptor changed")
        require(expected(spec_path)[0] == d and source_record() == manifest["source"],
                "bounded source or retained metadata changed during numerical gate")
        s = d["S"]
        publish(f[f"{stage}_report"], {
            "status": f"retained_legacy_star_{stage}_{'verified' if verified else 'failed'}",
            "case": d["case"], "character": d["character"], "prime": PRIME, "stage": stage,
            "verified": verified, "preparation_manifest": small_record(f["manifest"]),
            "native_result": small_record(f[f"{stage}_result"]), "predecessor": prior,
            "launch": small_record(f[f"{stage}_launch"]), "execution": execution,
            "checked_entries": result["checked_entries"],
            "nonzero_residual_count": result["nonzero_residual_count"],
            "complete_residual_stream": residual, "layout": d["layout"],
            "source_metadata": d["source_metadata"], "source_size": d["free_size"],
            "source_schur": {"path": s["path"], "sha256": s["sha256"], "rows": s["rows"],
                             "cols": s["cols"], "byte_count": s["bytes"], "format": s["format"]},
            "saved_S_physical_provenance_established": stage == "schur" and verified,
            "rank_recomputed": False, "factorization_performed": False,
            "kernel_constructed": False, "wall_rank_or_mixed_orbit_claimed": False,
            "ledger_changed": False, "scope": manifest["scope"],
        })
        print(json.dumps({"status": "verified" if verified else "failed", "stage": stage,
                          "report": str(f[f"{stage}_report"]), "checked_entries": result["checked_entries"]}))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, required=True)
    parser.add_argument("--stage", choices=("prepare", *STAGES), required=True)
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare(args.spec)
    else:
        run(args.spec, args.stage)
