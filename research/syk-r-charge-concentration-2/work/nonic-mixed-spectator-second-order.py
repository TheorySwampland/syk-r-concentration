"""One bounded mixed stage against a previously factored invertible spectator.

    uv run --no-project python <this.py> --prefix nonic-mixed-second-order-344 \
        --old-prefix nonic-mixed-chi344 \
        --factor-certificate work/nonic-mixed-second-order-020-factor.json \
        --stage kernel|cross|coupling [--orbit-weight 108]
"""

import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import re
import struct


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PROCESS_LIMIT = 300


def inspect(node):
    if isinstance(node, dict):
        if {"path", "sha256", "bytes"} <= node.keys():
            path = p.resolve(node["path"])
            if path.stat().st_size != node["bytes"] or p.sha(path) != node["sha256"]:
                raise RuntimeError(f"manifest or artifact mismatch: {path}")
        for value in node.values():
            inspect(value)
    elif isinstance(node, list):
        for value in node:
            inspect(value)


def fresh(*paths):
    for path in paths:
        if path.exists():
            raise RuntimeError(f"refusing to repeat or overwrite output: {path}")


def basis_guard(piece, dimension, rank):
    w = p.resolve(piece["original_W"]["path"]).read_bytes()
    u = p.resolve(piece["original_U"]["path"]).read_bytes()
    combined = p.resolve(piece["combined_basis"]["path"]).read_bytes()
    if combined != w + u or len(combined) != 4 * dimension:
        raise RuntimeError("physical basis is not the original W followed by original U")
    if (len(w) != 4 * rank["rows"] or len(u) != 4 * rank["cols"]
            or rank["metadata"]["row_basis_sha256"] != piece["original_W"]["sha256"]
            or rank["metadata"]["column_basis_sha256"] != piece["original_U"]["sha256"]):
        raise RuntimeError("rank certificate and physical basis disagree")
    return w, u


def incoming_file(m, prefix, coordinate_rows):
    basis = [value[0] for value in struct.iter_unpack(
        "<I", p.resolve(m["row_basis"]["combined_basis"]["path"]).read_bytes()
    )]
    position = {mask: i for i, mask in enumerate(basis)}
    coefficient = list(struct.iter_unpack(
        "<IH", p.resolve(m["old_coefficient_binary"]["path"]).read_bytes()
    ))
    charge_path = WORK / "nonic-finite-star-manifest.json"
    charges = p.read_json(charge_path)["coordinate_charges"]
    if len(charges) != 31:
        raise RuntimeError("incoming construction requires the fixed 31-coordinate grading")
    supports = [(1 << i) | (1 << j) for i, j in itertools.combinations(range(31), 2)
                if charges[i] ^ charges[j] == m["row_old_character"]]
    if len(supports) != m["incoming_degree_two_dimension"]:
        raise RuntimeError("literal degree-two basis dimension disagrees with the manifest")
    path = p.TMP / f"{prefix}-incoming.bin"
    fresh(path)
    entries = 0
    with path.open("xb") as stream:
        for j, support in enumerate(supports):
            for mask, value in coefficient:
                sign = p.exterior_sign(mask, support)
                if not sign or not value:
                    continue
                if mask | support not in position:
                    raise RuntimeError("actual incoming boundary falls outside the physical row basis")
                stream.write(struct.pack("<IIH", position[mask | support], j, sign * value % 251))
                entries += 1
    return path, {
        "status": "literal C0 wedge degree-two basis constructed",
        "degree_two_support_mask": supports, "column_count": len(supports),
        "row_count": len(basis), "entry_count": entries, "file": p.record(path),
        "old_coefficient_binary": m["old_coefficient_binary"],
        "coordinate_charge_manifest": p.record(charge_path),
        "kernel_coordinate_rows": coordinate_rows,
    }


