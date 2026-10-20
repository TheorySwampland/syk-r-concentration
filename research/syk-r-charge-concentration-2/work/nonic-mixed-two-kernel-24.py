"""One literal chi24/old101 first-order rank calculation, with no coupling stage.

    uv run --no-project python <this.py> --stage cross|residual

Both kernel dimensions come from the completed kernel certificates. The old101
kernel must explicitly bind its authoritative rank certificate, including a
replacement certificate if the historical minor required repair.
"""

import argparse
import importlib.util
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-two-kernel-24"
PRIME, WEIGHT = 251, 2


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def fresh(*paths):
    for path in paths:
        require(not path.exists(), f"completed or partial stage output exists: {path}")


def inspect(node):
    if isinstance(node, dict):
        if {"path", "sha256"} <= node.keys():
            path = p.resolve(node["path"])
            length = node.get("bytes", node.get("byte_count"))
            require(length is None or path.stat().st_size == length, f"artifact size mismatch: {path}")
            require(p.sha(path) == node["sha256"], f"artifact SHA256 mismatch: {path}")
        for value in node.values():
            inspect(value)
    elif isinstance(node, list):
        for value in node:
            inspect(value)


def checked_residual_binary():
    path = WORK / "nonic-mixed-residual-check.json"
    check = p.read_json(path)
    require("passed" in check["status"], "residual interface check has not passed")
    for name, digest in check["source_sha256"].items():
        require(p.sha(WORK / name) == digest, f"native source changed after check: {name}")
    return p.build("nonic-mixed-residual-engine.cpp"), p.record(path), check["source_sha256"]


def basis_guard(piece, dimension, rank):
    w = p.resolve(piece["original_W"]["path"]).read_bytes()
    u = p.resolve(piece["original_U"]["path"]).read_bytes()
    combined = p.resolve(piece["combined_basis"]["path"]).read_bytes()
    require(combined == w + u and len(combined) == 4 * dimension,
            "physical basis must be original W followed by original U")
    require(len(w) == 4 * rank["rows"] and len(u) == 4 * rank["cols"]
            and rank["metadata"]["row_basis_sha256"] == piece["original_W"]["sha256"]
            and rank["metadata"]["column_basis_sha256"] == piece["original_U"]["sha256"],
            "physical basis and authoritative rank certificate disagree")


def authoritative_old101_rank(kernel):
    expected = kernel["rank_certificate_sha256"]
    for key in ("old_rank_certificate", "rank_certificate"):
        record = kernel.get(key)
        if isinstance(record, dict) and record.get("sha256") == expected and "path" in record:
            inspect(record)
            path = p.resolve(record["path"]).resolve()
            return path, p.read_json(path)
    path = WORK / "nonic-finite-case-101-rank.json"
    require(p.sha(path) == expected,
            "old101 kernel must link its authoritative replacement rank certificate")
    return path, p.read_json(path)


def old101_kernel_source_guard(kernel, rank):
    status = kernel["status"]
    require(status in ("exact_spectator_kernel_from_certified_minor",
                       "exact_spectator_kernel_from_retained_factor"),
            "unrecognized old101 kernel source")
    if status == "exact_spectator_kernel_from_retained_factor":
        factor = rank["factorization"]
        require(kernel["retained_minor_rank"] == rank["rank"]
                and kernel["input_sha256"] == factor["sha256"]
                and kernel["full_input_factor"]["sha256"] == factor["sha256"],
                "retained old101 kernel uses another authoritative PLUQ factor")
    else:
        require(kernel["reconstructed_minor_rank"] == rank["rank"]
                and kernel["input_sha256"] == rank["input_sha256"],
                "minor-based old101 kernel uses another authoritative physical B")


