#!/usr/bin/env python3
"""Mock-only launcher checks; never start a process or read physical data."""

from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch


SOURCE = Path(__file__).with_name("strong-septic27-sl2-degree-ten-run.py")
SOURCE_SHA256 = "c31c8f77427d990fd8a9dd2a0408f4802a7a792520b2bfd4a38d8ce36e503115"
REPORT = Path(__file__).with_suffix(".json")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class SyntheticStream:
    def __init__(self, error: BaseException | None = None):
        self.error = error
        self.closed = False

    def __iter__(self):
        yield '{"phase":"begin-fixed-spin"}\n'
        if self.error is not None:
            raise self.error
        yield "0\n"  # Valid scalar JSON exercises the dictionary guard.
        yield '{"phase":"spin-determinant-nonzero"}\n'

    def close(self):
        self.closed = True


class SyntheticProcess:
    def __init__(self, stream, result=0, timeout=False, mutate=None, cleanup_error=False):
        self.stdout = stream
        self.pid = 12345
        self.returncode = None
        self.result = result
        self.timeout = timeout
        self.mutate = mutate
        self.cleanup_error = cleanup_error
        self.terminated = False
        self.killed = False
        self.waits = []

    def poll(self):
        return self.returncode

    def terminate(self):
        self.terminated = True
        if self.cleanup_error:
            raise OSError("synthetic terminate failure")

    def kill(self):
        self.killed = True

    def wait(self, timeout=None):
        self.waits.append(timeout)
        if self.timeout and not self.killed:
            raise subprocess.TimeoutExpired("synthetic process", timeout)
        if self.mutate is not None:
            self.mutate.write_text("changed synthetic binding\n")
            self.mutate = None
        self.returncode = -9 if self.killed else -15 if self.terminated else self.result
        return self.returncode


class FailingLog:
    def __init__(self, stream):
        self.stream = stream

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.stream.close()

    def write(self, line):
        raise OSError("synthetic retained-log write failure")

    def flush(self):
        self.stream.flush()


