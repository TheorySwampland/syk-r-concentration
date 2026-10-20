"""Build the separate Schur entry that captures its single completed PLUQ factor.

Use the existing safe Schur arguments plus --capture-prefix PREFIX. The native
entry writes PREFIX.factor.f32, four complete uint32 permutation files, and
PREFIX.capture.json. --matrix-output remains the unfactored Schur array.
Captured rank and physical-wall quantities remain candidates until the separate
physical Schur identity and complete S/LU identity checks pass.
"""

import argparse
import importlib.util
import os
from pathlib import Path
import struct
import sys
import time

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "undecic_schur_capture_backend", WORK / "undecic-schur-capture-backend.py",
)
capture_backend = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(capture_backend)
backend = capture_backend.backend


def validate_chain(solve_path, rank_manifest=None):
    return capture_backend.closed_schur_wrapper().validate_chain(solve_path, rank_manifest)


def add_physical_minor(report, solve, parent):
    order = solve["kernel_column_order"]
    sign = -1 if solve["rank"] % 2 else 1
    factor = sign * parent["minor"]["determinant_mod_prime"] ** 2
    report["physical_wall_determinant_mod_prime"] = (
        factor * report["residual_determinant_mod_prime"] % 251
    )
    report["determinant_identity"] = "det(full symmetric wall)=(-1)^m*det(B_pivot)^2*det(S)"
    common = parent["minor"]["row_index"] + [
        solve["rows"] + index for index in order[:solve["rank"]]
    ]
    report["physical_minor"] = {
        "size": 2 * solve["rank"] + report["residual_rank"],
        "basis": "original W basis followed by original U basis",
        "index_base": 0, "order": "listed factorization order, not sorted",
        "row_index": common + [
            solve["rows"] + order[solve["rank"] + index]
            for index in report["minor"]["row_index"]
        ],
        "column_index": common + [
            solve["rows"] + order[solve["rank"] + index]
            for index in report["minor"]["column_index"]
        ],
        "determinant_mod_prime": factor * report["minor"]["determinant_mod_prime"] % 251,
        "identity": "det Q[(W,P,I),(W,P,J)]=(-1)^m*det(B_P)^2*det S[I,J]",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-only", action="store_true")
    parser.add_argument("--solve-certificate", type=Path)
    parser.add_argument("--d-input", type=Path)
    parser.add_argument("--d-certificate", type=Path)
    parser.add_argument("--matrix-output", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--capture-prefix", type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=backend.TIMEOUT_CAP)
    parser.add_argument("--max-peak-bytes", type=int, default=backend.PEAK_CAP)
    argument = parser.parse_args()
    backend.require(1 <= argument.timeout_seconds <= backend.TIMEOUT_CAP,
                    "native stage timeout must be between 1 and 300 seconds")
    backend.require(1 <= argument.max_peak_bytes <= backend.PEAK_CAP,
                    "process RSS cap must be positive and at most 8 GiB")
    manifest = capture_backend.build_manifest()
    target, executable = capture_backend.build_engine(manifest)
    if argument.build_only:
        backend.require(len(sys.argv) == 2, "--build-only must be used alone")
        print(target)
        return
    backend.require(all((argument.solve_certificate, argument.d_input, argument.d_certificate,
                         argument.matrix_output, argument.output, argument.capture_prefix)),
                    "solve certificate, D input/certificate, matrix/output and capture-prefix are required")
    output = capture_backend.allowed_output(argument.output)
    matrix_output = capture_backend.allowed_output(argument.matrix_output)
    prefix = capture_backend.allowed_output(argument.capture_prefix)
    capture_paths = capture_backend.capture_paths(prefix)
    trace_path = backend.trace_path(output)
    backend.fresh(output, matrix_output, trace_path, *capture_paths.values())
    solve_path = argument.solve_certificate.resolve()
    rank_manifest = backend.build_manifest("rank")
    solve, solve_hash, parent_path, parent_hash, parent, x_path = validate_chain(
        solve_path, rank_manifest,
    )
    backend.require(solve["rank"] == solve["rows"],
                    "direct symmetric-star formula requires a full-row-rank safe B factor")
    free = solve["cols"] - solve["rank"]
    backend.require(free > 0, "capture Schur requires a positive residual dimension")
    order = solve["kernel_column_order"]
    d_path = argument.d_input.resolve()
    d_digest = backend.digest(d_path)
    d_certificate_path = argument.d_certificate.resolve()
    d_certificate, d_certificate_hash = backend.read_json(d_certificate_path)
    backend.require(
        d_certificate["status"] == "exact physical pairing generated"
        and d_certificate["output_sha256"] == d_digest
        and d_certificate["mode"] == "D" and d_certificate["prime"] == 251
        and d_certificate["row_count"] == solve["cols"]
        and d_certificate["column_count"] == solve["cols"]
        and d_certificate["row_basis_sha256"] == parent["metadata"]["column_basis_sha256"]
        and d_certificate["column_basis_sha256"] == parent["metadata"]["column_basis_sha256"]
        and d_certificate["coefficient_sha256"] == parent["metadata"]["coefficient_sha256"],
        "D construction differs from the physical B coefficient, basis or field",
    )
    permutation_file = Path("/tmp") / f"undecic-capture-schur-order-{os.getpid()}.u32"
    backend.fresh(permutation_file)
    with permutation_file.open("xb") as stream:
        for value in order:
            stream.write(struct.pack("<I", value))
    command = [
        str(target), "--pivot-size", str(solve["rank"]), "--free-size", str(free),
        "--prime", "251", "--x-input", str(x_path),
        "--x-sha256", solve["kernel_coefficient"]["sha256"],
        "--column-order", str(permutation_file), "--d-input", str(d_path),
        "--d-sha256", d_digest, "--matrix-output", str(matrix_output),
        "--output", str(output),
    ]
    environment = backend.environment(trace_path)
    environment["UNDECIC_SAFE_SCHUR_CAPTURE_PREFIX"] = str(prefix)
    bounded = backend.bounded_runtime()
    runtime = None
    failure = None
    report = None
    validation_started = None
    try:
        try:
            runtime = bounded.run_limited(
                command, environment, argument.timeout_seconds, argument.max_peak_bytes,
            )
        except bounded.StageLimitError as error:
            runtime, failure = error.report, str(error)
        backend.require(runtime["returncode"] == 0 and failure is None,
                        failure or f"native process exited with status {runtime['returncode']}")
        validation_started = time.monotonic()
        report, _ = backend.read_json(output)
        backend.require(report["status"] == "exact_physical_schur_rank"
                        and report["prime"] == 251 and report["pivot_size"] == solve["rank"]
                        and report["residual_dimension"] == free,
                        "native Schur report has an unexpected shape or status")
        trace = backend.record(trace_path)
        factorization, factor_capture = capture_backend.validate_capture(prefix, report, trace)
        unfactored = capture_backend.validate_unfactored_matrix(report, matrix_output)
        backend.require(backend.digest(solve_path) == solve_hash
                        and backend.digest(parent_path) == parent_hash
                        and backend.digest(d_certificate_path) == d_certificate_hash,
                        "a parent certificate changed during Schur capture")
        backend.attach_provenance(report, "schur", manifest, executable, runtime)
        report.update({
            "native_status": report["status"],
            "status": "candidate_physical_schur_with_saved_factor",
            "method": "symmetric_Schur_with_one_unique_safe_PLUQ_and_factor_capture",
            "capture_contract": capture_backend.CONTRACT,
            "capture_prefix": str(prefix),
            "factorization": factorization,
            "factor_capture": factor_capture,
            "unfactored_matrix": unfactored,
            "pluq_executed": True, "pluq_trace": trace,
            "safe_pluq": {
                "trace": trace, "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
                "local_pluq_sha256": backend.LOCAL_PLUQ_SHA256, "no_new_factorization": False,
            },
            "single_factorization_capture": True,
            "rank_certified": False,
            "schur_identity_certified": False,
            "independent_checks_pending": ["physical Schur identity", "complete retained S/LU identity"],
            "parent_pluq_trace": parent["pluq_trace"],
            "solve_certificate": str(solve_path), "solve_certificate_sha256": solve_hash,
            "rank_certificate": str(parent_path), "rank_certificate_sha256": parent_hash,
            "physical_B_input_sha256": parent["input_sha256"],
            "d_input_path": str(d_path),
            "d_construction_certificate": str(d_certificate_path),
            "d_construction_certificate_sha256": d_certificate_hash,
            "coefficient_provenance": solve["coefficient_provenance"],
            "native_command": command,
            "native_capture_environment": {
                "UNDECIC_SAFE_PLUQ_REPORT": str(trace_path),
                "UNDECIC_SAFE_SCHUR_CAPTURE_PREFIX": str(prefix),
            },
            "wrapper_validation_seconds": time.monotonic() - validation_started,
        })
        add_physical_minor(report, solve, parent)
    except Exception as error:
        failure = str(error)
    finally:
        permutation_file.unlink(missing_ok=True)
    if failure:
        failure_report = {
            "status": "incomplete_or_invalid_schur_factor_capture",
            "capture_contract": capture_backend.CONTRACT,
            "failure": failure, "native_command": command,
            "capture_prefix": str(prefix),
            "solve_certificate": str(solve_path), "solve_certificate_sha256": solve_hash,
            "rank_certified": False, "schur_identity_certified": False,
            "retained_capture_path": {
                name: str(path) for name, path in capture_paths.items() if path.exists()
            },
        }
        if runtime is not None:
            backend.attach_provenance(failure_report, "schur", manifest, executable, runtime)
        else:
            failure_report.update({
                "build_provenance": manifest, "executable": executable,
                "process_limit_seconds": argument.timeout_seconds,
                "process_peak_byte_cap": argument.max_peak_bytes,
            })
        if report is not None:
            failure_report["unaccepted_native_report"] = report
        backend.publish_json(output, failure_report, replace=output.exists())
        raise RuntimeError(failure)
    backend.publish_json(output, report, replace=True)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-wall-safe-capture-schur-engine: {error}") from error
