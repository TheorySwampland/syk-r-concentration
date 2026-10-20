"""Repair the unchanged full old101 B and independently check every LU entry."""

import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shlex
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("bounded", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-pluq-safe-full"
MANIFEST = WORK / f"{PREFIX}-manifest.json"
FACTOR = WORK / f"{PREFIX}-factor.json"
RESIDUAL = WORK / f"{PREFIX}-residual.json"
CERTIFICATE = WORK / f"{PREFIX}-certificate.json"
ARTIFACT_PREFIX = p.TMP / PREFIX
OPERATOR = WORK / "nonic-pluq-operator-trace.json"
MICRO = WORK / "nonic-copy-actual-row-micro.json"
CHILD = WORK / "nonic-pluq-safe-child-certificate.json"
RESIDUAL_STREAM = p.TMP / f"{PREFIX}-residual.bin"
DIMENSION = 17802
SOURCE = {
    "factor": WORK / "nonic-pluq-safe-full-factor-engine.cpp",
    "residual": WORK / "nonic-pluq-safe-full-residual-engine.cpp",
    "local_pluq": WORK / "nonic-pluq-safe-st.inl",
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
    fresh(MANIFEST, FACTOR, RESIDUAL, CERTIFICATE)
    require(not list(p.TMP.glob(f"{PREFIX}-*")), "safe-child artifacts already exist")
    operator, micro, child = p.read_json(OPERATOR), p.read_json(MICRO), p.read_json(CHILD)
    require(operator["status"] == "exact_recursive_operator_failure_located"
            and operator["failing_operator"]["operator"] == "PermApplyT+MatrixApplyT"
            and operator["isolation_rows"] == operator["isolation_cols"] == 8901
            and operator["original_lda"] == 17802
            and operator["active_input_snapshot_sha256_verified"],
            "unexpected fixed failing child")
    require(micro["status"] == "actual_row_copy_step_failure_located"
            and micro["completed_step_count"] == 4,
            "the authorized actual-row copy localization has not completed")
    require(child["status"] == "exact_repaired_child_factorization"
            and child["rank"] == 7986 and child["rank_argument_established"]
            and child["checked_entries"] == 8901 * 8901
            and child["nonzero_residual_count"] == 0,
            "the fixed child has not passed its exact repair certificate")
    original = Path(operator["input_path"])
    active = Path(operator["failed_input_path"])
    require(p.sha(original) == operator["input_sha256"], "original sparse input changed")
    require(p.sha(active) == operator["failed_input_sha256"], "fixed active input changed")
    for path in SOURCE.values():
        require(path.is_file(), f"repair source missing: {path}")
    require(p.sha(SOURCE["local_pluq"]) ==
            "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31",
            "the validated safe S/T implementation changed")
    flags = ["-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations"]
    config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
    for option in ("--cflags", "--libs", "--blas-libs"):
        flags += shlex.split(subprocess.check_output([config, option], text=True))
    flags += ["-framework", "Accelerate"]
    compiler = subprocess.check_output(["clang++", "--version"], text=True).strip()
    manifest = {
        "status": "unchanged_full_B_safe_factor_and_exact_check_prepared",
        "prime": 251, "rows": DIMENSION, "cols": DIMENSION, "leading_dimension": DIMENSION,
        "original_input": p.record(original), "fixed_child_input": p.record(active),
        "operator_trace": p.record(OPERATOR), "actual_row_micro": p.record(MICRO),
        "validated_child_certificate": p.record(CHILD),
        "code": {key: p.record(path) for key, path in SOURCE.items()},
        "compiler": compiler, "compiler_flags": flags,
        "library_provenance": library_provenance(),
        "factor_matrix_bytes": DIMENSION * DIMENSION * 4,
        "maximum_integer_dot_product": DIMENSION * 250 * 250,
        "row_panel": 256, "column_tile": 1024,
        "maximum_L_panel_bytes": 256 * DIMENSION * 8,
        "maximum_U_tile_bytes": DIMENSION * 1024 * 8,
        "maximum_product_tile_bytes": 256 * 1024 * 8,
        "single_array_byte_cap": 3 << 30, "measured_resident_byte_cap": 8 << 30,
        "combined_factor_and_check_limit_seconds": 300,
        "environment": {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"},
        "scope": "only the unchanged old101 B at prime 251; no other orbit restoration claim",
    }
    material = {
        "code": {key: value["sha256"] for key, value in manifest["code"].items()},
        "compiler": compiler, "flags": flags, "library": manifest["library_provenance"],
    }
    binaries, commands = {}, {}
    for kind in ("factor", "residual"):
        key = hashlib.sha256(json.dumps({**material, "kind": kind}, sort_keys=True).encode()).hexdigest()
        binary = Path(tempfile.gettempdir()) / f"{PREFIX}-{kind}-{key[:20]}"
        command = ["clang++", SOURCE[kind], "-o", binary, *flags]
        if not binary.exists():
            p.run(command, 180)
        binaries[kind] = {**p.record(binary), "build_key_sha256": key}
        commands[kind] = list(map(str, command))
    manifest.update({"binary": binaries, "build_command": commands})
    for record in manifest["code"].values():
        verify(record)
    p.publish(MANIFEST, manifest)
    print(json.dumps({"status": manifest["status"], "manifest": str(MANIFEST),
                      "binary": binaries}, indent=2))


def run():
    fresh(FACTOR, RESIDUAL, CERTIFICATE)
    require(not list(p.TMP.glob(f"{PREFIX}-*")), "safe-child artifacts already exist")
    manifest = p.read_json(MANIFEST)
    require(manifest["status"] == "unchanged_full_B_safe_factor_and_exact_check_prepared",
            "unexpected safe-full manifest")
    for key in ("original_input", "fixed_child_input", "operator_trace", "actual_row_micro",
                "validated_child_certificate"):
        verify(manifest[key])
    for record in list(manifest["code"].values()) + list(manifest["binary"].values()):
        verify(record)
    start = time.monotonic()
    factor_command = [
        manifest["binary"]["factor"]["path"],
        "--rows", DIMENSION, "--cols", DIMENSION, "--prime", 251,
        "--input", manifest["original_input"]["path"],
        "--input-sha256", manifest["original_input"]["sha256"],
        "--artifact-prefix", ARTIFACT_PREFIX, "--output", FACTOR,
    ]
    stdout, stderr, factor_seconds = p.run(factor_command, 300)
    factor = p.read_json(FACTOR)
    require(factor["status"] == "candidate_factor_saved"
            and factor["rows"] == factor["cols"] == DIMENSION and factor["prime"] == 251,
            "unexpected candidate factor")
    require(factor["peak_resident_bytes"] < 8 << 30, "factor exceeded resident cap")
    for key in ("factor", "row_lapack", "column_lapack", "row_order", "column_order"):
        verify(factor[key])
    factor.update({
        "preparation_manifest": p.record(MANIFEST),
        "command": list(map(str, factor_command)), "wall_seconds": factor_seconds,
        "stdout": stdout.strip(), "stderr": stderr.strip(),
    })
    p.publish(FACTOR, factor)
    remaining = 300 - (time.monotonic() - start)
    require(remaining > 0, "factor exhausted combined execution budget")
    residual_command = [
        manifest["binary"]["residual"]["path"],
        "--rows", DIMENSION, "--cols", DIMENSION, "--prime", 251,
        "--factor-input", factor["factor"]["path"],
        "--factor-format", "float32-le-row-major",
        "--factor-sha256", factor["factor"]["sha256"],
        "--rank", factor["rank"],
        "--row-order", factor["row_order"]["path"],
        "--row-order-sha256", factor["row_order"]["sha256"],
        "--column-order", factor["column_order"]["path"],
        "--column-order-sha256", factor["column_order"]["sha256"],
        "--input", manifest["original_input"]["path"],
        "--input-sha256", manifest["original_input"]["sha256"],
        "--row-panel", 256, "--column-tile", 1024,
        "--residual-output", RESIDUAL_STREAM,
        "--output", RESIDUAL,
    ]
    stdout, stderr, residual_seconds = p.run(residual_command, max(1, math.floor(remaining)))
    residual = p.read_json(RESIDUAL)
    require(residual["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed"),
            "unexpected exact residual status")
    require(residual["peak_resident_bytes"] < 8 << 30, "residual checker exceeded resident cap")
    residual.update({
        "preparation_manifest": p.record(MANIFEST), "candidate_factor": p.record(FACTOR),
        "command": list(map(str, residual_command)), "wall_seconds": residual_seconds,
        "stdout": stdout.strip(), "stderr": stderr.strip(),
    })
    p.publish(RESIDUAL, residual)
    for record in manifest["code"].values():
        verify(record)
    exact = (
        residual["status"] == "exact_factor_identity_verified"
        and residual["checked_entries"] == DIMENSION * DIMENSION
        and residual["nonzero_residual_count"] == 0
        and residual["nonzero_u_diagonal_count"] == factor["rank"]
        and residual["permutation_bijective"] is True
        and residual["normalized_residue_valid"] is True
    )
    certificate = {
        "status": "exact_repaired_full_B_factorization" if exact else "repaired_full_B_factorization_failed",
        "prime": 251, "rows": DIMENSION, "cols": DIMENSION,
        "rank" if exact else "candidate_rank": factor["rank"],
        "left_nullity" if exact else "candidate_left_nullity": DIMENSION - factor["rank"],
        "right_nullity" if exact else "candidate_right_nullity": DIMENSION - factor["rank"],
        "input": manifest["original_input"],
        "input_sha256": manifest["original_input"]["sha256"],
        "original_input": manifest["original_input"],
        "preparation_manifest": p.record(MANIFEST),
        "candidate_factor": p.record(FACTOR),
        "exact_residual_certificate": p.record(RESIDUAL),
        "complete_residual_stream": p.record(RESIDUAL_STREAM),
        "factor": factor["factor"], "row_order": factor["row_order"],
        "column_order": factor["column_order"],
        "checked_entries": residual["checked_entries"],
        "nonzero_residual_count": residual["nonzero_residual_count"],
        "nonzero_u_diagonal_count": residual["nonzero_u_diagonal_count"],
        "permutation_bijective": residual["permutation_bijective"],
        "normalized_residue_valid": residual["normalized_residue_valid"],
        "rank_argument_established": exact,
        "rank_argument": "bijective row and column permutations; exact A[P,Q]=L*U; leading rank-square L is unit lower triangular; all leading U diagonal entries are nonzero",
        "combined_wall_seconds": time.monotonic() - start,
        "combined_process_limit_seconds": 300,
        "peak_resident_bytes": max(factor["peak_resident_bytes"], residual["peak_resident_bytes"]),
        "single_array_byte_cap": 3 << 30, "measured_resident_byte_cap": 8 << 30,
        "scope": manifest["scope"],
    }
    p.publish(CERTIFICATE, certificate)
    print(json.dumps({key: certificate[key] for key in (
        "status", "rank", "candidate_rank", "left_nullity", "right_nullity",
        "checked_entries", "nonzero_residual_count",
        "nonzero_u_diagonal_count", "peak_resident_bytes", "combined_wall_seconds",
    ) if key in certificate}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    arguments = parser.parse_args()
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "4"
    p.preflight()
    {"prepare": prepare, "run": run}[arguments.stage]()
