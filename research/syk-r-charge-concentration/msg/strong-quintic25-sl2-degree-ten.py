#!/usr/bin/env python3
"""Build by default; run the fixed physical recipe only with a reviewed contract.

Use ``uv run <this-file> --build-only`` to compile without invoking the generator.
Execution is a separate, explicit mode. There is no output override, resume,
candidate retry, alternative prime, or automatic rebuild in execution mode.
"""

from __future__ import annotations

import argparse
import codecs
from contextlib import contextmanager
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import re
import selectors
import signal
import struct
import subprocess
import sys
import tempfile
import time
from typing import Any, Callable


MSG = Path(__file__).resolve().parent
UNIT = MSG.parent
PREFIX = "strong-quintic25-sl2-degree-ten"
PLAN_MD = MSG / f"{PREFIX}-plan.md"
PLAN_JSON = MSG / f"{PREFIX}-plan.json"
CONTRACT_JSON = MSG / f"{PREFIX}-execution-contract.json"
ARTIFACT = MSG / f"{PREFIX}-artifact"
RUN_RECORD = MSG / f"{PREFIX}-run.json"
RUN_LOG = MSG / f"{PREFIX}-run.log"
BUILD_BINARY_RELATIVE = f"../work/{PREFIX}-build/generator"
BUILD_RECORD_RELATIVE = f"../work/{PREFIX}-build/build-record.json"
BINARY = (MSG / BUILD_BINARY_RELATIVE).resolve()
BUILD_RECORD = (MSG / BUILD_RECORD_RELATIVE).resolve()
COMPILER = "/usr/bin/clang++"
FLAGS = [
    "-O3", "-std=c++20", "-Wall", "-Wextra", "-Wpedantic", "-Werror",
    "-fno-fast-math", "-ffp-contract=off", "-pthread",
]
SOURCE_NAMES = (
    f"{PREFIX}-backend.hpp", f"{PREFIX}-shake.hpp", f"{PREFIX}-projector.hpp",
    f"{PREFIX}.cpp", f"{PREFIX}.py",
)
FROZEN_PLAN = {
    "mdhash": "7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3",
    "jsonhash": "cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549",
}
FROZEN_INPUT = {
    "strong-quintic25-sl2-character-count.json":
        "9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99",
    "strong-quintic25-sl2-product-plan.json":
        "990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72",
    "strong-quintic25-sl2-degree-five.md":
        "499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522",
    "strong-quintic25-sl2-degree-five-review.md":
        "37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d",
    "strong-quintic25-sl2-degree-five-certificate.json":
        "1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c",
    "strong-quintic25-sl2-degree-five-input.txt":
        "df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59",
    "../input/upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md":
        "cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3",
    "../input/upstream/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md":
        "57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8",
}
COEFFICIENT_INPUT = MSG / "strong-quintic25-sl2-degree-five-input.txt"
COEFFICIENT_HASH = "67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af"
FREE_COORDINATES = (1333, 1369, 1376, 1391, 1393)
HASH_PATTERN = re.compile(r"[0-9a-f]{64}\Z")
HEARTBEAT_SECONDS = 20.0


class RunnerError(RuntimeError):
    pass


class TerminationRequested(Exception):
    def __init__(self, signum: int) -> None:
        self.signum = signum
        super().__init__(f"Runner received signal {signum}")


class DeferredTermination:
    """Defer SIGTERM until the newly launched child has an owned handle."""

    def __init__(self) -> None:
        self.signum: int | None = None

    def request(self, signum: int, _frame: Any) -> None:
        self.signum = signum

    def check(self) -> None:
        if self.signum is not None:
            raise TerminationRequested(self.signum)


@contextmanager
def deferred_sigterm():
    request = DeferredTermination()
    previous = signal.signal(signal.SIGTERM, request.request)
    try:
        yield request
    finally:
        signal.signal(signal.SIGTERM, previous)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def sha256_file(path: Path, tick: Callable[[], None] | None = None) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        while chunk := source.read(4 * 1024 * 1024):
            digest.update(chunk)
            if tick is not None:
                tick()
    return digest.hexdigest()


