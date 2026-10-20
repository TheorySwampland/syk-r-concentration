"""Prepare or check one retained B27/B24 factor without changing old artifacts.

Preparation builds a provenance-bound cache and reads only source, toolchain and
JSON metadata; large B/factor content is hashed by the frozen checker during run.
Only run writes the fresh mathematical-order u32 files and starts the numerical
checker. No rank search, factor repair, X/S/kernel restoration or ledger update.
"""

import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import shlex
import signal
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
SOURCE = WORK / "nonic-pluq-safe-full-residual-engine.cpp"
SOURCE_SHA = "827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321"
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PANEL, TILE = 256, 1024
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
CASE = {
    "27": {
        "rows": 15580, "cols": 26975,
        "metadata_sha256": "575328a1dbdbb95278ac727c3a4d284942e7201259d4ba008e5f1e9404a5fe10",
        "input_sha256": "10534264cbb9a09f7f7b7e5330c3c02dcc96e8d95535dc1c43d0f493cbb750f0",
        "factor_sha256": "8e8c4f7238e17b3bed9e1a90cbbe73a3a6672669e597d326416322ab3f787d82",
    },
    "24": {
        "rows": 14712, "cols": 25653,
        "metadata_sha256": "eb9f07366591745678b1f47df05d21fe16346fc6bc646f99fb9d357f8020f299",
        "input_sha256": "47b239d050a663bc474b34a0fc7048697c9264a1cf63749508c122e40b86309f",
        "factor_sha256": "7e4d66a2f963c85c0befb5293cef52e0373457cfbd8b0bc6671b4a16eb07e0ee",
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


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": sha(path)}


def read(path):
    return json.loads(Path(path).read_text())


def output(command):
    return subprocess.check_output(list(map(str, command)), text=True, timeout=60).strip()


def fresh(*paths):
    for path in paths:
        require(not path.exists() and not path.is_symlink(), f"refusing overwrite: {path}")
        require(not list(path.parent.glob(path.name + ".partial.*")), f"partial output exists: {path}")


def publish_bytes(path, data):
    fresh(path)
    temporary = path.with_name(path.name + f".partial.{os.getpid()}")
    with temporary.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.link(temporary, path)
    temporary.unlink()


def publish(path, value):
    publish_bytes(path, (json.dumps(value, indent=2) + "\n").encode())


def paths(case):
    prefix = f"nonic-retained-star-{case}"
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


def expected(case):
    fixed = CASE[case]
    metadata_path = WORK / f"nonic-mixed-chi{case}-rank.json"
    require(sha(metadata_path) == fixed["metadata_sha256"], "frozen legacy metadata changed")
    d = read(metadata_path)
    m, n = fixed["rows"], fixed["cols"]
    factor = d["factorization"]
    require(d["rows"] == m and d["cols"] == n and d["rank"] == m and d["prime"] == 251,
            "legacy dimensions, prime or candidate rank changed")
    require(d["input_sha256"] == fixed["input_sha256"]
            and factor["sha256"] == fixed["factor_sha256"]
            and factor["format"] == "float32-le-row-major"
            and factor["rows"] == m and factor["cols"] == n
            and factor["byte_count"] == 4 * m * n,
            "legacy artifact descriptors changed")
    original = (TMP / f"nonic-mixed-chi{case}-cross-block.bin").resolve()
    packed = (TMP / f"nonic-mixed-chi{case}-factor.f32").resolve()
    require(Path(d["input_path"]).resolve() == original
            and Path(factor["path"]).resolve() == packed, "unexpected original or factor path")
    require(original.stat().st_size == 10 * d["input_record_count"]
            and packed.stat().st_size == 4 * m * n, "retained input size changed")
    orders = {}
    for key, size in (("row_order", m), ("column_order", n)):
        values = factor[key]
        require(len(values) == size and all(type(v) is int for v in values)
                and sorted(values) == list(range(size)), f"incomplete mathematical {key}")
        orders[key] = struct.pack(f"<{size}I", *values)
    return {
        "case": case, "prime": 251, "rows": m, "cols": n, "candidate_rank": m,
        "legacy_metadata": record(metadata_path),
        "original_B": {"path": str(original), "bytes": original.stat().st_size,
                       "sha256": fixed["input_sha256"], "hash_checked_by_prepare": False},
        "retained_factor": {"path": str(packed), "bytes": packed.stat().st_size,
                            "sha256": fixed["factor_sha256"],
                            "format": "float32-le-row-major", "hash_checked_by_prepare": False},
        "order": {key: {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                        "meaning": "factor index maps to original index; full mathematical gather order"}
                  for key, raw in orders.items()},
    }, orders


def runtime_libraries():
    """Bind shared-cache libraries by Mach-O UUID instead of hashing the cache."""
    handles = [ctypes.CDLL(name) for name in (
        "/System/Library/Frameworks/Accelerate.framework/Accelerate",
        "/usr/lib/libSystem.B.dylib", "/usr/lib/libc++.1.dylib",
    )]
    dyld = ctypes.CDLL(None)
    dyld._dyld_image_count.restype = ctypes.c_uint32
    dyld._dyld_get_image_name.argtypes = [ctypes.c_uint32]
    dyld._dyld_get_image_name.restype = ctypes.c_char_p
    dyld._dyld_get_image_header.argtypes = [ctypes.c_uint32]
    dyld._dyld_get_image_header.restype = ctypes.c_void_p
    result = []
    for i in range(dyld._dyld_image_count()):
        name = dyld._dyld_get_image_name(i).decode()
        if not ("Accelerate.framework/" in name or "vecLib.framework/" in name
                or name in ("/usr/lib/libSystem.B.dylib", "/usr/lib/libc++.1.dylib")
                or (name.startswith("/usr/lib/system/") and
                    any(part in name.lower() for part in ("crypto", "system_c.", "system_kernel.", "system_malloc.")))):
            continue
        address = dyld._dyld_get_image_header(i)
        header = struct.unpack("<8I", ctypes.string_at(address, 32))
        require(header[0] == 0xFEEDFACF and header[5] < (4 << 20), "unexpected Mach-O image header")
        commands = ctypes.string_at(address + 32, header[5])
        cursor, uuid = 0, None
        for _ in range(header[4]):
            command, size = struct.unpack_from("<II", commands, cursor)
            require(size >= 8 and cursor + size <= len(commands), "invalid Mach-O load command")
            if command == 0x1B:
                uuid = commands[cursor + 8:cursor + 24].hex()
            cursor += size
        require(uuid is not None, f"loaded library lacks UUID: {name}")
        result.append({"path": name, "mach_o_uuid": uuid})
    require(any("Accelerate.framework/" in r["path"] for r in result), "Accelerate image not identified")
    require(handles, "library loading failed")
    return sorted(result, key=lambda r: r["path"])


def toolchain():
    compiler = Path(output(["xcrun", "--find", "clang++"])).resolve()
    sdk = Path(output(["xcrun", "--show-sdk-path"])).resolve()
    flags = ["--driver-mode=g++", "-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
             "-isysroot", str(sdk), "-framework", "Accelerate"]
    # Hash the compiler-resolved header closure, including every direct header.
    dependency = output([compiler, *flags, "-M", "-MT", "bound_target", SOURCE])
    require(dependency.startswith("bound_target:"), "unexpected dependency output")
    names = shlex.split(dependency.split(":", 1)[1].replace("\\\n", " "))
    headers = sorted({Path(name).resolve() for name in names if Path(name).resolve() != SOURCE.resolve()})
    require(headers and all(p.is_file() for p in headers), "unresolved compiler header dependency")
    framework = sdk / "System/Library/Frameworks/Accelerate.framework"
    stubs = set(framework.rglob("*.tbd"))
    stubs.update((sdk / "usr/lib" / name) for name in ("libSystem.tbd", "libc++.tbd"))
    stubs.update((sdk / "usr/lib/system").glob("*[Cc]rypto*.tbd"))
    require(stubs and all(p.is_file() for p in stubs), "missing direct link-library stub")
    return {
        "compiler": record(compiler), "compiler_version": output([compiler, "--version"]),
        "flags": flags, "sdk": str(sdk), "system_version": output(["sw_vers"]),
        "resolved_header": [record(p) for p in headers],
        "link_library_stub": [record(p) for p in sorted(stubs)],
        "runtime_library": runtime_libraries(),
        "fflas_or_ffpack_linked": False,
    }


def build(chain):
    require(sha(SOURCE) == SOURCE_SHA, "frozen checker source changed")
    material = {"source": record(SOURCE), "adapter": record(__file__), "toolchain": chain}
    key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-retained-star-check-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    command = [chain["compiler"]["path"], str(SOURCE), "-o", str(binary), *chain["flags"]]
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete build cache")
        prior = read(receipt)
        require(prior["build_key_sha256"] == key and prior["material"] == material
                and prior["binary"] == record(binary), "stale or changed cached binary")
    else:
        temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, temporary)
        compile_command = [chain["compiler"]["path"], str(SOURCE), "-o", str(temporary), *chain["flags"]]
        subprocess.run(compile_command, cwd=UNIT, env={**os.environ, **ENV},
                       check=True, timeout=180, capture_output=True, text=True)
        require(material["source"] == record(SOURCE)
                and material["adapter"] == record(__file__), "source changed during build")
        os.link(temporary, binary)
        temporary.unlink()
        publish(receipt, {"build_key_sha256": key, "material": material,
                          "binary": record(binary), "command": command,
                          "dynamic_link": output(["otool", "-L", binary])})
    return {**record(binary), "build_key_sha256": key, "receipt": record(receipt)}


def resource_plan(d):
    m, n, r = d["rows"], d["cols"], d["candidate_rank"]
    arrays = {"factor_mapping": 4 * m * n, "L_panel": 8 * PANEL * r,
              "U_tile": 8 * r * TILE, "product_tile": 8 * PANEL * TILE,
              "csr_column": 4 * (d["original_B"]["bytes"] // 10),
              "csr_value": 2 * (d["original_B"]["bytes"] // 10)}
    require(max(arrays.values()) < ARRAY_CAP, "planned array reaches 3 GiB")
    base = sum(arrays.values()) + 64 * (m + n) + (8 << 20)
    require(base + (1 << 30) < RSS_CAP, "planned memory including reserve reaches 8 GiB")
    return {"array_bytes": arrays, "index_allowance_bytes": 64 * (m + n) + (8 << 20),
            "base_bytes": base, "workspace_reserve_bytes": 1 << 30,
            "planned_peak_bytes": base + (1 << 30), "checked_entries": m * n,
            "integer_dot_bound": r * 250 * 250, "integer_exact_limit": 1 << 53}


def prepare(case):
    p = paths(case)
    fresh(*p.values())
    d, _ = expected(case)
    chain = toolchain()
    binary = build(chain)
    manifest = {
        "status": "retained_factor_residual_prepared_not_certified", **d,
        "source": record(SOURCE), "adapter": record(__file__), "toolchain": chain,
        "binary": binary, "resource": resource_plan(d), "environment": ENV,
        "row_panel": PANEL, "column_tile": TILE, "time_limit_seconds": TIME_CAP,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "output": {key: str(value) for key, value in p.items()},
        "scope": f"Only retained original B{case} factor identity; no X/S/kernel, wall or orbit restoration.",
        "order_files_written": False, "large_input_hashes_checked": False,
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(p["manifest"]),
                      "resource": manifest["resource"], "native_run_started": False}, indent=2))


def bounded_run(command, p):
    fresh(p["stdout"], p["stderr"])
    peak = 0
    started = time.monotonic()
    with p["stdout"].open("x") as out, p["stderr"].open("x") as err:
        child = subprocess.Popen(list(map(str, command)), cwd=UNIT,
                                 env={**os.environ, **ENV}, stdout=out, stderr=err,
                                 start_new_session=True)
        try:
            while child.poll() is None:
                require(time.monotonic() - started < TIME_CAP, "native 300-second limit exceeded")
                sample = subprocess.run(["ps", "-o", "rss=", "-p", str(child.pid)],
                                        capture_output=True, text=True, timeout=5).stdout.strip()
                if sample:
                    peak = max(peak, int(sample) * 1024)
                    require(peak < RSS_CAP, "measured native RSS reaches 8 GiB")
                time.sleep(0.1)
            require(child.returncode == 0, f"native checker exit {child.returncode}; see {p['stderr']}")
        except BaseException:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGKILL)
            child.wait()
            raise
    return {"wall_seconds": time.monotonic() - started, "sampled_peak_resident_bytes": peak,
            "stdout": record(p["stdout"]), "stderr": record(p["stderr"])}


def run(case):
    p = paths(case)
    fresh(*(value for key, value in p.items() if key != "manifest"))
    manifest = read(p["manifest"])
    d, orders = expected(case)
    require(manifest["status"] == "retained_factor_residual_prepared_not_certified",
            "unexpected preparation manifest")
    require(all(manifest[k] == v for k, v in d.items()), "prepared retained input changed")
    require(manifest["source"] == record(SOURCE) and sha(SOURCE) == SOURCE_SHA
            and manifest["adapter"] == record(__file__), "prepared source changed")
    require(manifest["toolchain"] == toolchain(), "compiler/header/library provenance changed")
    binary = manifest["binary"]
    require({k: binary[k] for k in ("path", "bytes", "sha256")} == record(binary["path"])
            and binary["receipt"] == record(binary["receipt"]["path"]), "cached binary changed")
    receipt = read(binary["receipt"]["path"])
    require(receipt["material"] == {"source": manifest["source"], "adapter": manifest["adapter"],
                                    "toolchain": manifest["toolchain"]}
            and receipt["build_key_sha256"] == binary["build_key_sha256"],
            "binary build provenance does not match the preparation manifest")
    require(manifest["resource"] == resource_plan(d), "resource plan changed")
    lock = TMP / "nonic-retained-star-factor-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": case}) + "\n")
    try:
        for key, raw in orders.items():
            publish_bytes(p[key], raw)
        command = [
            binary["path"], "--rows", d["rows"], "--cols", d["cols"],
            "--rank", d["candidate_rank"], "--prime", 251,
            "--factor-input", d["retained_factor"]["path"],
            "--factor-format", "float32-le-row-major",
            "--factor-sha256", d["retained_factor"]["sha256"],
            "--input", d["original_B"]["path"], "--input-sha256", d["original_B"]["sha256"],
            "--row-order", p["row_order"], "--row-order-sha256", d["order"]["row_order"]["sha256"],
            "--column-order", p["column_order"], "--column-order-sha256", d["order"]["column_order"]["sha256"],
            "--row-panel", PANEL, "--column-tile", TILE,
            "--residual-output", p["residual"], "--output", p["result"],
        ]
        execution = bounded_run(command, p)
        result = read(p["result"])
        require(result["rows"] == d["rows"] and result["cols"] == d["cols"]
                and result["claimed_rank"] == d["candidate_rank"]
                and result["checked_entries"] == d["rows"] * d["cols"]
                and result["all_entries_checked"] is True
                and result["all_four_expected_sha256_verified"] is True
                and result["factor_sha256"] == d["retained_factor"]["sha256"]
                and result["input_sha256"] == d["original_B"]["sha256"]
                and result["peak_resident_bytes"] < RSS_CAP
                and result["single_array_byte_cap"] == ARRAY_CAP,
                "native result does not match the prepared full comparison")
        exact = (result["factorization_verified"] is True
                 and result["rank_certified_by_full_identity"] is True
                 and result["certified_rank"] == d["candidate_rank"]
                 and result["nonzero_residual_count"] == 0)
        publish(p["report"], {
            "status": "retained_B_factor_identity_verified" if exact else "retained_B_factor_identity_failed",
            "case": case, "rank": d["candidate_rank"] if exact else None,
            "candidate_rank": d["candidate_rank"], "preparation_manifest": record(p["manifest"]),
            "native_result": record(p["result"]), "execution": execution,
            "command": list(map(str, command)),
            "nonzero_residual_count": result["nonzero_residual_count"],
            "checked_entries": result["checked_entries"], "rank_recomputed": False,
            "scope": manifest["scope"], "ledger_changed": False,
        })
        print(json.dumps({"status": "verified" if exact else "failed", "case": case,
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p["report"])}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("27", "24"), required=True)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    args = parser.parse_args()
    {"prepare": prepare, "run": run}[args.stage](args.case)
