"""Continue the literal 020+221 mixed block using the checked native engines."""

import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import struct


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-second-order-020"


def incoming(manifest, coordinate_rows):
    basis = [x[0] for x in struct.iter_unpack(
        "<I", p.resolve(manifest["row_basis"]["combined_basis"]["path"]).read_bytes()
    )]
    position = {mask: i for i, mask in enumerate(basis)}
    coefficient = list(struct.iter_unpack(
        "<IH", p.resolve(manifest["old_coefficient_binary"]["path"]).read_bytes()
    ))
    charges = p.read_json(WORK / "nonic-finite-star-manifest.json")["coordinate_charges"]
    supports = [((1 << i) | (1 << j)) for i, j in itertools.combinations(range(31), 2)
                if charges[i] ^ charges[j] == manifest["row_old_character"]]
    assert len(supports) == manifest["incoming_degree_two_dimension"] == 4
    entries = []
    for j, support in enumerate(supports):
        for mask, value in coefficient:
            sign = p.exterior_sign(mask, support)
            if sign and value:
                entries.append((position[mask | support], j, sign * value % 251))
    path = p.TMP / f"{PREFIX}-incoming.bin"
    path.write_bytes(b"".join(struct.pack("<IIH", *entry) for entry in entries))
    return path, {
        "status": "literal C0 wedge degree-two basis constructed",
        "degree_two_support_mask": supports, "column_count": len(supports),
        "row_count": len(basis), "entry_count": len(entries),
        "file": p.record(path), "kernel_coordinate_rows": coordinate_rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=("kernel", "factor", "cross", "coupling"), required=True)
    stage = parser.parse_args().stage
    # The native sources and shared command builders are exactly those exercised
    # by the successful physical integration check. No native feature is added.
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    manifest = p.read_json(manifest_path)
    def inspect(node):
        if isinstance(node, dict):
            if {"path", "sha256", "bytes"} <= node.keys():
                file = p.resolve(node["path"])
                assert file.stat().st_size == node["bytes"] and p.sha(file) == node["sha256"]
            for value in node.values():
                inspect(value)
        elif isinstance(node, list):
            for value in node:
                inspect(value)
    inspect(manifest)
    rank_path = p.resolve(manifest["old_row_rank_certificate"]["path"])
    old_partner = p.resolve(manifest["old_column_rank_certificate"]["path"])
    solve_path = WORK / f"{PREFIX}-solve.json"
    schur_path = WORK / f"{PREFIX}-schur.json"
    schur = p.read_json(schur_path)
    k = schur["residual_nullity"]
    incoming_dimension = manifest["incoming_degree_two_dimension"]
    if k <= incoming_dimension:
        raise RuntimeError("old bound already suffices; no additional deformation stage needed")
    assert schur["physical_wall_dimension"] == manifest["rows"]
    assert schur["rank_certificate_sha256"] == p.sha(rank_path)
    assert schur["d_sha256"] == p.read_json(WORK / f"{PREFIX}-D-construction.json")["matrix"]["sha256"]
    closed = {str(file): p.sha(file) for file in (rank_path, old_partner, solve_path, schur_path)}
    output = WORK / f"{PREFIX}-{stage}.json"
    if output.exists():
        raise RuntimeError(f"refusing to repeat completed stage: {output}")
    kernel_path = p.TMP / f"{PREFIX}-kernel.f32"
    factor_path = WORK / f"{PREFIX}-factor.json"
    if stage == "kernel":
        command, coordinate_rows = p.kernel_command(
            rank_path, solve_path, schur_path, p.TMP / f"{PREFIX}-kernel-index",
            output, kernel_path,
        )
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["kernel_coordinate_rows"] = coordinate_rows
        result["kernel_file"] = p.record(kernel_path)
    elif stage == "factor":
        old = p.read_json(old_partner)
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
            "--rows", old["rows"], "--cols", old["cols"], "--prime", 251,
            "--input", p.resolve(old["input_path"]), "--output", output,
            "--factor-output", p.TMP / f"{PREFIX}-221-factor.f32",
            "--coefficient-sha256", old["metadata"]["coefficient_sha256"],
            "--row-basis-sha256", old["metadata"]["row_basis_sha256"],
            "--column-basis-sha256", old["metadata"]["column_basis_sha256"],
            "--timeout-seconds", 300,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        assert result["rank"] == old["rank"] == old["rows"]
        assert result["input_sha256"] == old["input_sha256"]
        result["purpose"] = "necessary solve-factor materialization of already certified full B221"
        result["old_rank_certificate"] = p.record(old_partner)
    elif stage == "cross":
        command = [str(p.build("nonic-mixed-cross-stream.cpp")),
                   *manifest["planned_cross_argv"][1:]]
        g_path = p.resolve(command[-1])
        if g_path.exists():
            raise RuntimeError("cross stream already exists; inspect instead of rerun")
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        assert construction["rows"] == manifest["rows"]
        assert construction["columns"] == manifest["columns"]
        result = {"status": "literal mixed cross stream generated",
                  "construction": construction, "matrix": p.record(g_path)}
    else:
        kernel = p.read_json(WORK / f"{PREFIX}-kernel.json")
        coordinate_rows = kernel["kernel_coordinate_rows"]
        incoming_path, incoming_record = incoming(manifest, coordinate_rows)
        cross = p.read_json(WORK / f"{PREFIX}-cross.json")
        g_path = p.resolve(cross["matrix"]["path"])
        assert p.sha(g_path) == cross["matrix"]["sha256"]
        command = p.coupling_command(
            factor_path, kernel_path, g_path, manifest["rows"], k,
            p.TMP / f"{PREFIX}-coupling-index", output,
            p.TMP / f"{PREFIX}-U.f32", p.TMP / f"{PREFIX}-Z.f32",
            p.TMP / f"{PREFIX}-H2.f32", incoming_path,
            incoming_dimension, coordinate_rows,
        )
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["incoming_construction"] = incoming_record
        result["kernel_certificate"] = p.record(WORK / f"{PREFIX}-kernel.json")
        result["factor_certificate"] = p.record(factor_path)
        result["cross_certificate"] = p.record(WORK / f"{PREFIX}-cross.json")
        result["target_rank"] = k - incoming_dimension
        result["old_wall_rank_sum"] = schur["physical_wall_rank"] + manifest["columns"]
        result["formal_wall_rank_lower_bound"] = result["old_wall_rank_sum"] + result["rank"]
        result["formal_wall_nullity_upper_bound"] = (
            manifest["rows"] + manifest["columns"] - result["formal_wall_rank_lower_bound"]
        )
        result["target_met"] = result["rank"] == result["target_rank"]
        result["formal_identity"] = "Schur=A020+t^2*G*A221^-1*G^T; kernel leading term=t^2*H2+O(t^4)"
        result["scope"] = "one mixed character orbit (00,b=2), nine characters"
    assert {str(file): p.sha(file) for file in (rank_path, old_partner, solve_path, schur_path)} == closed
    result.update({
        "stage": stage, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed,
        "source_sha256": p.source_digest(), "wrapper_sha256": p.sha(Path(__file__)),
        "preparation_manifest": p.record(manifest_path),
        "base_schur_certificate": p.record(schur_path),
        "closed_certificate_sha256": closed, "closed_certificate_unchanged": True,
        "same_perturbation_as_successful_010_pilot": True,
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "target_met", "formal_wall_nullity_upper_bound",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
