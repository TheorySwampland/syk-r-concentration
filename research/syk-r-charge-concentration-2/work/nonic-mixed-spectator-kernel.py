"""Recover both physical spectator kernels from a certified square-block minor."""

import argparse
import importlib.util
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rank-certificate", required=True)
    parser.add_argument("--prefix", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"nonic-mixed-[a-z0-9-]+", args.prefix):
        parser.error("prefix must be one nonic-mixed artifact name")
    p.preflight()
    check_path = WORK / "nonic-spectator-kernel-check.json"
    check = p.read_json(check_path)
    assert "passed" in check["status"]
    for name, digest in check["source_sha256"].items():
        assert p.sha(WORK / name) == digest
    rank_path = p.resolve(args.rank_certificate)
    rank_hash = p.sha(rank_path)
    rank = p.read_json(rank_path)
    n, r = rank["rows"], rank["rank"]
    assert n == rank["cols"] and 0 < r < n
    raw = p.resolve(rank["input_path"])
    assert p.sha(raw) == rank["input_sha256"]
    output = WORK / f"{args.prefix}-kernel.json"
    kernel_path = p.TMP / f"{args.prefix}-kernel.f32"
    factor_path = p.TMP / f"{args.prefix}-minor-factor.f32"
    x_path = p.TMP / f"{args.prefix}-right.f32"
    y_path = p.TMP / f"{args.prefix}-left.f32"
    for path in (output, kernel_path, factor_path, x_path, y_path):
        if path.exists():
            raise RuntimeError(f"refusing to overwrite {path}")
    rows = p.index_file(p.TMP / f"{args.prefix}-minor-row.u32", rank["minor"]["row_index"])
    cols = p.index_file(p.TMP / f"{args.prefix}-minor-column.u32", rank["minor"]["column_index"])
    command = [
        p.build("nonic-spectator-kernel-engine.cpp"),
        "--size", n, "--rank", r, "--prime", 251,
        "--input", raw, "--input-sha256", rank["input_sha256"],
        "--pivot-rows", rows, "--pivot-columns", cols,
        "--factor-output", factor_path, "--kernel-output", kernel_path,
        "--right-compact-output", x_path, "--left-compact-output", y_path,
        "--source-sha256", p.sha(WORK / "nonic-spectator-kernel-engine.cpp"),
        "--backend-sha256", p.sha(WORK / "nonic-wall-rank-engine.cpp"),
        "--rank-certificate-sha256", rank_hash, "--output", output,
    ]
    stdout, stderr, elapsed = p.run(command)
    result = p.read_json(output)
    assert result["reconstructed_minor_rank"] == r
    assert result["reconstructed_minor_determinant_mod_prime"] == rank["minor"]["determinant_mod_prime"]
    assert result["kernel"]["rows"] == 2 * n and result["kernel"]["cols"] == 2 * (n - r)
    assert p.sha(rank_path) == rank_hash
    result.update({
        "command": list(map(str, command)), "process_limit_seconds": 300,
        "wall_seconds": elapsed, "old_rank_certificate": p.record(rank_path),
        "new_interface_check": p.record(check_path),
        "source_sha256": check["source_sha256"],
        "wrapper_sha256": p.sha(Path(__file__)),
        "kernel_file": p.record(kernel_path), "closed_certificate_unchanged": True,
        "purpose": "necessary solve factor and two kernels of the already certified minor",
    })
    p.publish(output, result)
    import json
    print(json.dumps({key: result[key] for key in (
        "status", "rank", "known_wall_rank", "peak_resident_bytes", "wall_seconds",
    )}, indent=2))


if __name__ == "__main__":
    main()