def load_object(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as source:
        value = json.load(source)
    if not isinstance(value, dict):
        raise RunnerError(f"Expected a JSON object: {path}")
    return value


def write_exclusive_json(path: Path, value: dict[str, Any]) -> None:
    with path.open("x", encoding="utf-8") as target:
        json.dump(value, target, indent=2)
        target.write("\n")
        target.flush()
        os.fsync(target.fileno())


def replace_json(path: Path, value: dict[str, Any]) -> None:
    # Only records already owned by this runner are replaced, never certificates.
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent,
        prefix=f".{path.name}.", suffix=".tmp", delete=False,
    ) as target:
        temporary = Path(target.name)
        json.dump(value, target, indent=2)
        target.write("\n")
        target.flush()
        os.fsync(target.fileno())
    os.replace(temporary, path)


def relative_input_path(name: str) -> Path:
    relative = Path(name)
    result = (MSG / relative).resolve()
    if relative.is_absolute() or not result.is_relative_to(UNIT):
        raise RunnerError(f"Input binding leaves the research unit: {name}")
    return result


def verify_hash(path: Path, expected: str) -> str:
    if not isinstance(expected, str) or HASH_PATTERN.fullmatch(expected) is None:
        raise RunnerError(f"Malformed SHA256 binding: {path}")
    actual = sha256_file(path)
    if actual != expected:
        raise RunnerError(f"SHA256 mismatch: {path}")
    return actual


def verify_frozen_input() -> dict[str, Any]:
    verify_hash(PLAN_MD, FROZEN_PLAN["mdhash"])
    verify_hash(PLAN_JSON, FROZEN_PLAN["jsonhash"])
    for name, digest in FROZEN_INPUT.items():
        verify_hash(relative_input_path(name), digest)
    return load_object(PLAN_JSON)


def source_hashes() -> dict[str, str]:
    return {name: sha256_file(MSG / name) for name in SOURCE_NAMES}


def refuse_existing_run() -> None:
    for path in (ARTIFACT, RUN_RECORD, RUN_LOG):
        if path.exists() or path.is_symlink():
            raise RunnerError(f"Existing fixed-run path; no resume or retry: {path}")


def build_only() -> int:
    refuse_existing_run()
    verify_frozen_input()  # Hash input bytes; do not parse any C coefficient.
    before = source_hashes()
    BINARY.parent.mkdir(parents=True, exist_ok=True)
    version = subprocess.run(
        [COMPILER, "--version"], check=True, capture_output=True, text=True,
    ).stdout.strip()
    command = [COMPILER, *FLAGS, str(MSG / f"{PREFIX}.cpp"), "-o", str(BINARY)]
    print("Build only: compiling the generator; it will not be invoked.", flush=True)
    subprocess.run(command, check=True, cwd=MSG)
    after = source_hashes()
    if before != after:
        raise RunnerError("Source changed while compiling; no build record accepted")
    verify_frozen_input()
    record = {
        "status": "built_without_generator_invocation",
        "created_utc": utc_now(),
        "compiler": COMPILER,
        "compiler_version": version,
        "flags": FLAGS,
        "command": command,
        "build_platform": {"system": platform.system(), "machine": platform.machine()},
        "source_sha256": after,
        "input_sha256": FROZEN_INPUT,
        "frozen_plan_sha256": FROZEN_PLAN,
        "binary_relative_from_msg": BUILD_BINARY_RELATIVE,
        "build_record_relative_from_msg": BUILD_RECORD_RELATIVE,
        "binary_sha256": sha256_file(BINARY),
        "generator_invoked": False,
    }
    replace_json(BUILD_RECORD, record)
    print(json.dumps({
        "status": record["status"], "build_record": str(BUILD_RECORD),
        "build_record_sha256": sha256_file(BUILD_RECORD),
        "binary_sha256": record["binary_sha256"],
    }), flush=True)
    return 0


