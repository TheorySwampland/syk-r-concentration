"""Recover one old physical star kernel from closed certificates.

    uv run --no-project python <this.py> --old-prefix nonic-mixed-chi27 \
        --prefix nonic-mixed-chi27
"""

import argparse
import importlib.util
import json
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--old-prefix", required=True)
    parser.add_argument("--prefix", required=True)
    args = parser.parse_args()
    for prefix in (args.old_prefix, args.prefix):
        if not re.fullmatch(r"nonic-[A-Za-z0-9-]+", prefix):
            parser.error("prefixes must be plain nonic artifact names")
    p.preflight()
    paths = [WORK / f"{args.old_prefix}-{suffix}.json"
             for suffix in ("rank", "solve", "schur")]
    rank, solve, schur = map(p.read_json, paths)
    records = {name: p.record(path) for name, path in zip(("rank", "solve", "schur"), paths)}
    baseline = {str(path): records[name]["sha256"]
                for name, path in zip(("rank", "solve", "schur"), paths)}
    r, h, s = rank["rank"], solve["kernel_dimension"], schur["residual_rank"]
    rows, k = rank["rows"] + rank["cols"], schur["residual_nullity"]
    if (any(value["prime"] != 251 for value in (rank, solve, schur))
            or r != rank["rows"] or r <= 0 or r + h != rank["cols"]
            or solve["rank"] != r or solve["rows"] != r or solve["cols"] != rank["cols"]
            or schur["pivot_size"] != r or schur["residual_dimension"] != h
            or h - s != k or k <= 0
            or schur["physical_wall_dimension"] != rows
            or schur["physical_wall_rank"] != rows - k):
        raise RuntimeError("closed certificates do not describe a full-row-rank star with a nonzero kernel")
    if (solve["metadata"]["factor_certificate_sha256"] != records["rank"]["sha256"]
            or schur["rank_certificate_sha256"] != records["rank"]["sha256"]
            or schur["solve_certificate_sha256"] != records["solve"]["sha256"]
            or schur["x_sha256"] != solve["kernel_coefficient"]["sha256"]):
        raise RuntimeError("closed rank/solve/Schur certificate hashes disagree")
    output = WORK / f"{args.prefix}-kernel.json"
    kernel_path = p.TMP / f"{args.prefix}-kernel.f32"
    temporary = p.TMP / f"{args.prefix}-kernel-index"
    for path in (output, kernel_path, *(temporary.with_suffix(suffix) for suffix in (
            ".b-row.u32", ".b-column.u32", ".s-row.u32", ".s-column.u32", ".schur-factor.f32"))):
        if path.exists():
            raise RuntimeError(f"refusing to repeat or overwrite output: {path}")
    command, coordinate_rows = p.kernel_command(
        *paths, temporary, output, kernel_path,
    )
    stdout, stderr, elapsed = p.run(command, 300)
    result = p.read_json(output)
    if (result["kernel"]["rows"] != rows or result["kernel"]["cols"] != k
            or result["kernel_dimension"] != k or result["known_wall_rank"] != rows - k
            or result["reconstructed_minor_rank"] != s or len(coordinate_rows) != k):
        raise RuntimeError("recovered kernel dimensions disagree with the closed Schur certificate")
    if {str(path): p.sha(path) for path in paths} != baseline:
        raise RuntimeError("a closed predecessor certificate changed during kernel recovery")
    result.update({
        "stage": "kernel", "prefix": args.prefix, "old_prefix": args.old_prefix,
        "command": list(map(str, command)), "process_limit_seconds": 300,
        "wall_seconds": elapsed, "kernel_file": p.record(kernel_path),
        "kernel_coordinate_rows": coordinate_rows, "old_certificate": records,
        "old_rank_certificate": records["rank"], "old_solve_certificate": records["solve"],
        "base_schur_certificate": records["schur"],
        "actual_old_wall_dimension": rows, "actual_old_wall_nullity": k,
        "closed_certificate_sha256": baseline, "closed_certificate_unchanged": True,
        "source_sha256": p.source_digest(), "wrapper_sha256": p.sha(Path(__file__)),
        "kernel_stage_metadata_complete": True,
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "status", "actual_old_wall_dimension", "actual_old_wall_nullity",
        "known_wall_rank", "peak_resident_bytes", "wall_seconds",
    )}, indent=2))


if __name__ == "__main__":
    main()
