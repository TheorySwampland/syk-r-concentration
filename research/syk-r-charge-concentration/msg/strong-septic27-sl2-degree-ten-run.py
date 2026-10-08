#!/usr/bin/env python3
"""Execute the single frozen septic27 critical certificate with full provenance."""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import resource
import shutil
import subprocess
import time


UNIT = Path(__file__).resolve().parent.parent
EXPECTED = {
    "msg/strong-septic27-sl2-degree-ten.cpp": "a45f0bd60c4b1b937ed60b0c99537bee91800e3dd09f368b237de7279c052070",
    "msg/strong-septic27-sl2-degree-ten-plan.md": "6fb2429488b2ccd7b086b76d50b7504609af12b5f34a6b4096b0c5b884513585",
    "msg/strong-septic27-sl2-degree-ten-backend.hpp": "262e5608db217008c8c00b1664fbe0b9fe861817145449530022bfa50c6eb505",
    "msg/strong-septic27-sl2-degree-ten-projector.hpp": "86bffe5c247eef5f5da29157affca9eb9467c00150dfc7033dde9ec1ed940f68",
    "msg/strong-septic27-sl2-degree-ten-backend-test.cpp": "4f049bb61104f8125d6bcc29ec1ab4104710ff4da7ad38ca8fff77be7b0fedb3",
    "msg/strong-septic27-sl2-degree-ten-backend-test.md": "8f285bb584ede2d3fe95eb335b9dc5de887701827c7035edae3163b5a5b34a61",
    "msg/strong-quintic25-sl2-degree-ten-shake.hpp": "ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210",
    "msg/strong-septic27-sl2-candidate.md": "fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b",
    "msg/strong-septic27-sl2-candidate-artifact/coefficient.txt": "95ad9bda2359660bfcdb360b271d26a6cdfcb12054ef847bcf222782b2111798",
    "msg/strong-septic27-sl2-incoming-independent.md": "a694bb823da70aa6510bc7880e5adf162c8d52b325d48ce50006942fda5ebf6f",
    "msg/strong-septic27-sl2-incoming-independent-review.md": "bca6d22905eb30ead4a73dd9965a4a94d252737cf82d6c8dd0d8d66c205803fd",
    "msg/strong-septic27-sl2-incoming-independent-artifact/report.json": "6941036c1636ab36c559b30577876e976a47e313163a301de5306d5d670278c7",
    "work/strong-septic27-sl2-degree-ten-build/generator": "9e379d1c962673db68d27a658cad0824be9b7597064b1c38bd8f0e94ae794542",
}


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def checked_bindings() -> dict[str, str]:
    actual = {name: digest(UNIT / name) for name in EXPECTED}
    for name, expected in EXPECTED.items():
        if actual[name] != expected:
            raise RuntimeError(f"Frozen binding differs: {name}")
    return actual