def cross_command(m, prefix):
    planned = m["planned_cross_argv"][1:]
    if len(planned) % 2 or len(set(planned[::2])) != len(planned[::2]):
        raise RuntimeError("planned cross arguments must be distinct option/value pairs")
    options = dict(zip(planned[::2], planned[1::2]))
    expected = {
        "--row-basis": m["row_basis"]["combined_basis"]["path"],
        "--column-basis": m["column_basis"]["combined_basis"]["path"],
        "--coeff": m["perturbation_binary"]["path"], "--prime": "251",
        "--output": str(p.TMP / f"{prefix}-cross-block.bin"),
    }
    if set(options) != set(expected):
        raise RuntimeError("planned cross options disagree with the checked interface")
    for flag, value in expected.items():
        same = (str(options[flag]) == value if flag == "--prime" else
                p.resolve(options[flag]).resolve() == p.resolve(value).resolve())
        if not same:
            raise RuntimeError(f"planned cross argument disagrees with manifest: {flag}")
    output = p.resolve(options["--output"])
    fresh(output)
    return [p.build("nonic-mixed-cross-stream.cpp"), *planned], output


def load_stage(path, stage, manifest_hash, closed):
    value = p.read_json(path)
    if (value.get("stage") != stage or not value.get("mixed_stage_metadata_complete")
            or value.get("preparation_manifest", {}).get("sha256") != manifest_hash
            or value.get("closed_certificate_sha256") != closed):
        raise RuntimeError(f"incomplete stage or changed closed input: {path}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--old-prefix", required=True)
    parser.add_argument("--factor-certificate", required=True, type=Path)
    parser.add_argument("--stage", choices=("kernel", "cross", "coupling"), required=True)
    parser.add_argument("--orbit-weight", type=int)
    args = parser.parse_args()
    if (not re.fullmatch(r"nonic-mixed-second-order-[A-Za-z0-9-]+", args.prefix)
            or not re.fullmatch(r"nonic-[A-Za-z0-9-]+", args.old_prefix)):
        parser.error("prefixes must be plain nonic artifact names")
    p.preflight()
    prefix, stage = args.prefix, args.stage
    manifest_path = WORK / f"{prefix}-manifest.json"
    m = p.read_json(manifest_path)
    inspect(m)
    manifest_record = p.record(manifest_path)
    rank_path, solve_path, schur_path = [
        WORK / f"{args.old_prefix}-{suffix}.json" for suffix in ("rank", "solve", "schur")
    ]
    factor_path = p.resolve(args.factor_certificate).resolve()
    rank, solve, schur, partner = map(p.read_json, (rank_path, solve_path, schur_path, factor_path))
    rows, columns, incoming = m["rows"], m["columns"], m["incoming_degree_two_dimension"]
    k = schur["residual_nullity"]
    weight = args.orbit_weight if args.orbit_weight is not None else m.get("orbit_weight")
    if weight is not None and (not isinstance(weight, int) or weight <= 0):
        raise RuntimeError("orbit weight must be a positive integer")
    if (m["prime"] != 251 or rank["prime"] != 251 or partner["prime"] != 251
            or rank["rank"] != rank["rows"] or rank["rows"] + rank["cols"] != rows
            or schur["physical_wall_dimension"] != rows
            or schur["physical_wall_rank"] != rows - k
            or solve["rank"] != rank["rank"] or solve["cols"] != rank["cols"]
            or schur["residual_dimension"] - schur["residual_rank"] != k):
        raise RuntimeError("old full-row-rank star certificate dimensions disagree")
    if (schur["rank_certificate_sha256"] != p.sha(rank_path)
            or schur["solve_certificate_sha256"] != p.sha(solve_path)
            or solve["metadata"]["factor_certificate_sha256"] != p.sha(rank_path)
            or schur["x_sha256"] != solve["kernel_coefficient"]["sha256"]):
        raise RuntimeError("closed old star certificate hash chain disagrees")
    if m.get("row_old_wall_nullity") not in (None, k):
        raise RuntimeError("manifest kernel dimension disagrees with actual old Schur result")
    if not 0 <= incoming < k:
        raise RuntimeError("no nontrivial one-sided kernel reduction remains")
    if (partner["rank"] != partner["rows"] or partner["rows"] != partner["cols"]
            or 2 * partner["rank"] != columns or m["column_old_wall_nullity"] != 0):
        raise RuntimeError("the reused partner factor must certify a full square spectator block")
    for certificate in (rank, partner):
        if certificate["metadata"]["coefficient_sha256"] != m["old_coefficient_json"]["sha256"]:
            raise RuntimeError("row and partner certificates do not use the manifest's original coefficient")
    basis_guard(m["row_basis"], rows, rank)
    partner_w, partner_u = basis_guard(m["column_basis"], columns, partner)
    # A common occupied coordinate in each half proves both diagonal pairings
    # vanish, so the frozen native A=[[0,B],[-B^T,0]] interface applies.
    for half in (partner_w, partner_u):
        common = (1 << 31) - 1
        for value, in struct.iter_unpack("<I", half):
            common &= value
        if not common:
            raise RuntimeError("partner basis does not establish two isotropic spectator halves")
    old_partner_path = p.resolve(m["old_column_rank_certificate"]["path"])
    old_partner = p.read_json(old_partner_path)
    if (partner["input_sha256"] != old_partner["input_sha256"]
            or partner["rank"] != old_partner["rank"]):
        raise RuntimeError("reused factor does not match the original partner rank certificate")
    if (m.get("old_row_rank_certificate")
            and p.resolve(m["old_row_rank_certificate"]["path"]).resolve() != rank_path.resolve()):
        raise RuntimeError("old-prefix and manifest row certificate refer to different files")
    closed_paths = [rank_path, solve_path, schur_path, factor_path, old_partner_path]
    if incoming:
        closed_paths.append(WORK / "nonic-finite-star-manifest.json")
    closed = {str(path): p.sha(path) for path in closed_paths}
    output = WORK / f"{prefix}-{stage}.json"
    kernel_path = p.TMP / f"{prefix}-kernel.f32"
    fresh(output)
    if stage == "kernel":
        temporary = p.TMP / f"{prefix}-kernel-index"
        fresh(kernel_path, *(temporary.with_suffix(suffix) for suffix in (
            ".b-row.u32", ".b-column.u32", ".s-row.u32", ".s-column.u32", ".schur-factor.f32"
        )))
        command, coordinate_rows = p.kernel_command(
            rank_path, solve_path, schur_path, temporary, output, kernel_path,
        )
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        result = p.read_json(output)
        if (result["kernel"]["rows"] != rows or result["kernel"]["cols"] != k
                or len(coordinate_rows) != k):
            raise RuntimeError("recovered kernel dimensions disagree with actual Schur nullity")
        result.update({"kernel_coordinate_rows": coordinate_rows,
                       "kernel_file": p.record(kernel_path)})
    elif stage == "cross":
        command, cross_path = cross_command(m, prefix)
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        construction = json.loads(stdout)
        if construction["rows"] != rows or construction["columns"] != columns:
            raise RuntimeError("physical cross dimensions disagree with the manifest")
        result = {"status": "literal mixed cross stream generated",
                  "construction": construction, "matrix": p.record(cross_path)}
    else:
        kernel_certificate, cross_certificate = [
            WORK / f"{prefix}-{suffix}.json" for suffix in ("kernel", "cross")
        ]
        kernel = load_stage(kernel_certificate, "kernel", manifest_record["sha256"], closed)
        cross = load_stage(cross_certificate, "cross", manifest_record["sha256"], closed)
        inspect(kernel["kernel_file"])
        inspect(cross["matrix"])
        if (kernel["kernel"]["rows"] != rows or kernel["kernel"]["cols"] != k
                or p.resolve(kernel["kernel_file"]["path"]).resolve() != kernel_path.resolve()):
            raise RuntimeError("saved kernel does not have the expected physical dimensions or path")
        coordinate_rows = kernel["kernel_coordinate_rows"]
        cross_path = p.resolve(cross["matrix"]["path"])
        temporary = p.TMP / f"{prefix}-coupling-index"
        u_output, z_output, h_output = [p.TMP / f"{prefix}-{name}.f32" for name in ("U", "Z", "H2")]
        fresh(u_output, z_output, h_output,
              temporary.with_suffix(".row.u32"), temporary.with_suffix(".column.u32"))
        incoming_path, incoming_record = None, None
        if incoming:
            fresh(temporary.with_suffix(".coordinate-row.u32"))
            incoming_path, incoming_record = incoming_file(m, prefix, coordinate_rows)
        command = p.coupling_command(
            factor_path, kernel_path, cross_path, rows, k, temporary, output,
            u_output, z_output, h_output, incoming_path, incoming, coordinate_rows,
        )
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        result = p.read_json(output)
        q = result["rank"]
        target = k - incoming - ((rows + columns - incoming) % 2)
        if (result["status"] != "exact_second_order_kernel_form_rank"
                or result["kernel_rows"] != rows or result["kernel_cols"] != k
                or result["nullity"] != k - q or q % 2 or not 0 <= q <= target
                or not result["alternating_by_construction"]):
            raise RuntimeError("second-order result violates its exact dimensions or rank bound")
        if incoming:
            inc = result["incoming_consistency"]
            if (inc["rows"] != rows or inc["cols"] != incoming
                    or inc["coordinate_rank"] != incoming or inc["incoming_rank"] != incoming
                    or not inc["selected_kernel_rows_are_identity"]
                    or not inc["kernel_times_coordinate_equals_incoming"]
                    or not inc["second_order_times_coordinate_is_zero"]
                    or inc["second_order_rank_upper_bound"] != k - incoming
                    or inc["coordinate_rows"] != coordinate_rows
                    or inc["sha256"] != incoming_record["file"]["sha256"]):
                raise RuntimeError("actual incoming boundary certificate is inconsistent")
        elif result["incoming_consistency"] is not None:
            raise RuntimeError("unexpected incoming columns in a zero-incoming block")
        old_sum = schur["physical_wall_rank"] + columns
        nullity = rows + columns - old_sum - q
        result.update({
            "incoming_construction": incoming_record, "incoming_dimension": incoming,
            "kernel_certificate": p.record(kernel_certificate),
            "cross_certificate": p.record(cross_certificate),
            "target_rank": target, "target_met": q == target,
            "old_wall_rank_sum": old_sum, "formal_wall_dimension": rows + columns,
            "formal_wall_rank_lower_bound": old_sum + q,
            "formal_wall_nullity_upper_bound": nullity,
            "cohomology_upper_bound": nullity - incoming,
            "formal_identity": "Schur=Arow+t^2*G*Apartner^-1*G^T; kernel leading term=t^2*H2+O(t^4)",
        })
        if weight is not None:
            result["weighted_cohomology_upper_bound"] = weight * (nullity - incoming)
    if {str(path): p.sha(path) for path in closed_paths} != closed:
        raise RuntimeError("a closed input certificate changed during this stage")
    if p.sha(manifest_path) != manifest_record["sha256"]:
        raise RuntimeError("preparation manifest changed during this stage")
    result.update({
        "stage": stage, "prefix": prefix, "old_prefix": args.old_prefix,
        "command": list(map(str, command)), "process_limit_seconds": PROCESS_LIMIT,
        "wall_seconds": elapsed, "preparation_manifest": manifest_record,
        "base_schur_certificate": p.record(schur_path), "factor_certificate": p.record(factor_path),
        "actual_old_wall_nullity": k, "literal_old_character": m["row_old_character"],
        "expected_incoming_dimension": incoming, "orbit_weight": weight,
        "source_sha256": p.source_digest(), "wrapper_sha256": p.sha(Path(__file__)),
        "closed_certificate_sha256": closed, "closed_certificate_unchanged": True,
        "mixed_stage_metadata_complete": True,
        "scope": "one prepared literal mixed orbit; cohomology bound uses actual incoming boundary rank",
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "actual_old_wall_nullity", "target_met",
        "formal_wall_nullity_upper_bound", "cohomology_upper_bound",
        "weighted_cohomology_upper_bound", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
