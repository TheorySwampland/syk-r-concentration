"""Construct and certify one symmetric physical Schur restriction from saved factors."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import struct
import subprocess


DIRECTORY = Path(__file__).resolve().parent
ORIGIN = DIRECTORY / "nonic-wall-schur-engine.cpp"


def file_digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def publish(path: Path, data: dict) -> None:
    temporary = path.with_name(path.name + f".wrapper.{os.getpid()}")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve-certificate", type=Path)
    parser.add_argument("--d-input", type=Path)
    parser.add_argument("--d-certificate", type=Path)
    parser.add_argument("--matrix-output", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--build-only", action="store_true")
    argument = parser.parse_args()
    source = Path(__file__).with_suffix(".cpp").resolve()
    shared_source = DIRECTORY / "undecic-wall-rank-engine.cpp"
    shared_wrapper = DIRECTORY / "undecic-wall-rank-engine.py"
    digest = {
        "engine_source_sha256": file_digest(source),
        "shared_rank_engine_source_sha256": file_digest(shared_source),
        "wrapper_source_sha256": file_digest(Path(__file__).resolve()),
        "shared_rank_wrapper_sha256": file_digest(shared_wrapper),
        "origin_nonic_schur_source_sha256": file_digest(ORIGIN),
    }
    cache_key = hashlib.sha256(json.dumps(digest, sort_keys=True).encode()).hexdigest()
    target = Path("/tmp") / f"undecic-wall-schur-engine-{cache_key[:20]}"
    if not target.exists():
        config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
        flags = []
        for option in ("--cflags", "--libs", "--blas-libs"):
            flags.extend(shlex.split(subprocess.check_output([config, option], text=True)))
        subprocess.run([
            "clang++", "-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
            str(source), "-o", str(target), *flags, "-framework", "Accelerate",
        ], check=True, timeout=180)
    if argument.build_only:
        print(target)
        return
    if not all((
        argument.solve_certificate, argument.d_input, argument.d_certificate,
        argument.matrix_output, argument.output,
    )):
        parser.error("solve certificate, D input/certificate, matrix output, and output required")
    if argument.output.exists() or argument.matrix_output.exists():
        raise SystemExit("refusing to overwrite a Schur certificate or matrix")

    solve_path = argument.solve_certificate.resolve()
    solve_bytes = solve_path.read_bytes()
    solve = json.loads(solve_bytes)
    if solve["rank"] != solve["rows"]:
        raise SystemExit("direct symmetric-star formula requires full row rank of B")
    if solve["prime"] != 251:
        raise SystemExit("undecic backend supports prime 251")
    parent_path = Path(solve["factor_certificate"]).resolve()
    parent_bytes = parent_path.read_bytes()
    if hashlib.sha256(parent_bytes).hexdigest() != solve["metadata"]["factor_certificate_sha256"]:
        raise SystemExit("parent rank certificate has changed since X was solved")
    parent = json.loads(parent_bytes)
    if any(solve[key] != parent[key] for key in ("rank", "rows", "cols", "prime")):
        raise SystemExit("solve and parent rank dimensions or field disagree")
    kernel = solve["kernel_coefficient"]
    free = solve["cols"] - solve["rank"]
    if (
        solve["kernel_dimension"] != free
        or kernel["rows"] != solve["rank"]
        or kernel["cols"] != free
        or kernel["format"] != "float32-le-row-major"
        or kernel["byte_count"] != 4 * solve["rank"] * free
    ):
        raise SystemExit("kernel coefficient shape or storage does not match parent factor")
    x_path = Path(kernel["path"])
    if not x_path.is_absolute():
        x_path = Path(solve["working_directory"]) / x_path
    order = solve["kernel_column_order"]
    if order != parent["factorization"]["column_order"]:
        raise SystemExit("solve and factor column orders disagree")
    if sorted(order) != list(range(solve["cols"])):
        raise SystemExit("invalid kernel column permutation")
    if sorted(parent["factorization"]["row_order"]) != list(range(solve["rows"])):
        raise SystemExit("invalid factor row permutation")

    d_path = argument.d_input.resolve()
    d_digest = file_digest(d_path)
    d_certificate_path = argument.d_certificate.resolve()
    d_certificate_bytes = d_certificate_path.read_bytes()
    d_certificate = json.loads(d_certificate_bytes)
    if (
        d_certificate["output_sha256"] != d_digest
        or d_certificate["mode"] != "D"
        or d_certificate["prime"] != solve["prime"]
        or d_certificate["row_count"] != solve["cols"]
        or d_certificate["column_count"] != solve["cols"]
        or d_certificate["row_basis_sha256"] != parent["metadata"]["column_basis_sha256"]
        or d_certificate["column_basis_sha256"] != parent["metadata"]["column_basis_sha256"]
        or d_certificate["coefficient_sha256"] != parent["metadata"]["coefficient_sha256"]
    ):
        raise SystemExit("D construction does not match the physical B coefficient and U basis")

    permutation_file = Path("/tmp") / f"undecic-schur-order-{os.getpid()}.u32"
    permutation_file.write_bytes(b"".join(struct.pack("<I", value) for value in order))
    command = [
        str(target), "--pivot-size", str(solve["rank"]),
        "--free-size", str(free), "--prime", str(solve["prime"]),
        "--x-input", str(x_path.resolve()), "--x-sha256", kernel["sha256"],
        "--column-order", str(permutation_file), "--d-input", str(d_path),
        "--d-sha256", d_digest, "--matrix-output", str(argument.matrix_output.resolve()),
        "--output", str(argument.output.resolve()),
    ]
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    spec = importlib.util.spec_from_file_location("undecic_rank_wrapper", shared_wrapper)
    rank_wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rank_wrapper)
    try:
        runtime = rank_wrapper.run_limited(command, environment)
    except rank_wrapper.StageLimitError as error:
        publish(argument.output, {
            "status": "incomplete_schur_stage",
            "runtime": error.report,
            "solve_certificate": str(solve_path),
            "solve_certificate_sha256": hashlib.sha256(solve_bytes).hexdigest(),
            **digest,
        })
        raise SystemExit(str(error))
    finally:
        permutation_file.unlink(missing_ok=True)
    if runtime["returncode"]:
        raise SystemExit(runtime["returncode"])
    report = json.loads(argument.output.read_bytes())
    report.update(digest)
    report["solve_certificate"] = str(solve_path)
    report["solve_certificate_sha256"] = hashlib.sha256(solve_bytes).hexdigest()
    report["rank_certificate"] = str(parent_path)
    report["rank_certificate_sha256"] = hashlib.sha256(parent_bytes).hexdigest()
    report["physical_B_input_sha256"] = parent["input_sha256"]
    pivot_determinant = parent["minor"]["determinant_mod_prime"]
    sign = -1 if solve["rank"] % 2 else 1
    factor = sign * pivot_determinant**2
    report["physical_wall_determinant_mod_prime"] = (
        factor * report["residual_determinant_mod_prime"] % solve["prime"]
    )
    report["determinant_identity"] = (
        "det(full symmetric wall)=(-1)^m*det(B_pivot)^2*det(S)"
    )
    row_order = parent["minor"]["row_index"]
    pivot_order = order[:solve["rank"]]
    common = row_order + [solve["rows"] + index for index in pivot_order]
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
        "determinant_mod_prime": (
            factor * report["minor"]["determinant_mod_prime"] % solve["prime"]
        ),
        "identity": (
            "det Q[(W,P,I),(W,P,J)]=(-1)^m*det(B_P)^2*det S[I,J]"
        ),
    }
    report["d_input_path"] = str(d_path)
    report["d_construction_certificate"] = str(d_certificate_path)
    report["d_construction_certificate_sha256"] = hashlib.sha256(
        d_certificate_bytes
    ).hexdigest()
    report["coefficient_provenance"] = solve["coefficient_provenance"]
    report["process_limit_seconds"] = 300
    report["process_peak_budget_bytes"] = 8 << 30
    report["runtime"] = runtime
    publish(argument.output, report)


if __name__ == "__main__":
    main()
