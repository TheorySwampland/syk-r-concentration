"""Literal spectator1346 kernel and projected full-star329 second order."""

import argparse
import importlib.util
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-second-order-1346"


def inspect(node):
    if isinstance(node, dict):
        if {"path", "sha256", "bytes"} <= node.keys():
            path = p.resolve(node["path"])
            assert path.stat().st_size == node["bytes"] and p.sha(path) == node["sha256"]
        for value in node.values():
            inspect(value)
    elif isinstance(node, list):
        for value in node:
            inspect(value)


def checked_binary(stem):
    check_path = WORK / f"{stem}-check.json"
    check = p.read_json(check_path)
    assert "passed" in check["status"]
    for name, digest in check["source_sha256"].items():
        assert p.sha(WORK / name) == digest
    return p.build(f"{stem}-engine.cpp"), p.record(check_path), check["source_sha256"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=("kernel", "cross", "coupling"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    m = p.read_json(manifest_path)
    inspect(m)
    assert m["rows"] == 37864 and m["columns"] == 44564
    rank_path = WORK / "nonic-mixed-chi1346-rank.json"
    row_rank = p.read_json(rank_path)
    n, r = row_rank["rows"], row_rank["rank"]
    k = 2 * (n - r)
    assert n == row_rank["cols"] == 18932 and k > 0
    assert m["row_old_wall_nullity"] == k
    assert max(4 * 37864 * k, 4 * 44564 * k, 4 * k * k) < 2 << 30
    output = WORK / f"{PREFIX}-{stage}.json"
    if output.exists():
        raise RuntimeError("completed stage exists; inspect instead of rerunning")
    old_paths = [rank_path, WORK / "nonic-finite-star-rank.json",
                 WORK / "nonic-finite-star-solve.json", WORK / "nonic-finite-star-schur-rank.json"]
    baseline = {str(path): p.sha(path) for path in old_paths}
    planned = m["planned_cross_argv"]
    cross_path = p.resolve(planned[planned.index("--output") + 1])
    kernel_path = p.TMP / f"{PREFIX}-kernel.f32"
    interface_check, native_hashes = None, {}
    if stage == "kernel":
        factor = row_rank["factorization"]
        rows = p.index_file(p.TMP / f"{PREFIX}-b-row.u32", factor["row_order"])
        cols = p.index_file(p.TMP / f"{PREFIX}-b-column.u32", factor["column_order"])
        binary, interface_check, native_hashes = checked_binary("nonic-spectator-factor-kernel")
        command = [
            binary, "--size", n, "--rank", r, "--prime", 251,
            "--factor-input", p.resolve(factor["path"]), "--factor-sha256", factor["sha256"],
            "--row-order", rows, "--column-order", cols,
            "--minor-determinant", row_rank["minor"]["determinant_mod_prime"],
            "--factor-output", p.TMP / f"{PREFIX}-minor-factor.f32",
            "--kernel-output", kernel_path,
            "--right-compact-output", p.TMP / f"{PREFIX}-right.f32",
            "--left-compact-output", p.TMP / f"{PREFIX}-left.f32",
            "--source-sha256", p.sha(WORK / "nonic-spectator-factor-kernel-engine.cpp"),
            "--backend-sha256", p.sha(WORK / "nonic-wall-rank-engine.cpp"),
            "--rank-certificate-sha256", p.sha(rank_path), "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        assert result["kernel"]["rows"] == 37864 and result["kernel"]["cols"] == k
        result["kernel_file"] = p.record(kernel_path)
        result["new_literal_rank_certificate"] = p.record(rank_path)
    elif stage == "cross":
        if cross_path.exists():
            raise RuntimeError("literal cross stream already exists")
        command = [p.build("nonic-mixed-cross-stream.cpp"), *planned[1:]]
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        assert construction["rows"] == 37864 and construction["columns"] == 44564
        result = {"status": "literal mixed cross stream generated",
                  "construction": construction, "matrix": p.record(cross_path)}
    else:
        kernel_certificate = WORK / f"{PREFIX}-kernel.json"
        kernel = p.read_json(kernel_certificate)
        cross_certificate = WORK / f"{PREFIX}-cross.json"
        cross = p.read_json(cross_certificate)
        assert p.sha(kernel_path) == kernel["kernel_file"]["sha256"]
        assert p.sha(cross_path) == cross["matrix"]["sha256"]
        old_rank, old_solve, old_schur = map(p.read_json, old_paths[1:])
        assert old_schur["rank_certificate_sha256"] == p.sha(old_paths[1])
        assert old_schur["solve_certificate_sha256"] == p.sha(old_paths[2])
        assert old_solve["metadata"]["factor_certificate_sha256"] == p.sha(old_paths[1])
        assert old_rank["rank"] == old_rank["rows"] == 15808
        assert old_schur["residual_rank"] == old_schur["residual_dimension"] == 12948
        factor, x = old_rank["factorization"], old_solve["kernel_coefficient"]
        rows = p.index_file(p.TMP / f"{PREFIX}-star-row.u32", factor["row_order"])
        cols = p.index_file(p.TMP / f"{PREFIX}-star-column.u32", factor["column_order"])
        binary, interface_check, native_hashes = checked_binary("nonic-star-projected")
        command = [
            binary, "--pivot-size", 15808, "--free-size", 12948, "--rhs-width", k, "--prime", 251,
            "--b-factor", p.resolve(factor["path"]), "--b-factor-sha256", factor["sha256"],
            "--b-row-order", rows, "--b-column-order", cols,
            "--x", p.resolve(x["path"]), "--x-sha256", x["sha256"],
            "--f", p.resolve(old_schur["d_input_path"]), "--f-sha256", old_schur["d_sha256"],
            "--schur", p.resolve(old_schur["matrix"]["path"]),
            "--schur-sha256", old_schur["matrix"]["sha256"],
            "--schur-factor-output", p.TMP / f"{PREFIX}-220-schur-factor.f32",
            "--g-input", cross_path, "--g-sha256", cross["matrix"]["sha256"],
            "--kernel-input", kernel_path, "--kernel-sha256", kernel["kernel_file"]["sha256"],
            "--kernel-rows", 37864, "--kernel-cols", k,
            "--rhs-output", p.TMP / f"{PREFIX}-U.f32",
            "--form-output", p.TMP / f"{PREFIX}-H2.f32", "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["kernel_certificate"] = p.record(kernel_certificate)
        result["cross_certificate"] = p.record(cross_certificate)
        result["target_rank"] = k
        result["old_wall_rank_sum"] = 2 * r + 44564
        result["formal_wall_rank_lower_bound"] = result["old_wall_rank_sum"] + result["rank"]
        result["formal_wall_nullity_upper_bound"] = 82428 - result["formal_wall_rank_lower_bound"]
        result["cohomology_upper_bound"] = result["formal_wall_nullity_upper_bound"]
        result["weighted_cohomology_upper_bound"] = 108 * result["cohomology_upper_bound"]
        result["target_met"] = result["rank"] == k
        result["formal_identity"] = "Schur=A1346+t^2*G*A329^-1*G^T; kernel leading term=t^2*H2+O(t^4)"
    assert baseline == {str(path): p.sha(path) for path in old_paths}
    result.update({
        "stage": stage, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed,
        "preparation_manifest": p.record(manifest_path),
        "closed_certificate_sha256": baseline, "closed_certificate_unchanged": True,
        "source_sha256": {**p.source_digest(), **native_hashes},
        "wrapper_sha256": p.sha(Path(__file__)), "actual_old_wall_nullity": k,
        "incoming_dimension": 0, "orbit_weight": 108, "formal_wall_dimension": 82428,
        "scope": "literal 1346/329 mixed orbit (1O,b=2)",
    })
    if interface_check:
        result["new_interface_check"] = interface_check
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "actual_old_wall_nullity", "target_met",
        "formal_wall_nullity_upper_bound", "weighted_cohomology_upper_bound",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
