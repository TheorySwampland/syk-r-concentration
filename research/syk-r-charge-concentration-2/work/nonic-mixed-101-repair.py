"""Retain one same-input full factor and recover its candidate kernels.

The historical rank/minor remains untouched. Candidate kernels are not
published for mixed production until the separate integer residual succeeds.
"""

import argparse
import importlib.util
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-101-repair"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def fresh(*paths):
    for path in paths:
        require(not Path(path).exists(), f"refusing to overwrite or repeat: {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("factor", "kernel"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    old_path = WORK / "nonic-finite-case-101-rank.json"
    old = p.read_json(old_path)
    old_hash = p.sha(old_path)
    n = old["rows"]
    require(n == old["cols"] == 17802 and old["prime"] == 251, "unexpected old101 dimensions")
    source = p.resolve(old["input_path"])
    require(p.sha(source) == old["input_sha256"], "old101 physical input changed")
    output = WORK / f"{PREFIX}-{'rank' if stage == 'factor' else 'kernel-native'}.json"
    fresh(output)
    if stage == "factor":
        native_source = WORK / "nonic-spectator-full-factor-engine.cpp"
        factor_path = p.TMP / f"{PREFIX}-factor.f32"
        fresh(factor_path)
        command = [
            p.build(native_source.name), "--rows", n, "--cols", n, "--prime", 251,
            "--input", source, "--format", "triplet-u32-u32-u16",
            "--output", output, "--factor-output", factor_path,
            "--max-matrix-bytes", 2 << 30,
        ]
        flag = {
            "coefficient_seed": "--seed",
            "constructor_sha256": "--source-sha256",
            "coefficient_sha256": "--coefficient-sha256",
            "row_basis_sha256": "--row-basis-sha256",
            "column_basis_sha256": "--column-basis-sha256",
        }
        for name, option in flag.items():
            command.extend((option, old["metadata"][name]))
        stdout, stderr, elapsed = p.run(command, 300)
        result = p.read_json(output)
        factor = result["factorization"]
        require(result["rows"] == result["cols"] == n and result["prime"] == 251
                and result["input_sha256"] == old["input_sha256"],
                "new factor used a different physical B")
        require(all(len(factor[key]) == n for key in
                    ("row_lapack", "column_lapack", "row_order", "column_order")),
                "raw and decoded permutations must all be retained")
        require(p.sha(factor_path) == factor["sha256"], "retained factor hash mismatch")
        result.update({
            "same_physical_B_as_historical_certificate": True,
            "historical_rank_certificate": p.record(old_path),
            "historical_rank_report": old["rank"],
            "new_rank_matches_historical_report": result["rank"] == old["rank"],
            "decoded_minor_rows_match_historical": result["minor"]["row_index"] == old["minor"]["row_index"],
            "decoded_minor_columns_match_historical": result["minor"]["column_index"] == old["minor"]["column_index"],
            "rank_and_minor_repair_pending": True,
            "scope": "one necessary same-input full factor; physical permutation/rank claims pending exact kernel residual",
        })
    else:
        rank_path = WORK / f"{PREFIX}-rank.json"
        rank = p.read_json(rank_path)
        factor = rank["factorization"]
        r = rank["rank"]
        require(0 < r < n and rank["input_sha256"] == old["input_sha256"], "unexpected retained rank")
        check_path = WORK / "nonic-spectator-factor-kernel-check.json"
        check = p.read_json(check_path)
        require("passed" in check["status"], "retained-factor kernel interface is unchecked")
        for name, digest in check["source_sha256"].items():
            require(p.sha(WORK / name) == digest, f"checked source changed: {name}")
        row_path = p.TMP / f"{PREFIX}-row.u32"
        column_path = p.TMP / f"{PREFIX}-column.u32"
        kernel_path = p.TMP / f"{PREFIX}-kernel.f32"
        minor_path = p.TMP / f"{PREFIX}-minor-factor.f32"
        right_path = p.TMP / f"{PREFIX}-right.f32"
        left_path = p.TMP / f"{PREFIX}-left.f32"
        fresh(row_path, column_path, kernel_path, minor_path, right_path, left_path)
        p.index_file(row_path, factor["row_order"])
        p.index_file(column_path, factor["column_order"])
        native_source = WORK / "nonic-spectator-factor-kernel-engine.cpp"
        command = [
            p.build(native_source.name), "--size", n, "--rank", r, "--prime", 251,
            "--factor-input", p.resolve(factor["path"]), "--factor-sha256", factor["sha256"],
            "--row-order", row_path, "--column-order", column_path,
            "--minor-determinant", rank["minor"]["determinant_mod_prime"],
            "--factor-output", minor_path, "--kernel-output", kernel_path,
            "--right-compact-output", right_path, "--left-compact-output", left_path,
            "--source-sha256", p.sha(native_source),
            "--backend-sha256", p.sha(WORK / "nonic-wall-rank-engine.cpp"),
            "--rank-certificate-sha256", p.sha(rank_path), "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command, 300)
        result = p.read_json(output)
        require(result["kernel"]["rows"] == 2 * n
                and result["kernel"]["cols"] == 2 * (n-r), "candidate kernel shape disagrees")
        result.update({
            "old_rank_certificate": p.record(rank_path),
            "historical_rank_certificate": p.record(old_path),
            "kernel_file": p.record(kernel_path),
            "new_interface_check": p.record(check_path),
            "physical_kernel_validation_pending": True,
            "scope": "candidate physical kernel; do not use until exact B and transpose residuals pass",
        })
    require(result["peak_resident_bytes"] < 6 << 30, "resident memory exceeded six GiB")
    require(p.sha(old_path) == old_hash, "historical certificate changed")
    result.update({
        "stage": stage, "command": list(map(str, command)), "wall_seconds": elapsed,
        "process_limit_seconds": 300, "wrapper_sha256": p.sha(Path(__file__)),
        "native_source_sha256": p.sha(native_source), "stdout": stdout.strip(),
        "stderr": stderr.strip(), "historical_certificate_unchanged": True,
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "kernel_dimension", "new_rank_matches_historical_report",
        "decoded_minor_rows_match_historical", "decoded_minor_columns_match_historical",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