def old101_kernel_residual_guard(kernel, rank, raw):
    record = kernel.get("exact_kernel_residual_certificate")
    require(isinstance(record, dict) and {"path", "sha256"} <= record.keys(),
            "old101 kernel requires its linked exact integer residual certificate")
    inspect(record)
    path = p.resolve(record["path"]).resolve()
    certificate = p.read_json(path)
    n, k = kernel["size"], kernel["kernel_dimension"]
    require(certificate["status"] == "exact_spectator_kernel_residual_verified"
            and certificate["prime"] == PRIME and certificate["size"] == n
            and certificate["kernel_dimension"] == k
            and 2 * certificate["half_kernel_dimension"] == k
            and certificate["input"]["rows"] == certificate["input"]["cols"] == n
            and certificate["input"]["sha256"] == rank["input_sha256"]
            and certificate["kernel"]["rows"] == 2 * n
            and certificate["kernel"]["cols"] == k
            and certificate["kernel"]["sha256"] == raw["sha256"]
            and certificate["coordinate_rows"]["index"] == kernel["coordinate_rows"]
            and all(certificate[key] for key in (
                "block_structure_verified", "coordinate_identity_verified",
                "full_column_rank_verified", "right_kernel_residual_verified",
                "left_kernel_residual_verified")),
            "old101 integer residual certificate has incompatible inputs or failed checks")
    for key in ("right_kernel_residual", "left_kernel_residual"):
        residual = certificate[key]
        require(residual["rows"] == n and residual["cols"] == k // 2
                and residual["format"] == "uint16-le-row-major"
                and residual["nonzero_count"] == 0,
                "old101 left or right kernel has a nonzero integer residual")
        inspect(residual)
    inspect(certificate["coordinate_rows"])
    return path, p.record(path)


