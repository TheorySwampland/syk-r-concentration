#!/usr/bin/env python3
"""Lossless retained-array copy/restore supervisor; no retirement operation.

Plan reads only small metadata, the codec executable, and filesystem stat data.
Copy and restore are explicit heavy stages. Each invocation performs one attempt,
retains every partial output, and never removes, renames, or overwrites a file.
The caller must provide a new operation ID and attest that the unit is idle.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import selectors
import shutil
import signal
import stat
import subprocess
import sys
import time
from datetime import datetime, timezone


UNIT = Path(__file__).resolve().parent.parent
SOURCE = Path(__file__).resolve()
OBJECT_ROOT = UNIT / "tmp/retained-archive/object"
CATALOG_ROOT = UNIT / "work/undecic-retained-archive/catalog"
SECONDS = 300
RSS_CAP = 8 * 1024**3
FREE_RESERVE = 16 * 1024**3
OUTPUT_ALLOWANCE = 64 * 1024**2
RECEIPT_ALLOWANCE = 1024**2
CHUNK = 1024**2
SMALL_LIMIT = 1024**2
STDERR_LIMIT = 65536
CODEC = {
    "path": "/opt/homebrew/Cellar/zstd/1.5.7_1/bin/zstd",
    "sha256": "aff8169fb421bb925fb16c44a7e0143fa2c7a941dc45cce76b15062a2ce54917",
    "bytes": 205776,
    "version": "*** Zstandard CLI (64-bit) v1.5.7, by Yann Collet ***",
}
COMPRESS_FLAG = ["--single-thread", "-3", "--check", "-c", "--"]
DECOMPRESS_FLAG = ["--single-thread", "-d", "--check", "-c", "--"]
CLOSED = {
    "050": (5871, "615d3b72ce72ff551e11bf1ed8b84cf35defed3845e62e5770f141684cf3507b"),
    "221": (6791, "a5a0ff3dd431333c7399b10467b5a3a6a8e566647b1179d858bd64a52b08e653"),
}
# These bytes and SHA256 values are frozen from accepted identity reports.
# The accepted enclosing summary pins every identity report used below.
RAW = {
    "050-B-factor": (1556521200, "5a019ff6579bdde15c3967ec82ec66d467200f69b488c511f5ae46cf353bb8b9"),
    "050-X": (747687600, "89979602de6fd9746d480aeac65b8cd706fc0e9f05e5ac9c5b63c76ec2255518"),
    "050-S": (691164100, "f38e5b9c38e7813c92c40eb3a8490463e7eac6461bb42a32243208fd5e93561c"),
    "050-S-factor": (691164100, "3f305a17abbfd11a319f28a022f879378ef6038362e6113144c641585367f6be"),
    "221-B-factor": (2064269124, "7154288e2085682814b240ac05fcd8e5ba954310cc61e5cc6755984d499fc817"),
    "221-X": (1011007008, "7c31bd40cc583549f60c7774b6a0d7e18bd86d0020a33843c0b8378f0a391f9f"),
    "221-S": (970447104, "49e099b3a19357ea2d1ea7b116f5bcc84f74d526d6467e334a4cfbbf55c7c04d"),
    "221-S-factor": (970447104, "a10cf32a889ea85716c29d328d955f0f49d9f5d922ec688b3b7d1434453d07a8"),
}
FIELD = {
    "B-factor": ("B-factor-identity", "factor_input", "factor_sha256", "factor_mapped_bytes",
                 "B-factor.f32", "exact_factor_identity_verified"),
    "X": ("X-identity", "x_input", "x_sha256", "x_mapped_bytes",
          "X.f32", "exact_star_x_identity_verified"),
    "S": ("S-schur-identity", "schur_input", "schur_sha256", "schur_mapped_bytes",
          "S.f32", "exact_star_schur_identity_verified"),
    "S-factor": ("S-factor-identity", "factor_input", "factor_sha256", "factor_mapped_bytes",
                 "S-capture.factor.f32", "exact_factor_identity_verified"),
}


class Refusal(RuntimeError):
    """An invariant, immutable pin, or resource boundary was not satisfied."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise Refusal(message)


def utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def fingerprint(value: os.stat_result) -> dict:
    return {
        "device": value.st_dev, "inode": value.st_ino, "bytes": value.st_size,
        "mtime_ns": value.st_mtime_ns, "ctime_ns": value.st_ctime_ns,
        "mode": stat.S_IMODE(value.st_mode),
        "allocated_bytes": value.st_blocks * 512,
    }


def regular_stat(path: Path) -> dict:
    value = path.lstat()
    require(stat.S_ISREG(value.st_mode), f"Expected a regular nonsymlink file: {path}")
    return fingerprint(value)


def open_read(path: Path) -> int:
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise Refusal(f"Expected a regular file: {path}")
    return fd


def small_descriptor(path: Path, limit: int = SMALL_LIMIT) -> tuple[dict, bytes]:
    before = regular_stat(path)
    require(before["bytes"] <= limit, f"Small-file limit exceeded: {path}")
    fd = open_read(path)
    try:
        require(fingerprint(os.fstat(fd)) == before, f"Input changed while opening: {path}")
        data = bytearray()
        while len(data) <= limit:
            chunk = os.read(fd, min(CHUNK, limit + 1 - len(data)))
            if not chunk:
                break
            data.extend(chunk)
        require(len(data) == before["bytes"], f"Incomplete or oversized small input: {path}")
        require(fingerprint(os.fstat(fd)) == before, f"Input changed while reading: {path}")
    finally:
        os.close(fd)
    require(regular_stat(path) == before, f"Input path changed: {path}")
    return {"path": str(path), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}, bytes(data)


def pinned_json(path: Path, size: int, sha256: str) -> tuple[dict, dict]:
    descriptor, data = small_descriptor(path)
    require(descriptor["bytes"] == size and descriptor["sha256"] == sha256,
            f"Immutable metadata pin mismatch: {path}")
    return json.loads(data), descriptor


def accepted_artifact(key: str) -> dict:
    case, kind = key.split("-", 1)
    size, sha256 = CLOSED[case]
    summary_path = UNIT / f"work/undecic-pilot-{case}-certificate.json"
    summary, summary_ref = pinned_json(summary_path, size, sha256)
    require(summary.get("accepted") is True and summary.get("type") == case,
            f"Case is not accepted: {case}")
    identity_key, path_key, hash_key, bytes_key, suffix, status = FIELD[kind]
    identity_ref = summary["certificate"][identity_key]
    identity_path = UNIT / f"work/undecic-pilot-{case}-{identity_key}.json"
    require(identity_ref["path"] == str(identity_path), "Frozen identity logical path changed")
    identity, checked_ref = pinned_json(identity_path, identity_ref["bytes"], identity_ref["sha256"])
    expected_bytes, expected_sha256 = RAW[key]
    original = UNIT / f"tmp/undecic-pilot-{case}-{suffix}"
    require(identity.get("status") == status, "Identity report is not accepted")
    require(identity[path_key] == str(original), "Frozen original logical path changed")
    require(identity[hash_key] == expected_sha256 and identity[bytes_key] == expected_bytes,
            "Frozen original descriptor disagrees with the accepted identity")
    return {
        "artifact": key, "closed_case": case,
        "original": {"path": str(original), "bytes": expected_bytes, "sha256": expected_sha256},
        "logical_alias": [str(original)],
        "accepted_certificate": summary_ref, "accepted_identity": checked_ref,
        "identity_field": {"path": path_key, "sha256": hash_key, "bytes": bytes_key},
    }