def write_json_new(path: Path, value: object) -> None:
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute-fixed-septic27", action="store_true", required=True)
    parser.add_argument("--preflight-review-sha256", required=True)
    args = parser.parse_args()
    review_hash = args.preflight_review_sha256
    if len(review_hash) != 64 or any(c not in "0123456789abcdef" for c in review_hash):
        raise RuntimeError("Expected a complete lowercase SHA-256 for the final preflight review")
    review = UNIT / "msg/strong-septic27-sl2-degree-ten-preflight-review.md"
    if digest(review) != review_hash:
        raise RuntimeError("Final critical preflight review binding differs")
    binding = checked_bindings()
    binding[str(Path(__file__).resolve().relative_to(UNIT))] = digest(Path(__file__).resolve())
    binding[str(review.relative_to(UNIT))] = review_hash
    output = UNIT / "msg/strong-septic27-sl2-degree-ten-artifact"
    build = UNIT / "work/strong-septic27-sl2-degree-ten-build"
    log = build / "physical-execution.log"
    start_record = build / "physical-execution-start.json"
    if output.exists() or log.exists() or start_record.exists():
        raise RuntimeError("Refusing an existing physical run or artifact destination")
    free = shutil.disk_usage(UNIT).free
    if free < 64 * 2**30:
        raise RuntimeError("The frozen single archive requires at least 64 GiB free before launch")
    command = [
        str(build / "generator"),
        "--execute-fixed-septic27",
        str(UNIT / "msg/strong-septic27-sl2-candidate-artifact/coefficient.txt"),
        str(output),
    ]
    record = {
        "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "binding": binding,
        "command": command,
        "compile_command": "clang++ -std=c++20 -O3 -fno-fast-math -ffp-contract=off -Wall -Wextra research/syk-r-charge-concentration/msg/strong-septic27-sl2-degree-ten.cpp -o research/syk-r-charge-concentration/work/strong-septic27-sl2-degree-ten-build/generator",
        "compile_working_directory": str(UNIT.parent.parent),
        "initial_free_disk_bytes": free,
        "expected_full_archive_payload_bytes": 57395060432,
        "dominant_live_array_bound_bytes": 12491624112,
    }
    write_json_new(start_record, record)
    started = time.perf_counter()
    last_echo = started
    process = None
    manifest = {}
    try:
        with log.open("x") as retained_log:
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            record["child_pid"] = process.pid
            print(json.dumps({"event": "fixed-critical-process-started", "pid": process.pid}), flush=True)
            assert process.stdout is not None
            for line in process.stdout:
                retained_log.write(line)
                retained_log.flush()
                now = time.perf_counter()
                try:
                    event = json.loads(line)
                    phase = event.get("phase", "") if isinstance(event, dict) else ""
                except (ValueError, TypeError):
                    phase = ""
                if now - last_echo >= 15 or phase in {
                    "begin-fixed-spin", "spin-determinant-nonzero", "spin-determinant-zero-stop",
                    "fixed-degree-ten-calculation-complete",
                } or not phase:
                    print(line, end="", flush=True)
                    last_echo = now
            returncode = process.wait()
        record.update({
            "returncode": returncode,
            "elapsed_process_seconds": time.perf_counter() - started,
            "peak_child_rss_bytes": resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
        })
        if not output.is_dir():
            raise RuntimeError("Generator did not create its artifact directory; retained build log identifies failure")
        log.rename(output / "execution.log")
        after = {name: digest(UNIT / name) for name in binding}
        if after != binding:
            raise RuntimeError("A frozen source, review, or executable changed during execution")
        record["binding_after_execution"] = after
        for path in sorted(output.iterdir()):
            if not path.is_file():
                raise RuntimeError(f"Unexpected non-file artifact: {path.name}")
            manifest[path.name] = {"bytes": path.stat().st_size, "sha256": digest(path)}
            if path.name.endswith("-H.u32le"):
                print(json.dumps({"event": "retained-bank-hashed", "file": path.name}), flush=True)
        record["artifact"] = manifest
        record["artifact_bytes"] = sum(item["bytes"] for item in manifest.values())
        record["total_elapsed_seconds"] = time.perf_counter() - started
        write_json_new(output / "execution.json", record)
        print(json.dumps({
            "event": "fixed-critical-execution-retained",
            "returncode": returncode,
            "elapsed_process_seconds": record["elapsed_process_seconds"],
            "total_elapsed_seconds": record["total_elapsed_seconds"],
            "peak_child_rss_bytes": record["peak_child_rss_bytes"],
            "artifact_bytes": record["artifact_bytes"],
        }), flush=True)
        return returncode
    except BaseException as error:
        if process is not None:
            try:
                if process.poll() is None:
                    process.terminate()
                    try:
                        process.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait(timeout=10)
            except BaseException as cleanup_error:
                record["child_cleanup_failure"] = f"{type(cleanup_error).__name__}: {cleanup_error}"
            record["returncode"] = process.returncode
        record.update({
            "launcher_failure_type": type(error).__name__,
            "launcher_failure": str(error),
            "total_elapsed_seconds": time.perf_counter() - started,
            "artifact_hashed_before_failure": manifest,
        })
        failure_directory = output if output.is_dir() else build
        try:
            if log.exists() and output.is_dir() and not (output / "execution.log").exists():
                log.rename(output / "execution.log")
            write_json_new(failure_directory / "launcher-failure.json", record)
        except OSError as retention_error:
            print(f"Cannot write launcher failure record: {retention_error}", flush=True)
        raise
    finally:
        if process is not None and process.stdout is not None:
            process.stdout.close()


if __name__ == "__main__":
    raise SystemExit(main())
