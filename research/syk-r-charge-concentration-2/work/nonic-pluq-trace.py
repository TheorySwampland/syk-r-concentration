"""Prepare and run one isolated recursive PLUQ diagnostic on the unchanged B."""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import struct
import subprocess
import tempfile


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("bounded", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-pluq-trace"
SOURCE = WORK / f"{PREFIX}-engine.cpp"
OVERLAY = WORK / f"{PREFIX}-overlay" / "ffpack_pluq.inl"
BACKEND = WORK / "nonic-wall-rank-engine.cpp"
MANIFEST = WORK / f"{PREFIX}-manifest.json"
OUTPUT = WORK / f"{PREFIX}.json"
VECTOR = p.TMP / f"{PREFIX}-root-vector.u16"
ARTIFACT_PREFIX = p.TMP / PREFIX


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def fresh(*paths):
    for path in paths:
        require(not Path(path).exists(), f"refusing to overwrite or repeat: {path}")


def verify(record):
    path = p.resolve(record["path"])
    require(p.sha(path) == record["sha256"], f"input hash changed: {path}")
    count = record.get("bytes", record.get("byte_count"))
    require(count is None or path.stat().st_size == count, f"input size changed: {path}")
    return path


def library_provenance():
    packages = {}
    for name in ("fflas-ffpack", "givaro"):
        root = Path("/opt/homebrew/opt") / name
        headers = [p.record(path) for path in sorted((root / "include").rglob("*"))
                   if path.is_file()]
        libraries = [p.record(path) for path in sorted((root / "lib").glob("*.dylib"))
                     if path.is_file()]
        packages[name] = {"installation": str(root.resolve()),
                          "header": headers, "library": libraries}
    config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
    return {
        "package": packages,
        "fflas_ffpack_version": subprocess.check_output([config, "--version"], text=True).strip(),
        "compiler": subprocess.check_output(["clang++", "--version"], text=True).strip(),
        "operating_system": subprocess.check_output(["sw_vers"], text=True).strip(),
        "blas_link": "Apple Accelerate framework",
    }


def build(manifest):
    digest = hashlib.sha256("".join(
        manifest[key]["sha256"] for key in ("source", "overlay", "backend")
    ).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"{PREFIX}-engine-{digest[:20]}"
    if not binary.exists():
        config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
        flags = []
        for option in ("--cflags", "--libs", "--blas-libs"):
            flags += shlex.split(subprocess.check_output([config, option], text=True))
        p.run(["clang++", "-std=c++17", "-O3", "-DNDEBUG",
               "-Wno-deprecated-declarations", SOURCE, "-o", binary,
               *flags, "-framework", "Accelerate"], 180)
    return binary


def prepare():
    fresh(MANIFEST, VECTOR, OUTPUT)
    require(not list(p.TMP.glob(f"{PREFIX}-call*")), "trace call artifacts already exist")
    old_path = WORK / "nonic-finite-case-101-rank.json"
    proof_path = WORK / "nonic-mixed-101-minor-diagnostic-full-column-residual.json"
    selected_path = WORK / "nonic-mixed-101-minor-diagnostic-manifest.json"
    old, proof, selected = map(p.read_json, (old_path, proof_path, selected_path))
    n = old["rows"]
    require(n == old["cols"] == 17802 and old["prime"] == 251, "wrong old101 dimensions")
    require(proof["nonzero_row_count"] == 0 and proof["all_selected_rows_zero"]
            and proof["source"]["sha256"] == old["input_sha256"],
            "the supplied root vector lacks its exact full-B null proof")
    input_path = verify(proof["source"])
    candidate_path = verify(proof["candidate"])
    columns_path = verify(selected["pivot_columns"])
    selected_columns = [value[0] for value in struct.iter_unpack("<I", columns_path.read_bytes())]
    selected_vector = [value[0] for value in struct.iter_unpack("<H", candidate_path.read_bytes())]
    require(len(selected_columns) == len(selected_vector)
            and len(set(selected_columns)) == len(selected_columns)
            and all(0 <= i < n for i in selected_columns)
            and all(0 <= v < 251 for v in selected_vector), "invalid selected root vector")
    vector = [0] * n
    for index, value in zip(selected_columns, selected_vector):
        vector[index] = value
    require(any(vector) and len(set(vector)) > 1, "root probe must be nonzero and nonconstant")
    for path in (SOURCE, OVERLAY, BACKEND):
        require(path.is_file(), f"trace source missing: {path}")
    with VECTOR.open("xb") as output:
        output.write(struct.pack(f"<{n}H", *vector))
    manifest = {
        "status": "recursive_pluq_trace_prepared",
        "prime": 251, "rows": n, "cols": n,
        "original_input": p.record(input_path),
        "historical_rank_certificate": p.record(old_path),
        "known_vector_certificate": p.record(proof_path),
        "selected_minor_manifest": p.record(selected_path),
        "root_vector": p.record(VECTOR),
        "root_vector_nonzero_count": sum(value != 0 for value in vector),
        "source": p.record(SOURCE), "overlay": p.record(OVERLAY), "backend": p.record(BACKEND),
        "wrapper": p.record(Path(__file__)),
        "physical_matrix_bytes": 4*n*n,
        "active_snapshot_upper_bound_bytes": (4 * (4*n*n) + 2) // 3,
        "single_array_byte_cap": 3 << 30,
        "measured_resident_byte_cap": 8 << 30,
        "process_limit_seconds": 300,
        "artifact_prefix": str(ARTIFACT_PREFIX),
        "scope": "fixed-probe recursive localization; no rank certificate or repair claim",
        "environment": {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"},
        "library_provenance": library_provenance(),
    }
    require(manifest["physical_matrix_bytes"] < 3 << 30, "trace matrix exceeds cap")
    binary = build(manifest)
    manifest["binary"] = p.record(binary)
    for key in ("source", "overlay", "backend"):
        verify(manifest[key])
    p.publish(MANIFEST, manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(MANIFEST),
                      "binary": str(binary), "physical_matrix_bytes": 4*n*n}, indent=2))


def run():
    fresh(OUTPUT)
    require(not list(p.TMP.glob(f"{PREFIX}-call*")), "trace call artifacts already exist")
    manifest = p.read_json(MANIFEST)
    require(manifest["status"] == "recursive_pluq_trace_prepared", "unexpected trace manifest")
    for key in ("original_input", "historical_rank_certificate", "known_vector_certificate",
                "selected_minor_manifest", "root_vector", "source", "overlay", "backend",
                "wrapper", "binary"):
        verify(manifest[key])
    command = [
        manifest["binary"]["path"], "--rows", manifest["rows"], "--cols", manifest["cols"],
        "--prime", 251, "--input", manifest["original_input"]["path"],
        "--input-sha256", manifest["original_input"]["sha256"],
        "--output", OUTPUT, "--artifact-prefix", ARTIFACT_PREFIX,
        "--known-vector", VECTOR, "--known-vector-sha256", manifest["root_vector"]["sha256"],
        "--source-sha256", manifest["source"]["sha256"],
        "--overlay-sha256", manifest["overlay"]["sha256"],
        "--backend-sha256", manifest["backend"]["sha256"],
        "--known-vector-certificate-sha256", manifest["known_vector_certificate"]["sha256"],
        "--rank-certificate-sha256", manifest["historical_rank_certificate"]["sha256"],
    ]
    stdout, stderr, elapsed = p.run(command, 300)
    result = p.read_json(OUTPUT)
    require(result["status"] in ("exact_recursive_pluq_failure_located",
                                "fixed_probe_trace_completed_no_failure"),
            "unexpected diagnostic status")
    require(result["peak_resident_bytes"] < 8 << 30, "trace exceeded eight GiB resident limit")
    for key in ("source", "overlay", "backend", "historical_rank_certificate"):
        verify(manifest[key])
    result.update({
        "preparation_manifest": p.record(MANIFEST),
        "command": list(map(str, command)), "wall_seconds": elapsed,
        "process_limit_seconds": 300, "single_array_byte_cap": 3 << 30,
        "measured_resident_byte_cap": 8 << 30, "stdout": stdout.strip(), "stderr": stderr.strip(),
        "root_known_vector_certificate": manifest["known_vector_certificate"],
        "wrapper_sha256": p.sha(Path(__file__)),
        "scope": "minimal observed failing call only; passing fixed probes does not certify a factorization",
    })
    p.publish(OUTPUT, result)
    print(json.dumps({key: result[key] for key in (
        "status", "diagnostic_scope", "call_id", "rows", "cols",
        "depth", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    arguments = parser.parse_args()
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "4"
    p.preflight()
    prepare() if arguments.stage == "prepare" else run()