def codec_descriptor() -> dict:
    descriptor, _ = small_descriptor(Path(CODEC["path"]))
    require(descriptor == {k: CODEC[k] for k in ("path", "bytes", "sha256")},
            "Installed codec does not match its frozen executable pin")
    result = subprocess.run([CODEC["path"], "--version"], capture_output=True, timeout=5, check=True)
    version = result.stdout.decode().strip()
    require(version == CODEC["version"], "Installed codec version does not match its pin")
    return {**descriptor, "version": version, "compress_flag": COMPRESS_FLAG,
            "decompress_flag": DECOMPRESS_FLAG, "input": "supervised raw-byte stdin"}


def free_bytes(path: Path) -> int:
    value = os.statvfs(path)
    return value.f_bavail * value.f_frsize


def existing_directory(path: Path) -> None:
    require(stat.S_ISDIR(path.lstat().st_mode), f"Expected a nonsymlink directory: {path}")


def ensure_directory(path: Path) -> None:
    # Inspect every ancestor inside the unit; never follow a substituted symlink.
    require(path.is_relative_to(UNIT), "Output directory is outside the research unit")
    existing_directory(UNIT)
    current = UNIT
    for part in path.relative_to(UNIT).parts:
        current = current / part
        try:
            current.mkdir(mode=0o700)
        except FileExistsError:
            pass
        existing_directory(current)


def fsync_directory(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def exclusive_file(path: Path) -> int:
    return os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)


