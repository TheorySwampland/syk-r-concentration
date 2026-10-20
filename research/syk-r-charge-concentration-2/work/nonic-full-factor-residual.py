"""Check every entry of a retained rectangular PLUQ against its original matrix.

    uv run --no-project python work/nonic-full-factor-residual.py \
        --factor-certificate work/nonic-mixed-101-double-factor.json \
        --prefix nonic-mixed-101-double

This performs no rank elimination. A nonzero residual is a completed negative
check; every nonzero entry is saved in original physical coordinates.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
SOURCE = WORK / "nonic-full-factor-residual-engine.cpp"
PROCESS_LIMIT = 300


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(8 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def resolve(path, directory=UNIT):
    path = Path(path)
    return (path if path.is_absolute() else directory / path).resolve()


def record(path):
    return {"path": str(path), "sha256": sha(path), "bytes": path.stat().st_size}


def fresh(*paths):
    for path in paths:
        if path.exists() or path.is_symlink():
            raise RuntimeError(f"refusing to repeat or overwrite output: {path}")


def write_order(path, order, size, expected_hash=None):
    if (len(order) != size or any(type(value) is not int for value in order)
            or sorted(order) != list(range(size))):
        raise RuntimeError("factor decoded order is not a permutation")
    raw = b"".join(struct.pack("<I", value) for value in order)
    digest = hashlib.sha256(raw).hexdigest()
    if expected_hash is not None and digest != expected_hash:
        raise RuntimeError("decoded order hash disagrees with the factor certificate")
    with path.open("xb") as stream:
        stream.write(raw)
    return digest


def build():
    digest = sha(SOURCE)
    target = Path(tempfile.gettempdir()) / f"nonic-full-factor-residual-engine-{digest[:20]}"
    if not target.exists():
        subprocess.run([
            "clang++", "-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
            str(SOURCE), "-o", str(target), "-framework", "Accelerate",
        ], check=True, timeout=180)
    return target, digest


def run_once(command):
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    started = time.monotonic()
    with subprocess.Popen(command, cwd=UNIT, env=environment, start_new_session=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
        try:
            stdout, stderr = process.communicate(timeout=PROCESS_LIMIT)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.communicate()
            raise RuntimeError("full residual check exceeded 300 seconds; process group terminated")
        if process.returncode:
            raise RuntimeError(f"residual check failed ({process.returncode}): {stderr.strip()}")
    return stdout, stderr, time.monotonic() - started


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--factor-certificate", required=True, type=Path)
    parser.add_argument("--prefix", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"nonic-[A-Za-z0-9-]+", args.prefix):
        parser.error("prefix must be a plain nonic artifact name")
    certificate_path = resolve(args.factor_certificate)
    certificate_raw = certificate_path.read_bytes()
    certificate_hash = hashlib.sha256(certificate_raw).hexdigest()
    certificate = json.loads(certificate_raw)
    m, n, rank = [certificate[key] for key in ("rows", "cols", "rank")]
    if (any(type(value) is not int for value in (m, n, rank))
            or m <= 0 or n <= 0 or not 0 <= rank <= min(m, n)
            or certificate["prime"] != 251
            or certificate["input_format"] != "triplet-u32-u32-u16"):
        raise RuntimeError("invalid factor certificate dimensions, field or original input format")
    factor = certificate["factorization"]
    if factor["rows"] != m or factor["cols"] != n:
        raise RuntimeError("factor and certificate dimensions disagree")
    storage = factor["format"]
    if storage not in ("float32-le-row-major", "float64-le-row-major"):
        raise RuntimeError("factor must use native float32 or float64 row-major storage")
    element_bytes = 4 if storage.startswith("float32") else 8
    size = m * n * element_bytes
    if size > 3 << 30 or factor["byte_count"] != size:
        raise RuntimeError("factor byte count disagrees or exceeds the authorized 3-GiB cap")
    directory = resolve(certificate.get("working_directory", str(UNIT)))
    factor_path, input_path = [resolve(path, directory) for path in (factor["path"], certificate["input_path"])]
    if factor_path.stat().st_size != size:
        raise RuntimeError("factor file has the wrong length")
    for value in (factor["sha256"], certificate["input_sha256"]):
        if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
            raise RuntimeError("factor and original input require canonical SHA256 digests")
    output = WORK / f"{args.prefix}-residual.json"
    native_output = TMP / f"{args.prefix}-residual-native.json"
    residual_output = TMP / f"{args.prefix}-residual.bin"
    row_path = TMP / f"{args.prefix}-residual-row.u32"
    column_path = TMP / f"{args.prefix}-residual-column.u32"
    fresh(output, native_output, residual_output, row_path, column_path)
    row_hash = write_order(row_path, factor["row_order"], m, factor.get("row_order_sha256"))
    column_hash = write_order(column_path, factor["column_order"], n, factor.get("column_order_sha256"))
    binary, source_hash = build()
    command = [
        str(binary), "--rows", str(m), "--cols", str(n), "--rank", str(rank), "--prime", "251",
        "--factor-input", str(factor_path), "--factor-format", storage,
        "--factor-sha256", factor["sha256"], "--input", str(input_path),
        "--input-sha256", certificate["input_sha256"], "--row-order", str(row_path),
        "--column-order", str(column_path), "--row-panel", "256", "--inner-tile", "1024",
        "--residual-output", str(residual_output), "--output", str(native_output),
    ]
    stdout, stderr, elapsed = run_once(command)
    result = json.loads(native_output.read_bytes())
    if (result["rows"] != m or result["cols"] != n or result["claimed_rank"] != rank
            or result["factor_sha256"] != factor["sha256"]
            or result["input_sha256"] != certificate["input_sha256"]
            or result["row_order_sha256"] != row_hash or result["column_order_sha256"] != column_hash
            or result["entries_checked"] != m * n or result["all_entries_checked"] is not True):
        raise RuntimeError("full residual result does not match the selected certificate")
    if (result["factorization_verified"] != (result["nonzero_residual_count"] == 0)
            or residual_output.stat().st_size != 10 * result["nonzero_residual_count"]
            or sha(residual_output) != result["residual"]["sha256"]):
        raise RuntimeError("residual artifact or verification state disagrees")
    if sha(certificate_path) != certificate_hash or sha(SOURCE) != source_hash:
        raise RuntimeError("factor certificate or residual-check source changed during the check")
    result.update({
        "factor_certificate": {
            "path": str(certificate_path), "sha256": certificate_hash, "bytes": len(certificate_raw),
        },
        "factor_certificate_status": certificate.get("status"),
        "factor_certificate_unchanged": True,
        "factor_certificate_metadata": certificate.get("metadata", {}),
        "physical_transport_checked_from_full_decoded_orders": True,
        "source_sha256": source_hash,
        "wrapper_sha256": sha(Path(__file__)),
        "binary": record(binary),
        "native_certificate": record(native_output),
        "command": command,
        "process_limit_seconds": PROCESS_LIMIT,
        "wall_seconds": elapsed,
        "native_stdout": stdout,
        "native_stderr": stderr,
        "scope": "all entries of this fixed matrix and retained factor; no other certificate is validated",
    })
    fresh(output)
    temporary = output.with_name(output.name + f".wrapper.{os.getpid()}")
    with temporary.open("x") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    temporary.replace(output)
    print(json.dumps({key: result[key] for key in (
        "status", "factorization_verified", "claimed_rank", "entries_checked",
        "nonzero_residual_count", "first_nonzero", "peak_resident_bytes", "wall_seconds",
    )}, indent=2))


if __name__ == "__main__":
    main()
