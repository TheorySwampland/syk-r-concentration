"""Build or run the separate prime-251 undecic backend with unique safe PLUQ."""

import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("undecic_safe_backend", WORK / "undecic-safe-backend.py")
backend = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(backend)


def source_manifest():
    return backend.build_manifest("rank")


def validate_parent(parent, manifest, executable=None):
    """Reject an unsafe parent before consulting any build cache."""
    backend.require(parent.get("safe_backend_contract") == backend.CONTRACT
                    and parent.get("safe_backend_stage") == "rank",
                    "unsafe or legacy rank certificate is not accepted by the safe backend")
    if executable is None:
        _, executable = backend.verify_cached_engine(manifest)
    return backend.validate_parent(parent, manifest, executable)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-only", action="store_true")
    parser.add_argument("--rows", type=int)
    parser.add_argument("--cols", type=int)
    parser.add_argument("--prime", type=int, choices=(251,))
    parser.add_argument("--input", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--factor-output", type=Path)
    parser.add_argument("--kernel-output", type=Path)
    parser.add_argument("--solve-certificate", type=Path)
    parser.add_argument("--plan-only", action="store_true")
    parser.add_argument("--format", choices=("triplet-u32-u32-u16", "dense-u16", "text-triplet"),
                        default="triplet-u32-u32-u16")
    parser.add_argument("--timeout-seconds", type=int, default=backend.TIMEOUT_CAP)
    parser.add_argument("--max-peak-bytes", type=int, default=backend.PEAK_CAP)
    parser.add_argument("--max-matrix-bytes", type=int, default=backend.ARRAY_CAP)
    metadata_flags = {
        "seed": "coefficient_seed",
        "source_sha256": "constructor_sha256",
        "coefficient_sha256": "coefficient_sha256",
        "row_basis_sha256": "row_basis_sha256",
        "column_basis_sha256": "column_basis_sha256",
    }
    for name in metadata_flags:
        parser.add_argument("--" + name.replace("_", "-"))
    argument = parser.parse_args()
    backend.require(1 <= argument.timeout_seconds <= backend.TIMEOUT_CAP,
                    "native stage timeout must be between 1 and 300 seconds")
    backend.require(1 <= argument.max_peak_bytes <= backend.PEAK_CAP,
                    "process RSS cap must be positive and at most 8 GiB")
    backend.require(1 <= argument.max_matrix_bytes <= backend.ARRAY_CAP,
                    "dense array cap must be positive and at most 3 GiB")
    manifest = source_manifest()
    target, executable = backend.build_engine(manifest)
    if argument.build_only:
        backend.require(len(sys.argv) == 2, "--build-only must be used alone")
        print(target)
        return
    backend.require(argument.output is not None, "--output is required")
    output = argument.output.resolve()
    trace_path = backend.trace_path(output)
    backend.fresh(output, trace_path, argument.factor_output, argument.kernel_output)
    parent = parent_hash = parent_path = None
    metadata = {}
    if argument.solve_certificate:
        backend.require(not argument.plan_only and argument.kernel_output is not None,
                        "saved-factor solve requires kernel output and cannot be plan-only")
        backend.require(all(value is None for value in (
            argument.rows, argument.cols, argument.prime, argument.input, argument.factor_output,
            *(getattr(argument, name) for name in metadata_flags),
        )), "solve certificate supplies all matrix, factor and coefficient metadata")
        parent_path = argument.solve_certificate.resolve()
        parent, parent_hash = backend.read_json(parent_path)
        factor_path = validate_parent(parent, manifest, executable)
        rows, cols, prime = parent["rows"], parent["cols"], parent["prime"]
        command = [
            str(target), "--solve-factor", "--input", str(factor_path),
            "--factor-rank", str(parent["rank"]),
            "--factor-sha256", parent["factorization"]["sha256"],
            "--factor-certificate-sha256", parent_hash,
            "--kernel-output", str(argument.kernel_output.resolve()),
        ]
        metadata = {key: parent["metadata"][key] for key in metadata_flags.values()
                    if key in parent["metadata"]}
    else:
        backend.require(argument.rows is not None and argument.cols is not None
                        and argument.prime == 251, "rows, cols and --prime 251 are required")
        rows, cols, prime = argument.rows, argument.cols, argument.prime
        backend.require(0 < rows <= (1 << 32) - 1 and 0 < cols <= (1 << 32) - 1,
                        "safe rank requires positive uint32 matrix dimensions")
        backend.require(argument.input is not None or argument.plan_only, "--input is required")
        backend.require(argument.kernel_output is None, "kernel output requires solve-certificate")
        command = [str(target), "--format", argument.format]
        if argument.input:
            command += ["--input", str(argument.input.resolve())]
        if argument.factor_output:
            command += ["--factor-output", str(argument.factor_output.resolve())]
        if argument.plan_only:
            command += ["--plan-only"]
        metadata = {key: getattr(argument, name) for name, key in metadata_flags.items()
                    if getattr(argument, name) is not None}
    backend.require(4 * rows * cols <= argument.max_matrix_bytes,
                    "matrix exceeds the configured array cap")
    command += [
        "--rows", str(rows), "--cols", str(cols), "--prime", str(prime),
        "--output", str(output), "--max-matrix-bytes", str(argument.max_matrix_bytes),
    ]
    for name, key in metadata_flags.items():
        if key in metadata:
            command += ["--" + name.replace("_", "-"), metadata[key]]
    source_flags = {
        "--engine-sha256": "engine_source_sha256",
        "--wrapper-sha256": "wrapper_sha256",
        "--origin-engine-sha256": "origin_engine_source_sha256",
        "--origin-wrapper-sha256": "origin_wrapper_sha256",
    }
    source_metadata = backend.expected_metadata(manifest)
    for flag, key in source_flags.items():
        command += [flag, source_metadata[key]]
    executes_pluq = parent is None and not argument.plan_only
    environment = backend.environment(trace_path if executes_pluq else None)
    bounded = backend.bounded_runtime()
    failure = None
    try:
        runtime = bounded.run_limited(
            command, environment, argument.timeout_seconds, argument.max_peak_bytes,
        )
    except bounded.StageLimitError as error:
        runtime, failure = error.report, str(error)
    stage = "solve" if parent is not None else "plan" if argument.plan_only else "rank"
    if runtime["returncode"] != 0 or failure:
        report = {
            "status": "incomplete_safe_native_stage",
            "failure": failure or f"native process exited with status {runtime['returncode']}",
            "native_peak_resident_bytes": None,
        }
        backend.attach_provenance(report, stage, manifest, executable, runtime)
        if trace_path.exists():
            report["unaccepted_pluq_trace"] = backend.record(trace_path)
        backend.publish_json(output, report, replace=output.exists())
        raise RuntimeError(report["failure"])
    report, _ = backend.read_json(output)
    backend.attach_provenance(report, stage, manifest, executable, runtime)
    report["matrix_byte_cap"] = argument.max_matrix_bytes
    report["pluq_executed"] = executes_pluq
    if executes_pluq:
        trace = backend.record(trace_path)
        backend.validate_trace(trace, rows, cols, report["rank"])
        report["pluq_trace"] = trace
        report["safe_pluq"] = {
            "trace": trace, "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
            "local_pluq_sha256": backend.LOCAL_PLUQ_SHA256, "no_new_factorization": False,
        }
    else:
        backend.require(not trace_path.exists(), "solve/plan unexpectedly produced a PLUQ trace")
    if parent is not None:
        report.update({
            "factor_certificate": str(parent_path),
            "factor_certificate_sha256": parent_hash,
            "coefficient_provenance": parent["metadata"],
            "physical_input_sha256": parent["input_sha256"],
            "kernel_column_order": parent["factorization"]["column_order"],
            "pivot_row_order": parent["factorization"]["row_order"],
            "pluq_trace": parent["pluq_trace"],
            "safe_pluq": {
                "trace": parent["pluq_trace"], "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
                "local_pluq_sha256": backend.LOCAL_PLUQ_SHA256, "no_new_factorization": True,
            },
        })
    backend.publish_json(output, report, replace=True)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-wall-safe-rank-engine: {error}") from error
