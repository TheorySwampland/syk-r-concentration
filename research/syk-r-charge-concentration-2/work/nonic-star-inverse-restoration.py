"""Restore saved 111/91 and 1346/220 star-inverse forms through physical solves.

    uv run --no-project python work/nonic-star-inverse-restoration.py --case 111|1346 --stage prepare|project|solve|verify|rank

Prepare reads bounded metadata/source/basis and stats retained data; it does not
hash large data or accept pending root gates. Numerical stages require closed
root reports and remain separate exclusive-create 300-second operator calls.
The old G, K, U, H2 and Schur factors are never overwritten or regenerated.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import shutil
import struct
import subprocess
import sys
import tempfile
import time


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP, SMALL_CAP = 251, 3 << 30, 8 << 30, 300, 16 << 20
CASE = {
    "111": {"star": "91", "a_rows": 36488, "pivot": 16078, "free": 11430,
            "width": 312, "old_rank": 36176, "weight": 72, "orbit": "1O,b=1",
            "coupling_sha256": "c89a1b69e911c6c50848d88bb8f8211ca16a4c0af74007d1c43193dcd460bfe8"},
    "1346": {"star": "220", "a_rows": 37864, "pivot": 15808, "free": 12948,
             "width": 1128, "old_rank": 36736, "weight": 108, "orbit": "1O,b=2",
             "coupling_sha256": "d68648d1f21b80ae913983b88b098a8ca83552e4143e5780bfc3155b3bbe0177"},
}
SOURCE = {
    "product": WORK / "nonic-star-inverse-integer-engine.cpp",
    "solve": WORK / "nonic-star-compatible-retained-solve-engine.cpp",
    "verify": WORK / "nonic-mixed-compatible-integer-engine.cpp",
    "factor": WORK / "nonic-pluq-safe-dense-factor-engine.cpp",
    "residual": WORK / "nonic-pluq-safe-dense-residual-engine.cpp",
}
FROZEN = {
    "nonic-star-inverse-integer-engine.cpp": "18855ab1bc99714ba9467da8a18eeb6b3b17f5bc8a6ab2cef25cc33086e21316",
    "nonic-star-compatible-retained-solve-engine.cpp": "21bc2303e0917c520c239539a07ded2c010afe142e81048367cbbb04a73a72f0",
    "nonic-mixed-compatible-integer-engine.cpp": "cecf3f649be863beaa157b93297ad66177a920cb128fb1325e7c5630212ef996",
    "nonic-pluq-safe-dense-factor-engine.cpp": "e2da5d4d33115de33a47a15ac03cf61b4574737d75ada3a00450696e3838d60b",
    "nonic-pluq-safe-dense-residual-engine.cpp": "b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e",
    "nonic-pluq-safe-st.inl": "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31",
    "nonic-mixed-101-certified-kernel.py": "a884b64eac5a97a7660c24049f5ce90aa36e112d4f3475b13fcd982a02b41f7d",
    "nonic-retained-star-factor-check.py": "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
}
CROSS_HASH = "6f1e14dea6cb219aa962d84799d5e910e2cdb6216e17e7bcaac28f66be8d36a2"
STAR_HASH = "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def resolve(value):
    value = Path(value)
    return (value if value.is_absolute() else UNIT / value).resolve()


def small_record(value):
    value = resolve(value)
    require(value.is_file() and value.stat().st_size < SMALL_CAP, f"not bounded metadata/source: {value}")
    raw = value.read_bytes()
    return {"path": str(value), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def read(value):
    small_record(value)
    return json.loads(resolve(value).read_text())


def linked(value):
    actual = small_record(value["path"])
    require(actual["sha256"] == value["sha256"]
            and actual["bytes"] == value.get("bytes", value.get("byte_count", actual["bytes"])),
            f"linked metadata changed: {value['path']}")
    return read(value["path"])


def load(name, filename):
    source = WORK / filename
    require(small_record(source)["sha256"] == FROZEN[filename], f"frozen helper changed: {filename}")
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h = load("inverse_monitor", "nonic-mixed-101-certified-kernel.py")
libraries = load("inverse_library", "nonic-retained-star-factor-check.py")
fresh, publish = h.fresh, h.publish


def paths(case):
    stem = f"nonic-star-inverse-{case}"
    result = {"stem": stem, "manifest": WORK / f"{stem}-manifest.json",
              "identity": TMP / f"{stem}-schur-source-identity.u32",
              "Y": TMP / f"{stem}-Y.f32", "z": TMP / f"{stem}-z.f32",
              "v": TMP / f"{stem}-projected-rhs.f32",
              "computed_h2": TMP / f"{stem}-computed-H2.f32",
              "factor_prefix": TMP / f"{stem}-H2-candidate"}
    for key in ("b_row_order", "b_column_order", "s_row_order", "s_column_order"):
        result[key] = TMP / f"{stem}-{key.replace('_', '-')}.u32"
    for stage in ("project", "solve", "verify", "compare", "factor", "rank"):
        result[f"{stage}_native"] = WORK / f"{stem}-{stage}.json"
        result[f"{stage}_report"] = WORK / f"{stem}-{stage}-report.json"
        result[f"{stage}_launch"] = WORK / f"{stem}-{stage}-launch.json"
        result[f"{stage}_residual"] = TMP / f"{stem}-{stage}-residual.bin"
    return result


def data(value, rows=None, cols=None):
    """Stat retained inputs only; the numerical consumer checks their SHA256."""
    p = resolve(value["path"])
    size = value.get("bytes", value.get("byte_count"))
    require(p.is_relative_to(UNIT) and p.is_file() and type(size) is int
            and p.stat().st_size == size and len(value["sha256"]) == 64,
            f"retained input descriptor changed: {p}")
    result = {"path": str(p), "bytes": size, "sha256": value["sha256"]}
    if rows is not None:
        require(value.get("rows", rows) == rows and value.get("cols", cols) == cols
                and value["format"] in ("float32-le-row-major", "float32-le-row-major-balanced")
                and size == 4 * rows * cols and size < ARRAY_CAP, "dense input shape changed")
        result.update(rows=rows, cols=cols, format=value["format"])
    return result


def same(a, b):
    return resolve(a["path"]) == resolve(b["path"]) and a["sha256"] == b["sha256"]


def index_bytes(values, size):
    require(len(values) == size and all(type(v) is int for v in values)
            and sorted(values) == list(range(size)), "invalid mathematical permutation")
    return struct.pack(f"<{size}I", *values)


def binding(case):
    c, p = CASE[case], paths(case)
    a, r, f, k = (c[key] for key in ("a_rows", "pivot", "free", "width"))
    n, urows = 2 * r + f, r + f
    prefix = f"nonic-mixed-second-order-{case}"
    source = {name: small_record(WORK / filename) for name, filename in (
        ("historical_manifest", f"{prefix}-manifest.json"),
        ("historical_coupling", f"{prefix}-coupling.json"),
        ("cross", f"{prefix}-cross.json"), ("kernel", f"{prefix}-kernel.json"),
        ("star_preparation", f"nonic-retained-invertible-star-{c['star']}-manifest.json"),
    )}
    require(source["historical_coupling"]["sha256"] == c["coupling_sha256"], "historical coupling changed")
    old, coupling, cross, kernel, star = (read(source[name]["path"]) for name in source)
    d = star["binding"]
    require(old["rows"] == a and old["columns"] == n and old["prime"] == PRIME
            and old["row_old_wall_nullity"] == k and old["incoming_degree_two_dimension"] == 0
            and coupling["rhs_width"] == k and coupling["pivot_size"] == r
            and coupling["free_size"] == f and coupling["wall_dimension"] == n
            and coupling["solution_requested"] is False
            and coupling["form"]["meaning"] == "rhs^T*old_wall^-1*rhs"
            and d["rows"] == r and d["cols"] == urows and d["free_size"] == f,
            "historical star-inverse dimensions or positive form contract changed")
    require(same(coupling["kernel_certificate"], source["kernel"])
            and same(coupling["cross_certificate"], source["cross"])
            and same(cross["preparation_manifest"], source["historical_manifest"])
            and same(d["source_metadata"]["saved_s_factor_metadata"], source["historical_coupling"]),
            "historical products belong to another preparation")
    construction = cross["construction"]
    require(construction["status"] == "exact physical mixed cross-block generated"
            and construction["rows"] == a and construction["columns"] == n
            and construction["coordinate_filter"] is False
            and cross["source_sha256"]["nonic-mixed-cross-stream.cpp"] == CROSS_HASH
            and cross["source_sha256"]["nonic-wall-star-stream.cpp"] == STAR_HASH,
            "saved G construction contract changed")
    for side, size in (("row", a), ("column", n)):
        basis = old[f"{side}_basis"]
        for key in ("original_W", "original_U", "combined_basis"):
            require(small_record(basis[key]["path"])["sha256"] == basis[key]["sha256"], "physical basis changed")
        require(resolve(basis["combined_basis"]["path"]).read_bytes()
                == resolve(basis["original_W"]["path"]).read_bytes()
                + resolve(basis["original_U"]["path"]).read_bytes()
                and basis["combined_basis"]["bytes"] == 4 * size, "basis is not original W then U")
    require(old["column_basis"]["original_W"]["sha256"] == d["physical_binding"]["row_basis"]["sha256"]
            and old["column_basis"]["original_U"]["sha256"] == d["physical_binding"]["column_basis"]["sha256"]
            and old["old_coefficient_json"]["sha256"] == d["physical_binding"]["coefficient_json"]["sha256"]
            and old["old_coefficient_binary"]["sha256"] == d["physical_binding"]["coefficient_binary"]["sha256"],
            "star physical basis or unchanged C0 differs")
    command = cross["command"]
    for flag, item in (("--row-basis", old["row_basis"]["combined_basis"]),
                       ("--column-basis", old["column_basis"]["combined_basis"]),
                       ("--coeff", old["perturbation_binary"]), ("--output", cross["matrix"])):
        require(resolve(command[command.index(flag) + 1]) == resolve(item["path"]), "saved G argument mismatch")
    for key in ("old_coefficient_json", "old_coefficient_binary", "perturbation_json", "perturbation_binary"):
        require(small_record(old[key]["path"])["sha256"] == old[key]["sha256"], "coefficient changed")
    inputs = {
        "G": {**data(cross["matrix"]), "rows": a, "cols": n},
        "K": data(kernel["kernel"], a, k), "U": data(coupling["rhs"], n, k),
        "H2": data(coupling["form"], k, k),
        "B": {**data(d["B"]), "rows": r, "cols": urows},
        "B_factor": data(d["B_factor"], r, urows), "X": data(d["X"], r, f),
        "D": {**data(d["D"]), "rows": urows, "cols": urows},
        "S": data(d["S"], f, f), "S_factor": data(d["S_factor"], f, f),
    }
    for native_key, key in (("g", "G"), ("kernel", "K"), ("rhs", "U"), ("b_factor", "B_factor"),
                            ("x", "X"), ("f", "D"), ("schur", "S")):
        require(coupling["input_sha256"][native_key] == inputs[key]["sha256"], "saved product input changed")
    require(same(kernel["kernel_file"], inputs["K"])
            and same(coupling["schur_factorization"], inputs["S_factor"])
            and d["layout"]["column_order_sha256"] == d["order"]["b_column_order"]["sha256"],
            "retained factor order differs from the physical X/S order")
    b_rank = linked(d["source_metadata"]["rank_certificate"])
    arrays = {
        "b_row_order": index_bytes(b_rank["factorization"]["row_order"], r),
        "b_column_order": index_bytes(b_rank["factorization"]["column_order"], urows),
        "s_row_order": index_bytes(coupling["schur_factorization"]["row_order"], f),
        "s_column_order": index_bytes(coupling["schur_factorization"]["column_order"], f),
        "identity": index_bytes(list(range(f)), f),
    }
    for key in ("b_row_order", "b_column_order", "s_row_order", "s_column_order"):
        require(hashlib.sha256(arrays[key]).hexdigest() == d["order"][key]["sha256"], "retained local order changed")
    return {
        "case": case, "star": c["star"], "prime": PRIME, "orbit": c["orbit"], "weight": c["weight"],
        "a_rows": a, "wall_rows": n, "pivot": r, "free": f, "width": k,
        "old_spectator_wall_rank": c["old_rank"], "incoming_dimension": 0,
        "source_metadata": source, "input": inputs,
        "row_basis": old["row_basis"], "column_basis": old["column_basis"],
        "coefficient": {key: old[key] for key in
                        ("old_coefficient_json", "old_coefficient_binary", "perturbation_json", "perturbation_binary")},
        "required_kernel_gate": str(WORK / f"nonic-retained-singular-square-{case}-complete.json"),
        "required_star_gate": str(WORK / f"nonic-retained-invertible-star-{c['star']}-factor-report.json"),
        "root_gates_accepted_at_prepare": False,
    }, arrays


def root_gate(d):
    completion = read(d["required_kernel_gate"])
    require(completion["status"] == "singular_square_complete_kernel_verified"
            and str(completion["case"]) == d["case"] and completion["prime"] == PRIME
            and completion["physical_wall_rank"] == d["old_spectator_wall_rank"]
            and completion["physical_wall_nullity"] == d["width"]
            and same(completion["K"], d["input"]["K"]), "complete spectator kernel gate is not closed")
    physical = completion["physical_family"]
    for key, other in (("row_mask", d["row_basis"]["original_W"]),
                       ("column_mask", d["row_basis"]["original_U"]),
                       ("coefficient_json", d["coefficient"]["old_coefficient_json"]),
                       ("coefficient_binary", d["coefficient"]["old_coefficient_binary"])):
        require(physical[key]["sha256"] == other["sha256"], "accepted K physical basis/C0 differs")
    reports = {}
    for stage in ("b", "x", "schur", "factor"):
        filename = WORK / f"nonic-retained-invertible-star-{d['star']}-{stage}-report.json"
        report = read(filename)
        native = linked(report["native_result"])
        require(report["status"] == f"retained_invertible_star_{stage}_verified"
                and report["verified"] is True and report["nonzero_residual_count"] == 0
                and same(report["preparation_manifest"], d["source_metadata"]["star_preparation"])
                and report["predecessor"] == reports
                and native["nonzero_residual_count"] == 0, f"star {stage} gate is not closed")
        reports[stage] = {"report": small_record(filename), "native_result": report["native_result"]}
        if stage == "factor":
            require(report["physical_wall_invertibility_certified"] is True
                    and report["physical_wall_rank"] == d["wall_rows"]
                    and native["rank_certified_by_full_identity"] is True
                    and native["certified_rank"] == d["free"]
                    and native["input_sha256"] == d["input"]["S"]["sha256"]
                    and native["factor_sha256"] == d["input"]["S_factor"]["sha256"],
                    "full star invertibility or S factor binding failed")
    return {"spectator_complete_kernel": small_record(d["required_kernel_gate"]),
            "star": reports}


def source_record():
    result = {}
    for name, digest in FROZEN.items():
        require(small_record(WORK / name)["sha256"] == digest, f"frozen source changed: {name}")
    for source in SOURCE.values():
        h.local_source(source, result)
    for source in (Path(__file__), Path(h.__file__), Path(libraries.__file__)):
        result[str(source.resolve())] = small_record(source)
    for name, digest in (("nonic-mixed-cross-stream.cpp", CROSS_HASH), ("nonic-wall-star-stream.cpp", STAR_HASH)):
        item = small_record(WORK / name)
        require(item["sha256"] == digest, "saved G constructor source changed")
        result[item["path"]] = item
    return result


def toolchain():
    chain = h.toolchain()
    require(chain["compiler_invocation"] == "/usr/bin/clang++", "unexpected compiler launcher")
    chain["runtime_library"] = libraries.runtime_libraries()
    chain["native"] = {}
    for kind, source in SOURCE.items():
        flags = (chain["flags"] + ["-isysroot", chain["sdk_path"]] if kind in ("solve", "factor") else
                 ["-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
                  "-isysroot", chain["sdk_path"], "-framework", "Accelerate"])
        deps = h.command_output([chain["compiler_invocation"], *flags, "-M", "-MT", "star_inverse", source])
        require(deps.startswith("star_inverse:"), "unexpected source dependency output")
        closure = sorted({Path(name).resolve() for name in
                          shlex.split(deps.split(":", 1)[1].replace("\\\n", " "))})
        chain["native"][kind] = {"flags": flags,
                                 "resolved_source_and_header": [h.record(path) for path in closure]}
    return chain


def build(kind, sources, chain):
    material = {"kind": kind, "source": sources, "toolchain": chain}
    key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-star-inverse-{kind}-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete native cache")
        old = read(receipt)
        require(old["material"] == material and old["build_key_sha256"] == key
                and old["binary"] == h.record(binary), "native cache provenance mismatch")
    else:
        partial = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, partial)
        command = [chain["compiler_invocation"], str(SOURCE[kind]), "-o", str(partial),
                   *chain["native"][kind]["flags"]]
        subprocess.run(command, cwd=UNIT, env={**os.environ, **h.ENVIRONMENT},
                       check=True, timeout=180, capture_output=True, text=True)
        require(source_record() == sources, "source changed during build")
        h.inspect(chain)
        os.link(partial, binary)
        partial.unlink()
        publish(receipt, {"material": material, "build_key_sha256": key, "binary": h.record(binary),
                          "command": command, "dynamic_link": h.command_output(["otool", "-L", binary])})
    return {**h.record(binary), "build_key_sha256": key, "receipt": h.record(receipt)}


def resources(d):
    a, r, f, k, n = (d[key] for key in ("a_rows", "pivot", "free", "width", "wall_rows"))
    inputs = d["input"]
    for key in ("G", "B", "D"):
        require(inputs[key]["bytes"] % 10 == 0, "incomplete retained sparse record")
    arrays = {
        "project": {"K_mapping": 4*a*k, "K_canonical": 2*a*k, "U_mapping": 4*n*k,
                    "product_int64": 8*n*k, "G_sparse_capacity": 12*(inputs["G"]["bytes"]//10),
                    "index_allowance": 16 << 20},
        "solve": {"B_pivot_factor": 4*r*r, "X": 4*r*f, "S": 4*f*f, "S_factor": 4*f*f,
                  "two_wall_panels": 8*n*k, "two_pivot_panels": 8*r*k,
                  "four_free_panels": 16*f*k, "two_U_panels": 8*(r+f)*k,
                  "index_allowance": 64*(r+f)+64*f+32*k+(4 << 20)},
        "verify": {"U_mapping": 4*n*k, "Y_mapping": 4*n*k, "Y_canonical": 2*n*k,
                   "wall_accumulator": 8*n*k, "U_double": 8*n*k, "Y_double": 8*n*k,
                   "H2_double": 8*k*k, "H2_float": 4*k*k,
                   "B_sparse_capacity": 12*(inputs["B"]["bytes"]//10),
                   "D_sparse_capacity": 12*(inputs["D"]["bytes"]//10),
                   "index_allowance": 16 << 20},
        "rank": {"H2_mapping": 4*k*k, "factor": 4*k*k, "safe_move": 4*k*k,
                 "L_panel": 8*min(256,k)*k, "U_tile": 8*k*min(1024,k),
                 "product_tile": 8*min(256,k)*min(1024,k), "index_allowance": 16 << 20},
    }
    result = {}
    for stage, items in arrays.items():
        peak = sum(items.values()) + (2 << 30)
        require(max(items.values()) < ARRAY_CAP and peak < RSS_CAP, "resource plan reaches a hard cap")
        failure = 10*n*k if stage in ("project", "verify") else 10*k*k
        if stage == "verify":
            failure += 10*k*k + 4*k*k
        result[stage] = {"array_bytes": items, "workspace_reserve_bytes": 2 << 30,
                         "planned_peak_bytes": peak, "time_limit_seconds": TIME_CAP,
                         "minimum_free_disk_bytes": failure + 4*n*k + (1 << 30)}
    result["verify"]["full_wall_and_saved_H2_comparison_share_deadline"] = True
    result["rank"]["factor_and_full_identity_share_deadline"] = True
    return result


def prepare(case):
    p = paths(case)
    fresh(p["manifest"])
    require(not list(TMP.glob(p["stem"] + "*")), "exclusive output prefix already exists")
    d, arrays = binding(case)
    sources, chain = source_record(), toolchain()
    binary = {kind: build(kind, sources, chain) for kind in SOURCE}
    indices = {}
    for key, raw in arrays.items():
        fresh(p[key])
        with p[key].open("xb") as stream:
            stream.write(raw)
        indices[key] = {**small_record(p[key]), "format": "uint32-le", "length": len(raw)//4}
    manifest = {"status": "star_inverse_prepared_root_gates_required", "binding": d,
                "source": sources, "toolchain": chain, "binary": binary, "index": indices,
                "resource": resources(d), "environment": h.ENVIRONMENT,
                "large_data_read_or_hashed": False, "numerical_run_started": False,
                "positive_form_contract": "Astar*Y=U; H2=U^T*Y; compare against saved H2 without sign change",
                "historical_rank_accepted": False, "ledger_changed": False}
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "case": case, "manifest": str(p["manifest"]),
                      "resource": manifest["resource"]}, indent=2))


def prepared(case):
    p = paths(case)
    m = read(p["manifest"])
    d, arrays = binding(case)
    require(m["status"] == "star_inverse_prepared_root_gates_required"
            and m["binding"] == d and m["source"] == source_record()
            and m["resource"] == resources(d), "prepared source or retained metadata changed")
    h.inspect(m["toolchain"])
    for kind, binary in m["binary"].items():
        require(h.record(binary["path"]) == {key: binary[key] for key in ("path", "bytes", "sha256")},
                "prepared binary changed")
        receipt = linked(binary["receipt"])
        material = {"kind": kind, "source": m["source"], "toolchain": m["toolchain"]}
        key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
        require(receipt["material"] == material and receipt["build_key_sha256"] == binary["build_key_sha256"] == key
                and receipt["binary"] == {key: binary[key] for key in ("path", "bytes", "sha256")},
                "prepared binary is not bound to its receipt")
    for key, raw in arrays.items():
        require(resolve(m["index"][key]["path"]).read_bytes() == raw, "prepared mathematical order changed")
    return p, m, root_gate(d)


def previous(p, m, gates, stage):
    result = read(p[f"{stage}_report"])
    require(result["status"] == f"star_inverse_{stage}_verified"
            and same(result["preparation_manifest"], small_record(p["manifest"]))
            and result["root_gate"] == gates, f"unaccepted predecessor: {stage}")
    linked(result["native_result"])
    return result


def hashed(name, value):
    return [f"--{name}", value["path"], f"--{name}-sha256", value["sha256"]]


def launch(p, m, gates, stage, command, deadline):
    fresh(p[f"{stage}_launch"], p[f"{stage}_native"])
    publish(p[f"{stage}_launch"], {"status": "launch_requested", "stage": stage, "pid": os.getpid(),
                                 "preparation_manifest": small_record(p["manifest"]), "root_gate": gates,
                                 "command": list(map(str, command)), "remaining_seconds": deadline-time.monotonic(),
                                 "time_limit_seconds": 300, "resident_byte_cap": RSS_CAP})
    h.PREFIX = p["stem"]
    return h.bounded_run(command, stage, deadline)


def report(p, gates, stage, native, execution, deadline, **fields):
    require(time.monotonic() < deadline, "combined numerical stage exceeded 300 seconds")
    result = {"status": f"star_inverse_{stage}_verified", "stage": stage,
              "preparation_manifest": small_record(p["manifest"]), "root_gate": gates,
              "native_result": small_record(native), "execution": execution,
              "ledger_changed": False, **fields}
    publish(p[f"{stage}_report"], result)
    print(json.dumps({"status": result["status"], "report": small_record(p[f"{stage}_report"])}, indent=2))


def checked_integer(result, schema, stage, inputs, rows, cols):
    require(result["schema"] == schema and result["stage"] == stage
            and result["completed"] is True and result["status"] == "complete_pass" and result["passed"] is True
            and result["prime"] == PRIME and result["width"] == cols
            and result["factorization_used"] is False and result["rank_computed"] is False
            and result["fflas_ffpack_used"] is False, "exact integer gate did not pass")
    require(result["memory_plan"]["array_limit_bytes"] == ARRAY_CAP
            and result["memory_plan"]["resident_limit_bytes"] == RSS_CAP
            and max(result["memory_plan"]["array_bytes"].values()) < ARRAY_CAP
            and result["memory_plan"]["planned_peak_bytes"] < RSS_CAP
            and result["peak_rss_bytes"] < RSS_CAP, "integer gate resource cap failed")
    require(set(result["inputs"]) == set(inputs), "integer gate input set differs")
    for key, expected in inputs.items():
        actual = result["inputs"][key]
        require(same(actual, expected) and actual["bytes"] == expected["bytes"]
                and actual["rows"] == expected["rows"] and actual["cols"] == expected["cols"]
                and actual["hash_verified_before"] is True and actual["hash_verified_after"] is True
                and actual["encoding_validated"] is True, f"integer gate input changed: {key}")
    if schema == "nonic-star-inverse-integer-v1":
        require(result["sign_multiplier"] == 1 and result["residual_complete"] is True
                and result["residual_entries_checked"] == rows*cols
                and result["residual_nonzero_entries"] == 0
                and result["residual_zero_entries"] == rows*cols, "incomplete exact comparison")


def output(value, expected, rows, cols):
    require(resolve(value["path"]) == expected.resolve(), "unexpected output path")
    item = data(value, rows, cols)
    require(h.sha(expected) == item["sha256"], "output hash changed")
    return item


def run(case, stage):
    p, m, gates = prepared(case)
    d, i, j = m["binding"], m["binding"]["input"], m["index"]
    a, n, r, f, k = (d[key] for key in ("a_rows", "wall_rows", "pivot", "free", "width"))
    require(shutil.disk_usage(UNIT).free > m["resource"][stage]["minimum_free_disk_bytes"],
            "insufficient disk for a complete failure stream")
    fresh(p[f"{stage}_report"])
    deadline = time.monotonic() + TIME_CAP
    if stage == "project":
        fresh(p["project_residual"])
        command = [m["binary"]["product"]["path"], "--stage", "project", "--prime", PRIME,
                   "--a-rows", a, "--wall-rows", n, "--width", k,
                   "--g-input", i["G"]["path"], "--g-sha256", i["G"]["sha256"],
                   "--kernel-input", i["K"]["path"], "--kernel-sha256", i["K"]["sha256"],
                   "--u-input", i["U"]["path"], "--u-sha256", i["U"]["sha256"],
                   "--residual-output", p["project_residual"], "--output", p["project_native"]]
        execution = launch(p, m, gates, stage, command, deadline)
        result = read(p["project_native"])
        checked_integer(result, "nonic-star-inverse-integer-v1", "project",
                        {"g": i["G"], "kernel": i["K"], "saved_u": i["U"]}, n, k)
        require(result["projection_verified"] is True and result["projection_entries_checked"] == n*k,
                "saved U projection not fully checked")
        report(p, gates, stage, p["project_native"], execution, deadline, U=i["U"], checked_entries=n*k)
    elif stage == "solve":
        previous(p, m, gates, "project")
        fresh(p["Y"], p["z"], p["v"])
        command = [m["binary"]["solve"]["path"], "--pivot-size", r, "--free-size", f,
                   "--schur-rank", f, "--rhs-width", k, "--prime", PRIME,
                   *hashed("b-factor", i["B_factor"]), *hashed("b-row-order", j["b_row_order"]),
                   *hashed("b-column-order", j["b_column_order"]), *hashed("x", i["X"]),
                   *hashed("f", i["D"]), *hashed("schur", i["S"]),
                   *hashed("schur-pivot-rows", j["identity"]), *hashed("schur-pivot-columns", j["identity"]),
                   *hashed("schur-minor-factor", i["S_factor"]),
                   *hashed("schur-minor-row-order", j["s_row_order"]),
                   *hashed("schur-minor-column-order", j["s_column_order"]), *hashed("rhs", i["U"]),
                   "--solution-output", p["Y"], "--z-output", p["z"],
                   "--projected-rhs-output", p["v"], "--output", p["solve_native"]]
        execution = launch(p, m, gates, stage, command, deadline)
        result = read(p["solve_native"])
        require(result["status"] == "retained_compatible_solve_candidate_saved"
                and result["factorization_call_count"] == 0 and result["rank_certified"] is False
                and result["full_wall_residual_pending"] is True and result["rhs_width"] == k
                and result["wall_size"] == n and result["schur_rank"] == f
                and result["all_expected_input_sha256_verified"] is True
                and result["single_array_byte_cap"] == ARRAY_CAP
                and result["peak_resident_bytes"] < RSS_CAP and result["planned_peak_bytes"] < RSS_CAP,
                "retained solve candidate has wrong input or resources")
        for key, expected in (("rhs", i["U"]), ("b_factor", i["B_factor"]), ("x", i["X"]),
                              ("f", i["D"]), ("schur", i["S"]), ("schur_minor_factor", i["S_factor"]),
                              ("b_row_order", j["b_row_order"]), ("b_column_order", j["b_column_order"]),
                              ("schur_pivot_rows", j["identity"]), ("schur_pivot_columns", j["identity"]),
                              ("schur_minor_row_order", j["s_row_order"]),
                              ("schur_minor_column_order", j["s_column_order"])):
            require(same(result[key], expected), "retained solve input binding failed")
        report(p, gates, stage, p["solve_native"], execution, deadline,
               Y=output(result["solution"], p["Y"], n, k),
               z=output(result["z"], p["z"], f, k), projected_rhs=output(result["projected_rhs"], p["v"], f, k),
               candidate_only=True)
    elif stage == "verify":
        previous(p, m, gates, "project")
        solved = previous(p, m, gates, "solve")
        fresh(p["verify_residual"], p["computed_h2"], p["compare_residual"])
        command = [m["binary"]["verify"]["path"], "--stage", "verify", "--prime", PRIME,
                   "--a-rows", a, "--wall-pivot", r, "--wall-free", f, "--width", k,
                   "--b-input", i["B"]["path"], "--b-sha256", i["B"]["sha256"],
                   "--d-input", i["D"]["path"], "--d-sha256", i["D"]["sha256"],
                   "--u-input", i["U"]["path"], "--u-sha256", i["U"]["sha256"],
                   "--v-input", solved["Y"]["path"], "--v-sha256", solved["Y"]["sha256"],
                   "--residual-output", p["verify_residual"], "--h2-output", p["computed_h2"],
                   "--output", p["verify_native"]]
        execution = {"physical": launch(p, m, gates, "verify", command, deadline)}
        result = read(p["verify_native"])
        checked_integer(result, "nonic-mixed-compatible-integer-v1", "verify",
                        {"b": i["B"], "d": i["D"], "u": i["U"], "v": solved["Y"]}, n, k)
        require(result["full_physical_solve_passed"] is True and result["residual_complete"] is True
                and result["residual_entries_checked"] == n*k and result["residual_nonzero_entries"] == 0
                and result["h2_entries_computed"] == k*k and result["h2_alternating"] is True
                and result["h2_claim_valid"] is True, "physical solve or positive form failed")
        form = output(result["h2"], p["computed_h2"], k, k)
        command = [m["binary"]["product"]["path"], "--stage", "compare-form", "--prime", PRIME, "--width", k,
                   "--computed-input", form["path"], "--computed-sha256", form["sha256"],
                   "--saved-input", i["H2"]["path"], "--saved-sha256", i["H2"]["sha256"],
                   "--residual-output", p["compare_residual"], "--output", p["compare_native"]]
        execution["saved_form"] = launch(p, m, gates, "compare", command, deadline)
        comparison = read(p["compare_native"])
        checked_integer(comparison, "nonic-star-inverse-integer-v1", "compare-form",
                        {"computed_h2": form, "saved_h2": i["H2"]}, k, k)
        require(comparison["form_equal"] is True and comparison["form_entries_checked"] == k*k,
                "saved H2 does not equal the positive physical inverse form")
        report(p, gates, stage, p["verify_native"], execution, deadline,
               saved_form_comparison=small_record(p["compare_native"]), H2=i["H2"], computed_H2=form,
               physical_entries_checked=n*k, saved_form_entries_checked=k*k, rank_pending=True)
    else:
        previous(p, m, gates, "verify")
        fresh(p["factor_native"], p["rank_native"], p["rank_residual"])
        require(not list(TMP.glob(p["factor_prefix"].name + "*")), "candidate factor output exists")
        common = ["--rows", k, "--cols", k, "--input-rows", k, "--input-cols", k,
                  "--prime", PRIME, "--input", i["H2"]["path"], "--input-sha256", i["H2"]["sha256"]]
        execution = {"factor": launch(p, m, gates, "factor",
                     [m["binary"]["factor"]["path"], *common, "--artifact-prefix", p["factor_prefix"],
                      "--output", p["factor_native"]], deadline)}
        candidate = read(p["factor_native"])
        q = candidate["rank"]
        require(candidate["status"] == "candidate_factor_saved" and candidate["input_sha256"] == i["H2"]["sha256"]
                and candidate["rows"] == candidate["cols"] == candidate["input_rows"] == candidate["input_cols"] == k
                and type(q) is int and 0 <= q <= k, "wrong full H2 candidate")
        identity_hash = hashlib.sha256(index_bytes(list(range(k)), k)).hexdigest()
        for key in ("selected_rows", "selected_columns"):
            selector = candidate[key]
            require(selector["path"] is None and selector["implicit_identity"] is True
                    and selector["sha256"] == identity_hash and selector["length"] == selector["source_dimension"] == k,
                    "terminal candidate is not the full saved H2")
        # Inspect only descriptors with real paths; full-source selectors are null by design.
        h.inspect([candidate[key] for key in ("factor", "row_order", "column_order")])
        command = [m["binary"]["residual"]["path"], *common, "--rank", q,
                   "--factor-input", candidate["factor"]["path"], "--factor-format", "float32-le-row-major",
                   "--factor-sha256", candidate["factor"]["sha256"],
                   *hashed("row-order", candidate["row_order"]), *hashed("column-order", candidate["column_order"]),
                   "--row-panel", 256, "--column-tile", 1024,
                   "--residual-output", p["rank_residual"], "--output", p["rank_native"]]
        execution["full_identity"] = launch(p, m, gates, "rank", command, deadline)
        result = read(p["rank_native"])
        require(result["status"] == "exact_factor_identity_verified"
                and result["rank_certified_by_full_identity"] is True and result["factorization_verified"] is True
                and result["certified_rank"] == q and result["checked_entries"] == k*k
                and result["all_entries_checked"] is True and result["nonzero_residual_count"] == 0
                and result["nonzero_u_diagonal_count"] == q and result["permutation_bijective"] is True
                and result["normalized_residue_valid"] is True and result["source_selectors_present"] is False
                and result["all_expected_input_sha256_verified"] is True
                and result["input_sha256"] == i["H2"]["sha256"]
                and result["factor_sha256"] == candidate["factor"]["sha256"]
                and result["row_order_sha256"] == candidate["row_order"]["sha256"]
                and result["column_order_sha256"] == candidate["column_order"]["sha256"]
                and result["single_array_byte_cap"] == ARRAY_CAP
                and result["peak_resident_bytes"] < RSS_CAP,
                "complete H2 factor identity failed")
        require(q % 2 == 0 and q <= k, "certified H2 rank violates alternation")
        report(p, gates, stage, p["rank_native"], execution, deadline,
               candidate_certificate=small_record(p["factor_native"]), second_order_rank=q,
               cohomology_upper_bound=k-q, raw_nullity_upper_bound=k-q,
               weighted_cohomology_upper_bound=d["weight"]*(k-q), target_rank=k,
               target_attained=q == k, orbit=d["orbit"], weight=d["weight"])
    require(time.monotonic() < deadline, "combined numerical stage exceeded 300 seconds")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CASE), required=True)
    parser.add_argument("--stage", choices=("prepare", "project", "solve", "verify", "rank"), required=True)
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare(args.case)
    else:
        lock = TMP / "nonic-star-inverse-restoration.lock"
        fresh(lock)
        with lock.open("x") as stream:
            stream.write(json.dumps({"pid": os.getpid(), "case": args.case, "stage": args.stage}) + "\n")
        try:
            run(args.case, args.stage)
        finally:
            lock.unlink()
