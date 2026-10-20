"""Prepare or check the retained physical K24 without changing old artifacts.

The native checker accepts a general physical star, but this adapter binds the
specific saved K24 in original W-then-U order. It checks A K = 0 and the recorded
coordinate identity. It does not search for rank or by itself certify that K spans
the complete kernel; completeness also requires a separate wall-rank lower bound.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import struct
import subprocess
import sys
import tempfile


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
SOURCE = WORK / "nonic-star-kernel-residual-engine.cpp"
SOURCE_SHA = "ae44a7539f841369bcf3d2ce32a4e694cade3d22c7d80bfc6acc128dd1fa08d9"
HELPER = WORK / "nonic-retained-star-factor-check.py"
HELPER_SHA = "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f"
KERNEL_METADATA = WORK / "nonic-mixed-second-order-24-kernel.json"
KERNEL_METADATA_SHA = "b5883f25c48afd05615fe0b7441d961a9ddc1e225af3a8dd49b03f7bbd7b7dc0"
STAR_MANIFEST = WORK / "nonic-star-provenance-24-manifest.json"
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}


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


def read_json(value):
    path = unit_path(value)
    require(path.suffix == ".json" and path.stat().st_size < (64 << 20),
            f"expected bounded JSON metadata: {path}")
    return json.loads(path.read_text())


def paths():
    prefix = "nonic-retained-star-kernel-24"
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
    require(sha(KERNEL_METADATA) == KERNEL_METADATA_SHA, "frozen K24 metadata changed")
    kernel, star = read_json(KERNEL_METADATA), read_json(STAR_MANIFEST)
    require(star["status"] == "star_provenance_prepared_not_certified"
            and (star["rows"], star["cols"], star["prime"], star["symmetry"])
            == (14712, 25653, 251, "alternating"), "unexpected physical-star manifest")
    m, n, k = 14712, 25653, 879
    wall = m + n
    source = kernel["kernel"]
    require(source["format"] == "float32-le-row-major"
            and source["rows"] == wall and source["cols"] == k
            and source["byte_count"] == 4 * wall * k
            and source["row_order"] == "original W row-mask order followed by original U column-mask order"
            and kernel["prime"] == 251 and kernel["pivot_size"] == m
            and kernel["free_size"] == n - m and kernel["kernel_dimension"] == k,
            "saved K is not the expected physical W-then-U matrix")
    require(kernel["base_schur_certificate"] == star["source_metadata"]["schur_certificate"]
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
    require(len(rows) == k and all(type(v) is int and 0 <= v < wall for v in rows)
            and len(set(rows)) == k, "recorded physical identity rows are not injective")
    raw = struct.pack(f"<{k}I", *rows)
    rank = read_json(sources["rank_certificate"]["path"])
    basis = rank["metadata"]
    return {
        "case": "24", "prime": 251, "rows": m, "cols": n,
        "wall_rows": wall, "kernel_cols": k, "symmetry": "alternating",
        "physical_wall": "[[0,B],[-B^T,D]] in original W order followed by original U order",
        "source_metadata": sources, **data,
        "basis_sha256": {"W": basis["row_basis_sha256"], "U": basis["column_basis_sha256"]},
        "identity_row": {
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "source": "kernel_certificate.kernel_coordinate_rows",
            "meaning": "entry j is the physical K row that must equal coordinate row e_j",
            "order_preserved": True, "row_count": k,
        },
        "separate_completeness_premise": {
            "required_wall_rank_lower_bound": wall - k,
            "decomposition": "2*14712+10062=39486",
            "not_certified_by_this_adapter": True,
        },
    }, raw


def toolchain():
    compiler = Path(output(["xcrun", "--find", "clang++"])).resolve()
    sdk = Path(output(["xcrun", "--show-sdk-path"])).resolve()
    flags = ["--driver-mode=g++", "-std=c++17", "-O3", "-DNDEBUG",
             "-Wno-deprecated-declarations", "-isysroot", str(sdk)]
    dependency = output([compiler, *flags, "-M", "-MT", "bound_target", SOURCE])
    require(dependency.startswith("bound_target:"), "unexpected compiler dependency output")
    names = shlex.split(dependency.split(":", 1)[1].replace("\\\n", " "))
    headers = sorted({Path(name).resolve() for name in names if Path(name).resolve() != SOURCE.resolve()})
    require(headers and all(p.is_file() for p in headers), "unresolved compiler header dependency")
    stubs = {(sdk / "usr/lib" / name) for name in ("libSystem.tbd", "libc++.tbd")}
    stubs.update((sdk / "usr/lib/system").glob("*[Cc]rypto*.tbd"))
    require(all(p.is_file() for p in stubs), "missing direct link-library stub")
    return {
        "compiler": record(compiler), "compiler_version": output([compiler, "--version"]),
        "flags": flags, "sdk": str(sdk), "system_version": output(["sw_vers"]),
        "resolved_header": [record(p) for p in headers],
        "link_library_stub": [record(p) for p in sorted(stubs)],
        "runtime_library": [item for item in helper.runtime_libraries()
                            if "Accelerate.framework/" not in item["path"]
                            and "vecLib.framework/" not in item["path"]],
        "fflas_or_ffpack_linked": False, "blas_linked": False,
    }


def material(chain):
    require(sha(SOURCE) == SOURCE_SHA and sha(HELPER) == HELPER_SHA, "frozen source changed")
    return {"source": record(SOURCE), "adapter": record(__file__),
            "helper": record(HELPER), "toolchain": chain}


def build(chain):
    bound = material(chain)
    key = hashlib.sha256(json.dumps(bound, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-star-kernel-check-{key[:24]}"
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
        publish(receipt, {"build_key_sha256": key, "material": bound,
                          "binary": record(binary), "command": command,
                          "dynamic_link": output(["otool", "-L", binary])})
    return {**record(binary), "build_key_sha256": key, "receipt": record(receipt)}


def resource_plan(d):
    w, k = d["wall_rows"], d["kernel_cols"]
    arrays = {
        "kernel_mapping": 4 * w * k, "canonical_kernel_uint16": 2 * w * k,
        "full_residual_int64": 8 * w * k,
        "B_sparse_entry_capacity": 12 * (d["B"]["bytes"] // 10),
        "D_sparse_entry_capacity": 12 * (d["D"]["bytes"] // 10),
        "physical_row_degree": 8 * w,
    }
    require(max(arrays.values()) < ARRAY_CAP, "planned array reaches 3 GiB")
    allowance = 64 * (w + k) + (8 << 20)
    base = sum(arrays.values()) + allowance
    require(base + (1 << 30) < RSS_CAP, "planned memory including reserve reaches 8 GiB")
    return {
        "array_bytes": arrays, "index_allowance_bytes": allowance, "base_bytes": base,
        "workspace_reserve_bytes": 1 << 30, "planned_peak_bytes": base + (1 << 30),
        "checked_entries": w * k, "coordinate_identity_entries": k * k,
        "native_int64_bound": "maximum duplicate-combined physical row degree times 250^2",
        "no_blas": True,
    }


def prepare():
    p = paths()
    fresh(*p.values())
    d, _ = expected()
    chain = toolchain()
    binary = build(chain)
    manifest = {
        "status": "physical_star_kernel_prepared_not_certified", **d,
        "build_material": material(chain), "binary": binary, "resource": resource_plan(d),
        "environment": ENV, "time_limit_seconds": TIME_CAP,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "output": {key: str(value) for key, value in p.items()},
        "scope": "Complete physical AK residual and prescribed coordinate identity only; exact nullity needs a separate wall-rank lower bound.",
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
    require(manifest["build_material"] == material(toolchain()), "prepared source or toolchain changed")
    binary = manifest["binary"]
    require({k: binary[k] for k in ("path", "bytes", "sha256")} == record(binary["path"])
            and binary["receipt"] == record(binary["receipt"]["path"]), "cached binary changed")
    receipt = helper.read(binary["receipt"]["path"])
    require(receipt["material"] == manifest["build_material"]
            and receipt["build_key_sha256"] == binary["build_key_sha256"], "build provenance changed")
    require(manifest["resource"] == resource_plan(d), "resource plan changed")
    lock = TMP / "nonic-retained-star-kernel-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": "24"}) + "\n")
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
        execution = helper.bounded_run(command, p)
        result = read_json(p["result"])
        require(result["prime"] == 251 and result["rows"] == d["rows"] and result["cols"] == d["cols"]
                and result["kernel_cols"] == d["kernel_cols"]
                and result["checked_entries"] == d["wall_rows"] * d["kernel_cols"]
                and result["all_entries_checked"] is True
                and result["all_input_hashes_verified"] is True
                and result["input_sha256"] == d["B"]["sha256"]
                and result["d_sha256"] == d["D"]["sha256"]
                and result["kernel_sha256"] == d["K"]["sha256"]
                and result["identity_rows_sha256"] == d["identity_row"]["sha256"]
                and unit_path(result["input_path"]) == unit_path(d["B"]["path"])
                and unit_path(result["d_input_path"]) == unit_path(d["D"]["path"])
                and unit_path(result["kernel_input"]) == unit_path(d["K"]["path"])
                and unit_path(result["identity_rows_path"]) == p["identity_rows"]
                and result["symmetry"] == d["symmetry"]
                and result["peak_resident_bytes"] < RSS_CAP
                and result["single_array_byte_cap"] == ARRAY_CAP
                and result["resident_byte_cap"] == RSS_CAP
                and result["planned_base_array_bytes"] == manifest["resource"]["base_bytes"]
                and result["planned_peak_with_workspace_reserve_bytes"] == manifest["resource"]["planned_peak_bytes"],
                "native result does not match the prepared complete comparison")
        verified = (result["annihilation_verified"] is True
                    and result["identity_submatrix_verified"] is True
                    and result["kernel_columns_independent"] is True
                    and result["nonzero_residual_count"] == 0
                    and result["d_closure_verified"] is True)
        publish(p["report"], {
            "status": "physical_star_kernel_verified" if verified else "physical_star_kernel_failed",
            "case": "24", "preparation_manifest": record(p["manifest"]),
            "native_result": record(p["result"]), "execution": execution,
            "command": list(map(str, command)),
            "independent_kernel_columns_certified": d["kernel_cols"] if verified else None,
            "nonzero_residual_count": result["nonzero_residual_count"],
            "checked_entries": result["checked_entries"],
            "complete_kernel_certified": False,
            "separate_completeness_premise": d["separate_completeness_premise"],
            "rank_recomputed": False, "ledger_changed": False, "scope": manifest["scope"],
        })
        print(json.dumps({"status": "verified" if verified else "failed", "case": "24",
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p["report"])}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("24",), required=True)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    argument = parser.parse_args()
    {"prepare": prepare, "run": run}[argument.stage]()
