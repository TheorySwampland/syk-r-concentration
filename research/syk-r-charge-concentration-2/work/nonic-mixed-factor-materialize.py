"""Retain solve factors once for an already certified full square block.

    uv run --no-project python work/nonic-mixed-factor-materialize.py \
        --rank-certificate work/nonic-finite-case-201-rank.json \
        --prefix nonic-mixed-second-order-24

This materializes a known factorization for a subsequent solve. It does not
select a new matrix, coefficient, prime, or rank-search attempt.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
PROCESS_LIMIT = 300
MATRIX_LIMIT = 2 << 30
RESIDENT_LIMIT = 6 << 30
FROZEN = {
    "nonic-wall-rank-engine.py": "9ed40a6d6b3649a806afc2a49f171f5c5de9f5cb4d506a8761c6bcddf832e1cb",
    "nonic-wall-rank-engine.cpp": "a636de0de438e201b12bc4be7905e4affa1d5ebdad2d58d409ddc7a1e86f1d07",
}
METADATA_FLAG = {
    "coefficient_seed": "--seed",
    "constructor_sha256": "--source-sha256",
    "coefficient_sha256": "--coefficient-sha256",
    "row_basis_sha256": "--row-basis-sha256",
    "column_basis_sha256": "--column-basis-sha256",
}


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(8 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def resolve(path, directory=UNIT):
    path = Path(path)
    return (path if path.is_absolute() else directory / path).resolve()


def digest_value(value, name):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise RuntimeError(f"missing or invalid SHA256 metadata: {name}")
    return value


def fresh(*paths):
    for path in paths:
        if path.exists() or path.is_symlink():
            raise RuntimeError(f"refusing to repeat or overwrite output: {path}")


def publish(path, value):
    temporary = path.with_name(path.name + f".materialize.{os.getpid()}")
    with temporary.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
    temporary.replace(path)


def run_once(command):
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    start = time.monotonic()
    # A process group lets the outer 300-second bound also terminate the native
    # child if the frozen wrapper is building or waiting when the limit expires.
    with subprocess.Popen(command, cwd=UNIT, env=environment, start_new_session=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
        try:
            stdout, stderr = process.communicate(timeout=PROCESS_LIMIT)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.communicate()
            raise RuntimeError("factor materialization exceeded 300 seconds; process group terminated")
        if process.returncode:
            raise RuntimeError(f"factor materialization failed ({process.returncode}): {stderr.strip()}")
    return stdout, stderr, time.monotonic() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank-certificate", required=True, type=Path)
    parser.add_argument("--prefix", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"nonic-mixed-second-order-[A-Za-z0-9-]+", args.prefix):
        parser.error("prefix must be a plain nonic-mixed-second-order artifact name")
    rank_path = resolve(args.rank_certificate)
    certificate_bytes = rank_path.read_bytes()
    certificate_hash = hashlib.sha256(certificate_bytes).hexdigest()
    old = json.loads(certificate_bytes)
    n = old.get("rows")
    if (type(n) is not int or n <= 0 or old.get("cols") != n or old.get("rank") != n
            or old.get("nullity") != 0 or old.get("prime") != 251
            or old.get("status") != "exact_rank_and_ordered_minor"
            or old.get("method") != "FFPACK_PLUQ_in_place"):
        raise RuntimeError("input must certify an already known full square rank over F_251")
    if "factorization" in old:
        raise RuntimeError("the old certificate already retains factors; reuse them")
    matrix_bytes = 4 * n * n
    if matrix_bytes > MATRIX_LIMIT or old.get("matrix_bytes") != matrix_bytes:
        raise RuntimeError("certified matrix size disagrees or exceeds 2 GiB")
    if old.get("input_format") != "triplet-u32-u32-u16":
        raise RuntimeError("this materialization requires the certified triplet input")
    metadata = old.get("metadata", {})
    for key in (*METADATA_FLAG.keys(), "engine_source_sha256"):
        value = metadata.get(key)
        if key == "coefficient_seed":
            if not isinstance(value, str) or not re.fullmatch(r"[0-9]+", value):
                raise RuntimeError("missing or invalid coefficient seed metadata")
        else:
            digest_value(value, key)
    for filename, expected in FROZEN.items():
        if sha(WORK / filename) != expected:
            raise RuntimeError(f"frozen rank backend changed: {filename}")
    if metadata["engine_source_sha256"] != FROZEN["nonic-wall-rank-engine.cpp"]:
        raise RuntimeError("old rank certificate uses a different native rank source")
    working_directory = resolve(old.get("working_directory", str(UNIT)))
    input_path = resolve(old["input_path"], working_directory)
    input_hash = digest_value(old.get("input_sha256"), "input_sha256")
    if sha(input_path) != input_hash:
        raise RuntimeError("certified physical matrix input SHA256 mismatch")
    output = WORK / f"{args.prefix}-factor.json"
    factor_output = TMP / f"{args.prefix}-factor.f32"
    native_output = TMP / f"{args.prefix}-factor-native.json"
    fresh(output, factor_output, native_output)
    if not TMP.is_dir():
        raise RuntimeError("the research unit tmp directory is missing")
    command = [
        "uv", "run", "--no-project", "python", str(WORK / "nonic-wall-rank-engine.py"),
        "--rows", str(n), "--cols", str(n), "--prime", "251",
        "--input", str(input_path), "--format", old["input_format"],
        "--output", str(native_output), "--factor-output", str(factor_output),
        "--max-matrix-bytes", str(MATRIX_LIMIT), "--timeout-seconds", str(PROCESS_LIMIT),
    ]
    for key, flag in METADATA_FLAG.items():
        command.extend((flag, metadata[key]))
    stdout, stderr, elapsed = run_once(command)
    result = json.loads(native_output.read_bytes())
    for key in ("status", "method", "rows", "cols", "prime", "rank", "nullity",
                "input_format", "input_sha256", "matrix_bytes"):
        if result.get(key) != old.get(key):
            raise RuntimeError(f"materialized result disagrees with the known certificate: {key}")
    if resolve(result["input_path"], UNIT) != input_path:
        raise RuntimeError("materialized result refers to a different physical input")
    for key in (*METADATA_FLAG.keys(), "engine_source_sha256"):
        if result.get("metadata", {}).get(key) != metadata[key]:
            raise RuntimeError(f"materialized basis/coefficient/source metadata changed: {key}")
    factor = result.get("factorization", {})
    if (factor.get("rows") != n or factor.get("cols") != n
            or factor.get("format") != "float32-le-row-major"
            or factor.get("byte_count") != matrix_bytes
            or resolve(factor.get("path", ""), UNIT) != factor_output
            or factor_output.stat().st_size != matrix_bytes):
        raise RuntimeError("materialized factor shape, format, path or length disagrees")
    for key in ("row_order", "column_order"):
        if sorted(factor.get(key, [])) != list(range(n)):
            raise RuntimeError(f"materialized factor has an invalid {key}")
    if sha(factor_output) != digest_value(factor.get("sha256"), "factorization.sha256"):
        raise RuntimeError("materialized factor SHA256 mismatch")
    if result.get("peak_resident_bytes", RESIDENT_LIMIT) >= RESIDENT_LIMIT:
        raise RuntimeError("materialization exceeded the 6-GiB resident-memory bound")
    if sha(rank_path) != certificate_hash:
        raise RuntimeError("the closed old rank certificate changed during materialization")
    for filename, expected in FROZEN.items():
        if sha(WORK / filename) != expected:
            raise RuntimeError(f"frozen rank backend changed during materialization: {filename}")
    # Preserve the standard native factor certificate and every old provenance
    # field so the generic one-sided wrapper can consume this output directly.
    result["metadata"] = dict(metadata)
    result.update({
        "purpose": "necessary solve-factor materialization of an already certified full square block",
        "stage": "factor",
        "old_rank_certificate": {
            "path": str(rank_path), "sha256": certificate_hash, "bytes": len(certificate_bytes),
        },
        "old_rank_certificate_sha256": certificate_hash,
        "old_rank_certificate_unchanged": True,
        "known_rank_materialization_only": True,
        "factor_materialization_metadata_complete": True,
        "basis_and_coefficient_metadata_preserved": True,
        "command": command,
        "process_limit_seconds": PROCESS_LIMIT,
        "wall_seconds": elapsed,
        "wrapper_sha256": sha(Path(__file__)),
        "frozen_rank_backend_sha256": FROZEN,
        "native_certificate": {
            "path": str(native_output), "sha256": sha(native_output),
            "bytes": native_output.stat().st_size,
        },
        "native_stdout": stdout,
        "native_stderr": stderr,
    })
    fresh(output)
    publish(output, result)
    print(json.dumps({
        "status": result["status"], "purpose": result["purpose"], "rank": result["rank"],
        "factor_certificate": str(output), "factor_path": str(factor_output),
        "peak_resident_bytes": result["peak_resident_bytes"], "wall_seconds": elapsed,
    }, indent=2))


if __name__ == "__main__":
    main()