def incoming_guard(path, m, side, dimension, expected):
    certificate = p.read_json(path)
    piece = m[f"{side}_basis"]
    require(certificate["status"] == "exact_actual_incoming_rank_certified"
            and certificate["prime"] == PRIME
            and certificate["character"] == piece["old_character"]
            and certificate["source_dimension"] == dimension
            and certificate["incoming_rank"] == certificate["rank"]
            == certificate["incoming_dimension"] == expected
            and certificate["full_column_rank"]
            and certificate["basis_wedge_output_closure_verified"]
            and certificate["coefficient_manifest_hash_verified"]
            and certificate["coefficient_degree"] == 9
            and certificate["coefficient_character"] == 0
            and certificate["incoming_degree"] == 2,
            f"actual incoming certificate disagrees: {path}")
    require(certificate["basis"]["sha256"] == piece["combined_basis"]["sha256"]
            and certificate["basis"]["bytes"] == 4 * dimension
            and certificate["coefficient"]["sha256"] == m["old_coefficient_binary"]["sha256"]
            and certificate["matrix"]["rows"] == dimension
            and certificate["matrix"]["cols"] == expected,
            "incoming certificate uses another physical W+U basis or C0")
    for key in ("basis", "coefficient", "matrix"):
        inspect(certificate[key])
    require(certificate["minor"]["size"] == expected
            and certificate["minor"]["determinant_mod_prime"] % PRIME != 0,
            "incoming certificate lacks its nonzero ordered minor")
    return {"certificate": p.record(path), "rank": certificate["incoming_rank"],
            "physical_basis": certificate["basis"], "coefficient": certificate["coefficient"],
            "matrix": certificate["matrix"], "minor": certificate["minor"],
            "kernel_identity": certificate["kernel_identity"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("cross", "residual"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    m = p.read_json(manifest_path)
    inspect(m)
    manifest = p.record(manifest_path)
    n_a, n_d = m["rows"], m["columns"]
    require(n_a == 40365 and n_d == 35604 and m["prime"] == PRIME
            and m["row_old_character"] == 24 and m["column_old_character"] == 1025
            and m["perturbation_old_character"] == 1049
            and m["row_incoming_degree_two_dimension"] == 6
            and m["column_incoming_degree_two_dimension"] == 2
            and m["incoming_degree_two_dimension"] == 8,
            "literal chi24/old101 manifest dimensions or characters disagree")
    a_path = WORK / "nonic-mixed-second-order-24-kernel.json"
    d_path = WORK / "nonic-mixed-compatible-27-row-kernel.json"
    a_rank_path = WORK / "nonic-mixed-chi24-rank.json"
    schur_path = WORK / "nonic-mixed-chi24-schur.json"
    a, d, a_rank, schur = map(p.read_json, (a_path, d_path, a_rank_path, schur_path))
    d_rank_path, d_rank = authoritative_old101_rank(d)
    ka, kd = a.get("kernel_file", a["kernel"]), d.get("kernel_file", d["kernel"])
    inspect(ka); inspect(kd)
    k_a, k_d = a["kernel_dimension"], d["kernel_dimension"]
    rank_a, rank_d = a["known_wall_rank"], d["known_wall_rank"]
    require(a["prime"] == d["prime"] == PRIME
            and a["kernel"]["rows"] == n_a and a["kernel"]["cols"] == k_a
            and a["kernel"]["sha256"] == ka["sha256"]
            and rank_a == schur["physical_wall_rank"] == n_a - k_a
            and k_a == schur["residual_nullity"]
            and schur["physical_wall_dimension"] == n_a
            and schur["rank_certificate_sha256"] == p.sha(a_rank_path)
            and a["base_schur_certificate"]["sha256"] == p.sha(schur_path),
            "actual chi24 kernel and Schur certificate disagree")
    # Do not fix the historical rank or nullity. A repaired
    # old101 certificate must establish these dimensions and the same input.
    old101_kernel_source_guard(d, d_rank)
    residual_certificate_path, residual_certificate = old101_kernel_residual_guard(d, d_rank, kd)
    require(d["size"] * 2 == n_d and d_rank["rows"] == d_rank["cols"] == d["size"]
            and d["rank"] == d_rank["rank"]
            and rank_d == 2 * d_rank["rank"] == n_d - k_d
            and d["kernel"]["rows"] == n_d and d["kernel"]["cols"] == k_d
            and d["kernel"]["sha256"] == kd["sha256"],
            "actual old101 kernel and authoritative rank certificate disagree")
    for rank in (a_rank, d_rank):
        require(rank["prime"] == PRIME
                and rank["metadata"]["coefficient_sha256"] == m["old_coefficient_json"]["sha256"],
                "authoritative rank certificate uses another C0")
    basis_guard(m["row_basis"], n_a, a_rank)
    basis_guard(m["column_basis"], n_d, d_rank)
    incoming_a_path = WORK / "nonic-mixed-incoming-24.json"
    incoming_d_path = WORK / "nonic-mixed-incoming-101.json"
    incoming = {
        "row": incoming_guard(incoming_a_path, m, "row", n_a, 6),
        "column": incoming_guard(incoming_d_path, m, "column", n_d, 2),
        "rank_additivity": "distinct old characters give a direct sum at unchanged C0",
        "generic_rank_lower_bound_reason": "nonzero incoming minors at t=0 remain nonzero over F_251(t)",
    }
    incoming_rank = incoming["row"]["rank"] + incoming["column"]["rank"]
    require(incoming_rank == 8 and k_a >= incoming["row"]["rank"]
            and k_d >= incoming["column"]["rank"], "actual kernel or incoming dimensions disagree")
    incoming["rank"] = incoming_rank
    predecessor = [manifest_path, a_path, d_path, a_rank_path, d_rank_path, schur_path,
                   incoming_a_path, incoming_d_path, residual_certificate_path]
    closed = {str(path): p.sha(path) for path in predecessor}
    output = WORK / f"{PREFIX}-{stage}.json"
    fresh(output)
    planned = m["planned_cross_argv"][1:]
    require(len(planned) % 2 == 0 and len(set(planned[::2])) == len(planned[::2]),
            "cross arguments must be distinct option/value pairs")
    options = dict(zip(planned[::2], planned[1::2]))
    expected = {"--row-basis": m["row_basis"]["combined_basis"]["path"],
                "--column-basis": m["column_basis"]["combined_basis"]["path"],
                "--coeff": m["perturbation_binary"]["path"], "--prime": "251",
                "--output": str(p.TMP / f"{PREFIX}-cross-block.bin")}
    require(set(options) == set(expected), "cross interface options disagree")
    for flag, value in expected.items():
        require(str(options[flag]) == value if flag == "--prime"
                else p.resolve(options[flag]).resolve() == p.resolve(value).resolve(),
                f"cross manifest argument disagrees: {flag}")
    g_path = p.resolve(options["--output"])
    interface_check, native_hashes = None, {}
    total, old_sum = n_a + n_d, rank_a + rank_d
    if stage == "cross":
        fresh(g_path)
        command = [p.build("nonic-mixed-cross-stream.cpp"), *planned]
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        require(construction["rows"] == n_a and construction["columns"] == n_d,
                "generated cross dimensions disagree")
        result = {"status": "literal two-kernel cross stream generated",
                  "construction": construction, "matrix": p.record(g_path)}
    else:
        cross_path = WORK / f"{PREFIX}-cross.json"
        cross = p.read_json(cross_path)
        require(cross.get("stage") == "cross" and cross.get("two_kernel_stage_metadata_complete")
                and cross["preparation_manifest"]["sha256"] == manifest["sha256"]
                and cross["closed_certificate_sha256"] == closed,
                "cross certificate is incomplete or its input changed")
        inspect(cross["matrix"])
        require(p.resolve(cross["matrix"]["path"]).resolve() == g_path.resolve(),
                "cross certificate refers to another stream")
        binary, interface_check, native_hashes = checked_residual_binary()
        command = [
            binary, "--a-rows", n_a, "--a-cols", k_a, "--d-rows", n_d, "--d-cols", k_d,
            "--prime", PRIME, "--a-kernel", p.resolve(ka["path"]), "--a-kernel-sha256", ka["sha256"],
            "--d-kernel", p.resolve(kd["path"]), "--d-kernel-sha256", kd["sha256"],
            "--g-input", g_path, "--g-sha256", cross["matrix"]["sha256"],
            "--u-output", p.TMP / f"{PREFIX}-U.f32", "--t-output", p.TMP / f"{PREFIX}-T.f32",
            "--factor-output", p.TMP / f"{PREFIX}-T-factor.f32",
            "--left-output", p.TMP / f"{PREFIX}-LA.f32",
            "--residual-output", p.TMP / f"{PREFIX}-U-residual.f32",
            "--source-sha256", p.sha(WORK / "nonic-mixed-residual-engine.cpp"),
            "--backend-sha256", p.sha(WORK / "nonic-wall-rank-engine.cpp"), "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        rank = result["rank"]
        require(0 <= rank <= min(k_a, k_d)
                and result["a_rows"] == n_a and result["a_cols"] == k_a
                and result["d_rows"] == n_d and result["d_cols"] == k_d
                and result["full_column_rank"] == (rank == k_d)
                and result["u"]["rows"] == n_d and result["u"]["cols"] == k_a
                and result["t"]["rows"] == k_a and result["t"]["cols"] == k_d
                and result["a_kernel_sha256"] == ka["sha256"]
                and result["d_kernel_sha256"] == kd["sha256"],
                "actual first-order rank certificate dimensions or kernel hashes disagree")
        if rank < k_d:
            require(result["status"] == "needs_two_sided" and result["left_kernel"] is None
                    and result["residual"] is None,
                    "rank-deficient T must retain its actual rank without a one-sided residual")
        raw_bound = k_a + k_d - 2 * rank
        require(raw_bound == total - old_sum - 2 * rank and raw_bound >= incoming_rank,
                "wall-rank and independent incoming-rank bounds are inconsistent")
        result.update({
            "cross_certificate": p.record(cross_path), "first_order_rank": rank,
            "first_order_rank_gain": 2 * rank, "first_order_rank_was_assumed": False,
            "old_wall_rank_sum": old_sum, "formal_wall_rank_lower_bound": old_sum + 2 * rank,
            "formal_wall_nullity_upper_bound": raw_bound,
            "cohomology_upper_bound": raw_bound - incoming_rank,
            "weighted_cohomology_upper_bound": WEIGHT * (raw_bound - incoming_rank),
            "formal_identity": "rank >= rank A24 + rank D101 + 2 rank T; h <= k24+k101-2 rank T-8",
            "native_rank_deficiency_is_retained_result": rank < k_d,
        })
    require(closed == {str(path): p.sha(path) for path in predecessor},
            "closed input certificate changed during the stage")
    result.update({
        "stage": stage, "prefix": PREFIX, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed, "preparation_manifest": manifest,
        "a_kernel_certificate": p.record(a_path), "d_kernel_certificate": p.record(d_path),
        "authoritative_old101_rank_certificate": p.record(d_rank_path),
        "old101_exact_kernel_residual_certificate": residual_certificate,
        "old101_kernel_residual_verified": True,
        "old101_kernel_full_column_rank_verified": True,
        "base_schur_certificate": p.record(schur_path),
        "actual_a_kernel_dimension": k_a, "actual_d_kernel_dimension": k_d,
        "prepared_d_kernel_dimension": m.get("column_old_wall_nullity"),
        "prepared_d_kernel_dimension_matches_actual": m.get("column_old_wall_nullity") == k_d,
        "actual_a_wall_rank": rank_a, "actual_d_wall_rank": rank_d,
        "incoming_dimension": incoming_rank, "incoming_consistency": incoming,
        "orbit_weight": WEIGHT, "formal_wall_dimension": total,
        "closed_certificate_sha256": closed, "closed_certificate_unchanged": True,
        "source_sha256": {**p.source_digest(), **native_hashes},
        "wrapper_sha256": p.sha(Path(__file__)), "two_kernel_stage_metadata_complete": True,
        "coefficient_resampled": False, "coupling_stage_available": False,
        "scope": "one first-order calculation for literal chi24/old101 mixed orbit (01,b=0)",
    })
    if interface_check:
        result["new_interface_check"] = interface_check
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "full_column_rank", "actual_a_kernel_dimension",
        "actual_d_kernel_dimension", "formal_wall_nullity_upper_bound",
        "cohomology_upper_bound", "weighted_cohomology_upper_bound", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
