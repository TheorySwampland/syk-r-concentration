"""One bounded stage of the literal 344/1345 two-kernel calculation."""

import argparse
import importlib.util
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-two-kernel-344"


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
    parser.add_argument("--stage", choices=("cross", "residual", "coupling"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    m = p.read_json(manifest_path)
    inspect(m)
    assert m["rows"] == 42608 and m["columns"] == 37864
    output = WORK / f"{PREFIX}-{stage}.json"
    if output.exists():
        raise RuntimeError("completed stage exists; inspect instead of rerunning")
    a_path = WORK / "nonic-mixed-second-order-344-kernel.json"
    d_path = WORK / f"{PREFIX}-d-kernel.json"
    a, d = p.read_json(a_path), p.read_json(d_path)
    ka, kd = a["kernel_file"], d["kernel_file"]
    assert p.sha(p.resolve(ka["path"])) == ka["sha256"]
    assert p.sha(p.resolve(kd["path"])) == kd["sha256"]
    assert d["kernel"]["rows"] == 37864 and d["kernel"]["cols"] == 1128
    assert d["rank"] == 18368
    predecessor = [manifest_path, a_path, d_path, WORK / "nonic-mixed-chi344-schur.json",
                   WORK / "nonic-finite-case-121-rank.json"]
    baseline = {str(path): p.sha(path) for path in predecessor}
    planned = m["planned_cross_argv"]
    g_path = p.resolve(planned[planned.index("--output") + 1])
    interface_check = None
    native_hashes = {}
    if stage == "cross":
        if g_path.exists():
            raise RuntimeError("literal cross stream already exists")
        command = [p.build("nonic-mixed-cross-stream.cpp"), *planned[1:]]
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        assert construction["rows"] == 42608 and construction["columns"] == 37864
        result = {"status": "literal two-kernel cross stream generated",
                  "construction": construction, "matrix": p.record(g_path)}
    elif stage == "residual":
        cross_path = WORK / f"{PREFIX}-cross.json"
        cross = p.read_json(cross_path)
        assert p.sha(g_path) == cross["matrix"]["sha256"]
        binary, interface_check, native_hashes = checked_binary("nonic-mixed-residual")
        command = [
            binary, "--a-rows", 42608, "--a-cols", 1824,
            "--d-rows", 37864, "--d-cols", 1128, "--prime", 251,
            "--a-kernel", p.resolve(ka["path"]), "--a-kernel-sha256", ka["sha256"],
            "--d-kernel", p.resolve(kd["path"]), "--d-kernel-sha256", kd["sha256"],
            "--g-input", g_path, "--g-sha256", cross["matrix"]["sha256"],
            "--u-output", p.TMP / f"{PREFIX}-U.f32",
            "--t-output", p.TMP / f"{PREFIX}-T.f32",
            "--factor-output", p.TMP / f"{PREFIX}-T-factor.f32",
            "--left-output", p.TMP / f"{PREFIX}-LA.f32",
            "--residual-output", p.TMP / f"{PREFIX}-U-residual.f32",
            "--source-sha256", p.sha(WORK / "nonic-mixed-residual-engine.cpp"),
            "--backend-sha256", p.sha(WORK / "nonic-wall-rank-engine.cpp"),
            "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["cross_certificate"] = p.record(cross_path)
        result["formal_wall_rank_lower_bound"] = 40784 + 36736 + 2 * result["rank"]
        result["formal_wall_nullity_upper_bound"] = 80472 - result["formal_wall_rank_lower_bound"]
        result["weighted_cohomology_upper_bound"] = 18 * result["formal_wall_nullity_upper_bound"]
    else:
        residual_path = WORK / f"{PREFIX}-residual.json"
        residual = p.read_json(residual_path)
        if not residual["full_column_rank"]:
            raise RuntimeError("first-order pairing needs a two-sided residual calculation")
        assert residual["rank"] == 1128 and residual["residual_dimension"] == 696
        rhs = residual["residual"]
        assert p.sha(p.resolve(rhs["path"])) == rhs["sha256"]
        factor, x, y = d["factorization"], d["right_compact"], d["left_compact"]
        row = p.index_file(p.TMP / f"{PREFIX}-minor-local-row.u32", factor["row_order"])
        col = p.index_file(p.TMP / f"{PREFIX}-minor-local-column.u32", factor["column_order"])
        pivot_row = p.index_file(p.TMP / f"{PREFIX}-minor-physical-row.u32", d["pivot_rows"]["index"])
        pivot_col = p.index_file(p.TMP / f"{PREFIX}-minor-physical-column.u32", d["pivot_columns"]["index"])
        binary, interface_check, native_hashes = checked_binary("nonic-spectator-projected")
        command = [
            binary, "--size", 18932, "--rank", 18368, "--rhs-width", 696, "--prime", 251,
            "--minor-factor", p.resolve(factor["path"]), "--minor-factor-sha256", factor["sha256"],
            "--minor-row-order", row, "--minor-column-order", col,
            "--pivot-rows", pivot_row, "--pivot-columns", pivot_col,
            "--x", p.resolve(x["path"]), "--x-sha256", x["sha256"],
            "--y", p.resolve(y["path"]), "--y-sha256", y["sha256"],
            "--rhs", p.resolve(rhs["path"]), "--rhs-sha256", rhs["sha256"],
            "--z-output", p.TMP / f"{PREFIX}-Z.f32",
            "--form-output", p.TMP / f"{PREFIX}-H2.f32", "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["first_order_certificate"] = p.record(residual_path)
        result["first_order_rank"] = 1128
        result["old_wall_rank_sum"] = 40784 + 36736
        result["formal_wall_rank_lower_bound"] = (
            result["old_wall_rank_sum"] + 2 * result["first_order_rank"] + result["rank"]
        )
        result["formal_wall_nullity_upper_bound"] = 80472 - result["formal_wall_rank_lower_bound"]
        result["cohomology_upper_bound"] = result["formal_wall_nullity_upper_bound"]
        result["weighted_cohomology_upper_bound"] = 18 * result["cohomology_upper_bound"]
        result["target_rank"] = 696
        result["target_met"] = result["rank"] == 696
        result["formal_identity"] = "rank >= rank A + rank D + 2 rank T + rank H2 on ker T^T"
    assert baseline == {str(path): p.sha(path) for path in predecessor}
    result.update({
        "stage": stage, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed,
        "preparation_manifest": p.record(manifest_path),
        "a_kernel_certificate": p.record(a_path), "d_kernel_certificate": p.record(d_path),
        "closed_certificate_sha256": baseline, "closed_certificate_unchanged": True,
        "source_sha256": {**p.source_digest(), **native_hashes},
        "wrapper_sha256": p.sha(Path(__file__)), "incoming_dimension": 0,
        "orbit_weight": 18, "formal_wall_dimension": 80472,
        "scope": "literal 344/1345 mixed orbit (01,b=2)",
    })
    if interface_check:
        result["new_interface_check"] = interface_check
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "full_column_rank", "residual_dimension", "target_met",
        "formal_wall_nullity_upper_bound", "weighted_cohomology_upper_bound",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
