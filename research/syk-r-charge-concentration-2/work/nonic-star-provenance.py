"""Prepare or run exact retained X/Schur provenance checks over GF(251).

Preparation reads JSON, stats retained data, and builds a source-bound executable.
Numerical stages use fresh outputs and never regenerate X, S, a factor or a rank.
The actual [pivot, free] order comes from the solve certificate, not a later B
factorization. A generic spec supports symmetric and alternating physical stars.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import struct
import subprocess
import sys
import tempfile


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
SOURCE = WORK / "nonic-star-provenance-engine.cpp"
HELPER = WORK / "nonic-retained-star-factor-check.py"
HELPER_SHA = "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f"
SOURCE_SHA = "d813edd849084be43ddd36d30296355a6a6eff6f44bed6a3d15109c91da79105"
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PANEL, TILE = 256, 1024
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
FIXED = {
    "27": {
        "rank_certificate": "575328a1dbdbb95278ac727c3a4d284942e7201259d4ba008e5f1e9404a5fe10",
        "solve_certificate": "90179d5e265eeaa232f5e9d7787c755f7d23bfc7b72fabacd2f9c6497d3d18bb",
        "schur_certificate": "5337b88ab2f263b8c04392d11c5c85515939ab3a2f71b2490831ce802060999f",
        "d_certificate": "9d67ceee3cdb8fe2cb49859a136365839a256529d5fbb8b28bf3819bb4b0d953",
    },
    "24": {
        "rank_certificate": "eb9f07366591745678b1f47df05d21fe16346fc6bc646f99fb9d357f8020f299",
        "solve_certificate": "c3701b3fec3c3a175af5d57a6a22a87756d90e385ca14bcfe3cd04573dba4b49",
        "schur_certificate": "6815ddd730400905629b91e96d2b5c94cff87dcd2c21bcf8dd904b4b81e089fc",
        "d_certificate": "7a5a45fdebca7947fcb40915afeef9e89c58d3cbc971e8476edc1eebf644aede",
    },
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


require(sha(HELPER) == HELPER_SHA, "frozen provenance helper changed")
_spec = importlib.util.spec_from_file_location("retained_star_helper", HELPER)
helper = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(helper)
record, publish, publish_bytes = helper.record, helper.publish, helper.publish_bytes
fresh, output = helper.fresh, helper.output


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves the research unit: {path}")
    return path


def read_json(path):
    path = unit_path(path)
    require(path.suffix == ".json" and path.stat().st_size < (64 << 20),
            f"expected bounded JSON metadata: {path}")
    return json.loads(path.read_text())


def digest_valid(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def descriptor(path, size, digest, *, dense=False):
    path = unit_path(path)
    require(type(size) is int and size > 0 and digest_valid(digest), "invalid data descriptor")
    require(path.is_file() and path.stat().st_size == size, f"retained data size changed: {path}")
    if dense:
        require(size < ARRAY_CAP, "dense mapping reaches 3 GiB")
    return {"path": str(path), "bytes": size, "sha256": digest,
            "hash_checked_by_prepare": False}


def load_spec(case, spec_path):
    if case:
        prefix = f"nonic-mixed-chi{case}"
        data = {
            "schema_version": 1, "name": f"nonic-star-provenance-{case}",
            "symmetry": "alternating",
            "rank_certificate": f"work/{prefix}-rank.json",
            "solve_certificate": f"work/{prefix}-solve.json",
            "schur_certificate": f"work/{prefix}-schur.json",
            "d_certificate": f"work/{prefix}-D-construction.json",
            "b_identity_certificate": f"work/nonic-retained-star-{case}-residual.json",
        }
        source = {"builtin_case": case}
    else:
        path = unit_path(spec_path)
        data, source = read_json(path), {"spec": record(path)}
    require(data["schema_version"] == 1, "unsupported generic spec schema")
    require(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,100}", data["name"]) is not None,
            "name must be a new lowercase filename prefix")
    require(data["symmetry"] in ("alternating", "symmetric"), "invalid star symmetry")
    allowed = {"schema_version", "name", "symmetry", "rank_certificate", "solve_certificate",
               "schur_certificate", "d_certificate", "b_identity_certificate"}
    require(set(data) == allowed, "generic spec has missing or unrecognized fields")
    return data, source


def expected(case, spec_path):
    spec, spec_source = load_spec(case, spec_path)
    metadata, sources = {}, {}
    for key in ("rank_certificate", "solve_certificate", "schur_certificate",
                "d_certificate", "b_identity_certificate"):
        path = unit_path(spec[key])
        metadata[key], sources[key] = read_json(path), record(path)
        if case and key in FIXED[case]:
            require(sources[key]["sha256"] == FIXED[case][key],
                    f"frozen legacy {key} changed")
    rank, solve, schur, dc, identity = (metadata[key] for key in (
        "rank_certificate", "solve_certificate", "schur_certificate",
        "d_certificate", "b_identity_certificate"))
    m, n = solve["rows"], solve["cols"]
    require(type(m) is int and type(n) is int and 0 < m < n < (1 << 31),
            "invalid full-row star dimensions")
    h = n - m
    require(solve["rank"] == m and solve["prime"] == 251
            and solve["kernel_dimension"] == h
            and rank["rows"] == m and rank["cols"] == n and rank["prime"] == 251,
            "solve and B dimensions disagree")
    require(unit_path(solve["factor_certificate"]) == unit_path(spec["rank_certificate"])
            and solve["metadata"]["factor_certificate_sha256"] == sources["rank_certificate"]["sha256"],
            "solve is not bound to the supplied original B factor certificate")
    require(schur["solve_certificate_sha256"] == sources["solve_certificate"]["sha256"]
            and unit_path(schur["solve_certificate"]) == unit_path(spec["solve_certificate"])
            and schur["rank_certificate_sha256"] == sources["rank_certificate"]["sha256"]
            and unit_path(schur["rank_certificate"]) == unit_path(spec["rank_certificate"]),
            "Schur is not bound to this exact solve and original B certificate")
    require(schur["prime"] == 251 and schur["pivot_size"] == m
            and schur["residual_dimension"] == h, "Schur dimensions disagree")
    b = descriptor(rank["input_path"], 10 * rank["input_record_count"], rank["input_sha256"])
    x_info, s_info = solve["kernel_coefficient"], schur["matrix"]
    require(x_info["rows"] == m and x_info["cols"] == h
            and x_info["byte_count"] == 4 * m * h
            and x_info["format"] == "float32-le-row-major"
            and s_info["byte_count"] == 4 * h * h
            and s_info["format"] == "float32-le-row-major", "unsupported retained X/S encoding")
    x = descriptor(x_info["path"], x_info["byte_count"], x_info["sha256"], dense=True)
    s = descriptor(s_info["path"], s_info["byte_count"], s_info["sha256"], dense=True)
    d = descriptor(schur["d_input_path"], 10 * schur["d_input_record_count"], schur["d_sha256"])
    require(solve["physical_input_sha256"] == b["sha256"]
            and schur["physical_B_input_sha256"] == b["sha256"]
            and schur["x_sha256"] == x["sha256"], "retained B/X/Schur input hash mismatch")
    if "construction" in dc:
        construction = dc["construction"]
        require(spec["symmetry"] == "alternating"
                and construction["prime"] == 251
                and construction["rows"] == n and construction["columns"] == n
                and construction["both_skew_entries_emitted"] is True
                and unit_path(dc["matrix"]["path"]) == unit_path(d["path"])
                and dc["matrix"]["sha256"] == d["sha256"]
                and dc["matrix"]["bytes"] == d["bytes"], "legacy D descriptor mismatch")
        preparation = solve["preparation_manifest"]
        require(schur["preparation_manifest"] == preparation
                and dc["preparation_manifest"] == preparation,
                "legacy D/B do not share the exact physical preparation")
        prep_path = unit_path(preparation["path"])
        read_json(prep_path)
        sources["physical_preparation"] = record(prep_path)
        require(sources["physical_preparation"]["sha256"] == preparation["sha256"],
                "physical preparation metadata changed")
    else:
        require(dc["mode"] == "D" and dc["prime"] == 251
                and dc["row_count"] == n and dc["column_count"] == n
                and dc["output_sha256"] == d["sha256"]
                and dc["output"]["bytes"] == d["bytes"]
                and dc["row_basis_sha256"] == rank["metadata"]["column_basis_sha256"]
                and dc["column_basis_sha256"] == rank["metadata"]["column_basis_sha256"]
                and dc["coefficient_sha256"] == rank["metadata"]["coefficient_sha256"],
                "D differs from B's physical coefficient, basis or field")
        require(schur["d_construction_certificate_sha256"] == sources["d_certificate"]["sha256"]
                and unit_path(schur["d_construction_certificate"]) == unit_path(spec["d_certificate"]),
                "Schur is not bound to the supplied D construction")
    require(identity["prime"] == 251 and identity["rows"] == m and identity["cols"] == n
            and identity["certified_rank"] == m
            and identity["factorization_verified"] is True
            and identity["rank_certified_by_full_identity"] is True
            and identity["all_entries_checked"] is True
            and identity["checked_entries"] == m * n
            and identity["all_four_expected_sha256_verified"] is True
            and identity["nonzero_residual_count"] == 0
            and identity["input_sha256"] == b["sha256"]
            and unit_path(identity["input_path"]) == unit_path(b["path"]),
            "independent all-entry B full-row-rank identity is missing")
    order = solve["kernel_column_order"]
    require(len(order) == n and all(type(v) is int for v in order)
            and sorted(order) == list(range(n)), "solve actual [P,F] order is not a bijection")
    order_bytes = struct.pack(f"<{n}I", *order)
    pivot_bytes, free_bytes = order_bytes[:4 * m], order_bytes[4 * m:]
    layout = {
        "source": "solve_certificate.kernel_column_order",
        "source_certificate_sha256": sources["solve_certificate"]["sha256"],
        "column_order_sha256": hashlib.sha256(order_bytes).hexdigest(),
        "column_order_bytes": len(order_bytes),
        "pivot_order_sha256": hashlib.sha256(pivot_bytes).hexdigest(),
        "pivot_order_bytes": len(pivot_bytes),
        "free_order_sha256": hashlib.sha256(free_bytes).hexdigest(),
        "free_order_bytes": len(free_bytes),
        "pivot_meaning": "physical B-column indices corresponding to X rows, in this order",
        "free_meaning": "physical B-column indices corresponding to X columns and both S axes",
        "schur_order_evidence": "exact Schur solve-certificate SHA256 binding",
        "free_order_sorted": order[m:] == sorted(order[m:]),
        "rank_factor_order_used_for_layout": False,
        "later_B_identity_may_use_other_pivots": True,
    }
    return {
        "name": spec["name"], "prime": 251, "rows": m, "cols": n, "free_size": h,
        "symmetry": spec["symmetry"], "spec_source": spec_source, "source_metadata": sources,
        "B": b, "D": d, "X": x, "S": s, "layout": layout,
    }, order_bytes


def paths(name):
    result = {"manifest": WORK / f"{name}-manifest.json",
              "column_order": TMP / f"{name}-column-order.u32"}
    for stage in ("x", "schur"):
        result.update({
            f"{stage}_result": WORK / f"{name}-{stage}.json",
            f"{stage}_report": WORK / f"{name}-{stage}-report.json",
            f"{stage}_residual": TMP / f"{name}-{stage}-residual.bin",
            f"{stage}_stdout": TMP / f"{name}-{stage}.stdout",
            f"{stage}_stderr": TMP / f"{name}-{stage}.stderr",
        })
    return result


def toolchain():
    compiler = Path(output(["xcrun", "--find", "clang++"])).resolve()
    sdk = Path(output(["xcrun", "--show-sdk-path"])).resolve()
    flags = ["--driver-mode=g++", "-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
             "-isysroot", str(sdk), "-framework", "Accelerate"]
    dependency = output([compiler, *flags, "-M", "-MT", "bound_target", SOURCE])
    require(dependency.startswith("bound_target:"), "unexpected compiler dependency output")
    names = shlex.split(dependency.split(":", 1)[1].replace("\\\n", " "))
    headers = sorted({Path(name).resolve() for name in names if Path(name).resolve() != SOURCE.resolve()})
    require(headers and all(p.is_file() for p in headers), "unresolved compiler header dependency")
    stubs = set((sdk / "System/Library/Frameworks/Accelerate.framework").rglob("*.tbd"))
    stubs.update((sdk / "usr/lib" / name) for name in ("libSystem.tbd", "libc++.tbd"))
    stubs.update((sdk / "usr/lib/system").glob("*[Cc]rypto*.tbd"))
    require(stubs and all(p.is_file() for p in stubs), "missing direct link-library stub")
    return {
        "compiler": record(compiler), "compiler_version": output([compiler, "--version"]),
        "flags": flags, "sdk": str(sdk), "system_version": output(["sw_vers"]),
        "resolved_header": [record(p) for p in headers],
        "link_library_stub": [record(p) for p in sorted(stubs)],
        "runtime_library": helper.runtime_libraries(), "fflas_or_ffpack_linked": False,
    }


def material(chain):
    require(sha(SOURCE) == SOURCE_SHA and sha(HELPER) == HELPER_SHA, "frozen source changed")
    return {"source": record(SOURCE), "adapter": record(__file__),
            "helper": record(HELPER), "toolchain": chain}


def build(chain):
    bound = material(chain)
    key = hashlib.sha256(json.dumps(bound, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-star-provenance-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete build cache")
        prior = helper.read(receipt)
        require(prior["build_key_sha256"] == key and prior["material"] == bound
                and prior["binary"] == record(binary), "stale or changed cached executable")
    else:
        temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, temporary)
        command = [chain["compiler"]["path"], str(SOURCE), "-o", str(temporary), *chain["flags"]]
        subprocess.run(command, cwd=UNIT, env={**os.environ, **ENV}, check=True,
                       timeout=180, capture_output=True, text=True)
        require(bound == material(chain), "source changed during build")
        os.link(temporary, binary)
        temporary.unlink()
        publish(receipt, {"build_key_sha256": key, "material": bound, "binary": record(binary),
                          "command": command, "dynamic_link": output(["otool", "-L", binary])})
    return {**record(binary), "build_key_sha256": key, "receipt": record(receipt)}


def resource_plan(d):
    m, n, h = d["rows"], d["cols"], d["free_size"]
    t, p = min(TILE, h), min(PANEL, h)
    plans = {}
    for stage in ("x", "schur"):
        schur = stage == "schur"
        q, z = (n, d["D"]["bytes"] // 10) if schur else (m, d["B"]["bytes"] // 10)
        arrays = {
            "X_mapping": 4 * m * h, "S_mapping": 4 * h * h if schur else 0,
            "negative_X_uint16_tile": 2 * m * t, "sparse_product_int64_tile": 8 * q * t,
            "pivot_product_double_tile": 8 * m * t if schur else 0,
            "X_transpose_double_panel": 8 * p * m if schur else 0,
            "gemm_product_double_panel": 8 * p * t if schur else 0,
            "sparse_entry_capacity": 12 * z, "row_offset": 8 * (q + 1),
        }
        require(max(arrays.values()) < ARRAY_CAP, "planned array reaches 3 GiB")
        allowance = 64 * (m + n) + (8 << 20)
        base = sum(arrays.values()) + allowance
        require(base + (1 << 30) < RSS_CAP, "planned memory including reserve reaches 8 GiB")
        require(m * 250 * 250 < (1 << 53), "binary64 dot product exactness bound failed")
        plans[stage] = {
            "array_bytes": arrays, "index_allowance_bytes": allowance, "base_bytes": base,
            "workspace_reserve_bytes": 1 << 30, "planned_peak_bytes": base + (1 << 30),
            "checked_entries": (h if schur else m) * h,
            "integer_dot_bound": m * 250 * 250, "integer_exact_limit": 1 << 53,
        }
    return plans


def prepare(case, spec_path):
    d, _ = expected(case, spec_path)
    p = paths(d["name"])
    fresh(*p.values())
    chain = toolchain()
    binary = build(chain)
    manifest = {
        "status": "star_provenance_prepared_not_certified", **d,
        "build_material": material(chain), "binary": binary, "resource": resource_plan(d),
        "environment": ENV, "row_panel": PANEL, "column_tile": TILE,
        "time_limit_seconds": TIME_CAP, "single_array_byte_cap": ARRAY_CAP,
        "measured_resident_byte_cap": RSS_CAP,
        "output": {key: str(value) for key, value in p.items()},
        "scope": "Exact X and Schur provenance only; no rank, kernel, incoming, coupling or orbit restoration.",
        "large_input_hashes_checked": False, "column_order_written": False,
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(p["manifest"]),
                      "resource": manifest["resource"], "native_run_started": False}, indent=2))


def validate_native(result, stage, d):
    expected_entries = (d["rows"] if stage == "x" else d["free_size"]) * d["free_size"]
    require(result["stage"] == stage and result["prime"] == 251
            and result["rows"] == d["rows"] and result["cols"] == d["cols"]
            and result["free_size"] == d["free_size"]
            and result["checked_entries"] == expected_entries
            and result["all_entries_checked"] is True
            and result["all_input_hashes_verified"] is True
            and result["x_sha256"] == d["X"]["sha256"]
            and unit_path(result["x_input"]) == unit_path(d["X"]["path"])
            and result["column_order_sha256"] == d["layout"]["column_order_sha256"]
            and unit_path(result["column_order_path"]) == paths(d["name"])["column_order"]
            and result["peak_resident_bytes"] < RSS_CAP
            and result["single_array_byte_cap"] == ARRAY_CAP
            and result["resident_byte_cap"] == RSS_CAP
            and result["planned_base_array_bytes"] == resource_plan(d)[stage]["base_bytes"]
            and result["planned_peak_with_workspace_reserve_bytes"] == resource_plan(d)[stage]["planned_peak_bytes"],
            "native result does not match the prepared complete comparison")
    if stage == "x":
        require(result["input_sha256"] == d["B"]["sha256"]
                and unit_path(result["input_path"]) == unit_path(d["B"]["path"]),
                "native X comparison used another B")
    else:
        require(result["d_sha256"] == d["D"]["sha256"]
                and unit_path(result["d_input_path"]) == unit_path(d["D"]["path"])
                and result["schur_sha256"] == d["S"]["sha256"]
                and unit_path(result["schur_input"]) == unit_path(d["S"]["path"])
                and result["symmetry"] == d["symmetry"], "native Schur comparison used another input")
    return (result["identity_verified"] is True and result["nonzero_residual_count"] == 0
            and (stage == "x" or result["d_closure_verified"] is True))


def run(stage, case, spec_path):
    d, order_bytes = expected(case, spec_path)
    p = paths(d["name"])
    fresh(*(value for key, value in p.items() if key.startswith(stage + "_")))
    manifest = read_json(p["manifest"])
    require(manifest["status"] == "star_provenance_prepared_not_certified"
            and all(manifest[key] == value for key, value in d.items()), "prepared inputs changed")
    require(manifest["build_material"] == material(toolchain()), "prepared source or toolchain changed")
    binary = manifest["binary"]
    require({k: binary[k] for k in ("path", "bytes", "sha256")} == record(binary["path"])
            and binary["receipt"] == record(binary["receipt"]["path"]), "cached binary changed")
    receipt = helper.read(binary["receipt"]["path"])
    require(receipt["material"] == manifest["build_material"]
            and receipt["build_key_sha256"] == binary["build_key_sha256"],
            "binary build provenance disagrees with preparation")
    require(manifest["resource"] == resource_plan(d), "resource plan changed")
    predecessor = None
    if stage == "x":
        fresh(p["column_order"])
    else:
        prior, prior_report = read_json(p["x_result"]), read_json(p["x_report"])
        require(validate_native(prior, "x", d)
                and prior_report["status"] == "star_x_identity_verified"
                and prior_report["preparation_manifest"] == record(p["manifest"])
                and prior_report["native_result"] == record(p["x_result"]),
                "Schur requires a verified all-entry X comparison for this exact manifest")
        require(p["column_order"].stat().st_size == len(order_bytes)
                and sha(p["column_order"]) == d["layout"]["column_order_sha256"],
                "actual solve order changed after X verification")
        predecessor = {"native_result": record(p["x_result"]), "report": record(p["x_report"])}
    lock = TMP / "nonic-star-provenance.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "name": d["name"], "stage": stage}) + "\n")
    try:
        if stage == "x":
            publish_bytes(p["column_order"], order_bytes)
        command = [
            binary["path"], "--stage", stage, "--rows", d["rows"], "--cols", d["cols"], "--prime", 251,
            "--column-order", p["column_order"], "--column-order-sha256", d["layout"]["column_order_sha256"],
            "--x-input", d["X"]["path"], "--x-sha256", d["X"]["sha256"],
            "--row-panel", PANEL, "--column-tile", TILE,
            "--residual-output", p[f"{stage}_residual"], "--output", p[f"{stage}_result"],
        ]
        if stage == "x":
            command.extend(["--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"]])
        else:
            command.extend(["--d-input", d["D"]["path"], "--d-sha256", d["D"]["sha256"],
                            "--schur-input", d["S"]["path"], "--schur-sha256", d["S"]["sha256"],
                            "--symmetry", d["symmetry"]])
        logs = {"stdout": p[f"{stage}_stdout"], "stderr": p[f"{stage}_stderr"]}
        execution = helper.bounded_run(command, logs)
        result = read_json(p[f"{stage}_result"])
        verified = validate_native(result, stage, d)
        publish(p[f"{stage}_report"], {
            "status": f"star_{stage}_identity_verified" if verified else f"star_{stage}_identity_failed",
            "name": d["name"], "stage": stage, "preparation_manifest": record(p["manifest"]),
            "native_result": record(p[f"{stage}_result"]), "execution": execution,
            "command": list(map(str, command)), "predecessor_X": predecessor,
            "independent_B_identity": d["source_metadata"]["b_identity_certificate"],
            "layout": d["layout"], "nonzero_residual_count": result["nonzero_residual_count"],
            "checked_entries": result["checked_entries"], "rank_recomputed": False,
            "ledger_changed": False, "scope": manifest["scope"],
        })
        print(json.dumps({"status": "verified" if verified else "failed",
                          "name": d["name"], "stage": stage,
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p[f"{stage}_report"])}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    selector = parser.add_mutually_exclusive_group(required=True)
    selector.add_argument("--case", choices=("27", "24"))
    selector.add_argument("--spec", type=Path)
    parser.add_argument("--stage", choices=("prepare", "x", "schur"), required=True)
    argument = parser.parse_args()
    if argument.stage == "prepare":
        prepare(argument.case, argument.spec)
    else:
        run(argument.stage, argument.case, argument.spec)
