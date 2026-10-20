"""Build and run the bounded undecic exact PLUQ engine.

    uv run --no-project python <this.py> --build-only
    uv run --no-project python <this.py> --rows M --cols N --prime 251 \
        --input <triplet.bin> --output <rank.json> --factor-output <factor.f32>
    uv run --no-project python <this.py> --solve-certificate <rank.json> \
        --kernel-output <x.f32> --output <solve.json>

The native input is a headerless little-endian <IIH> triplet stream by default.
Only prime 251 and float32 storage are supported. Every dense array is bounded
by 3 GiB; every native stage by 300 seconds and sampled process RSS of 8 GiB.
The optional --max-matrix-bytes, --timeout-seconds, and --max-peak-bytes can
lower these limits, never raise them. Native peak RSS and sampled peak RSS are
recorded separately because a sampled monitor can miss short memory spikes.

The saved-factor solve writes X=U11^-1 U12. Its kernel basis is [-X; I] in
kernel_column_order. Rank-deficient PLUQ factors remain valid retained output.
"""

import hashlib
import json
import math
import os
from pathlib import Path
import shlex
import signal
import subprocess
import sys
import time


ARRAY_CAP = 3 << 30
PEAK_CAP = 8 << 30
TIMEOUT_CAP = 300
RSS_POLL_SECONDS = 0.1
ORIGIN_ENGINE_SHA256 = (
    "a636de0de438e201b12bc4be7905e4affa1d5ebdad2d58d409ddc7a1e86f1d07"
)
ORIGIN_WRAPPER_SHA256 = (
    "9ed40a6d6b3649a806afc2a49f171f5c5de9f5cb4d506a8761c6bcddf832e1cb"
)


def file_digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


class StageLimitError(RuntimeError):
    """A terminated stage, with the partial monitor record in ``report``."""

    def __init__(self, message, report):
        super().__init__(message)
        self.report = report


def run_limited(command, environment, timeout=TIMEOUT_CAP, peak_bytes=PEAK_CAP):
    """Run one process group and return its exit status and sampled RSS record.

    RSS is the native process's resident set, reported by macOS ``ps`` in KiB.
    Group termination also stops any subprocess it spawned. The native JSON's
    getrusage(RUSAGE_SELF) peak is a separate, nonsampled observation.
    """
    if not isinstance(timeout, (int, float)) or not math.isfinite(timeout):
        raise ValueError("stage timeout must be a finite number")
    if not 0 < timeout <= TIMEOUT_CAP:
        raise ValueError("stage timeout must be positive and at most 300 seconds")
    if type(peak_bytes) is not int or not 0 < peak_bytes <= PEAK_CAP:
        raise ValueError("process peak cap must be positive and at most 8 GiB")
    started = time.monotonic()
    process = subprocess.Popen(command, env=environment, start_new_session=True)
    peak = samples = 0
    stop_reason = None
    try:
        while True:
            # Sample even before the first poll, so short fixtures get a chance
            # to be observed. A process that has already exited has no ps row.
            sample = subprocess.run(
                ["ps", "-o", "rss=", "-p", str(process.pid)],
                capture_output=True, text=True, timeout=2,
            )
            if sample.returncode == 0 and sample.stdout.strip():
                resident = int(sample.stdout.strip()) * 1024
                peak = max(peak, resident)
                samples += 1
            elif sample.returncode not in (0, 1):
                raise RuntimeError(f"RSS monitor failed: {sample.stderr.strip()}")
            elapsed = time.monotonic() - started
            if peak > peak_bytes:
                stop_reason = f"native process exceeded RSS cap of {peak_bytes} bytes"
                break
            returncode = process.poll()
            if returncode is not None:
                if elapsed > timeout:
                    stop_reason = f"native process exceeded {timeout:g} seconds"
                break
            if elapsed >= timeout:
                stop_reason = f"native process exceeded {timeout:g} seconds"
                break
            time.sleep(min(RSS_POLL_SECONDS, timeout - elapsed))
    except BaseException:
        _kill_process_group(process)
        raise
    if stop_reason is not None:
        _kill_process_group(process)
    returncode = process.wait()
    report = {
        "returncode": returncode,
        "monitored_peak_resident_bytes": peak,
        "elapsed_seconds": time.monotonic() - started,
        "process_limit_seconds": timeout,
        "process_peak_byte_cap": peak_bytes,
        "rss_monitor": "ps -o rss= -p PID; KiB converted to bytes",
        "rss_sample_interval_seconds": RSS_POLL_SECONDS,
        "rss_sample_count": samples,
        "rss_monitor_scope": "native process; entire process group killed on stop",
        "rss_monitor_limit": "sampled observation may miss transient RSS peaks",
    }
    if stop_reason is not None:
        report["stop_reason"] = stop_reason
        raise StageLimitError(stop_reason + "; process group terminated", report)
    return report