def verify_contract(reviewed_hash: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    if platform.system() != "Darwin" or platform.machine() != "arm64":
        raise RunnerError("The fixed physical run requires Darwin arm64")
    verify_hash(CONTRACT_JSON, reviewed_hash)
    contract = load_object(CONTRACT_JSON)
    plan = verify_frozen_input()
    if contract.get("frozen_plan_sha256") != FROZEN_PLAN:
        raise RunnerError("Contract does not bind the frozen Markdown and JSON plans")
    sources = contract.get("source_sha256")
    if not isinstance(sources, dict):
        raise RunnerError("Contract lacks source_sha256")
    current_sources = source_hashes()
    for name, digest in current_sources.items():
        if sources.get(name) != digest:
            raise RunnerError(f"Contract source binding missing or changed: {name}")
    for name, digest in sources.items():
        if not isinstance(name, str) or Path(name).name != name:
            raise RunnerError("Contract source keys must be basenames")
        verify_hash(MSG / name, digest)
    inputs = contract.get("input_sha256")
    if not isinstance(inputs, dict):
        raise RunnerError("Contract lacks input_sha256")
    for name, digest in FROZEN_INPUT.items():
        if inputs.get(name) != digest:
            raise RunnerError(f"Contract input binding missing or changed: {name}")
    for name, digest in inputs.items():
        verify_hash(relative_input_path(name), digest)
    build = contract.get("build")
    if not isinstance(build, dict):
        raise RunnerError("Contract lacks the fixed build description")
    for key, expected in {
        "compiler": COMPILER, "flags": FLAGS,
        "binary_relative_from_msg": BUILD_BINARY_RELATIVE,
        "build_record_relative_from_msg": BUILD_RECORD_RELATIVE,
    }.items():
        if build.get(key) != expected:
            raise RunnerError(f"Contract build mismatch: {key}")
    binary_hash = verify_hash(BINARY, build.get("binary_sha256"))
    if "build_record_sha256" in build:
        verify_hash(BUILD_RECORD, build["build_record_sha256"])
    record = load_object(BUILD_RECORD)
    if record.get("status") != "built_without_generator_invocation" or record.get("generator_invoked") is not False:
        raise RunnerError("Build record does not attest a build-only invocation")
    for key, expected in {
        "compiler": COMPILER, "flags": FLAGS, "source_sha256": current_sources,
        "input_sha256": FROZEN_INPUT, "frozen_plan_sha256": FROZEN_PLAN,
        "binary_relative_from_msg": BUILD_BINARY_RELATIVE,
        "build_record_relative_from_msg": BUILD_RECORD_RELATIVE,
        "binary_sha256": binary_hash,
        "build_platform": {"system": "Darwin", "machine": "arm64"},
    }.items():
        if record.get(key) != expected:
            raise RunnerError(f"Build record mismatch: {key}")
    if not os.access(BINARY, os.X_OK):
        raise RunnerError("Bound generator binary is not executable")
    return contract, plan, record


def check_coefficient_import() -> dict[str, Any]:
    """Parse only the accepted C prefix, and only after explicit execution checks."""
    coefficients: list[int] = []
    previous: tuple[int, ...] | None = None
    with COEFFICIENT_INPUT.open(encoding="ascii") as source:
        if source.readline().strip() != "QUINTIC25_FIXED_DEGREE_FIVE_V1":
            raise RunnerError("Accepted C input has an unexpected magic line")
        if source.readline().split() != ["65521"]:
            raise RunnerError("Accepted C input has an unexpected prime")
        if source.readline().split() != ["1394"]:
            raise RunnerError("Accepted C input has an unexpected coefficient count")
        for _ in range(1394):
            fields = source.readline().split()
            if len(fields) != 2:
                raise RunnerError("Malformed accepted C mask/coefficient row")
            mask, coefficient = map(int, fields)
            if not 0 <= mask < (1 << 25) or mask.bit_count() != 5:
                raise RunnerError("Accepted C mask is not a five-subset")
            indices = tuple(i for i in range(25) if mask & (1 << i))
            if sum(indices) != 60 or (previous is not None and indices <= previous):
                raise RunnerError("Accepted C row violates weight or lexicographic order")
            if not 0 <= coefficient < 65521:
                raise RunnerError("Accepted C coefficient is not canonical")
            coefficients.append(coefficient)
            previous = indices
        # Later degree-five material is intentionally not parsed or replayed.
    digest = hashlib.sha256(b"".join(struct.pack("<I", c) for c in coefficients)).hexdigest()
    if digest != COEFFICIENT_HASH:
        raise RunnerError("Accepted C canonical coefficient hash mismatch")
    if any(coefficients[index] != 1 for index in FREE_COORDINATES):
        raise RunnerError("Accepted C does not have the fixed all-ones free coordinates")
    return {
        "coefficient_count": 1394, "canonical_uint32_little_endian_sha256": digest,
        "free_coordinates": list(FREE_COORDINATES), "free_coordinate_values": [1] * 5,
    }


class LiveLog:
    def __init__(self, stream: Any, started: float) -> None:
        self.stream = stream
        self.started = started
        self.last_heartbeat = time.monotonic()
        self.phase = "generator"

    def emit(self, data: bytes) -> None:
        self.stream.write(data)
        sys.stdout.write(data.decode("utf-8", errors="replace"))
        sys.stdout.flush()

    def heartbeat(self) -> None:
        now = time.monotonic()
        if now - self.last_heartbeat >= HEARTBEAT_SECONDS:
            self.emit(("\n" + json.dumps({
                "event": "runner_heartbeat", "phase": self.phase,
                "elapsed_seconds": round(now - self.started, 1), "utc": utc_now(),
            }) + "\n").encode())
            self.last_heartbeat = now


def stream_process(
    process: subprocess.Popen[bytes], live: LiveLog, termination: DeferredTermination,
) -> int:
    # Reads are nonblocking byte reads; a partial line cannot suppress heartbeat.
    selector = selectors.DefaultSelector()
    decoders: dict[int, Any] = {}
    try:
        for pipe in (process.stdout, process.stderr):
            assert pipe is not None
            os.set_blocking(pipe.fileno(), False)
            selector.register(pipe, selectors.EVENT_READ)
            decoders[pipe.fileno()] = codecs.getincrementaldecoder("utf-8")("replace")
        while selector.get_map() or process.poll() is None:
            termination.check()
            events = selector.select(timeout=1.0)
            for key, _ in events:
                pipe = key.fileobj
                try:
                    chunk = os.read(pipe.fileno(), 65536)
                except BlockingIOError:
                    continue
                decoder = decoders[pipe.fileno()]
                if not chunk:
                    tail = decoder.decode(b"", final=True)
                    if tail:
                        sys.stdout.write(tail)
                        sys.stdout.flush()
                    selector.unregister(pipe)
                    pipe.close()
                else:
                    live.stream.write(chunk)
                    sys.stdout.write(decoder.decode(chunk))
                    sys.stdout.flush()
            live.heartbeat()
        termination.check()
        return process.wait()
    finally:
        selector.close()
        for pipe in (process.stdout, process.stderr):
            if pipe is not None and not pipe.closed:
                pipe.close()


def terminate_process(process: subprocess.Popen[bytes]) -> None:
    if process.poll() is not None:
        return
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.wait()


def _same_value(actual: Any, expected: Any) -> bool:
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(
            _same_value(a, b) for a, b in zip(actual, expected)
        )
    return actual == expected


def _expect(record: dict[str, Any], field: str, expected: Any, context: str) -> None:
    if field not in record or not _same_value(record[field], expected):
        raise RunnerError(f"{context}: unexpected {field}")


def _integer(
    record: dict[str, Any], field: str, context: str, minimum: int = 0,
    maximum: int | None = None,
) -> int:
    value = record.get(field)
    if type(value) is not int or value < minimum or (maximum is not None and value > maximum):
        raise RunnerError(f"{context}: invalid integer {field}")
    return value


def _nonnegative_time(record: dict[str, Any], field: str, context: str) -> float:
    value = record.get(field)
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise RunnerError(f"{context}: invalid time {field}")
    return float(value)


def validate_archive_structure(
    directory: Path, plan: dict[str, Any], contract: dict[str, Any], *, success: bool,
) -> dict[str, Any]:
    """Validate completed-file structure only; never read a physical binary entry.

    The caller has already hash-verified the fixed plan and contract. The same
    gate also recognizes the completed descending prefix ending at a zero
    determinant. A runtime-error archive may contain partial files and is
    preserved without being labelled structurally complete.
    """
    if directory.is_symlink() or not directory.is_dir():
        raise RunnerError("Completed generator archive is not an ordinary directory")
    planned = sorted(plan["block"], key=lambda item: item["spin"], reverse=True)
    if [item["spin"] for item in planned] != [75, *range(73, -1, -1)]:
        raise RunnerError("The bound plan does not describe the fixed 75-spin order")
    prime = plan["prime"]
    _expect(plan, "prime", 65521, "bound plan")
    _expect(plan, "coefficient_tuple", [1] * 5, "bound plan")
    candidate_total = sum(item["required_quotient_rank"] for item in planned)
    rank_target = sum((2 * item["spin"] + 1) * item["required_quotient_rank"] for item in planned)
    _expect(plan["cost"], "candidate_vectors", candidate_total, "bound plan cost")
    _expect(plan["cost"], "physical_rank_target", rank_target, "bound plan cost")
    summary = load_object(directory / "generator-certificate.json")
    context = "generator summary"
    for field, expected in {
        "status": "all-required-determinants-nonzero" if success else "zero-determinant-stop",
        "error": "" if success else "No later block was generated",
        "prime": prime,
        "coefficient_tuple": plan["coefficient_tuple"],
        "candidate_seed": plan["candidate_recipe"]["seed_ascii"],
        "processing_order": "descending75,73,...,0",
        "backend": contract["execution_recipe"]["backend"],
        "backend_workers": contract["execution_recipe"]["workers"],
        "projector_batch": contract["execution_recipe"]["projector_batch"],
        "SmallRow_bytes": 52,
        "required_physical_rank": rank_target,
    }.items():
        _expect(summary, field, expected, context)
    completed = _integer(summary, "completed_blocks", context, 1, 75)
    if success and completed != 75:
        raise RunnerError("Successful generator summary omits a required block")
    blocks = planned[:completed]
    names = [f"spin-{item['spin']:03d}" for item in blocks]
    _expect(summary, "block_record", [name + ".json" for name in names], context)
    _expect(summary, "last_spin", blocks[-1]["spin"], context)
    _expect(summary, "last_phase", "spin-determinant-nonzero" if success else "spin-determinant-zero-stop", context)
    _integer(summary, "basis_index_operator_allocated_bytes", context,
             contract["memory_bytes"]["basis_total_payload"])
    _integer(summary, "operator_nonzero_entries", context)
    _nonnegative_time(summary, "elapsed_seconds", context)
    summary_rss = _integer(summary, "peak_rss_bytes", context)
    expected_files = {"generator-certificate.json"}
    expected_sizes: dict[str, int] = {}
    weights = {item["spin"]: item["raw_weight_dimension"] for item in planned}
    weights[74] = 1
    totals = {
        "projector_and_EH_sparse_updates": 0,
        "projector_scalar_updates": 0,
        "sparse_image_updates": 0,
        "full_gram_multiply_accumulates": 0,
    }
    weighted_rank = 0
    completed_candidates = 0
    for position, (item, name) in enumerate(zip(blocks, names)):
        j = item["spin"]
        w = item["raw_weight_dimension"]
        n = item["required_quotient_rank"]
        record = load_object(directory / (name + ".json"))
        expected_files.add(name + ".json")
        for field, expected in {
            "spin": j, "raw_weight_dimension": w,
            "source_multiplicity": item["multiplicity"],
            "incoming_multiplicity": item["incoming_multiplicity"],
            "required_quotient_rank": n, "candidate_count": n,
            "highest_weight_all_entries_checked": True,
            "physical_kernel_symmetry_checked": True, "Gram_symmetry_checked": True,
        }.items():
            _expect(record, field, expected, name)
        zero_last = not success and position == completed - 1
        determinant = _integer(record, "determinant_mod_65521", name,
                               0 if zero_last else 1, 0 if zero_last else prime - 1)
        if zero_last:
            pivot_count = _integer(record, "first_zero_pivot_column", name, 0, n - 1)
            _expect(record, "rank_certified", None, name)
        else:
            pivot_count = n
            _expect(record, "first_zero_pivot_column", -1, name)
            _expect(record, "rank_certified", n, name)
            weighted_rank += (2 * j + 1) * n
        pivot_rows, pivot_values = record.get("pivot_rows"), record.get("pivot_values")
        if (not isinstance(pivot_rows, list) or not isinstance(pivot_values, list)
                or len(pivot_rows) != pivot_count or len(pivot_values) != pivot_count):
            raise RunnerError(f"{name}: incomplete pivot metadata")
        pivot_product = 1
        for k, (row, value) in enumerate(zip(pivot_rows, pivot_values)):
            if type(row) is not int or not k <= row < n or type(value) is not int or not 1 <= value < prime:
                raise RunnerError(f"{name}: noncanonical pivot metadata")
            pivot_product = pivot_product * value * (-1 if row != k else 1) % prime
        if not zero_last and pivot_product != determinant:
            raise RunnerError(f"{name}: determinant disagrees with retained pivot metadata")
        nnz = _integer(record, "kernel_nnz", name, 0, min(273 * w, w * w))
        max_row = _integer(record, "kernel_max_row_nnz", name, 0, min(273, w))
        if nnz > w * max_row or max_row > nnz:
            raise RunnerError(f"{name}: inconsistent sparse-kernel counts")
        _expect(record, "kernel_support_pair_checks", w * plan["degree_five_import"]["observed_modular_support"], name)
        _integer(record, "kernel_allocated_bytes", name, 8 * min(273 * w, w * w) + 4 * (w + 1))
        updates = _integer(record, "projector_and_EH_sparse_updates", name, 0,
                           n * (item["projector_updates_per_candidate_upper"] + 10 * w))
        scalar = n * sum(weights[t] for t in range(j, 76))
        _expect(record, "projector_scalar_updates", scalar, name)
        _integer(record, "peak_projector_workspace_bytes", name)
        _expect(record, "sparse_image_updates", nnz * n, name)
        _expect(record, "full_gram_multiply_accumulates", w * n * n, name)
        _nonnegative_time(record, "elapsed_seconds", name)
        _integer(record, "process_peak_rss_bytes", name, 0, summary_rss)
        totals["projector_and_EH_sparse_updates"] += updates
        totals["projector_scalar_updates"] += scalar
        totals["sparse_image_updates"] += nnz * n
        totals["full_gram_multiply_accumulates"] += w * n * n
        completed_candidates += n
        for suffix, size in {
            "-mask.u32le": 4 * w,
            "-H.u32le": 4 * w * n,
            "-Gram-upper.u32le": 4 * n * (n + 1) // 2,
        }.items():
            expected_sizes[name + suffix] = size
            expected_files.add(name + suffix)
    _expect(summary, "certified_physical_rank_lower_bound", weighted_rank, context)
    for field, total in totals.items():
        _expect(summary, field, total, context)
    entries = list(directory.iterdir())
    if any(path.is_symlink() or not path.is_file() for path in entries):
        raise RunnerError("Completed archive contains a symlink or non-file entry")
    if {path.name for path in entries} != expected_files:
        raise RunnerError("Completed archive file coverage differs from its prescribed block prefix")
    for name, size in expected_sizes.items():
        if (directory / name).stat().st_size != size:
            raise RunnerError(f"Completed archive file has an incorrect byte length: {name}")
    binary_bytes = sum(expected_sizes.values())
    if success:
        if completed_candidates != candidate_total or weighted_rank != rank_target:
            raise RunnerError("Successful completed-block totals differ from the bound plan")
        if binary_bytes != contract["memory_bytes"]["complete_binary_archive_bytes"]:
            raise RunnerError("Successful binary archive total differs from the bound contract")
    return {
        "status": "passed", "scope": "metadata, exact file coverage and byte lengths only; no physical arithmetic replay",
        "mode": "complete-success" if success else "zero-determinant-prefix",
        "completed_blocks": completed, "completed_candidates": completed_candidates,
        "certified_physical_rank_lower_bound": weighted_rank,
        "generator_file_count": len(expected_files), "binary_archive_bytes": binary_bytes,
    }


def archive_index(
    record: dict[str, Any], contract: dict[str, Any], plan: dict[str, Any], live: LiveLog,
) -> dict[str, Any] | None:
    if not ARTIFACT.exists():
        if record["subprocess_returncode"] == 0:
            raise RunnerError("Generator reported success without the fixed artifact directory")
        return None
    if ARTIFACT.is_symlink() or not ARTIFACT.is_dir():
        raise RunnerError("Generator artifact path is not an ordinary directory")
    index_path = ARTIFACT / "certificate-index.json"
    if index_path.exists() or index_path.is_symlink():
        raise RunnerError("Generator occupied the runner's reserved certificate-index.json")
    live.phase = "artifact_hashing"
    files: dict[str, Any] = {}
    for path in sorted(ARTIFACT.rglob("*")):
        if path.is_symlink():
            raise RunnerError(f"Artifact contains an unexpected symlink: {path}")
        if path.is_file():
            files[path.relative_to(ARTIFACT).as_posix()] = {
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path, live.heartbeat),
            }
            live.heartbeat()
    index = {
        "status": record["status"], "subprocess_returncode": record["subprocess_returncode"],
        "created_utc": utc_now(), "complete_generator_success": record["status"] == "generator_success",
        "structural_validation": record.get("structural_validation"),
        "review_status": "Physical certificate has not been independently reviewed by this runner",
        "contract_sha256": record["contract_sha256"],
        "source_sha256": contract["source_sha256"], "input_sha256": contract["input_sha256"],
        "frozen_plan_sha256": FROZEN_PLAN, "binary_sha256": record["binary_sha256"],
        "build_record_sha256": record["build_record_sha256"],
        "candidate_recipe": plan["candidate_recipe"], "projector": plan["projector"],
        "physical_pairing": plan["physical_pairing"],
        "coefficient_import_check": record["coefficient_import_check"],
        "artifact_sha256": files,
        "index_scope": "All generator artifact files; this index excludes its own bytes and is hashed in the external run record",
    }
    write_exclusive_json(index_path, index)
    return {"path": str(index_path), "sha256": sha256_file(index_path), "artifact_file_count": len(files)}