def exclusive_json(path: Path, value: dict) -> dict:
    data = (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()
    require(len(data) <= SMALL_LIMIT, "Receipt exceeds small-file limit")
    fd = exclusive_file(path)
    try:
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            require(written > 0, "Zero-length receipt write")
            view = view[written:]
        os.fsync(fd)
    finally:
        os.close(fd)
    fsync_directory(path.parent)
    return {"path": str(path), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def same_file(path: Path, fd: int, before: dict) -> None:
    require(fingerprint(os.fstat(fd)) == before, f"Opened source changed: {path}")
    require(regular_stat(path) == before, f"Source logical path changed: {path}")


def no_open_user(path: Path) -> dict:
    executable = shutil.which("lsof")
    require(executable is not None, "lsof is required for the pre-open consumer/writer check")
    result = subprocess.run([executable, "-F", "pcfa", "--", str(path)],
                            capture_output=True, timeout=10)
    require(result.returncode in (0, 1), "lsof failed")
    output = result.stdout.decode(errors="replace")
    require(not output.strip(), f"Source has an active file holder: {output[:2000]}")
    return {"executable": executable, "returncode": result.returncode,
            "open_holder_count": 0, "stderr": result.stderr.decode(errors="replace")[:2000]}


class StageGuard:
    def __init__(self) -> None:
        self.start = time.monotonic()
        self.deadline = self.start + SECONDS
        self.last_sample = 0.0
        self.peak_rss = 0
        self.minimum_free = free_bytes(UNIT)
        self.process: subprocess.Popen | None = None

    def elapsed(self) -> float:
        return time.monotonic() - self.start

    def check(self, force: bool = False, pending_write: int = 0) -> None:
        require(time.monotonic() < self.deadline, "Whole-stage 300-second deadline exceeded")
        available = free_bytes(UNIT)
        self.minimum_free = min(self.minimum_free, available)
        require(available - pending_write >= FREE_RESERVE + RECEIPT_ALLOWANCE,
                "Physical free-space reserve would be crossed")
        now = time.monotonic()
        if force or now - self.last_sample >= 0.2:
            ps = subprocess.run(["/bin/ps", "-axo", "pid=,ppid=,rss="],
                                capture_output=True, timeout=min(2, max(0.01, self.deadline - now)),
                                check=True, text=True)
            rows = [tuple(map(int, line.split())) for line in ps.stdout.splitlines() if line.strip()]
            descendant = {os.getpid()}
            while True:
                extended = descendant | {pid for pid, ppid, _ in rows if ppid in descendant}
                if extended == descendant:
                    break
                descendant = extended
            rss = sum(kib * 1024 for pid, _, kib in rows if pid in descendant)
            self.peak_rss = max(self.peak_rss, rss)
            require(rss <= RSS_CAP, "Aggregate supervisor/child RSS exceeded 8 GiB")
            self.last_sample = time.monotonic()

    def record(self) -> dict:
        return {"elapsed_seconds": self.elapsed(), "deadline_seconds": SECONDS,
                "peak_sampled_aggregate_resident_bytes": self.peak_rss,
                "rss_sample_interval_seconds": 0.2, "resident_byte_cap": RSS_CAP,
                "minimum_observed_physical_free_bytes": self.minimum_free,
                "physical_free_bytes_now": free_bytes(UNIT), "free_reserve_bytes": FREE_RESERVE,
                "receipt_reserve_bytes": RECEIPT_ALLOWANCE,
                "resident_limit_enforcement": "sample aggregate supervisor and descendant RSS; kill codec group on excess"}

    def terminate(self) -> None:
        if self.process is not None and self.process.poll() is None:
            try:
                os.killpg(self.process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            self.process.wait(timeout=2)


def child_limit() -> None:
    # macOS shared virtual reservations are unrelated to resident memory.
    # The parent enforces the requested RSS bound for the complete process group.
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def stream_stage(argv: list[str], source_fd: int, source_bytes: int, sink_fd: int | None,
                 sink_cap: int, guard: StageGuard, progress: dict) -> dict:
    """Pipe a regular-file source through one standard codec with bounded buffers."""
    guard.check(force=True)
    environment = dict(os.environ)
    environment.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1")
    process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, bufsize=0, start_new_session=True,
                               preexec_fn=child_limit, env=environment)
    guard.process = process
    selector = selectors.DefaultSelector()
    for pipe, event, label in ((process.stdin, selectors.EVENT_WRITE, "input"),
                               (process.stdout, selectors.EVENT_READ, "output"),
                               (process.stderr, selectors.EVENT_READ, "stderr")):
        os.set_blocking(pipe.fileno(), False)
        selector.register(pipe, event, label)
    source_hash, sink_hash = hashlib.sha256(), hashlib.sha256()
    source_count = sink_count = stderr_count = 0
    pending = memoryview(b"")
    stderr = bytearray()
    phase_start = time.monotonic()
    progress.update(argv=argv, exit_code=None, input_bytes=0, output_bytes=0)
    try:
        while selector.get_map():
            guard.check()
            for event, _ in selector.select(timeout=min(0.1, max(0, guard.deadline - time.monotonic()))):
                pipe, label = event.fileobj, event.data
                if label == "input":
                    if not pending:
                        chunk = os.read(source_fd, CHUNK)
                        if not chunk:
                            selector.unregister(pipe)
                            pipe.close()
                            continue
                        source_count += len(chunk)
                        require(source_count <= source_bytes, "Source exceeds immutable expected byte count")
                        source_hash.update(chunk)
                        pending = memoryview(chunk)
                        progress["input_bytes"] = source_count
                    try:
                        sent = os.write(pipe.fileno(), pending)
                        pending = pending[sent:]
                    except BlockingIOError:
                        pass
                else:
                    try:
                        chunk = os.read(pipe.fileno(), CHUNK)
                    except BlockingIOError:
                        continue
                    if not chunk:
                        selector.unregister(pipe)
                        pipe.close()
                        continue
                    if label == "stderr":
                        stderr_count += len(chunk)
                        stderr.extend(chunk[:max(0, STDERR_LIMIT - len(stderr))])
                        continue
                    sink_count += len(chunk)
                    require(sink_count <= sink_cap, "Output quota or immutable raw-byte count exceeded")
                    sink_hash.update(chunk)
                    progress["output_bytes"] = sink_count
                    if sink_fd is not None:
                        view = memoryview(chunk)
                        while view:
                            guard.check(pending_write=len(view))
                            written = os.write(sink_fd, view)
                            require(written > 0, "Zero-length data write")
                            view = view[written:]
        while process.poll() is None:
            guard.check()
            time.sleep(0.01)
        progress["exit_code"] = process.returncode
        require(process.returncode == 0, f"Codec exit {process.returncode}: {stderr.decode(errors='replace')}")
        require(source_count == source_bytes, "Source is shorter than immutable expected byte count")
        guard.check(force=True)
        progress.update(input={"sha256": source_hash.hexdigest(), "bytes": source_count},
                        output={"sha256": sink_hash.hexdigest(), "bytes": sink_count},
                        seconds=time.monotonic() - phase_start,
                        stderr=stderr.decode(errors="replace"), stderr_total_bytes=stderr_count)
        return progress
    finally:
        selector.close()
        if process.poll() is None:
            guard.terminate()
        progress["exit_code"] = process.returncode
        progress["stderr"] = stderr.decode(errors="replace")
        progress["stderr_total_bytes"] = stderr_count
        for pipe in (process.stdin, process.stdout, process.stderr):
            if not pipe.closed:
                pipe.close()
        guard.process = None


def compare_raw(observed: dict, expected: dict, label: str) -> None:
    require(observed == {key: expected[key] for key in ("sha256", "bytes")},
            f"{label} disagrees with immutable accepted original SHA256/byte count")


def publish_link(source: Path, target: Path, guard: StageGuard) -> None:
    guard.check(force=True)
    # link(2) is atomic and fails if target exists; source is deliberately retained.
    os.link(source, target, follow_symlinks=False)
    fsync_directory(target.parent)


def operation_copy(artifact: dict, operation: str, guard: StageGuard, record: dict) -> None:
    original = artifact["original"]
    path = Path(original["path"])
    before = regular_stat(path)
    require(before["bytes"] == original["bytes"], "Original stat length differs from immutable descriptor")
    quota = original["bytes"] + OUTPUT_ALLOWANCE
    require(free_bytes(UNIT) >= FREE_RESERVE + RECEIPT_ALLOWANCE + quota,
            "Insufficient physical free space for full output quota with original retained")
    final = OBJECT_ROOT / f"{original['sha256']}.zst"
    pending = OBJECT_ROOT / f"{original['sha256']}.{operation}.pending.zst"
    require(not os.path.lexists(final), f"Final object already exists: {final}")
    record.update(original_stat_before=before, output_quota_bytes=quota,
                  pending_object_path=str(pending), object_path=str(final),
                  active_holder_check=no_open_user(path), original_retained=True)
    source_fd = open_read(path)
    sink_fd = None
    try:
        same_file(path, source_fd, before)
        fcntl.flock(source_fd, fcntl.LOCK_SH | fcntl.LOCK_NB)
        sink_fd = exclusive_file(pending)
        record["compression"] = {}
        compression = stream_stage([CODEC["path"], *COMPRESS_FLAG], source_fd, original["bytes"],
                                   sink_fd, quota, guard, record["compression"])
        compare_raw(compression["input"], original, "Compression input")
        same_file(path, source_fd, before)
        os.fsync(sink_fd)
        os.close(sink_fd)
        sink_fd = None
        fsync_directory(OBJECT_ROOT)
        completed_stat = regular_stat(pending)
        require(completed_stat["bytes"] == compression["output"]["bytes"], "Completed object length changed")
        compressed_fd = open_read(pending)
        try:
            same_file(pending, compressed_fd, completed_stat)
            record["independent_decompression"] = {}
            verified = stream_stage([CODEC["path"], *DECOMPRESS_FLAG], compressed_fd,
                                    completed_stat["bytes"], None, original["bytes"], guard,
                                    record["independent_decompression"])
            compare_raw(verified["output"], original, "Independent decompression")
            require(verified["input"] == compression["output"], "Completed compressed object SHA256 changed")
            same_file(pending, compressed_fd, completed_stat)
        finally:
            os.close(compressed_fd)
        same_file(path, source_fd, before)
        record["compressed_object"] = {"path": str(final), **verified["input"]}
        record["original_stat_after"] = regular_stat(path)
        publish_link(pending, final, guard)
        record["published_object_path"] = str(final)
        record["pending_alias_retained"] = True
        record["status"] = "verified_copy_original_retained"
        record["capacity_admitted"] = False
        record["retired_original"] = False
    finally:
        if sink_fd is not None:
            os.close(sink_fd)
        os.close(source_fd)


def restore_receipt(artifact: dict, args: argparse.Namespace) -> tuple[dict, dict]:
    path = Path(args.receipt).absolute()
    require(path.parent == CATALOG_ROOT and path.name.endswith(".verified.json"),
            "Restore receipt must be an immutable verified catalog record")
    descriptor, data = small_descriptor(path)
    require(descriptor["sha256"] == args.receipt_sha256, "Copy receipt SHA256 pin mismatch")
    receipt = json.loads(data)
    require(receipt["status"] == "verified_copy_original_retained", "Copy receipt is not verified")
    require(receipt["artifact"] == artifact, "Copy receipt differs from accepted artifact metadata")
    require(not os.path.lexists(CATALOG_ROOT / f"{receipt['operation_id']}.failed.json"),
            "Copy operation also has a failure receipt")
    compressed = receipt["compressed_object"]
    original = artifact["original"]
    require(compressed["path"] == str(OBJECT_ROOT / f"{original['sha256']}.zst"),
            "Compressed object path is outside its frozen mapping")
    require(0 < compressed["bytes"] <= original["bytes"] + OUTPUT_ALLOWANCE, "Invalid compressed length")
    require(re.fullmatch("[0-9a-f]{64}", compressed["sha256"]) is not None, "Invalid compressed SHA256")
    compare_raw(receipt["compression"]["input"], original, "Catalog compression input")
    compare_raw(receipt["independent_decompression"]["output"], original, "Catalog round trip")
    require(receipt["independent_decompression"]["input"] ==
            {key: compressed[key] for key in ("bytes", "sha256")}, "Catalog compressed descriptor mismatch")
    return receipt, descriptor


def operation_restore(artifact: dict, args: argparse.Namespace, guard: StageGuard, record: dict) -> None:
    original = artifact["original"]
    target = Path(original["path"])
    require(not os.path.lexists(target), f"Restore refuses an existing original path: {target}")
    receipt, receipt_ref = restore_receipt(artifact, args)
    compressed = receipt["compressed_object"]
    source = Path(compressed["path"])
    before = regular_stat(source)
    require(before["bytes"] == compressed["bytes"], "Compressed object stat length differs from catalog")
    require(free_bytes(UNIT) >= FREE_RESERVE + RECEIPT_ALLOWANCE + original["bytes"],
            "Insufficient physical free space for full restored original")
    temporary = target.parent / f".{target.name}.{args.operation_id}.restore.pending"
    record.update(copy_receipt=receipt_ref, compressed_object=compressed, restore_temporary_path=str(temporary),
                  active_holder_check=no_open_user(source), compressed_stat_before=before,
                  output_quota_bytes=original["bytes"], compressed_object_retained=True)
    source_fd = open_read(source)
    sink_fd = None
    try:
        same_file(source, source_fd, before)
        fcntl.flock(source_fd, fcntl.LOCK_SH | fcntl.LOCK_NB)
        sink_fd = exclusive_file(temporary)
        record["restoration"] = {}
        result = stream_stage([CODEC["path"], *DECOMPRESS_FLAG], source_fd, compressed["bytes"],
                              sink_fd, original["bytes"], guard, record["restoration"])
        require(result["input"] == {key: compressed[key] for key in ("bytes", "sha256")},
                "Compressed object SHA256 differs from immutable copy receipt")
        compare_raw(result["output"], original, "Restored original")
        same_file(source, source_fd, before)
        os.fchmod(sink_fd, receipt["original_stat_before"]["mode"])
        os.fsync(sink_fd)
        restored_stat = fingerprint(os.fstat(sink_fd))
        os.close(sink_fd)
        sink_fd = None
        fsync_directory(target.parent)
        require(regular_stat(temporary) == restored_stat, "Restoration temporary file changed")
        require(not os.path.lexists(target), "Original appeared during restoration")
        publish_link(temporary, target, guard)
        record.update(status="verified_restore_original_published", restored_original_path=str(target),
                      restore_temporary_alias_retained=True, original_stat_after=regular_stat(target))
    finally:
        if sink_fd is not None:
            os.close(sink_fd)
        os.close(source_fd)


def stage(args: argparse.Namespace) -> dict:
    require(args.assert_unit_idle, "Caller must attest that no numerical job, writer, or consumer is active")
    require(re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}", args.operation_id) is not None,
            "Invalid operation ID")
    guard = StageGuard()
    old_handlers = {}

    def interrupt(signum: int, frame: object) -> None:
        raise Refusal(f"Stage interrupted by signal {signum}")

    for signum in (signal.SIGALRM, signal.SIGINT, signal.SIGTERM):
        old_handlers[signum] = signal.signal(signum, interrupt)
    signal.setitimer(signal.ITIMER_REAL, SECONDS)
    record = {"schema_version": 1, "operation_id": args.operation_id, "action": args.command,
              "started_utc": utc(), "no_automatic_retry": True, "all_partial_files_retained": True,
              "caller_attested_unit_idle": True, "numerical_rank_claim": False}
    started = False
    lock_fd = None
    try:
        source, _ = small_descriptor(SOURCE)
        require(source["sha256"] == args.expect_source_sha256, "Supervisor source pin mismatch")
        artifact = accepted_artifact(args.artifact)
        record.update(supervisor=source, artifact=artifact, codec=codec_descriptor())
        ensure_directory(OBJECT_ROOT)
        ensure_directory(CATALOG_ROOT)
        lock_path = CATALOG_ROOT / "supervisor.lock"
        try:
            lock_fd = os.open(lock_path, os.O_RDWR | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
            os.fsync(lock_fd)
            fsync_directory(CATALOG_ROOT)
        except FileExistsError:
            lock_fd = os.open(lock_path, os.O_RDWR | os.O_NOFOLLOW)
        require(stat.S_ISREG(os.fstat(lock_fd).st_mode), "Supervisor lock is not a regular file")
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        guard.check(force=True)
        # This immutable marker prevents any same-operation retry, including after failure.
        marker = CATALOG_ROOT / f"{args.operation_id}.started.json"
        require(not any(os.path.lexists(CATALOG_ROOT / f"{args.operation_id}.{ending}.json")
                        for ending in ("started", "verified", "failed")), "Operation ID has already been used")
        exclusive_json(marker, {**record, "status": "started", "resource": guard.record()})
        started = True
        if args.command == "copy":
            operation_copy(artifact, args.operation_id, guard, record)
        else:
            operation_restore(artifact, args, guard, record)
        guard.check(force=True)
        record["completed_utc"] = utc()
        record["resource"] = guard.record()
        receipt = exclusive_json(CATALOG_ROOT / f"{args.operation_id}.verified.json", record)
        # The timer covers metadata validation, data work, publication, and receipt fsync.
        signal.setitimer(signal.ITIMER_REAL, 0)
        return {"status": record["status"], "receipt": receipt, "resource": guard.record()}
    except BaseException as error:
        signal.setitimer(signal.ITIMER_REAL, 0)
        guard.terminate()
        record.update(status="failed_original_and_partial_files_preserved", failure=str(error),
                      failed_utc=utc(), resource=guard.record())
        if started:
            failure_path = CATALOG_ROOT / f"{args.operation_id}.failed.json"
            try:
                exclusive_json(failure_path, record)
            except Exception as receipt_error:
                print(f"Failure receipt could not be written: {receipt_error}", file=sys.stderr)
        raise
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
        if lock_fd is not None:
            os.close(lock_fd)


def plan(args: argparse.Namespace) -> dict:
    source, _ = small_descriptor(SOURCE)
    available = free_bytes(UNIT)
    items = []
    for key in (list(RAW) if args.artifact == "all" else [args.artifact]):
        artifact = accepted_artifact(key)
        original = artifact["original"]
        path = Path(original["path"])
        observed = regular_stat(path) if os.path.lexists(path) else None
        quota = original["bytes"] + OUTPUT_ALLOWANCE
        items.append({**artifact, "observed_original_stat": observed,
                      "original_stat_size_matches": observed is not None and observed["bytes"] == original["bytes"],
                      "object_path": str(OBJECT_ROOT / f"{original['sha256']}.zst"),
                      "copy_output_quota_bytes": quota,
                      "copy_required_physical_free_bytes": FREE_RESERVE + RECEIPT_ALLOWANCE + quota,
                      "copy_capacity_snapshot_passes": available >= FREE_RESERVE + RECEIPT_ALLOWANCE + quota,
                      "restore_required_physical_free_bytes": FREE_RESERVE + RECEIPT_ALLOWANCE + original["bytes"]})
    result = {
        "schema_version": 1, "status": "source_only_metadata_plan_no_stage_authorization",
        "created_utc": utc(), "supervisor": source, "codec": codec_descriptor(),
        "object_root": str(OBJECT_ROOT), "catalog_root": str(CATALOG_ROOT),
        "first_candidate": "050-B-factor", "artifact": items,
        "physical_free_bytes_snapshot": available, "snapshot_is_not_stage_admission": True,
        "original_array_read": False, "original_array_hashed": False,
        "compression_executed": False, "decompression_executed": False,
        "retirement_available": False, "source_deleted_or_moved": False,
        "stage_deadline_seconds": SECONDS, "resident_byte_cap": RSS_CAP,
        "free_reserve_bytes": FREE_RESERVE, "receipt_reserve_bytes": RECEIPT_ALLOWANCE,
        "restore_requires_exact_original_absence": True,
        "publication": "atomic no-clobber hard link; pending alias retained",
        "same_operation_retry": False,
        "concurrency": "caller unit-idle attestation, pre-open lsof check, advisory file and supervisor locks",
        "stage_scope": "one artifact; original SHA256/count must equal frozen accepted certificate values",
    }
    if args.output:
        path = Path(args.output).absolute()
        require(path.parent == UNIT / "work" and path.name.startswith("undecic-retained-archive")
                and path.suffix == ".json", "Plan output must be a new undecic-retained-archive*.json in work")
        result["plan_receipt"] = exclusive_json(path, result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparser = parser.add_subparsers(dest="command", required=True)
    plan_parser = subparser.add_parser("plan", help="stat and small metadata only; no raw-array read or codec stage")
    plan_parser.add_argument("--artifact", choices=["all", *RAW], default="all")
    plan_parser.add_argument("--output", help="exclusive new work/undecic-retained-archive*.json")
    for command in ("copy", "restore"):
        command_parser = subparser.add_parser(command, help=f"one explicitly authorized {command} attempt")
        command_parser.add_argument("--artifact", choices=list(RAW), required=True)
        command_parser.add_argument("--operation-id", required=True, help="unused durable ID; never automatically retried")
        command_parser.add_argument("--expect-source-sha256", required=True, help="reviewed supervisor source pin")
        command_parser.add_argument("--assert-unit-idle", action="store_true", required=True,
                                    help="caller attests no concurrent numerical work, writer, or required consumer")
        if command == "restore":
            command_parser.add_argument("--receipt", required=True, help="verified copy catalog receipt")
            command_parser.add_argument("--receipt-sha256", required=True, help="immutable copy receipt pin")
    args = parser.parse_args()
    try:
        result = plan(args) if args.command == "plan" else stage(args)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (Exception, KeyboardInterrupt) as error:
        print(json.dumps({"status": "refused_or_failed", "error": str(error)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
