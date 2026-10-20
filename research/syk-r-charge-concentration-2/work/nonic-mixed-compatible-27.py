"""One bounded compatible old101/literal chi27 stage.

    uv run --no-project python <this.py> --stage cross|residual|coupling

The residual stage saves U=G^T*K101 and the actual T=U^T*K27. Coupling is
permitted only when rank(T)=0; the compatible star engine then checks the full
Schur equation using the retained chi27 minor. Independent incoming ranks 2+1
convert the resulting raw-nullity bound into a cohomology bound.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-compatible-27"
PRIME, WEIGHT = 251, 12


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


def checked_binary(stem):
    path = WORK / f"{stem}-check.json"
    check = p.read_json(path)
    require("passed" in check["status"], f"interface check has not passed: {stem}")
    for name, digest in check["source_sha256"].items():
        require(p.sha(WORK / name) == digest, f"native source changed after check: {name}")
    return p.build(f"{stem}-engine.cpp"), p.record(path), check["source_sha256"]


def basis_guard(piece, dimension, rank):
    w = p.resolve(piece["original_W"]["path"]).read_bytes()
    u = p.resolve(piece["original_U"]["path"]).read_bytes()
    combined = p.resolve(piece["combined_basis"]["path"]).read_bytes()
    require(combined == w + u and len(combined) == 4 * dimension,
            "physical basis must be original W followed by original U")
    require(len(w) == 4 * rank["rows"] and len(u) == 4 * rank["cols"]
            and rank["metadata"]["row_basis_sha256"] == piece["original_W"]["sha256"]
            and rank["metadata"]["column_basis_sha256"] == piece["original_U"]["sha256"],
            "physical basis and old rank certificate disagree")


def index_hash(values):
    return hashlib.sha256(struct.pack(f"<{len(values)}I", *values)).hexdigest()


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


def incoming_guard(path, m, side, dimension, rank):
    certificate = p.read_json(path)
    piece = m[f"{side}_basis"]
    require(certificate["status"] == "exact_actual_incoming_rank_certified"
            and certificate["prime"] == PRIME
            and certificate["character"] == piece["old_character"]
            and certificate["source_dimension"] == dimension
            and certificate["incoming_rank"] == certificate["incoming_dimension"]
            == certificate["rank"] == rank
            and certificate["full_column_rank"]
            and certificate["basis_wedge_output_closure_verified"]
            and certificate["coefficient_manifest_hash_verified"]
            and certificate["coefficient_degree"] == 9
            and certificate["coefficient_character"] == 0
            and certificate["incoming_degree"] == 2,
            f"actual incoming certificate disagrees: {path}")
    require(certificate["basis"]["sha256"] == piece["combined_basis"]["sha256"]
            and certificate["coefficient"]["sha256"] == m["old_coefficient_binary"]["sha256"]
            and certificate["matrix"]["rows"] == dimension
            and certificate["matrix"]["cols"] == rank,
            "incoming certificate uses another physical basis or C0")
    for key in ("basis", "coefficient", "matrix"):
        inspect(certificate[key])
    require(certificate["minor"]["size"] == rank
            and certificate["minor"]["determinant_mod_prime"] % PRIME != 0,
            "incoming certificate lacks its nonzero ordered minor")
    return {
        "certificate": p.record(path), "rank": rank, "physical_basis": certificate["basis"],
        "coefficient": certificate["coefficient"], "matrix": certificate["matrix"],
        "minor": certificate["minor"], "kernel_identity": certificate["kernel_identity"],
    }


def load_stage(path, stage, manifest_hash, closed):
    value = p.read_json(path)
    require(value.get("stage") == stage and value.get("compatible_stage_metadata_complete")
            and value["preparation_manifest"]["sha256"] == manifest_hash
            and value["closed_certificate_sha256"] == closed,
            f"stage certificate is incomplete or its input changed: {path}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("cross", "residual", "coupling"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    m = p.read_json(manifest_path)
    inspect(m)
    manifest = p.record(manifest_path)
    n_a, n_d = m["rows"], m["columns"]
    require(n_a == 35604 and n_d == 42555 and m["prime"] == PRIME
            and m["row_old_character"] == 1025 and m["column_old_character"] == 27
            and m["row_incoming_degree_two_dimension"] == 2
            and m["column_incoming_degree_two_dimension"] == 1
            and m["incoming_degree_two_dimension"] == 3,
            "literal old101/chi27 manifest dimensions or characters disagree")
    a_path = WORK / f"{PREFIX}-row-kernel.json"
    d_path = WORK / "nonic-mixed-chi27-kernel.json"
    d_rank_path = WORK / "nonic-mixed-chi27-rank.json"
    solve_path = WORK / "nonic-mixed-chi27-solve.json"
    schur_path = WORK / "nonic-mixed-chi27-schur.json"
    a, d, d_rank, solve, schur = map(
        p.read_json, (a_path, d_path, d_rank_path, solve_path, schur_path)
    )
    a_rank_path, a_rank = authoritative_old101_rank(a)
    ka, kd = a.get("kernel_file", a["kernel"]), d.get("kernel_file", d["kernel"])
    inspect(ka); inspect(kd)
    k, j = a["kernel_dimension"], d["kernel_dimension"]
    old101_kernel_source_guard(a, a_rank)
    residual_certificate_path, residual_certificate = old101_kernel_residual_guard(a, a_rank, ka)
    require(a["size"] == 17802 and a_rank["rows"] == a_rank["cols"] == a["size"]
            and a["rank"] == a_rank["rank"] and 0 < a["rank"] < a["size"]
            and a["known_wall_rank"] == 2 * a["rank"] == n_a - k and k >= 2
            and a["kernel"]["rows"] == n_a and a["kernel"]["cols"] == k
            and a["kernel"]["sha256"] == ka["sha256"]
            and a["rank_certificate_sha256"] == p.sha(a_rank_path),
            "retained old101 kernel and rank certificate disagree")
    r, h, s = d_rank["rank"], solve["kernel_dimension"], schur["residual_rank"]
    require(d["status"] == "exact_old_wall_kernel_recovered"
            and r == d_rank["rows"] == 15580 and d_rank["cols"] == r + h
            and h == 11395 and s == 11394 and j == schur["residual_nullity"] == 1
            and d["pivot_size"] == r and d["free_size"] == h
            and d["known_schur_rank"] == s and d["known_wall_rank"] == 2 * r + s == 42554
            and schur["physical_wall_rank"] == 42554 and schur["physical_wall_dimension"] == n_d
            and d["kernel"]["rows"] == n_d and d["kernel"]["cols"] == j
            and d["kernel"]["sha256"] == kd["sha256"],
            "actual chi27 kernel, B or Schur dimensions disagree")
    require(m.get("column_old_wall_nullity") in (None, j)
            and schur["rank_certificate_sha256"] == p.sha(d_rank_path)
            and schur["solve_certificate_sha256"] == p.sha(solve_path)
            and solve["metadata"]["factor_certificate_sha256"] == p.sha(d_rank_path),
            "actual kernel dimension or closed chi27 hash chain disagrees")
    for old in (a_rank, d_rank):
        require(old["metadata"]["coefficient_sha256"] == m["old_coefficient_json"]["sha256"],
                "old rank certificate uses another C0")
    basis_guard(m["row_basis"], n_a, a_rank)
    basis_guard(m["column_basis"], n_d, d_rank)
    b_factor, x, minor = d_rank["factorization"], solve["kernel_coefficient"], d["schur_minor_factorization"]
    require(minor["rank"] == minor["rows"] == minor["cols"] == s
            and minor["schur_row_index"] == schur["minor"]["row_index"]
            and minor["schur_column_index"] == schur["minor"]["column_index"]
            and d["input_sha256"]["b_factor"] == b_factor["sha256"]
            and d["input_sha256"]["x"] == x["sha256"] == schur["x_sha256"]
            and d["input_sha256"]["d"] == schur["d_sha256"]
            and d["input_sha256"]["schur"] == schur["matrix"]["sha256"]
            and d["input_sha256"]["b_row_order"] == index_hash(b_factor["row_order"])
            and d["input_sha256"]["b_column_order"] == index_hash(b_factor["column_order"])
            and d["input_sha256"]["schur_pivot_rows"] == index_hash(minor["schur_row_index"])
            and d["input_sha256"]["schur_pivot_columns"] == index_hash(minor["schur_column_index"]),
            "retained chi27 minor does not belong to the saved B/X/F/S coordinates")
    incoming_a_path = WORK / "nonic-mixed-incoming-101.json"
    incoming_d_path = WORK / "nonic-mixed-incoming-27.json"
    incoming = {
        "row": incoming_guard(incoming_a_path, m, "row", n_a, 2),
        "column": incoming_guard(incoming_d_path, m, "column", n_d, 1),
        "rank": 3, "rank_additivity": "distinct old characters give a direct sum at unchanged C0",
        "column_kernel_is_incoming_only": True,
        "column_kernel_reason": "actual incoming rank one equals the certified chi27 kernel dimension one",
        "generic_rank_lower_bound_reason": "a nonzero incoming minor at t=0 remains nonzero over F_251(t)",
    }
    predecessor = [manifest_path, a_path, d_path, a_rank_path, d_rank_path, solve_path,
                   schur_path, incoming_a_path, incoming_d_path, residual_certificate_path]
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
    old_sum = a["known_wall_rank"] + d["known_wall_rank"]
    total = n_a + n_d
    incoming_rank = incoming["rank"]
    target = total - old_sum - incoming_rank
    target -= target % 2
    require(old_sum == 2 * a_rank["rank"] + 42554 and target == k - 2,
            "actual compatible projection rank target disagrees")
    if stage == "cross":
        fresh(g_path)
        command = [p.build("nonic-mixed-cross-stream.cpp"), *planned]
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        require(construction["rows"] == n_a and construction["columns"] == n_d,
                "generated cross dimensions disagree")
        result = {"status": "literal compatible cross stream generated",
                  "construction": construction, "matrix": p.record(g_path)}
    elif stage == "residual":
        cross_path = WORK / f"{PREFIX}-cross.json"
        cross = load_stage(cross_path, "cross", manifest["sha256"], closed)
        inspect(cross["matrix"])
        require(p.resolve(cross["matrix"]["path"]).resolve() == g_path.resolve(),
                "cross certificate refers to another stream")
        binary, interface_check, native_hashes = checked_binary("nonic-mixed-residual")
        command = [
            binary, "--a-rows", n_a, "--a-cols", k, "--d-rows", n_d, "--d-cols", j,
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
        t_rank = result["rank"]
        require(0 <= t_rank <= j and result["a_rows"] == n_a and result["a_cols"] == k
                and result["d_rows"] == n_d and result["d_cols"] == j
                and result["full_column_rank"] == (t_rank == j)
                and result["u"]["rows"] == n_d and result["u"]["cols"] == k
                and result["t"]["rows"] == k and result["t"]["cols"] == j
                and result["a_kernel_sha256"] == ka["sha256"]
                and result["d_kernel_sha256"] == kd["sha256"],
                "actual first-order rank or input coordinates disagree")
        if t_rank == 0:
            require(result["status"] == "needs_two_sided" and result["left_kernel"] is None
                    and result["residual"] is None, "zero T unexpectedly produced a one-sided residual")
        raw_bound = total - old_sum - 2 * t_rank
        result.update({
            "cross_certificate": p.record(cross_path), "first_order_rank": t_rank,
            "compatible_star_ready": t_rank == 0,
            "compatibility_identity": "T=U^T*K27; actual rank(T)=0 implies K27^T*U=0",
            "compatibility_for_full_u_certified": t_rank == 0,
            "rank_deficiency_interpretation": "chi27 kernel is entirely incoming; rank-zero T permits a compatible inverse form on all actual old101 kernel columns",
            "old_wall_rank_sum": old_sum, "formal_wall_rank_lower_bound": old_sum + 2 * t_rank,
            "formal_wall_nullity_upper_bound": raw_bound,
            "cohomology_upper_bound": raw_bound - incoming_rank,
            "weighted_cohomology_upper_bound": WEIGHT * (raw_bound - incoming_rank),
            "formal_identity": "rank >= rank A101 + rank D27 + 2 rank T; incoming boundary rank is at least three",
        })
    else:
        residual_path = WORK / f"{PREFIX}-residual.json"
        residual = load_stage(residual_path, "residual", manifest["sha256"], closed)
        require(residual["rank"] == 0 and not residual["full_column_rank"]
                and residual["compatible_star_ready"] and residual["compatibility_for_full_u_certified"],
                "actual rank(T) must be zero before the compatible star coupling can launch")
        rhs = residual["u"]
        inspect(rhs)
        require(rhs["rows"] == n_d and rhs["cols"] == k,
                "compatible inverse must use full original U=G^T*K101")
        order = {
            "b-row": b_factor["row_order"], "b-column": b_factor["column_order"],
            "s-row": minor["schur_row_index"], "s-column": minor["schur_column_index"],
            "s-minor-row": minor["row_order"], "s-minor-column": minor["column_order"],
        }
        order_path = {name: p.TMP / f"{PREFIX}-{name}.u32" for name in order}
        fresh(*order_path.values())
        for name, values in order.items():
            p.index_file(order_path[name], values)
        binary, interface_check, native_hashes = checked_binary("nonic-star-compatible")
        command = [
            binary, "--pivot-size", r, "--free-size", h, "--schur-rank", s,
            "--rhs-width", k, "--prime", PRIME,
            "--b-factor", p.resolve(b_factor["path"]), "--b-factor-sha256", b_factor["sha256"],
            "--b-row-order", order_path["b-row"], "--b-column-order", order_path["b-column"],
            "--x", p.resolve(x["path"]), "--x-sha256", x["sha256"],
            "--f", p.resolve(schur["d_input_path"]), "--f-sha256", schur["d_sha256"],
            "--schur", p.resolve(schur["matrix"]["path"]), "--schur-sha256", schur["matrix"]["sha256"],
            "--schur-pivot-rows", order_path["s-row"], "--schur-pivot-columns", order_path["s-column"],
            "--schur-minor-factor", p.resolve(minor["path"]), "--schur-minor-factor-sha256", minor["sha256"],
            "--schur-minor-row-order", order_path["s-minor-row"],
            "--schur-minor-column-order", order_path["s-minor-column"],
            "--rhs", p.resolve(rhs["path"]), "--rhs-sha256", rhs["sha256"],
            "--projected-rhs-output", p.TMP / f"{PREFIX}-v.f32",
            "--z-output", p.TMP / f"{PREFIX}-Z.f32",
            "--form-output", p.TMP / f"{PREFIX}-H2.f32", "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        q = result["rank"]
        retained = result["schur_minor_factorization"]
        require(result["status"] == "exact_projected_compatible_singular_star_form"
                and result["prime"] == PRIME and result["pivot_size"] == r
                and result["free_size"] == h and result["known_schur_rank"] == s
                and result["known_wall_rank"] == d["known_wall_rank"]
                and result["wall_dimension"] == n_d and result["rhs_width"] == k
                and result["rhs"]["sha256"] == rhs["sha256"]
                and result["schur_compatibility_verified"]
                and result["projected_alternating_verified"]
                and result["projected_form_independent_of_solution"]
                and not result["schur_full_matrix_refactored"]
                and retained["reused"] and retained["input_sha256"] == minor["sha256"]
                and retained["row_order"] == minor["row_order"]
                and retained["column_order"] == minor["column_order"]
                and q % 2 == 0 and 0 <= q <= target,
                "compatible form, full Schur equation, retained minor or rank bound disagrees")
        raw_bound = total - old_sum - q
        result.update({
            "first_order_certificate": p.record(residual_path), "first_order_rank": 0,
            "compatibility_for_full_u_certified": True,
            "full_schur_equation_checked": True, "schur_minor_factor_reused": True,
            "old_wall_rank_sum": old_sum, "formal_wall_rank_lower_bound": old_sum + q,
            "formal_wall_nullity_upper_bound": raw_bound,
            "cohomology_upper_bound": raw_bound - incoming_rank,
            "weighted_cohomology_upper_bound": WEIGHT * (raw_bound - incoming_rank),
            "target_rank": target, "target_met": q == target,
            "formal_identity": "actual T=0; rank >= rank A101 + rank D27 + rank H on K101; cohomology <= raw nullity - 3",
            "incoming_coordinate_reconstruction_required_for_bound": False,
            "bound_justification": "the compatible H minor supplies a wall-rank lower bound; the two independent incoming certificates supply generic boundary rank at least three",
        })
    require(closed == {str(path): p.sha(path) for path in predecessor},
            "closed input certificate changed during the stage")
    result.update({
        "stage": stage, "prefix": PREFIX, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed, "preparation_manifest": manifest,
        "row_kernel_certificate": p.record(a_path), "column_kernel_certificate": p.record(d_path),
        "authoritative_old101_rank_certificate": p.record(a_rank_path),
        "old101_exact_kernel_residual_certificate": residual_certificate,
        "old101_kernel_residual_verified": True,
        "old101_kernel_full_column_rank_verified": True,
        "base_schur_certificate": p.record(schur_path),
        "row_kernel_dimension": k, "column_kernel_dimension": j,
        "prepared_row_kernel_dimension": m.get("row_old_wall_nullity"),
        "prepared_row_kernel_dimension_matches_actual": m.get("row_old_wall_nullity") == k,
        "incoming_dimension": incoming_rank, "incoming_consistency": incoming,
        "orbit_weight": WEIGHT, "formal_wall_dimension": total,
        "target_second_order_rank": target,
        "closed_certificate_sha256": closed, "closed_certificate_unchanged": True,
        "source_sha256": {**p.source_digest(), **native_hashes},
        "wrapper_sha256": p.sha(Path(__file__)), "compatible_stage_metadata_complete": True,
        "scope": "literal old101/chi27 mixed orbit (1O,b=0), with actual incoming ranks two and one",
    })
    if interface_check:
        result["new_interface_check"] = interface_check
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "first_order_rank", "compatible_star_ready", "target_met",
        "formal_wall_nullity_upper_bound", "cohomology_upper_bound",
        "weighted_cohomology_upper_bound", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