def check_case(name: str) -> dict:
    with tempfile.TemporaryDirectory(prefix="septic27-launcher-mock-") as temporary:
        unit = Path(temporary).resolve()
        msg = unit / "msg"
        build = unit / "work/strong-septic27-sl2-degree-ten-build"
        msg.mkdir()
        build.mkdir(parents=True)
        copied = msg / SOURCE.name
        copied.write_bytes(SOURCE.read_bytes())
        review = msg / "strong-septic27-sl2-degree-ten-preflight-review.md"
        review.write_text("Synthetic dummy review; no certificate or execution approval.\n")
        bound = msg / "dummy-bound-input.txt"
        bound.write_text("Synthetic dummy binding only.\n")
        output = msg / "strong-septic27-sl2-degree-ten-artifact"
        start = build / "physical-execution-start.json"
        log = build / "physical-execution.log"
        spec = importlib.util.spec_from_file_location("synthetic_launcher_" + name, copied)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        assert module.UNIT == unit
        module.EXPECTED = {str(bound.relative_to(unit)): digest(bound)}
        review_hash = digest(review)
        if name == "bad_review":
            review_hash = "0" * 64
        if name == "bad_binding":
            bound.write_text("changed before synthetic launch\n")
        if name == "existing_output":
            output.mkdir()
        if name == "existing_log":
            log.write_text("existing synthetic log\n")
        if name == "existing_start":
            start.write_text("existing synthetic lock\n")

        stream_error = None
        if name in {"stream_error", "terminate_timeout", "cleanup_error"}:
            stream_error = OSError("synthetic stdout read failure")
        if name == "interrupt":
            stream_error = KeyboardInterrupt("synthetic interruption")
        stream = SyntheticStream(stream_error)
        process = SyntheticProcess(
            stream,
            result=10 if name == "zero_stop" else 0,
            timeout=name == "terminate_timeout",
            mutate=bound if name == "post_binding" else None,
            cleanup_error=name == "cleanup_error",
        )
        launches = []

        def fake_popen(command, **kwargs):
            launches.append(command)
            assert command == [
                str(build / "generator"), "--execute-fixed-septic27",
                str(msg / "strong-septic27-sl2-candidate-artifact/coefficient.txt"),
                str(output),
            ]
            assert kwargs == {"stdout": subprocess.PIPE, "stderr": subprocess.STDOUT, "text": True}
            if name == "spawn_error":
                raise OSError("synthetic Popen failure")
            output.mkdir()
            (output / "000-good.txt").write_text("synthetic artifact\n")
            if name == "artifact_hash":
                (output / "001-bad.bin").write_bytes(b"synthetic bytes only")
            return process

        real_open = Path.open

        def opened(path, *args, **kwargs):
            value = real_open(path, *args, **kwargs)
            if name == "log_error" and path == log and args and args[0] == "x":
                return FailingLog(value)
            return value

        real_digest = module.digest

        def synthetic_digest(path):
            if name == "artifact_hash" and path.name == "001-bad.bin":
                raise OSError("synthetic artifact hash failure")
            return real_digest(path)

        module.digest = synthetic_digest
        if name == "console_error":
            def broken_print(*args, **kwargs):
                raise BrokenPipeError("synthetic console failure")
            module.print = broken_print

        caught = None
        result = None
        argv = [str(copied), "--execute-fixed-septic27", "--preflight-review-sha256", review_hash]
        free = (64 * 2**30 - 1) if name == "low_disk" else 128 * 2**30
        with patch.object(sys, "argv", argv), \
             patch.object(module.subprocess, "Popen", fake_popen), \
             patch.object(module.shutil, "disk_usage", return_value=SimpleNamespace(free=free)), \
             patch.object(Path, "open", opened), contextlib.redirect_stdout(io.StringIO()):
            try:
                result = module.main()
            except BaseException as error:
                caught = error

        gated = name in {"bad_review", "bad_binding", "low_disk", "existing_output", "existing_log", "existing_start"}
        if gated:
            assert isinstance(caught, RuntimeError), (name, caught)
            assert launches == []
            assert not start.exists() or name == "existing_start"
            return {"case": name, "status": "passed", "mock_launch_count": 0}

        assert len(launches) == 1 and start.is_file()
        if name in {"success", "zero_stop"}:
            assert caught is None and result == (10 if name == "zero_stop" else 0)
            record = json.loads((output / "execution.json").read_text())
            assert record["returncode"] == result
            assert record["child_pid"] == process.pid
            assert record["binding_after_execution"] == record["binding"]
            assert record["artifact"]["000-good.txt"]["sha256"] == digest(output / "000-good.txt")
            assert "execution.log" in record["artifact"]
            assert not process.terminated and not process.killed and process.waits == [None]
            assert stream.closed and not log.exists()
        else:
            expected_type = KeyboardInterrupt if name == "interrupt" else BrokenPipeError if name == "console_error" else RuntimeError if name == "post_binding" else OSError
            assert isinstance(caught, expected_type), (name, caught)
            directory = build if name == "spawn_error" else output
            record = json.loads((directory / "launcher-failure.json").read_text())
            assert record["launcher_failure_type"] == expected_type.__name__
            assert not (output / "execution.json").exists()
            assert start.is_file()  # A failed attempt keeps the no-retry lock.
            if name == "spawn_error":
                assert log.is_file() and not output.exists()
            else:
                assert record["child_pid"] == process.pid
                assert (output / "execution.log").is_file() and stream.closed
                assert (output / "000-good.txt").is_file()
                if name in {"post_binding", "artifact_hash"}:
                    assert not process.terminated and process.waits == [None]
                elif name == "cleanup_error":
                    assert process.terminated and "child_cleanup_failure" in record
                elif name == "terminate_timeout":
                    assert process.terminated and process.killed and process.waits == [10, 10]
                else:
                    assert process.terminated and not process.killed and process.waits == [10]
                if name == "artifact_hash":
                    assert "000-good.txt" in record["artifact_hashed_before_failure"]
        return {"case": name, "status": "passed", "mock_launch_count": 1}


def main():
    assert digest(SOURCE) == SOURCE_SHA256, "Frozen launcher changed"
    cases = [
        "success", "zero_stop", "bad_review", "bad_binding", "low_disk",
        "existing_output", "existing_log", "existing_start", "spawn_error",
        "stream_error", "interrupt", "log_error", "console_error",
        "terminate_timeout", "cleanup_error", "post_binding", "artifact_hash",
    ]
    report = {
        "status": "passed_mock_only", "launcher_sha256": SOURCE_SHA256,
        "test_sha256": digest(Path(__file__)),
        "real_processes_started": 0, "physical_data_read": False,
        "case": [check_case(name) for name in cases],
    }
    with REPORT.open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps({"status": report["status"], "cases": len(cases), "report": str(REPORT)}))


if __name__ == "__main__":
    main()
