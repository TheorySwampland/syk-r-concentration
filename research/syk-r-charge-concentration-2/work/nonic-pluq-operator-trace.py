"""Replay only the fixed failing PLUQ child with exact operator diagnostics."""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import subprocess
import tempfile


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("bounded", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-pluq-operator-trace"
MANIFEST = WORK / f"{PREFIX}-manifest.json"
OUTPUT = WORK / f"{PREFIX}.json"
ARTIFACT_PREFIX = p.TMP / PREFIX
TRACE = WORK / "nonic-pluq-trace-v2.json"
SOURCE = {
    "source": WORK / "nonic-pluq-operator-engine.cpp",
    "overlay": WORK / "nonic-pluq-operator-overlay" / "ffpack_pluq.inl",
    "arithmetic": WORK / "nonic-pluq-operator-arithmetic.hpp",
    "permutation": WORK / "nonic-pluq-operator-permutation.hpp",
    "native_wrapper": WORK / "nonic-pluq-operator-wrapper.hpp",
    "backend": WORK / "nonic-wall-rank-engine.cpp",
    "wrapper": Path(__file__),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def fresh(*paths):
    for path in paths:
        require(not Path(path).exists(), f"refusing to overwrite: {path}")


def verify(record):
    path = p.resolve(record["path"])
    require(p.sha(path) == record["sha256"], f"hash changed: {path}")
    count = record.get("bytes", record.get("byte_count"))
    require(count is None or path.stat().st_size == count, f"size changed: {path}")
    return path


def library_provenance():
    result = {}
    for name in ("fflas-ffpack", "givaro"):
        root = Path("/opt/homebrew/opt") / name
        result[name] = {
            "installation": str(root.resolve()),
            "header": [p.record(path) for path in sorted((root / "include").rglob("*"))
                       if path.is_file()],
            "library": [p.record(path) for path in sorted((root / "lib").glob("*.dylib"))
                        if path.is_file()],
        }
    return result


def prepare():
    fresh(MANIFEST, OUTPUT)
    require(not list(p.TMP.glob(f"{PREFIX}-*")), "operator artifacts already exist")
    trace = p.read_json(TRACE)
    require(trace["status"] == "exact_recursive_pluq_failure_located"
            and trace["call_path"] == "root.1"
            and trace["rows"] == trace["cols"] == 8901
            and trace["source_stride"] == 17802
            and trace["root_storage_offset_elements"] == 0,
            "unexpected fixed failure geometry")
    original = Path(trace["input_path"])
    require(p.sha(original) == trace["input_sha256"], "original sparse matrix changed")
    failed = verify(trace["artifact"]["input"])
    for path in SOURCE.values():
        require(path.is_file(), f"operator trace source missing: {path}")
    config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
    flags = ["-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations"]
    for option in ("--cflags", "--libs", "--blas-libs"):
        flags += shlex.split(subprocess.check_output([config, option], text=True))
    flags += ["-framework", "Accelerate"]
    compiler = subprocess.check_output(["clang++", "--version"], text=True).strip()
    manifest = {
        "status": "fixed_child_operator_trace_prepared",
        "prime": 251, "active_rows": 8901, "active_columns": 8901,
        "source_dimension": 17802, "leading_dimension": 17802,
        "original_input": p.record(original),
        "failed_input": p.record(failed),
        "trace_certificate": p.record(TRACE),
        "code": {key: p.record(path) for key, path in SOURCE.items()},
        "compiler": compiler, "compiler_flags": flags,
        "library_provenance": library_provenance(),
        "matrix_storage_bytes": 8901 * 17802 * 4,
        "single_array_byte_cap": 3 << 30,
        "measured_resident_byte_cap": 8 << 30,
        "process_limit_seconds": 300,
        "scope": "only the fixed failing 8901-square child; exact probes can detect errors but passing probes do not certify arithmetic or rank",
        "environment": {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"},
    }
    key_material = {
        "code": {key: value["sha256"] for key, value in manifest["code"].items()},
        "compiler": compiler, "flags": flags, "library": manifest["library_provenance"],
    }
    key = hashlib.sha256(json.dumps(key_material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"{PREFIX}-engine-{key[:20]}"
    command = ["clang++", SOURCE["source"], "-o", binary, *flags]
    if not binary.exists():
        p.run(command, 180)
    manifest.update({"binary": p.record(binary), "build_key_sha256": key,
                     "build_command": list(map(str, command))})
    for record in manifest["code"].values():
        verify(record)
    p.publish(MANIFEST, manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(MANIFEST),
                      "binary": str(binary), "matrix_storage_bytes": manifest["matrix_storage_bytes"]},
                     indent=2))


def run():
    fresh(OUTPUT)
    require(not list(p.TMP.glob(f"{PREFIX}-*")), "operator artifacts already exist")
    manifest = p.read_json(MANIFEST)
    require(manifest["status"] == "fixed_child_operator_trace_prepared", "invalid manifest")
    for key in ("original_input", "failed_input", "trace_certificate", "binary"):
        verify(manifest[key])
    for record in manifest["code"].values():
        verify(record)
    command = [
        manifest["binary"]["path"],
        "--input", manifest["original_input"]["path"],
        "--input-sha256", manifest["original_input"]["sha256"],
        "--failed-input", manifest["failed_input"]["path"],
        "--failed-input-sha256", manifest["failed_input"]["sha256"],
        "--output", OUTPUT, "--artifact-prefix", ARTIFACT_PREFIX,
        "--trace-certificate-sha256", manifest["trace_certificate"]["sha256"],
    ]
    for key in ("source", "overlay", "arithmetic", "permutation", "backend"):
        command += [f"--{key}-sha256", manifest["code"][key]["sha256"]]
    command += ["--native-wrapper-sha256", manifest["code"]["native_wrapper"]["sha256"]]
    stdout, stderr, elapsed = p.run(command, 300)
    result = p.read_json(OUTPUT)
    require(result["status"] in (
        "exact_recursive_operator_failure_located",
        "exact_recursive_factor_failure_without_operator_failure",
        "fixed_probe_operator_trace_completed_no_failure",
    ), "unexpected operator diagnostic status")
    require(result["peak_resident_bytes"] < 8 << 30, "operator trace exceeded resident cap")
    for record in manifest["code"].values():
        verify(record)
    result.update({
        "preparation_manifest": p.record(MANIFEST),
        "command": list(map(str, command)), "wall_seconds": elapsed,
        "process_limit_seconds": 300, "single_array_byte_cap": 3 << 30,
        "measured_resident_byte_cap": 8 << 30,
        "stdout": stdout.strip(), "stderr": stderr.strip(),
        "wrapper_sha256": p.sha(Path(__file__)),
        "scope": manifest["scope"],
    })
    p.publish(OUTPUT, result)
    print(json.dumps({key: result[key] for key in (
        "status", "diagnostic_scope", "operator", "operation_id", "operation_count",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    arguments = parser.parse_args()
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "4"
    p.preflight()
    {"prepare": prepare, "run": run}[arguments.stage]()
