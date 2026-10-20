"""Restore one prescribed ordered B001/B011/B021 minor, with fresh artifacts.

Preparation reads bounded metadata/source/cache receipts and stats matrix files.
Execution is split into export, one safe factorization, and one complete exact
LU check. Each execution stage has an exclusive attempt receipt and cannot be
retried by this adapter. Original selectors and local factor permutations are
kept separate throughout. The accepted native sources and binaries are reused.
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
EXPORTER = WORK / "nonic-sparse-selected-minor-export.py"
EXPORTER_SHA = "0dd7dfbfd9224f8bfd7517fb9cfb02bf6d02a4a16864f5597057836f468de9f8"
FACTOR_SOURCE_SHA = "e847150007108435c67c356446dd2769b51f571ec8cf90eec3c141b1ff0f6e62"
LOCAL_PLUQ_SHA = "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31"
C0_JSON_SHA = "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
C0_BINARY_SHA = "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
CASE = {
    "001": {
        "literal": 1024, "original_size": 18543, "minor_size": 18540,
        "records": 1888632, "historical_determinant": 78,
        "rank_metadata_sha256": "9461a7d5f095c0401ad78ed1ad1501896503469d0b5101377682867a3624e82d",
        "family_manifest_sha256": "c23f9da5aa3bd6e1967ab9bbe15c0c722323d2973bd2fe19ad03347d9e1d7b65",
        "B_sha256": "41677c977e504c820e245a414d300bf2d7e0d8093b3fa5dcf00ae12ed6e0aec9",
    },
    "011": {
        "literal": 1088, "original_size": 17360, "minor_size": 17358,
        "records": 1771668, "historical_determinant": 185,
        "rank_metadata_sha256": "636c81b882f08fb440e77c46a5f1d21cb56a09dd68ed520f36286bf528204063",
        "family_manifest_sha256": "a9b17bcf267040530ea035844e5e88a25f41cd30e2f2fc0583e282d862017688",
        "B_sha256": "62f504ccf3c8224ce22208ff825ef4b48f5145bfd5a5bf23e8e2c3fe3f5b76e9",
    },
    "021": {
        "literal": 1344, "original_size": 17556, "minor_size": 17556,
        "records": 1617110, "historical_determinant": 106,
        "rank_metadata_sha256": "5022a6362c2d527861a0c3175cd9a8749187d519358814d07f0336e8f92888dc",
        "family_manifest_sha256": "9d0f78ebb452f35dd253893e0bdf2c6bb00bab23e6c351a7ebd3cd95d1e58fdf",
        "B_sha256": "76851e9ac12f4379d3d9c17f2cf5ebd97a011e6761a8424cc9e64e845a4af862",
    },
}
RECEIPT = {
    "factor_build": (
        "nonic-pluq-safe-full-manifest.json",
        "20dbdb9a6ed872deda3f7fc16c22d5b8fd37cd858a6b7d442d64092b363391e8",
    ),
    "factor_acceptance": (
        "nonic-pluq-safe-full-certificate.json",
        "8f30b0f2d40a89c47e7d75324f1a76bf8114763d96defdb42b728a97a9f0e476",
    ),
    "checker_build": (
        "nonic-retained-square-211-manifest.json",
        "48255e5b6947c2c7c2416ff2f5fcb5ec3994054f2827655396d673171f4fe0af",
    ),
    "checker_acceptance": (
        "nonic-retained-square-211-report.json",
        "3ad4f13346fd2be3af354c598dd158bc85563c175db5880f6cc4178827ed325b",
    ),
}


def small_record(value):
    path = Path(value).resolve()
    if path.stat().st_size >= 64 << 20:
        raise RuntimeError(f"bounded metadata/source/cache artifact required: {path}")
    raw = path.read_bytes()
    return {"path": str(path), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


if small_record(RUNNER)["sha256"] != RUNNER_SHA:
    raise RuntimeError("frozen sparse LU runner changed")
_spec = importlib.util.spec_from_file_location("frozen_specified_minor_runner", RUNNER)
runner = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(runner)
require, fresh = runner.require, runner.fresh
publish, publish_bytes = runner.publish, runner.publish_bytes


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves research unit: {path}")
    return path


def read_json(value):
    path = Path(value).resolve()
    require(path.suffix == ".json" and path.stat().st_size < 64 << 20,
            f"bounded JSON required: {path}")
    return json.loads(path.read_text())


def verify_small(node):
    require(small_record(node["path"]) == {k: node[k] for k in ("path", "bytes", "sha256")},
            f"bounded artifact changed: {node['path']}")


def described_input(node):
    path = unit_path(node["path"])
    size = node.get("bytes", node.get("byte_count"))
    require(type(size) is int and size >= 0 and path.stat().st_size == size
            and type(node.get("sha256")) is str and len(node["sha256"]) == 64,
            f"input descriptor or size changed: {path}")
    return {"path": str(path), "bytes": size, "sha256": node["sha256"]}


def paths(case):
    prefix = f"nonic-specified-square-{case}"
    result = {
        "manifest": WORK / f"{prefix}-manifest.json",
        "row_selector": TMP / f"{prefix}-selected-rows.u32",
        "column_selector": TMP / f"{prefix}-selected-columns.u32",
        "export_request": WORK / f"{prefix}-export-request.json",
        "minor": TMP / f"{prefix}-minor.bin",
        "factor_prefix": TMP / prefix,
        "residual_stream": TMP / f"{prefix}-residual.bin",
    }
    for stage in ("export", "factor", "check"):
        result[f"{stage}_result"] = WORK / f"{prefix}-{stage}.json"
        result[f"{stage}_report"] = WORK / f"{prefix}-{stage}-report.json"
        result[f"{stage}_attempt"] = WORK / f"{prefix}-{stage}-attempt.json"
        result[f"{stage}_stdout"] = TMP / f"{prefix}-{stage}.stdout"
        result[f"{stage}_stderr"] = TMP / f"{prefix}-{stage}.stderr"
    for name, extension in (("factor", "f32"), ("row_lapack", "u32"),
                            ("column_lapack", "u32"), ("row_order", "u32"),
                            ("column_order", "u32")):
        result[name] = TMP / f"{prefix}-{name.replace('_', '-')}.{extension}"
    return result


def expected(case):
    cfg, p = CASE[case], paths(case)
    rank_path = WORK / f"nonic-finite-case-{case}-rank.json"
    family_path = WORK / f"nonic-finite-case-{case}-manifest.json"
    require(small_record(rank_path)["sha256"] == cfg["rank_metadata_sha256"]
            and small_record(family_path)["sha256"] == cfg["family_manifest_sha256"],
            "frozen original rank/family metadata changed")
    old, family = read_json(rank_path), read_json(family_path)
    m, n = cfg["original_size"], cfg["minor_size"]
    require((old["rows"], old["cols"], old["rank"], old["prime"]) == (m, m, n, 251)
            and old["input_sha256"] == cfg["B_sha256"]
            and old["input_record_count"] == cfg["records"]
            and old["input_format"] == "triplet-u32-u32-u16"
            and old["duplicate_triplet_rule"] == "addition_mod_prime",
            "original B shape/stream descriptor changed")
    require(family["case"] == case and family["canonical_character"] == cfg["literal"]
            and family["coordinate"] == 28 and family["prime"] == 251
            and family["source_dimension"] == 2 * m
            and family["row_count"] == m and family["column_count"] == m
            and family["coefficient_seed"] == 202610213111485251
            and family["same_coefficient_as_historical_character_329"] is True,
            "physical family identity changed")
    construction = family["construction"]
    require(construction["ambient_dimension"] == 31 and construction["basis_degree"] == 11
            and construction["coefficient_degree"] == 9 and construction["prime"] == 251
            and construction["coordinate"] == 28
            and construction["rows"] == m and construction["columns"] == m
            and construction["nonzero_records"] == cfg["records"],
            "physical construction metadata changed")
    files = family["file"]
    require(files["coefficient_json"]["sha256"] == C0_JSON_SHA
            == old["metadata"]["coefficient_sha256"]
            and files["coefficient_binary"]["sha256"] == C0_BINARY_SHA
            and files["row_mask"]["sha256"] == old["metadata"]["row_basis_sha256"]
            and files["column_mask"]["sha256"] == old["metadata"]["column_basis_sha256"]
            and files["constructor_source"]["sha256"] == old["metadata"]["constructor_sha256"]
            and old["metadata"]["coefficient_seed"] == str(family["coefficient_seed"]),
            "original B is not bound to the recorded C0 and physical bases")
    physical = {key: described_input(files[key]) for key in
                ("coefficient_binary", "coefficient_json", "source_mask", "row_mask", "column_mask")}
    require(physical["source_mask"]["bytes"] == 8 * m
            and physical["row_mask"]["bytes"] == physical["column_mask"]["bytes"] == 4 * m,
            "physical basis descriptor length changed")
    original = described_input(files["cross_block"])
    require(unit_path(old["input_path"]) == Path(original["path"])
            == (TMP / f"nonic-finite-case-{case}-cross-block.bin").resolve()
            and original["sha256"] == cfg["B_sha256"]
            and original["bytes"] == 10 * cfg["records"], "original input binding changed")
    raw, selectors = {}, {}
    for key, old_key in (("row_selector", "row_index"), ("column_selector", "column_index")):
        values = old["minor"][old_key]
        require(len(values) == n and all(type(v) is int and 0 <= v < m for v in values)
                and len(set(values)) == n, "saved prescribed selector is not injective")
        raw[key] = struct.pack(f"<{n}I", *values)
        selectors[key] = {"path": str(p[key]), "bytes": len(raw[key]),
                          "sha256": hashlib.sha256(raw[key]).hexdigest()}
    require(old["minor"]["determinant_mod_prime"] == cfg["historical_determinant"],
            "historical ordered minor descriptor changed")
    binding = {
        "original_rank_metadata": small_record(rank_path),
        "family_manifest": small_record(family_path),
        "physical_metadata": old["metadata"], "physical_family": physical,
        "canonical_character": cfg["literal"], "coordinate": 28,
        "wall_dimension": 2 * m, "coefficient_seed": family["coefficient_seed"],
        "basis_order": family["basis_order"], "pairing": family["pairing"],
        "selector_source": "original rank JSON minor.row_index/column_index, order preserved",
        "basis_bytes_recomputed": False,
    }
    return {
        "case": case, "literal_old_character": cfg["literal"], "prime": 251,
        "original_rows": m, "original_columns": m, "rows": n, "cols": n,
        "target_minor_rank": n, "original_B": original,
        "original_record_count": cfg["records"], "selector": selectors,
        "source_binding": binding, "historical_ordered_minor_determinant": cfg["historical_determinant"],
        "source_selector_meaning": "M[i,j]=B[R[i],C[j]]; R,C are prescribed original indices",
        "local_factor_order_meaning": "M[P,Q]=L*U; P,Q are fresh local mathematical gather orders",
        "composed_identity": "B[R[P],C[Q]]=L*U modulo 251",
    }, raw


def cache_provenance():
    """Reuse immutable accepted build receipts; do not rescan header trees."""
    receipts, loaded = {}, {}
    for key, (name, digest) in RECEIPT.items():
        path = WORK / name
        receipts[key] = small_record(path)
        require(receipts[key]["sha256"] == digest, f"accepted receipt changed: {key}")
        loaded[key] = read_json(path)
    fb, fa = loaded["factor_build"], loaded["factor_acceptance"]
    require(fa["status"] == "exact_repaired_full_B_factorization"
            and fa["rank_argument_established"] is True and fa["nonzero_residual_count"] == 0
            and fa["preparation_manifest"] == receipts["factor_build"],
            "frozen safe factor build lacks its accepted identity receipt")
    require(fb["code"]["factor"]["sha256"] == FACTOR_SOURCE_SHA
            and fb["code"]["local_pluq"]["sha256"] == LOCAL_PLUQ_SHA,
            "frozen safe factor source binding changed")
    for node in fb["code"].values():
        verify_small(node)
    material = {
        "code": {key: node["sha256"] for key, node in fb["code"].items()},
        "compiler": fb["compiler"], "flags": fb["compiler_flags"],
        "library": fb["library_provenance"], "kind": "factor",
    }
    require(hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
            == fb["binary"]["factor"]["build_key_sha256"], "factor build key changed")
    factor = fb["binary"]["factor"]
    verify_small(factor)
    # Recheck runtime files already identified by the old build without reading
    # its compile-time header closure. The immutable executable embodies that
    # closure, whose historical descriptors remain in the pinned build receipt.
    checked = set()
    for library in fb["library_provenance"].values():
        for node in library["library"]:
            if node["path"] not in checked:
                verify_small(node)
                checked.add(node["path"])
    cb, ca = loaded["checker_build"], loaded["checker_acceptance"]
    require(ca["status"] == "retained_B_factor_identity_verified"
            and ca["preparation_manifest"] == receipts["checker_build"],
            "frozen independent checker lacks its accepted receipt")
    checker = cb["binary"]
    verify_small(checker)
    verify_small(checker["receipt"])
    receipt = read_json(checker["receipt"]["path"])
    require(receipt["material"] == cb["build_material"]
            and receipt["binary"] == {k: checker[k] for k in ("path", "bytes", "sha256")}
            and receipt["build_key_sha256"] == checker["build_key_sha256"]
            == hashlib.sha256(json.dumps(receipt["material"], sort_keys=True).encode()).hexdigest(),
            "independent checker build receipt mismatch")
    for key in ("source", "adapter"):
        verify_small(receipt["material"][key])
    require(receipt["material"]["source"]["sha256"] == runner.SOURCE_SHA
            and receipt["material"]["adapter"]["sha256"] == RUNNER_SHA,
            "independent checker source mismatch")
    system_runtime = runner.runtime_libraries()
    require(system_runtime == receipt["material"]["toolchain"]["runtime_library"],
            "system runtime differs from the accepted checker build")
    links = runner.output(["otool", "-L", factor["path"]])
    runtime = []
    for line in links.splitlines()[1:]:
        name = line.strip().split(" (", 1)[0]
        require(name.startswith(("/opt/homebrew/", "/System/", "/usr/lib/")),
                "unresolved factor runtime dependency")
        if name.startswith("/opt/homebrew/"):
            runtime.append({"load_path": name, **small_record(name)})
    require(runtime, "factor runtime dependency list is empty")
    require(small_record(EXPORTER)["sha256"] == EXPORTER_SHA, "shared sparse exporter changed")
    return {
        "accepted_receipt": receipts,
        "factor": factor, "checker": checker,
        "factor_source": fb["code"]["factor"], "local_pluq": fb["code"]["local_pluq"],
        "checker_source": receipt["material"]["source"],
        "exporter_source": small_record(EXPORTER), "runner_source": small_record(RUNNER),
        "factor_runtime_library": runtime, "system_runtime_library": system_runtime,
        "header_provenance": "bound by immutable accepted build receipt and exact cached executable",
        "new_compilation": False,
    }


def resource_plan(d):
    n, records = d["rows"], d["original_record_count"]
    matrix = 4 * n * n
    temporary = 4 * (n // 2) * n
    auxiliary = 128 * n + (8 << 20)
    factor = {
        "matrix_array_bytes": matrix, "safe_move_temporary_bound_bytes": temporary,
        "index_allowance_bytes": auxiliary, "workspace_reserve_bytes": 2 << 30,
        "planned_peak_bytes": matrix + temporary + auxiliary + (2 << 30),
    }
    checker = runner.resource_plan({
        "rows": n, "cols": n, "candidate_rank": n,
        "original_B": {"bytes": 10 * records},
    })
    require(matrix < runner.ARRAY_CAP and temporary < runner.ARRAY_CAP
            and factor["planned_peak_bytes"] < runner.RSS_CAP, "factor exceeds resource limit")
    return {
        "export": {"maximum_stream_array_bytes": 655360,
                   "index_and_stream_allowance_bytes": 128 * (d["original_rows"] + d["original_columns"])
                   + (8 << 20), "dense_matrix_allocated": False},
        "factor": factor, "check": checker,
        "check_record_count_is_original_stream_upper_bound": True,
        "stage_time_limit_seconds": runner.TIME_CAP,
        "single_array_byte_cap": runner.ARRAY_CAP, "measured_resident_byte_cap": runner.RSS_CAP,
    }


def disk_plan(d):
    n = d["rows"]
    return {
        "maximum_selected_sparse_bytes": d["original_B"]["bytes"],
        "factor_bytes": 4 * n * n,
        "selector_and_factor_order_bytes": 24 * n,
        "worst_nonzero_residual_bytes": 10 * n * n,
        "text_overhead_allowance_bytes": 64 << 20,
        "free_space_reserve_bytes": 16 << 30,
        "minimum_free_before_export_bytes":
            d["original_B"]["bytes"] + 14 * n * n + 24 * n + (64 << 20) + (16 << 30),
    }


def scope(case):
    return (f"Only the originally prescribed ordered B{case} minor. A nonsingular selected minor "
            + ("proves full B rank. " if case == "021" else "proves a lower bound on full B rank. ")
            + "No full-B upper bound, inverse action, wall/kernel or orbit release is inferred.")


def prepare(case):
    p = paths(case)
    fresh(*(value for key, value in p.items() if key != "factor_prefix"))
    d, _ = expected(case)
    backend = cache_provenance()
    disk = disk_plan(d)
    free = shutil.disk_usage(UNIT).free
    require(free >= disk["minimum_free_before_export_bytes"], "insufficient disk including 16-GiB reserve")
    manifest = {
        "status": "specified_ordered_minor_restoration_prepared_not_certified", **d,
        "adapter": small_record(__file__), "backend": backend,
        "resource": resource_plan(d), "disk": disk, "free_bytes_at_prepare": free,
        "environment": runner.ENV, "row_panel": runner.PANEL, "column_tile": runner.TILE,
        "output": {key: str(value) for key, value in p.items()},
        "scope": scope(case), "source_selectors_written": False,
        "large_input_content_read_or_hashed": False, "numerical_run_started": False,
        "execution_policy": "one export, one safe selected-minor factor, one complete LU check; no retry/search",
    }
    publish(p["manifest"], manifest)
    print(json.dumps({
        "status": manifest["status"], "case": case, "manifest": small_record(p["manifest"]),
        "resource": manifest["resource"], "disk": disk, "new_compilation": False,
        "numerical_run_started": False,
    }, indent=2))


def prepared(case):
    p = paths(case)
    manifest = read_json(p["manifest"])
    d, raw = expected(case)
    require(manifest["status"] == "specified_ordered_minor_restoration_prepared_not_certified"
            and all(manifest[key] == value for key, value in d.items()),
            "prepared source metadata changed")
    require(manifest["adapter"] == small_record(__file__)
            and manifest["backend"] == cache_provenance()
            and manifest["resource"] == resource_plan(d)
            and manifest["disk"] == disk_plan(d)
            and manifest["output"] == {key: str(value) for key, value in p.items()},
            "prepared code/cache/resource/path binding changed")
    return manifest, d, raw, p


def execute_once(case, stage, command, p, manifest, dependency=None):
    fresh(p[f"{stage}_attempt"], p[f"{stage}_report"], p[f"{stage}_stdout"], p[f"{stage}_stderr"])
    attempt = {
        "status": "single_authorized_stage_attempt_started", "case": case, "stage": stage,
        "preparation_manifest": small_record(p["manifest"]), "adapter": small_record(__file__),
        "command": list(map(str, command)), "environment": runner.ENV,
        "time_limit_seconds": runner.TIME_CAP, "measured_resident_byte_cap": runner.RSS_CAP,
        "retry_permitted": False, "dependency": dependency,
    }
    publish(p[f"{stage}_attempt"], attempt)
    try:
        return runner.bounded_run(command, {"stdout": p[f"{stage}_stdout"], "stderr": p[f"{stage}_stderr"]})
    except BaseException as error:
        publish(p[f"{stage}_report"], {
            "status": "specified_minor_stage_execution_failed", "case": case, "stage": stage,
            "attempt": small_record(p[f"{stage}_attempt"]), "error": str(error),
            "retry_permitted": False, "scope": manifest["scope"],
        })
        raise


def export(case):
    manifest, d, raw, p = prepared(case)
    fresh(p["row_selector"], p["column_selector"], p["minor"], p["export_request"], p["export_result"])
    require(shutil.disk_usage(UNIT).free >= manifest["disk"]["minimum_free_before_export_bytes"],
            "insufficient disk before export")
    for key, data in raw.items():
        publish_bytes(p[key], data)
    request = {
        "prime": 251, "original_rows": d["original_rows"], "original_columns": d["original_columns"],
        "original_B": d["original_B"], **d["selector"], "minor_output": str(p["minor"]),
        "source_binding": d["source_binding"],
    }
    publish(p["export_request"], request)
    command = [sys.executable, EXPORTER, "--request", p["export_request"], "--result", p["export_result"]]
    execution = execute_once(case, "export", command, p, manifest)
    result = read_json(p["export_result"])
    validate_export(result, d, p, manifest)
    publish(p["export_report"], {
        "status": "specified_original_ordered_minor_export_verified", "case": case,
        "preparation_manifest": small_record(p["manifest"]), "attempt": small_record(p["export_attempt"]),
        "request": small_record(p["export_request"]), "native_result": small_record(p["export_result"]),
        "minor": result["minor"], "execution": execution, "command": list(map(str, command)),
        "original_B_sha256_verified": True, "source_selector_bijection_verified": True,
        "scope": manifest["scope"],
    })
    print(json.dumps({"status": "export_verified", "case": case, "report": str(p["export_report"]),
                      "selected_record_count": result["selected_record_count"]}, indent=2))


def validate_export(result, d, p, manifest):
    require(result["status"] == "ordered_sparse_minor_export_verified"
            and result["prime"] == 251
            and result["rows"] == result["cols"] == d["rows"]
            and result["original_rows"] == result["original_columns"] == d["original_rows"]
            and result["original_B"] == d["original_B"]
            and result["original_record_count"] == d["original_record_count"]
            and result["original_sha256_verified"] is True
            and result["all_original_coordinates_and_residues_checked"] is True
            and result["selector_bijection_verified"] is True
            and result["selector"] == {"selector_row": d["selector"]["row_selector"],
                                      "selector_column": d["selector"]["column_selector"]}
            and result["source_binding"] == d["source_binding"]
            and result["input_request"] == small_record(p["export_request"])
            and result["exporter_source"] == manifest["backend"]["exporter_source"],
            "export result does not match prescribed original minor")
    minor = described_input(result["minor"])
    require(minor["path"] == str(p["minor"])
            and minor["bytes"] == 10 * result["selected_record_count"] <= d["original_B"]["bytes"]
            and result["peak_resident_bytes"] < runner.RSS_CAP
            and result["dense_matrix_allocated"] is False, "export artifact/resource mismatch")
    for key in ("row_selector", "column_selector"):
        verify_small(d["selector"][key])


def exported(d, p, manifest):
    report, result = read_json(p["export_report"]), read_json(p["export_result"])
    require(report["status"] == "specified_original_ordered_minor_export_verified"
            and report["preparation_manifest"] == small_record(p["manifest"])
            and report["native_result"] == small_record(p["export_result"])
            and report["request"] == small_record(p["export_request"])
            and report["attempt"] == small_record(p["export_attempt"])
            and report["minor"] == result["minor"], "export receipt changed")
    validate_export(result, d, p, manifest)
    return result


def factor(case):
    manifest, d, _, p = prepared(case)
    exported_result = exported(d, p, manifest)
    fresh(p["factor_result"], *(p[key] for key in ("factor", "row_lapack", "column_lapack",
                                                "row_order", "column_order")))
    require(shutil.disk_usage(UNIT).free >= (manifest["disk"]["factor_bytes"]
            + manifest["disk"]["worst_nonzero_residual_bytes"] + (64 << 20) + (16 << 30)),
            "insufficient disk before the single factorization")
    minor = exported_result["minor"]
    command = [
        manifest["backend"]["factor"]["path"], "--rows", d["rows"], "--cols", d["cols"],
        "--prime", 251, "--input", minor["path"], "--input-sha256", minor["sha256"],
        "--artifact-prefix", p["factor_prefix"], "--output", p["factor_result"],
    ]
    execution = execute_once(case, "factor", command, p, manifest, small_record(p["export_report"]))
    result = read_json(p["factor_result"])
    validate_factor(result, d, p, minor)
    publish(p["factor_report"], {
        "status": "specified_minor_single_safe_factor_saved_pending_exact_LU", "case": case,
        "preparation_manifest": small_record(p["manifest"]), "export_report": small_record(p["export_report"]),
        "attempt": small_record(p["factor_attempt"]), "native_result": small_record(p["factor_result"]),
        "execution": execution, "command": list(map(str, command)), "candidate_rank": result["rank"],
        "target_minor_rank": d["target_minor_rank"], "factor_invocation_count": 1,
        "rank_certified": False, "complete_original_minor_LU_pending": True,
        "scope": manifest["scope"],
    })
    print(json.dumps({"status": "factor_candidate_saved", "case": case,
                      "candidate_rank": result["rank"], "report": str(p["factor_report"])}, indent=2))


def validate_factor(result, d, p, minor):
    n = d["rows"]
    require(result["status"] == "candidate_factor_saved" and result["prime"] == 251
            and result["rows"] == result["cols"] == n
            and type(result["rank"]) is int and 0 <= result["rank"] <= n
            and result["rank_certified"] is False and result["all_entry_residual_pending"] is True
            and result["direct_unique_recursive_entry"] is True
            and result["entry_function"] == "FFPACK::_PLUQ_nonic_safe_st"
            and result["recursive_call_sites"] == 4
            and result["input_path"] == minor["path"] and result["input_sha256"] == minor["sha256"]
            and result["input_sha256_verified"] is True
            and result["input_record_count"] * 10 == minor["bytes"]
            and result["permutation_bijective"] is True and result["normalized_residue_valid"] is True
            and result["nonzero_u_diagonal_count"] == result["rank"]
            and result["single_array_byte_cap"] == runner.ARRAY_CAP
            and result["peak_resident_bytes"] < runner.RSS_CAP
            and result["counters"]["entered_calls"] == result["counters"]["completed_calls"] > 0,
            "candidate factor result does not match prescribed minor")
    for key in ("factor", "row_lapack", "column_lapack", "row_order", "column_order"):
        node = result[key]
        require(described_input(node)["path"] == str(p[key])
                and node["rows"] == n and node["cols"] == (n if key == "factor" else 1)
                and node["byte_count"] == (4 * n * n if key == "factor" else 4 * n),
                f"candidate artifact descriptor mismatch: {key}")
        if key != "factor":
            verify_small({"path": node["path"], "bytes": node["byte_count"], "sha256": node["sha256"]})


def mathematical_order(node, n):
    raw = Path(node["path"]).read_bytes()
    require(len(raw) == 4 * n and hashlib.sha256(raw).hexdigest() == node["sha256"],
            "local mathematical order changed")
    values = [v[0] for v in struct.iter_unpack("<I", raw)]
    require(sorted(values) == list(range(n)), "local mathematical order is not bijective")
    seen, cycles = bytearray(n), 0
    for i in range(n):
        if not seen[i]:
            cycles += 1
            while not seen[i]:
                seen[i] = 1
                i = values[i]
    return values, -1 if (n - cycles) % 2 else 1


def check(case):
    manifest, d, raw, p = prepared(case)
    er = exported(d, p, manifest)
    factor_report, f = read_json(p["factor_report"]), read_json(p["factor_result"])
    require(factor_report["status"] == "specified_minor_single_safe_factor_saved_pending_exact_LU"
            and factor_report["preparation_manifest"] == small_record(p["manifest"])
            and factor_report["native_result"] == small_record(p["factor_result"])
            and factor_report["export_report"] == small_record(p["export_report"])
            and factor_report["attempt"] == small_record(p["factor_attempt"])
            and factor_report["factor_invocation_count"] == 1, "single factor receipt changed")
    validate_factor(f, d, p, er["minor"])
    fresh(p["check_result"], p["residual_stream"])
    require(shutil.disk_usage(UNIT).free >= (manifest["disk"]["worst_nonzero_residual_bytes"]
            + (64 << 20) + (16 << 30)), "insufficient disk for complete failure residual")
    command = [
        manifest["backend"]["checker"]["path"], "--rows", d["rows"], "--cols", d["cols"],
        "--rank", f["rank"], "--prime", 251,
        "--factor-input", f["factor"]["path"], "--factor-format", "float32-le-row-major",
        "--factor-sha256", f["factor"]["sha256"],
        "--input", er["minor"]["path"], "--input-sha256", er["minor"]["sha256"],
        "--row-order", f["row_order"]["path"], "--row-order-sha256", f["row_order"]["sha256"],
        "--column-order", f["column_order"]["path"],
        "--column-order-sha256", f["column_order"]["sha256"],
        "--row-panel", runner.PANEL, "--column-tile", runner.TILE,
        "--residual-output", p["residual_stream"], "--output", p["check_result"],
    ]
    execution = execute_once(case, "check", command, p, manifest, small_record(p["factor_report"]))
    result = read_json(p["check_result"])
    n = d["rows"]
    require(result["rows"] == result["cols"] == n and result["prime"] == 251
            and result["claimed_rank"] == f["rank"] and result["checked_entries"] == n * n
            and result["all_entries_checked"] is True and result["all_four_expected_sha256_verified"] is True
            and result["factor_sha256"] == f["factor"]["sha256"]
            and result["input_sha256"] == er["minor"]["sha256"]
            and result["row_order_sha256"] == f["row_order"]["sha256"]
            and result["column_order_sha256"] == f["column_order"]["sha256"]
            and result["input_record_count"] * 10 == er["minor"]["bytes"]
            and result["fflas_used"] is False and result["ffpack_used"] is False
            and result["rank_recomputed"] is False
            and result["single_array_byte_cap"] == runner.ARRAY_CAP
            and result["peak_resident_bytes"] < runner.RSS_CAP,
            "complete independent LU result does not match prescribed minor")
    exact = (result["status"] == "exact_factor_identity_verified"
             and result["factorization_verified"] is True
             and result["rank_certified_by_full_identity"] is True
             and result["certified_rank"] == f["rank"]
             and result["nonzero_residual_count"] == 0)
    restored = exact and f["rank"] == n
    row, row_sign = mathematical_order(f["row_order"], n)
    column, column_sign = mathematical_order(f["column_order"], n)
    source_row = [v[0] for v in struct.iter_unpack("<I", raw["row_selector"])]
    source_column = [v[0] for v in struct.iter_unpack("<I", raw["column_selector"])]
    determinant = (row_sign * column_sign * result["ordered_pivot_minor_determinant_mod_prime"]) % 251 \
        if restored else None
    first = []
    for item in result["first_mismatch"]:
        first.append({**item, "original_B_row": source_row[item["row"]],
                      "original_B_column": source_column[item["column"]]})
    residual = result["residual"]
    require(unit_path(residual["path"]) == p["residual_stream"]
            and residual["byte_count"] == 10 * result["nonzero_residual_count"]
            and p["residual_stream"].stat().st_size == residual["byte_count"],
            "complete residual stream descriptor mismatch")
    status = ("specified_original_ordered_minor_restored" if restored else
              "specified_original_minor_rank_below_target" if exact else
              "specified_original_minor_factor_identity_failed")
    publish(p["check_report"], {
        "status": status, "case": case, "literal_old_character": d["literal_old_character"],
        "prime": 251, "original_B": d["original_B"], "selected_minor": er["minor"],
        "source_selector": d["selector"], "source_binding": d["source_binding"],
        "local_factor": f["factor"], "local_row_order": f["row_order"], "local_column_order": f["column_order"],
        "preparation_manifest": small_record(p["manifest"]),
        "export_report": small_record(p["export_report"]), "factor_report": small_record(p["factor_report"]),
        "attempt": small_record(p["check_attempt"]), "native_result": small_record(p["check_result"]),
        "execution": execution, "command": list(map(str, command)),
        "checked_entries": n * n, "nonzero_residual_count": result["nonzero_residual_count"],
        "factor_identity_verified": exact, "specified_minor_full_rank": restored,
        "certified_selected_minor_rank": f["rank"] if exact else None,
        "target_minor_rank": n, "full_B_rank_lower_bound": f["rank"] if exact else None,
        "full_B_rank_certified": bool(restored and d["original_rows"] == n),
        "full_B_rank": n if restored and d["original_rows"] == n else None,
        "ordered_original_minor_determinant_mod_prime": determinant,
        "historical_ordered_minor_determinant": d["historical_ordered_minor_determinant"],
        "historical_determinant_agrees": determinant == d["historical_ordered_minor_determinant"]
            if restored else None,
        "determinant_convention": "det B[R,C] = sign(P)*sign(Q)*product diag(U) when full rank",
        "composed_identity": d["composed_identity"],
        "local_row_permutation_sign": row_sign, "local_column_permutation_sign": column_sign,
        "composed_pivot_rows_sha256": hashlib.sha256(struct.pack(f"<{n}I", *(source_row[i] for i in row))).hexdigest(),
        "composed_pivot_columns_sha256": hashlib.sha256(struct.pack(f"<{n}I", *(source_column[i] for i in column))).hexdigest(),
        "complete_residual_stream": residual,
        "residual_coordinate_meaning": "stored local minor (i,j) means original B coordinate (R[i],C[j])",
        "first_mismatch_with_original_coordinates": first,
        "factor_invocation_count": 1, "check_invocation_count": 1,
        "profile_search_or_retry_performed": False, "ledger_changed": False, "scope": manifest["scope"],
    })
    print(json.dumps({"status": status, "case": case, "checked_entries": n * n,
                      "nonzero_residual_count": result["nonzero_residual_count"],
                      "report": str(p["check_report"])}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CASE), required=True)
    parser.add_argument("--stage", choices=("prepare", "export", "factor", "check"), required=True)
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare(args.case)
        return
    lock = TMP / "nonic-retained-star-factor-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": args.case,
                                 "stage": args.stage, "adapter": str(Path(__file__).resolve())}) + "\n")
    try:
        {"export": export, "factor": factor, "check": check}[args.stage](args.case)
    finally:
        lock.unlink()


if __name__ == "__main__":
    main()