def execute_fixed_recipe(reviewed_hash: str) -> int:
    refuse_existing_run()
    contract, plan, build_record = verify_contract(reviewed_hash)
    coefficient_check = check_coefficient_import()
    # Claim the one fixed run before launching; a second runner fails exclusively.
    refuse_existing_run()
    command = [str(BINARY), "--physical-execution-authorized", str(COEFFICIENT_INPUT), str(ARTIFACT)]
    started = time.monotonic()
    record: dict[str, Any] = {
        "status": "prepared", "started_utc": utc_now(), "command": command,
        "contract_sha256": reviewed_hash, "reviewed_contract_sha256_argument": reviewed_hash,
        "binary_sha256": build_record["binary_sha256"],
        "build_record_sha256": sha256_file(BUILD_RECORD),
        "source_sha256": contract["source_sha256"], "input_sha256": contract["input_sha256"],
        "frozen_plan_sha256": FROZEN_PLAN, "coefficient_import_check": coefficient_check,
        "artifact_directory": str(ARTIFACT), "run_log": str(RUN_LOG),
        "physical_execution_started": False, "subprocess_returncode": None,
        "host": {"system": platform.system(), "machine": platform.machine()},
    }
    # A deferred handler closes the Popen race: a pending SIGTERM is checked
    # before launch and again only after an owned child handle exists. It
    # never asynchronously raises between child creation and handle assignment.
    with deferred_sigterm() as termination:
        return execute_claimed_recipe(record, command, contract, plan, started, termination)


