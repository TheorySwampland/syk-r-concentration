#!/usr/bin/env python3
"""Build and run only bounded synthetic arithmetic checks, never physical data."""

from __future__ import annotations

import hashlib
import json
import platform
import re
import shlex
import subprocess
import time
from pathlib import Path


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    message = Path(__file__).resolve().parent
    stem = "strong-septic27-sl2-degree-ten-independent-arithmetic"
    source = message / f"{stem}-test.cpp"
    header = message / f"{stem}.hpp"
    build = message.parent / "work" / f"{stem}-test-v2"
    build.mkdir(exist_ok=False)
    record: dict = {
        "scope": "synthetic arithmetic only; no physical source or data read",
        "platform": platform.platform(),
        "compiler": subprocess.check_output(["clang++", "--version"], text=True),
        "source_sha256": {str(path): digest(path) for path in (source, header, Path(__file__))},
        "command": [],
        "artifact_sha256": {},
    }
    log: list[str] = []

    def run(command: list[str], expected_success: bool = True) -> subprocess.CompletedProcess:
        start = time.monotonic()
        process = subprocess.run(command, text=True, capture_output=True, timeout=120)
        elapsed = time.monotonic() - start
        entry = {
            "argv": command,
            "exit_code": process.returncode,
            "elapsed_seconds": elapsed,
            "stdout": process.stdout,
            "stderr": process.stderr,
        }
        record["command"].append(entry)
        log.extend([f"$ {shlex.join(command)}\n", process.stdout, process.stderr,
                    f"exit_code={process.returncode}; elapsed_seconds={elapsed:.6f}\n"])
        if (process.returncode == 0) != expected_success:
            raise RuntimeError(f"Unexpected status for {command}")
        return process

    flags = ["clang++", "-std=c++20", "-O3", "-fno-fast-math",
             "-ffp-contract=off", "-pthread", "-Wall", "-Wextra", "-Werror"]
    try:
        for name, extra in (("native", []), ("scalar", ["-U__aarch64__"]),
                            ("sanitizer", ["-O1", "-g", "-fsanitize=address,undefined",
                                           "-fno-omit-frame-pointer"])):
            executable = build / name
            run([*flags, *extra, str(source), "-o", str(executable)])
            record["artifact_sha256"][str(executable)] = digest(executable)
            result = json.loads(run([str(executable)]).stdout)
            if result["status"] != "pass":
                raise RuntimeError("Synthetic execution did not pass")
        assembly = build / "native.s"
        run([*flags, "-S", str(source), "-o", str(assembly)])
        assembly_text = assembly.read_text()
        neon_fma = re.findall(r"\bfmla(?:\.2d\b[^\n]*|\s+[^\n]*\.2d)", assembly_text)
        scalar_fma = re.findall(r"\bfmadd\s+d\d+", assembly_text)
        if not neon_fma or not scalar_fma:
            raise RuntimeError("Expected ordinary binary64 FMA instructions absent")
        record["assembly_evidence"] = {
            "neon_binary64_fmla_count": len(neon_fma),
            "scalar_binary64_fmadd_count": len(scalar_fma),
            "neon_sample": neon_fma[:3],
            "scalar_sample": scalar_fma[:3],
        }
        record["artifact_sha256"][str(assembly)] = digest(assembly)
        for name, forbidden_flag in (("fast-math", "-ffast-math"),
                                     ("finite-math-only", "-ffinite-math-only")):
            result = run([*flags, forbidden_flag, "-fsyntax-only", str(source)],
                         expected_success=False)
            if "requires compilation without fast-math" not in result.stderr:
                raise RuntimeError(f"{name} did not fail at the arithmetic guard")
        record["status"] = "pass"
    except BaseException as error:
        record["status"] = "fail"
        record["error"] = repr(error)
        raise
    finally:
        log_path = message / f"{stem}-test.log"
        log_path.write_text("".join(log))
        record["artifact_sha256"][str(log_path)] = digest(log_path)
        report = message / f"{stem}-test.json"
        report.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({"status": record["status"], "report": str(report)}))


if __name__ == "__main__":
    main()
