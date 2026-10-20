"""Build and rank the exact alternating Schur restriction from saved X and sparse D.

    uv run --no-project python <this.py> --solve-certificate <solve.json> \
        --d-input <D.bin> --matrix-output <E.f32> --output <schur.json>

D is the original U-basis pairing as little-endian <IIH> triplets, both halves.
No original B factorization is repeated. The native stage is limited to 300 s.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import struct
import subprocess
import tempfile


def file_digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve-certificate", type=Path)
    parser.add_argument("--d-input", type=Path)
    parser.add_argument("--matrix-output", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--build-only", action="store_true")
    argument = parser.parse_args()
    source = Path(__file__).with_suffix(".cpp").resolve()
    shared_source = source.with_name("nonic-wall-rank-engine.cpp")
    source_digest = hashlib.sha256(source.read_bytes()).hexdigest()
    shared_digest = hashlib.sha256(shared_source.read_bytes()).hexdigest()
    cache_key = hashlib.sha256((source_digest + shared_digest).encode()).hexdigest()
    target = Path(tempfile.gettempdir()) / f"nonic-wall-schur-engine-{cache_key[:20]}"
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
    if not all((argument.solve_certificate, argument.d_input,
                argument.matrix_output, argument.output)):
        parser.error("solve certificate, D input, matrix output, and output are required")
    solve_bytes = argument.solve_certificate.read_bytes()
    solve = json.loads(solve_bytes)
    if solve["rank"] != solve["rows"]:
        raise SystemExit("physical star formula requires full row rank of B")
    parent_path = Path(solve["factor_certificate"])
    parent_bytes = parent_path.read_bytes()
    if hashlib.sha256(parent_bytes).hexdigest() != solve["metadata"]["factor_certificate_sha256"]:
        raise SystemExit("parent rank certificate has changed since X was solved")
    parent = json.loads(parent_bytes)
    if solve["rank"] != parent["rank"] or solve["cols"] != parent["cols"]:
        raise SystemExit("solve and parent rank dimensions disagree")
    kernel = solve["kernel_coefficient"]
    x_path = Path(kernel["path"])
    if not x_path.is_absolute():
        x_path = Path(solve["working_directory"]) / x_path
    order = solve["kernel_column_order"]
    if order != parent["factorization"]["column_order"]:
        raise SystemExit("solve and factor column orders disagree")
    if sorted(order) != list(range(solve["cols"])):
        raise SystemExit("invalid kernel column permutation")
    permutation_file = Path(tempfile.gettempdir()) / f"nonic-schur-order-{os.getpid()}.u32"
    permutation_file.write_bytes(b"".join(struct.pack("<I", value) for value in order))
    d_digest = file_digest(argument.d_input)
    command = [
        str(target), "--pivot-size", str(solve["rank"]),
        "--free-size", str(solve["kernel_dimension"]), "--prime", str(solve["prime"]),
        "--x-input", str(x_path.resolve()), "--x-sha256", kernel["sha256"],
        "--column-order", str(permutation_file), "--d-input", str(argument.d_input.resolve()),
        "--d-sha256", d_digest, "--matrix-output", str(argument.matrix_output.resolve()),
        "--output", str(argument.output.resolve()),
    ]
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    try:
        subprocess.run(command, env=environment, check=True, timeout=300)
    finally:
        permutation_file.unlink(missing_ok=True)
    report = json.loads(argument.output.read_bytes())
    report["engine_source_sha256"] = source_digest
    report["shared_rank_engine_source_sha256"] = shared_digest
    report["solve_certificate"] = str(argument.solve_certificate.resolve())
    report["solve_certificate_sha256"] = hashlib.sha256(solve_bytes).hexdigest()
    report["rank_certificate"] = str(parent_path.resolve())
    report["rank_certificate_sha256"] = hashlib.sha256(parent_bytes).hexdigest()
    report["physical_B_input_sha256"] = parent["input_sha256"]
    pivot_determinant = parent["minor"]["determinant_mod_prime"]
    report["physical_wall_determinant_mod_prime"] = (
        pivot_determinant**2 * report["residual_determinant_mod_prime"] % solve["prime"]
    )
    report["determinant_identity"] = "det(full wall)=det(B_pivot)^2*det(residual)"
    report["d_input_path"] = str(argument.d_input.resolve())
    report["coefficient_provenance"] = solve["coefficient_provenance"]
    report["process_limit_seconds"] = 300
    temporary = argument.output.with_name(argument.output.name + f".wrapper.{os.getpid()}")
    temporary.write_text(json.dumps(report, indent=2) + "\n")
    temporary.replace(argument.output)


if __name__ == "__main__":
    main()