def execute_claimed_recipe(
    record: dict[str, Any], command: list[str], contract: dict[str, Any],
    plan: dict[str, Any], started: float, termination: DeferredTermination,
) -> int:
    write_exclusive_json(RUN_RECORD, record)
    process: subprocess.Popen[bytes] | None = None
    log = None
    result = 2
    try:
        termination.check()
        log = RUN_LOG.open("xb", buffering=0)
        live = LiveLog(log, started)
        termination.check()
        process = subprocess.Popen(
            command, cwd=MSG, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, bufsize=0, start_new_session=True,
        )
        record.update(status="running", physical_execution_started=True, pid=process.pid)
        replace_json(RUN_RECORD, record)
        termination.check()
        code = stream_process(process, live, termination)
        record["subprocess_returncode"] = code
        termination.check()
        if code == 0:
            record["status"] = "generator_returned_zero_pending_validation"
            record["structural_validation"] = validate_archive_structure(ARTIFACT, plan, contract, success=True)
            termination.check()
            record["status"] = "generator_success"
            result = 0
        elif code == 10:
            record["structural_validation"] = validate_archive_structure(ARTIFACT, plan, contract, success=False)
            termination.check()
            record["status"] = "zero_gram_determinant"
            result = 10
        else:
            record["status"] = "generator_error"
            result = 2
    except BaseException as error:
        if process is not None:
            terminate_process(process)
            record["subprocess_returncode"] = process.returncode
        interrupted = isinstance(error, (KeyboardInterrupt, TerminationRequested))
        record["status"] = "interrupted" if interrupted else "runner_error"
        record["runner_error"] = f"{type(error).__name__}: {error}"
        if isinstance(error, TerminationRequested):
            record["termination_signal"] = error.signum
            result = 128 + error.signum
        else:
            result = 130 if isinstance(error, KeyboardInterrupt) else 2
    finally:
        if process is not None:
            if process.poll() is None:
                terminate_process(process)
            record["subprocess_returncode"] = process.returncode
        if log is not None:
            try:
                index = archive_index(record, contract, plan, LiveLog(log, started))
                if index is not None:
                    record["certificate_index"] = index
            except BaseException as error:
                record["status_before_archive_error"] = record["status"]
                record["status"] = "runner_error"
                record["archive_error"] = f"{type(error).__name__}: {error}"
                result = 130 if isinstance(error, KeyboardInterrupt) else 2
            finally:
                log.close()
            record["run_log_sha256"] = sha256_file(RUN_LOG)
        if termination.signum is not None:
            if record["status"] != "interrupted":
                record["status_before_termination"] = record["status"]
            record["status"] = "interrupted"
            record["termination_signal"] = termination.signum
            result = 128 + termination.signum
        record["finished_utc"] = utc_now()
        record["elapsed_seconds"] = round(time.monotonic() - started, 3)
        record["failed_artifacts_preserved"] = result != 0
        replace_json(RUN_RECORD, record)
    print(json.dumps({
        "status": record["status"], "subprocess_returncode": record["subprocess_returncode"],
        "run_record": str(RUN_RECORD), "artifact_directory": str(ARTIFACT),
    }), flush=True)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--build-only", action="store_true", help="Compile only; this is the default")
    mode.add_argument("--execute-fixed-recipe", action="store_true", help="Run only the reviewed fixed contract")
    parser.add_argument("--reviewed-contract-sha256", help="Exact lowercase SHA256 of the reviewed execution contract JSON")
    arguments = parser.parse_args()
    if arguments.execute_fixed_recipe:
        digest = arguments.reviewed_contract_sha256
        if digest is None or HASH_PATTERN.fullmatch(digest) is None:
            parser.error("--execute-fixed-recipe requires --reviewed-contract-sha256 with 64 lowercase hex digits")
        return execute_fixed_recipe(digest)
    if arguments.reviewed_contract_sha256 is not None:
        parser.error("--reviewed-contract-sha256 is only valid with --execute-fixed-recipe")
    return build_only()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RunnerError, OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"Fixed degree-ten runner stopped: {error}", file=sys.stderr, flush=True)
        raise SystemExit(2)
