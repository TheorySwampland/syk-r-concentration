"""Bounded stages for old-111 kernel against the full literal chi91 star."""

import argparse
import importlib.util
from pathlib import Path


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("mixed_checked", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-second-order-111"


def inspect_manifest(node):
    if isinstance(node, dict):
        if {"path", "sha256", "bytes"} <= node.keys():
            file = p.resolve(node["path"])
            assert file.stat().st_size == node["bytes"] and p.sha(file) == node["sha256"]
        for value in node.values():
            inspect_manifest(value)
    elif isinstance(node, list):
        for value in node:
            inspect_manifest(value)


def checked_source(source_name, check_name):
    source = WORK / source_name
    check = p.read_json(WORK / check_name)
    assert "passed" in check["status"]
    hashes = check["source_sha256"]
    assert hashes[source_name] == p.sha(source)
    assert hashes["nonic-wall-rank-engine.cpp"] == p.sha(WORK / "nonic-wall-rank-engine.cpp")
    return p.build(source_name), p.record(WORK / check_name)


def kernel_command(output, kernel_path):
    rank_path = WORK / "nonic-finite-case-111-rank.json"
    rank = p.read_json(rank_path)
    assert rank["rows"] == rank["cols"] == 18244
    assert rank["rank"] == 18088 and rank["minor"]["determinant_mod_prime"] == 135
    raw = p.resolve(rank["input_path"])
    assert p.sha(raw) == rank["input_sha256"]
    rows = p.index_file(p.TMP / f"{PREFIX}-minor-row.u32", rank["minor"]["row_index"])
    columns = p.index_file(p.TMP / f"{PREFIX}-minor-column.u32", rank["minor"]["column_index"])
    binary, check = checked_source(
        "nonic-spectator-kernel-engine.cpp", "nonic-spectator-kernel-check.json"
    )
    command = [
        binary, "--size", 18244, "--rank", 18088, "--prime", 251,
        "--input", raw, "--input-sha256", rank["input_sha256"],
        "--pivot-rows", rows, "--pivot-columns", columns,
        "--factor-output", p.TMP / f"{PREFIX}-111-minor-factor.f32",
        "--kernel-output", kernel_path,
        "--right-compact-output", p.TMP / f"{PREFIX}-111-right.f32",
        "--left-compact-output", p.TMP / f"{PREFIX}-111-left.f32",
        "--source-sha256", p.sha(WORK / "nonic-spectator-kernel-engine.cpp"),
        "--backend-sha256", p.sha(WORK / "nonic-wall-rank-engine.cpp"),
        "--rank-certificate-sha256", p.sha(rank_path), "--output", output,
    ]
    return command, check


def coupling_command(manifest, output, kernel_path, cross_path):
    rank_path = WORK / "nonic-mixed-chi91-rank.json"
    solve_path = WORK / "nonic-mixed-chi91-solve.json"
    schur_path = WORK / "nonic-mixed-chi91-schur.json"
    rank, solve, schur = map(p.read_json, (rank_path, solve_path, schur_path))
    assert schur["rank_certificate_sha256"] == p.sha(rank_path)
    assert schur["solve_certificate_sha256"] == p.sha(solve_path)
    assert solve["metadata"]["factor_certificate_sha256"] == p.sha(rank_path)
    assert rank["rank"] == rank["rows"] == 16078
    assert schur["residual_rank"] == schur["residual_dimension"] == 11430
    factor, x = rank["factorization"], solve["kernel_coefficient"]
    rows = p.index_file(p.TMP / f"{PREFIX}-star-row.u32", factor["row_order"])
    columns = p.index_file(p.TMP / f"{PREFIX}-star-column.u32", factor["column_order"])
    binary, check = checked_source(
        "nonic-star-projected-engine.cpp", "nonic-star-projected-check.json"
    )
    command = [
        binary, "--pivot-size", 16078, "--free-size", 11430, "--rhs-width", 312,
        "--prime", 251,
        "--b-factor", p.resolve(factor["path"]), "--b-factor-sha256", factor["sha256"],
        "--b-row-order", rows, "--b-column-order", columns,
        "--x", p.resolve(x["path"]), "--x-sha256", x["sha256"],
        "--f", p.resolve(schur["d_input_path"]), "--f-sha256", schur["d_sha256"],
        "--schur", p.resolve(schur["matrix"]["path"]),
        "--schur-sha256", schur["matrix"]["sha256"],
        "--schur-factor-output", p.TMP / f"{PREFIX}-chi91-schur-factor.f32",
        "--g-input", cross_path, "--g-sha256", p.sha(cross_path),
        "--kernel-input", kernel_path, "--kernel-sha256", p.sha(kernel_path),
        "--kernel-rows", 36488, "--kernel-cols", 312,
        "--rhs-output", p.TMP / f"{PREFIX}-U.f32",
        "--form-output", p.TMP / f"{PREFIX}-H2.f32",
        "--output", output,
    ]
    return command, check


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=("kernel", "cross", "coupling"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    manifest = None
    if manifest_path.exists():
        manifest = p.read_json(manifest_path)
        inspect_manifest(manifest)
        assert manifest["rows"] == 36488 and manifest["columns"] == 43586
        assert manifest["row_old_wall_nullity"] == 312
    elif stage != "kernel":
        raise RuntimeError("literal mixed preparation is required for this stage")
    output = WORK / f"{PREFIX}-{stage}.json"
    if output.exists():
        raise RuntimeError("completed stage exists; inspect instead of rerunning")
    kernel_path = p.TMP / f"{PREFIX}-kernel.f32"
    cross_path = None
    if manifest:
        planned = manifest["planned_cross_argv"]
        cross_path = p.resolve(planned[planned.index("--output") + 1])
    old_paths = [
        WORK / "nonic-finite-case-111-rank.json",
        WORK / "nonic-mixed-chi91-rank.json",
        WORK / "nonic-mixed-chi91-solve.json",
        WORK / "nonic-mixed-chi91-schur.json",
    ]
    baseline = {str(path): p.sha(path) for path in old_paths}
    interface_check = None
    if stage == "kernel":
        if kernel_path.exists():
            raise RuntimeError("physical kernel already exists")
        command, interface_check = kernel_command(output, kernel_path)
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        assert result["reconstructed_minor_rank"] == 18088
        assert result["reconstructed_minor_determinant_mod_prime"] == 135
        assert result["kernel"]["rows"] == 36488 and result["kernel"]["cols"] == 312
        result["kernel_file"] = p.record(kernel_path)
        result["old_rank_certificate"] = p.record(old_paths[0])
        result["purpose"] = "necessary factor and two kernels of the already certified old111 minor"
    elif stage == "cross":
        if cross_path.exists():
            raise RuntimeError("mixed stream already exists")
        command = [
            p.build("nonic-mixed-cross-stream.cpp"),
            "--row-basis", p.resolve(manifest["row_basis"]["combined_basis"]["path"]),
            "--column-basis", p.resolve(manifest["column_basis"]["combined_basis"]["path"]),
            "--coeff", p.resolve(manifest["perturbation_binary"]["path"]),
            "--prime", 251, "--output", cross_path,
        ]
        stdout, stderr, elapsed = p.run(command)
        import json
        construction = json.loads(stdout)
        assert construction["rows"] == 36488 and construction["columns"] == 43586
        result = {"status": "literal mixed cross stream generated",
                  "construction": construction, "matrix": p.record(cross_path)}
    else:
        kernel_certificate = WORK / f"{PREFIX}-kernel.json"
        kernel = p.read_json(kernel_certificate)
        cross_certificate = WORK / f"{PREFIX}-cross.json"
        cross = p.read_json(cross_certificate)
        assert p.sha(kernel_path) == kernel["kernel_file"]["sha256"]
        assert p.sha(cross_path) == cross["matrix"]["sha256"]
        command, interface_check = coupling_command(manifest, output, kernel_path, cross_path)
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["kernel_certificate"] = p.record(kernel_certificate)
        result["cross_certificate"] = p.record(cross_certificate)
        result["target_rank"] = 312
        result["old_wall_rank_sum"] = 36176 + 43586
        result["formal_wall_rank_lower_bound"] = result["old_wall_rank_sum"] + result["rank"]
        result["formal_wall_dimension"] = 36488 + 43586
        result["formal_wall_nullity_upper_bound"] = (
            result["formal_wall_dimension"] - result["formal_wall_rank_lower_bound"]
        )
        result["incoming_dimension"] = 0
        result["cohomology_upper_bound"] = result["formal_wall_nullity_upper_bound"]
        result["orbit_weight"] = 72
        result["weighted_cohomology_upper_bound"] = 72 * result["cohomology_upper_bound"]
        result["target_met"] = result["rank"] == 312
        result["formal_identity"] = "Schur=A111+t^2*G*A91^-1*G^T; kernel leading term=t^2*H2+O(t^4)"
        result["scope"] = "one mixed character orbit (1O,b=1)"
    assert {str(path): p.sha(path) for path in old_paths} == baseline
    result.update({
        "stage": stage, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed,
        "preparation_manifest": p.record(manifest_path) if manifest else None,
        "closed_certificate_sha256": baseline, "closed_certificate_unchanged": True,
        "wrapper_sha256": p.sha(Path(__file__)),
        "source_sha256": p.source_digest(),
    })
    if interface_check:
        result["new_interface_check"] = interface_check
        result["source_sha256"].update(
            p.read_json(interface_check["path"])["source_sha256"]
        )
    p.publish(output, result)
    import json
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "target_met", "formal_wall_nullity_upper_bound",
        "weighted_cohomology_upper_bound", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
