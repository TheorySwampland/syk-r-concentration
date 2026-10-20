"""Build the uint64 physical constructor and retain its input/output provenance.

    uv run --no-project python <this.py> --mode B --coordinate 1 \
        --row-basis row.bin --column-basis column.bin --coeff coefficient.bin \
        --output B.bin --prepare-manifest preparation.json --report B.json

Use --mode pair with explicit degrees for small physical fixtures. This wrapper
never computes a rank. Native construction is capped at 300 seconds and sampled
8-GiB RSS; a stop preserves earlier artifacts and emits a failed stage report.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time


DIRECTORY = Path(__file__).resolve().parent
SOURCE_NAME = (
    "undecic-wall-stream.cpp",
    "undecic-wall-stream.py",
    "undecic-star-prepare.py",
)
ORIGINAL_NAME = ("nonic-wall-star-stream.cpp", "nonic-wall-D-stream.cpp")


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def artifact(path: Path, record_format: str | None = None) -> dict:
    result = {
        "path": str(path.resolve()),
        "sha256": digest(path),
        "bytes": path.stat().st_size,
    }
    if record_format is not None:
        result["record_format"] = record_format
    return result


def publish_json(path: Path, value: dict) -> None:
    """Publish once with an atomic no-clobber link in the destination directory."""
    fd, name = tempfile.mkstemp(prefix=path.name + ".partial.", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(fd, "w") as stream:
            json.dump(value, stream, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def source_provenance() -> dict:
    return {
        "source_sha256": {name: digest(DIRECTORY / name) for name in SOURCE_NAME},
        "original_nonic_source_sha256": {
            name: digest(DIRECTORY / name) for name in ORIGINAL_NAME
        },
    }


def build(provenance: dict) -> tuple[Path, dict]:
    compiler = shutil.which("clang++") or shutil.which("c++")
    if compiler is None:
        raise RuntimeError("no C++ compiler found")
    version = subprocess.check_output([compiler, "--version"], text=True).splitlines()[0]
    build_info = {
        **provenance, "compiler": compiler, "compiler_version": version,
        "flags": ["-std=c++17", "-O3", "-DNDEBUG"],
    }
    key = hashlib.sha256(json.dumps(build_info, sort_keys=True).encode()).hexdigest()
    target = Path("/tmp") / f"undecic-wall-stream-{key[:24]}"
    if not target.exists():
        fd, name = tempfile.mkstemp(prefix=target.name + ".build.", dir=target.parent)
        os.close(fd)
        temporary = Path(name)
        try:
            command = [
                compiler, *build_info["flags"], str(DIRECTORY / SOURCE_NAME[0]),
                "-o", str(temporary),
            ]
            subprocess.run(command, check=True, timeout=180)
            try:
                os.link(temporary, target)
            except FileExistsError:
                pass
        finally:
            temporary.unlink(missing_ok=True)
    build_info["cache_key_sha256"] = key
    build_info["executable"] = artifact(target)
    return target, build_info


def resolve_manifest_artifact(manifest_path: Path, entry: dict) -> Path:
    path = Path(entry.get("path", entry.get("name", "")))
    if not path.is_absolute():
        path = manifest_path.parent / path
    if not path.is_file() or digest(path) != entry["sha256"]:
        raise ValueError(f"preparation artifact is absent or changed: {path}")
    if path.stat().st_size != entry["bytes"]:
        raise ValueError(f"preparation artifact byte count changed: {path}")
    return path.resolve()


def validate_preparation(args: argparse.Namespace, input_info: dict) -> dict | None:
    if args.prepare_manifest is None:
        return None
    manifest_path = args.prepare_manifest.resolve()
    manifest = json.loads(manifest_path.read_bytes())
    required = {
        "coordinate_count": args.ambient, "source_degree": args.source_degree,
        "coefficient_degree": args.coefficient_degree, "prime": args.prime,
        "star_coordinate": args.coordinate,
    }
    for key, value in required.items():
        if manifest[key] != value:
            raise ValueError(f"preparation manifest disagrees on {key}")
    if args.mode == "pair":
        raise ValueError("prepare-manifest is for the production B/D coordinate star")
    entries = manifest["file"]
    # Verify the complete literal parent, including retained full source masks.
    for entry in entries.values():
        resolve_manifest_artifact(manifest_path, entry)
    for category in ("source_file", "input_file"):
        for entry in manifest.get(category, {}).values():
            resolve_manifest_artifact(manifest_path, entry)
    mapping = {
        "coefficient": "coefficient_binary",
        "row_basis": "row_mask" if args.mode == "B" else "column_mask",
        "column_basis": "column_mask",
    }
    for key, parent_key in mapping.items():
        parent_path = resolve_manifest_artifact(manifest_path, entries[parent_key])
        if str(parent_path) != input_info[key]["path"]:
            raise ValueError(f"physical {key} path differs from preparation manifest")
        if entries[parent_key]["sha256"] != input_info[key]["sha256"]:
            raise ValueError(f"physical {key} digest differs from preparation manifest")
    expected_rows = manifest["row_count"] if args.mode == "B" else manifest["column_count"]
    if input_info["row_basis"]["bytes"] != 8 * expected_rows:
        raise ValueError("row basis length differs from preparation manifest")
    if input_info["column_basis"]["bytes"] != 8 * manifest["column_count"]:
        raise ValueError("column basis length differs from preparation manifest")
    return {**artifact(manifest_path), "type": manifest.get("type"),
            "seed": manifest.get("seed"), "manifest": manifest}


def rss_bytes(pid: int) -> int | None:
    result = subprocess.run(
        ["ps", "-o", "rss=", "-p", str(pid)], capture_output=True, text=True,
        timeout=3, check=False,
    )
    text = result.stdout.strip()
    return int(text) * 1024 if text else None


def run_native(command: list[str], limit_seconds: float, limit_bytes: int) -> dict:
    # Temporary stdout/stderr avoids a pipe deadlock even on a verbose failure.
    with tempfile.TemporaryFile(mode="w+", dir="/tmp") as stdout, tempfile.TemporaryFile(
        mode="w+", dir="/tmp"
    ) as stderr:
        started = time.monotonic()
        process = subprocess.Popen(command, stdout=stdout, stderr=stderr)
        peak = 0
        sample_count = 0
        stop_reason = None
        try:
            while process.poll() is None:
                memory = rss_bytes(process.pid)
                if memory is not None:
                    peak = max(peak, memory)
                    sample_count += 1
                    if memory > limit_bytes:
                        stop_reason = "native RSS exceeded process peak budget"
                if time.monotonic() - started > limit_seconds:
                    stop_reason = "native construction exceeded time limit"
                if stop_reason:
                    process.terminate()
                    try:
                        process.wait(timeout=3)
                    except subprocess.TimeoutExpired:
                        process.kill()
                    break
                time.sleep(0.05)
            returncode = process.wait()
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
        elapsed = time.monotonic() - started
        stdout.seek(0)
        stderr.seek(0)
        return {
            "returncode": returncode, "stdout": stdout.read(), "stderr": stderr.read(),
            "stop_reason": stop_reason, "elapsed_seconds": elapsed,
            "observed_peak_rss_bytes": peak, "rss_sample_count": sample_count,
            "rss_sampling_seconds": 0.05,
            "process_limit_seconds": limit_seconds,
            "process_peak_budget_bytes": limit_bytes,
            "rss_budget_is_sampled_and_may_briefly_overshoot": True,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("B", "D", "pair"))
    parser.add_argument("--ambient", type=int, default=35)
    parser.add_argument("--source-degree", type=int, default=12)
    parser.add_argument("--coefficient-degree", type=int, default=11)
    parser.add_argument("--coordinate", type=int, default=0)
    parser.add_argument("--prime", type=int, default=251, choices=(251,))
    parser.add_argument("--row-basis", type=Path)
    parser.add_argument("--column-basis", type=Path)
    parser.add_argument("--coeff", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--prepare-manifest", type=Path)
    parser.add_argument("--timeout-seconds", type=float, default=300)
    parser.add_argument("--peak-budget-bytes", type=int, default=8 << 30)
    parser.add_argument("--build-only", action="store_true")
    args = parser.parse_args()
    if not 0 < args.timeout_seconds <= 300:
        parser.error("timeout must be positive and at most 300 seconds")
    if not 0 < args.peak_budget_bytes <= 8 << 30:
        parser.error("peak budget must be positive and at most 8 GiB")
    provenance = source_provenance()
    target, build_info = build(provenance)
    if args.build_only:
        print(target)
        return
    if not all((args.mode, args.row_basis, args.column_basis, args.coeff, args.output)):
        parser.error("mode, row-basis, column-basis, coeff, and output are required")
    output = args.output.resolve()
    report_path = (args.report or Path(str(output) + ".json")).resolve()
    if os.path.lexists(output) or os.path.lexists(report_path):
        raise FileExistsError("refusing to overwrite matrix output or construction report")
    if report_path == output:
        raise ValueError("report and matrix output must be different paths")
    input_info = {
        "row_basis": artifact(args.row_basis.resolve(), "<Q>"),
        "column_basis": artifact(args.column_basis.resolve(), "<Q>"),
        "coefficient": artifact(args.coeff.resolve(), "<QH>"),
    }
    for entry in input_info.values():
        if entry["path"] in (str(output), str(report_path)):
            raise ValueError("input paths must differ from matrix/report output paths")
    parent = validate_preparation(args, input_info)
    command = [
        str(target), "--mode", args.mode, "--ambient", str(args.ambient),
        "--source-degree", str(args.source_degree),
        "--coefficient-degree", str(args.coefficient_degree),
        "--coordinate", str(args.coordinate), "--prime", str(args.prime),
        "--row-basis", input_info["row_basis"]["path"],
        "--column-basis", input_info["column_basis"]["path"],
        "--coeff", input_info["coefficient"]["path"], "--output", str(output),
    ]
    outcome = run_native(command, args.timeout_seconds, args.peak_budget_bytes)
    report = {
        "status": "construction failed", "stage": "physical construction",
        "mode": args.mode, "ambient_dimension": args.ambient,
        "ambient": args.ambient,
        "source_degree": args.source_degree, "coefficient_degree": args.coefficient_degree,
        "coordinate": args.coordinate, "prime": args.prime,
        "working_directory": str(Path.cwd()), "command": command,
        **provenance, "build": build_info, "input": input_info,
        "coefficient_sha256": input_info["coefficient"]["sha256"],
        "row_basis_sha256": input_info["row_basis"]["sha256"],
        "column_basis_sha256": input_info["column_basis"]["sha256"],
        "constructor_cpp_sha256": provenance["source_sha256"]["undecic-wall-stream.cpp"],
        "constructor_wrapper_sha256": provenance["source_sha256"]["undecic-wall-stream.py"],
        "preparation_script_sha256": provenance["source_sha256"]["undecic-star-prepare.py"],
        "preparation": parent,
        "process": {key: value for key, value in outcome.items() if key != "stdout"},
    }
    if outcome["returncode"] == 0 and outcome["stop_reason"] is None:
        report.update(json.loads(outcome["stdout"]))
        report["output"] = artifact(output, "<IIH>")
        report["row_count"] = report["rows"]
        report["column_count"] = report["columns"]
        report["output_path"] = report["output"]["path"]
        report["output_sha256"] = report["output"]["sha256"]
        if report["output"]["bytes"] != report["matrix_bytes"]:
            raise ValueError("native output length differs from construction report")
        for entry in input_info.values():
            if digest(Path(entry["path"])) != entry["sha256"]:
                raise ValueError("physical input changed during construction")
    else:
        report["native_stdout"] = outcome["stdout"]
        if output.exists():
            report["published_output"] = artifact(output, "<IIH>")
    publish_json(report_path, report)
    print(json.dumps({"report": str(report_path), "status": report["status"]}))
    if outcome["returncode"] != 0 or outcome["stop_reason"] is not None:
        raise SystemExit(outcome["stop_reason"] or outcome["stderr"] or "constructor failed")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as error:
        print(f"undecic-wall-stream: {error}", file=sys.stderr)
        raise SystemExit(1)