def _kill_process_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait()


def source_manifest():
    wrapper = Path(__file__).resolve()
    source = wrapper.with_suffix(".cpp")
    origin_source = source.with_name("nonic-wall-rank-engine.cpp")
    origin_wrapper = wrapper.with_name("nonic-wall-rank-engine.py")
    if file_digest(origin_source) != ORIGIN_ENGINE_SHA256:
        raise RuntimeError("the recorded nonic rank source has changed")
    if file_digest(origin_wrapper) != ORIGIN_WRAPPER_SHA256:
        raise RuntimeError("the recorded nonic rank wrapper has changed")
    manifest = {
        "engine_source": {"path": str(source), "sha256": file_digest(source)},
        "wrapper": {"path": str(wrapper), "sha256": file_digest(wrapper)},
        "origin_engine_source": {
            "path": str(origin_source), "sha256": ORIGIN_ENGINE_SHA256,
        },
        "origin_wrapper": {
            "path": str(origin_wrapper), "sha256": ORIGIN_WRAPPER_SHA256,
        },
    }
    return manifest


def build_engine(manifest):
    cache_key = hashlib.sha256(json.dumps(
        {key: value["sha256"] for key, value in manifest.items()},
        sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()
    target = Path("/tmp") / f"undecic-wall-rank-engine-{cache_key[:20]}"
    if not target.exists():
        config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
        flags = []
        for option in ("--cflags", "--libs", "--blas-libs"):
            flags.extend(shlex.split(subprocess.check_output([config, option], text=True)))
        temporary = target.with_name(target.name + f".build.{os.getpid()}")
        try:
            subprocess.run([
                "clang++", "-std=c++17", "-O3", "-DNDEBUG",
                "-Wno-deprecated-declarations", manifest["engine_source"]["path"],
                "-o", str(temporary), *flags, "-framework", "Accelerate",
            ], check=True, timeout=180)
            temporary.replace(target)
        finally:
            temporary.unlink(missing_ok=True)
    return target, cache_key


def _integer(value, label):
    if type(value) is not int or value < 0:
        raise ValueError(f"{label} must be a nonnegative integer")
    return value


def _digest(value, label):
    if not isinstance(value, str) or len(value) != 64:
        raise ValueError(f"{label} is not a SHA256 digest")
    if any(c not in "0123456789abcdef" for c in value):
        raise ValueError(f"{label} is not a lowercase SHA256 digest")
    return value


def _parent_path(parent, value):
    path = Path(value)
    if not path.is_absolute():
        path = Path(parent["working_directory"]) / path
    return path.resolve()


def validate_parent(parent, manifest):
    """Validate the exact factor certificate before native factor reuse."""
    if parent["status"] != "exact_rank_and_ordered_minor":
        raise ValueError("solve requires an exact rank certificate")
    rows = _integer(parent["rows"], "rows")
    cols = _integer(parent["cols"], "cols")
    rank = _integer(parent["rank"], "rank")
    if max(rows, cols) > (1 << 32) - 1 or rank > min(rows, cols):
        raise ValueError("invalid parent matrix dimensions or rank")
    if parent["prime"] != 251 or parent["field_storage"] != "float":
        raise ValueError("solve requires prime 251 and float32 storage")
    matrix_bytes = rows * cols * 4
    if matrix_bytes > ARRAY_CAP or parent["matrix_bytes"] != matrix_bytes:
        raise ValueError("parent matrix allocation is inconsistent or above 3 GiB")
    factor = parent["factorization"]
    if (factor["rows"], factor["cols"], factor["byte_count"]) != (rows, cols, matrix_bytes):
        raise ValueError("factor and rank certificate dimensions disagree")
    if factor["format"] != "float32-le-row-major":
        raise ValueError("factor format must be float32-le-row-major")
    for label, size in (("row_order", rows), ("column_order", cols)):
        order = factor[label]
        if any(type(index) is not int for index in order) or sorted(order) != list(range(size)):
            raise ValueError(f"factor {label} permutation is invalid")
    minor = parent["minor"]
    if (minor["size"] != rank or minor["index_base"] != 0
            or minor["order"] != "factorization_order_not_sorted"
            or minor["row_index"] != factor["row_order"][:rank]
            or minor["column_index"] != factor["column_order"][:rank]):
        raise ValueError("parent ordered minor disagrees with its factor permutation")
    diagonal = minor["upper_diagonal_mod_prime"]
    if len(diagonal) != rank or any(type(v) is not int or not 0 < v < 251 for v in diagonal):
        raise ValueError("parent pivot diagonal is invalid")
    determinant = 1
    for value in diagonal:
        determinant = determinant * value % 251
    if minor["determinant_mod_prime"] != determinant:
        raise ValueError("parent pivot product disagrees with its minor determinant")
    metadata = parent["metadata"]
    for key, component in (
        ("engine_source_sha256", "engine_source"),
        ("wrapper_sha256", "wrapper"),
        ("origin_engine_source_sha256", "origin_engine_source"),
        ("origin_wrapper_sha256", "origin_wrapper"),
    ):
        if metadata.get(key) != manifest[component]["sha256"]:
            raise ValueError(f"parent {key} does not match this engine configuration")
    if parent.get("source_provenance") != manifest:
        raise ValueError("parent source manifest does not match the current sources")
    factor_path = _parent_path(parent, factor["path"])
    _digest(factor["sha256"], "factor SHA256")
    if factor_path.stat().st_size != matrix_bytes:
        raise ValueError("factor file length disagrees with the parent certificate")
    # Native streaming read verifies the full factor digest without a second
    # factor buffer. The literal B input is checked here before factor reuse.
    input_path = _parent_path(parent, parent["input_path"])
    if file_digest(input_path) != _digest(parent["input_sha256"], "physical input SHA256"):
        raise ValueError("physical input changed after its rank certificate")
    return factor_path


def write_report(path, report):
    temporary = path.with_name(path.name + f".wrapper.{os.getpid()}")
    try:
        temporary.write_text(json.dumps(report, indent=2) + "\n")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    argument = sys.argv[1:]

    def extract(option):
        if argument.count(option) > 1:
            raise ValueError(f"repeated option: {option}")
        if option not in argument:
            return None
        index = argument.index(option)
        if index + 1 == len(argument):
            raise ValueError(f"missing value for {option}")
        value = argument[index + 1]
        del argument[index:index + 2]
        return value

    timeout = int(extract("--timeout-seconds") or TIMEOUT_CAP)
    peak_bytes = int(extract("--max-peak-bytes") or PEAK_CAP)
    array_cap = int(extract("--max-matrix-bytes") or ARRAY_CAP)
    if not 1 <= timeout <= TIMEOUT_CAP:
        raise ValueError("process limit must be between 1 and 300 seconds")
    if not 1 <= peak_bytes <= PEAK_CAP:
        raise ValueError("process peak cap must be positive and at most 8 GiB")
    if not 1 <= array_cap <= ARRAY_CAP:
        raise ValueError("matrix byte cap must be positive and at most 3 GiB")
    manifest = source_manifest()
    target, cache_key = build_engine(manifest)
    if argument == ["--build-only"]:
        print(target)
        return
    if "--build-only" in argument:
        raise ValueError("--build-only cannot be combined with native arguments")
    certificate_path = extract("--solve-certificate")
    parent = None
    certificate_bytes = None
    metadata_flags = {
        "--seed": "coefficient_seed",
        "--source-sha256": "constructor_sha256",
        "--coefficient-sha256": "coefficient_sha256",
        "--row-basis-sha256": "row_basis_sha256",
        "--column-basis-sha256": "column_basis_sha256",
    }
    for option in (
        "--engine-sha256", "--wrapper-sha256",
        "--origin-engine-sha256", "--origin-wrapper-sha256",
        "--factor-certificate-sha256", "--solve-factor", "--factor-rank",
        "--factor-sha256",
    ):
        if option in argument:
            raise ValueError(f"{option} is supplied only by this wrapper")
    if certificate_path:
        forbidden = ("--rows", "--cols", "--prime", "--input", "--factor-output", *metadata_flags)
        if any(option in argument for option in forbidden):
            raise ValueError("solve-certificate supplies its own matrix, factor, and provenance")
        certificate_path = Path(certificate_path).resolve()
        certificate_bytes = certificate_path.read_bytes()
        parent = json.loads(certificate_bytes)
        factor_path = validate_parent(parent, manifest)
        argument += [
            "--solve-factor", "--input", str(factor_path),
            "--rows", str(parent["rows"]), "--cols", str(parent["cols"]),
            "--prime", str(parent["prime"]), "--factor-rank", str(parent["rank"]),
            "--factor-sha256", parent["factorization"]["sha256"],
            "--factor-certificate-sha256", hashlib.sha256(certificate_bytes).hexdigest(),
        ]
        for flag, key in metadata_flags.items():
            if key in parent["metadata"]:
                argument += [flag, parent["metadata"][key]]
    output_path = None
    output_paths = []
    for flag in ("--output", "--factor-output", "--kernel-output"):
        if argument.count(flag) > 1:
            raise ValueError(f"repeated option: {flag}")
        if flag in argument:
            index = argument.index(flag)
            if index + 1 == len(argument):
                raise ValueError(f"missing value for {flag}")
            path = Path(argument[index + 1]).resolve()
            if path.exists():
                raise ValueError(f"output already exists; retained artifact must be preserved: {path}")
            output_paths.append(path)
            if flag == "--output":
                output_path = path
    if len(set(output_paths)) != len(output_paths):
        raise ValueError("certificate and raw output paths must be distinct")
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    command = [str(target), *argument, "--max-matrix-bytes", str(array_cap)]
    for flag, component in (
        ("--engine-sha256", "engine_source"),
        ("--wrapper-sha256", "wrapper"),
        ("--origin-engine-sha256", "origin_engine_source"),
        ("--origin-wrapper-sha256", "origin_wrapper"),
    ):
        command += [flag, manifest[component]["sha256"]]
    failure = None
    try:
        monitor = run_limited(command, environment, timeout, peak_bytes)
    except StageLimitError as error:
        monitor = error.report
        failure = str(error)
    if output_path is not None:
        if monitor["returncode"] == 0 and failure is None:
            report = json.loads(output_path.read_bytes())
        else:
            report = {
                "status": "native_stage_stopped" if failure else "native_stage_failed",
                "failure": failure or f"native process exited with status {monitor['returncode']}",
                "native_peak_resident_bytes": None,
            }
        report["working_directory"] = str(Path.cwd())
        report["source_provenance"] = manifest
        report["compile_cache_key"] = cache_key
        report["wrapper_sha256"] = manifest["wrapper"]["sha256"]
        report["engine_source_sha256"] = manifest["engine_source"]["sha256"]
        report["matrix_byte_cap"] = array_cap
        report.update(monitor)
        if "peak_resident_bytes" in report:
            report["native_peak_resident_bytes"] = report["peak_resident_bytes"]
            report["native_peak_source"] = "getrusage(RUSAGE_SELF).ru_maxrss; macOS bytes"
        if parent is not None:
            report["factor_certificate"] = str(certificate_path)
            report["factor_certificate_sha256"] = hashlib.sha256(certificate_bytes).hexdigest()
            report["coefficient_provenance"] = parent.get("metadata", {})
            report["physical_input_sha256"] = parent["input_sha256"]
            report["kernel_column_order"] = parent["factorization"]["column_order"]
            report["pivot_row_order"] = parent["factorization"]["row_order"]
        write_report(output_path, report)
    if failure:
        raise RuntimeError(failure)
    raise SystemExit(monitor["returncode"])


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-wall-rank-engine: {error}") from error
