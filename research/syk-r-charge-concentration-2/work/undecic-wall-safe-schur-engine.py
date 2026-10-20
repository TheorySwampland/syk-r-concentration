"""Build or run the symmetric Schur backend with the unique safe PLUQ entry."""

import argparse
import importlib.util
import os
from pathlib import Path
import struct
import sys

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("undecic_safe_backend", WORK / "undecic-safe-backend.py")
backend = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(backend)


def validate_chain(solve_path, rank_manifest=None):
    """Validate the exact safe rank/solve chain without launching a native job."""
    solve, solve_hash = backend.read_json(solve_path)
    backend.require(solve.get("safe_backend_contract") == backend.CONTRACT
                    and solve.get("safe_backend_stage") == "solve",
                    "unsafe or legacy solve certificate is not accepted by the safe backend")
    if rank_manifest is None:
        rank_manifest = backend.build_manifest("rank")
    _, rank_executable = backend.verify_cached_engine(rank_manifest)
    parent_path, parent_hash, parent, x_path = backend.validate_solve(
        solve, rank_manifest, rank_executable,
    )
    return solve, solve_hash, parent_path, parent_hash, parent, x_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-only", action="store_true")
    parser.add_argument("--solve-certificate", type=Path)
    parser.add_argument("--d-input", type=Path)
    parser.add_argument("--d-certificate", type=Path)
    parser.add_argument("--matrix-output", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=backend.TIMEOUT_CAP)
    parser.add_argument("--max-peak-bytes", type=int, default=backend.PEAK_CAP)
    argument = parser.parse_args()
    backend.require(1 <= argument.timeout_seconds <= backend.TIMEOUT_CAP,
                    "native stage timeout must be between 1 and 300 seconds")
    backend.require(1 <= argument.max_peak_bytes <= backend.PEAK_CAP,
                    "process RSS cap must be positive and at most 8 GiB")
    manifest = backend.build_manifest("schur")
    target, executable = backend.build_engine(manifest)
    if argument.build_only:
        backend.require(len(sys.argv) == 2, "--build-only must be used alone")
        print(target)
        return
    backend.require(all((argument.solve_certificate, argument.d_input, argument.d_certificate,
                         argument.matrix_output, argument.output)),
                    "solve certificate, D input/certificate, matrix output and output are required")
    output, matrix_output = argument.output.resolve(), argument.matrix_output.resolve()
    trace_path = backend.trace_path(output)
    backend.fresh(output, matrix_output, trace_path)
    solve_path = argument.solve_certificate.resolve()
    rank_manifest = backend.build_manifest("rank")
    solve, solve_hash, parent_path, parent_hash, parent, x_path = validate_chain(
        solve_path, rank_manifest,
    )
    backend.require(solve["rank"] == solve["rows"],
                    "direct symmetric-star formula requires a full-row-rank safe B factor")
    free = solve["cols"] - solve["rank"]
    backend.require(free > 0, "safe Schur requires a positive residual dimension")
    order = solve["kernel_column_order"]
    d_path = argument.d_input.resolve()
    d_digest = backend.digest(d_path)
    d_certificate_path = argument.d_certificate.resolve()
    d_certificate, d_certificate_hash = backend.read_json(d_certificate_path)
    backend.require(
        d_certificate["output_sha256"] == d_digest
        and d_certificate["mode"] == "D" and d_certificate["prime"] == 251
        and d_certificate["row_count"] == solve["cols"]
        and d_certificate["column_count"] == solve["cols"]
        and d_certificate["row_basis_sha256"] == parent["metadata"]["column_basis_sha256"]
        and d_certificate["column_basis_sha256"] == parent["metadata"]["column_basis_sha256"]
        and d_certificate["coefficient_sha256"] == parent["metadata"]["coefficient_sha256"],
        "D construction differs from the physical B coefficient, basis or field",
    )
    permutation_file = Path("/tmp") / f"undecic-safe-schur-order-{os.getpid()}.u32"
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
    bounded = backend.bounded_runtime()
    failure = None
    try:
        try:
            runtime = bounded.run_limited(
                command, backend.environment(trace_path),
                argument.timeout_seconds, argument.max_peak_bytes,
            )
        except bounded.StageLimitError as error:
            runtime, failure = error.report, str(error)
    finally:
        permutation_file.unlink(missing_ok=True)
    if runtime["returncode"] != 0 or failure:
        report = {
            "status": "incomplete_safe_schur_stage",
            "failure": failure or f"native process exited with status {runtime['returncode']}",
            "solve_certificate": str(solve_path), "solve_certificate_sha256": solve_hash,
            "native_peak_resident_bytes": None,
        }
        backend.attach_provenance(report, "schur", manifest, executable, runtime)
        if trace_path.exists():
            report["unaccepted_pluq_trace"] = backend.record(trace_path)
        backend.publish_json(output, report, replace=output.exists())
        raise RuntimeError(report["failure"])
    report, _ = backend.read_json(output)
    trace = backend.record(trace_path)
    backend.validate_trace(trace, free, free, report["residual_rank"])
    backend.attach_provenance(report, "schur", manifest, executable, runtime)
    report.update({
        "pluq_executed": True, "pluq_trace": trace,
        "safe_pluq": {
            "trace": trace, "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
            "local_pluq_sha256": backend.LOCAL_PLUQ_SHA256, "no_new_factorization": False,
        },
        "parent_pluq_trace": parent["pluq_trace"],
        "solve_certificate": str(solve_path), "solve_certificate_sha256": solve_hash,
        "rank_certificate": str(parent_path), "rank_certificate_sha256": parent_hash,
        "physical_B_input_sha256": parent["input_sha256"],
        "d_input_path": str(d_path),
        "d_construction_certificate": str(d_certificate_path),
        "d_construction_certificate_sha256": d_certificate_hash,
        "coefficient_provenance": solve["coefficient_provenance"],
    })
    pivot_determinant = parent["minor"]["determinant_mod_prime"]
    sign = -1 if solve["rank"] % 2 else 1
    factor = sign * pivot_determinant**2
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
        "index_base": 0,
        "order": "listed factorization order, not sorted",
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
    backend.publish_json(output, report, replace=True)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-wall-safe-schur-engine: {error}") from error
