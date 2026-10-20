"""One bounded literal 88/1089 stage, carrying two incoming boundaries.

    uv run --no-project python <this.py> --stage cross|residual|coupling

The existing one-sided chi88 coupling certifies V=KA*C_A for the unchanged C0.
For full-column T, this wrapper verifies LA*C_L=C_A and then H2*C_L=0 exactly.
"""

import argparse
from array import array
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import struct
import sys


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-two-kernel-88"
PRIME, INCOMING, WEIGHT = 251, 2, 12


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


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


def fresh(*paths):
    for path in paths:
        require(not path.exists(), f"completed or partial stage output exists: {path}")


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


def rank_two(coordinate):
    require(all(len(row) == 2 for row in coordinate), "expected exactly two incoming columns")
    pivot = next((i for i, row in enumerate(coordinate) if any(row)), None)
    require(pivot is not None, "incoming coordinate matrix has rank zero")
    for j, row in enumerate(coordinate):
        determinant = (coordinate[pivot][0] * row[1] - coordinate[pivot][1] * row[0]) % PRIME
        if determinant:
            return {"size": 2, "row_index": [pivot, j], "column_index": [0, 1],
                    "determinant_mod_prime": determinant}
    raise RuntimeError("incoming coordinate matrix does not have rank two")


def coordinate_record(coordinate):
    values = [value % PRIME for row in coordinate for value in row]
    raw = b"".join(struct.pack("<f", value if value <= 125 else value - PRIME) for value in values)
    return {"rows": len(coordinate), "cols": INCOMING, "entry_order": "row-major",
            "entry_mod_prime": values, "raw_float32_le_sha256": hashlib.sha256(raw).hexdigest()}


def read_dense(record, rows, cols):
    require(record["rows"] == rows and record["cols"] == cols
            and record["format"] == "float32-le-row-major", "dense array shape or format mismatch")
    inspect(record)
    path = p.resolve(record["path"])
    require(path.stat().st_size == 4 * rows * cols, "dense array byte count mismatch")
    data = array("f")
    with path.open("rb") as stream:
        data.fromfile(stream, rows * cols)
    if sys.byteorder != "little":
        data.byteswap()
    require(data.itemsize == 4, "array('f') must contain IEEE float32 values")
    for value in data:
        require(math.isfinite(value) and value == int(value) and -125 <= value <= 125,
                "dense array must contain balanced integer field residues")
    return data


def times_two(record, rows, cols, coordinate):
    require(len(coordinate) == cols, "two-column product dimensions disagree")
    data = read_dense(record, rows, cols)
    support = [[(j, row[c]) for j, row in enumerate(coordinate) if row[c]]
               for c in range(INCOMING)]
    return [[sum(int(data[i * cols + j]) * value for j, value in support[c]) % PRIME
             for c in range(INCOMING)] for i in range(rows)]


def load_incoming(m, a, a_path, ka, k):
    prior_path = WORK / "nonic-mixed-second-order-88-coupling.json"
    prior = p.read_json(prior_path)
    require(prior.get("mixed_stage_metadata_complete") and prior.get("stage") == "coupling"
            and prior["status"] == "exact_second_order_kernel_form_rank",
            "prior one-sided chi88 incoming certificate is incomplete")
    require(prior["kernel_sha256"] == ka["sha256"]
            and p.resolve(prior["kernel_input"]).resolve() == p.resolve(ka["path"]).resolve()
            and prior["kernel_certificate"]["sha256"] == p.sha(a_path),
            "prior incoming certificate uses another KA")
    inspect(prior["preparation_manifest"])
    prior_manifest_path = p.resolve(prior["preparation_manifest"]["path"])
    previous = p.read_json(prior_manifest_path)
    require(previous["old_coefficient_binary"]["sha256"] == m["old_coefficient_binary"]["sha256"]
            and previous["row_basis"]["combined_basis"]["sha256"]
            == m["row_basis"]["combined_basis"]["sha256"],
            "prior incoming certificate uses another C0 or physical A basis")
    construction, inc = prior["incoming_construction"], prior["incoming_consistency"]
    require(construction["old_coefficient_binary"]["sha256"] == m["old_coefficient_binary"]["sha256"]
            and construction["file"]["sha256"] == inc["sha256"],
            "incoming boundary provenance is not the unchanged C0")
    inspect(construction["file"])
    require(inc["rows"] == m["rows"] and inc["cols"] == INCOMING
            and inc["incoming_rank"] == inc["coordinate_rank"] == INCOMING
            and inc["selected_kernel_rows_are_identity"]
            and inc["kernel_times_coordinate_equals_incoming"]
            and inc["second_order_times_coordinate_is_zero"]
            and inc["coordinate_rows"] == construction["kernel_coordinate_rows"]
            == a["kernel_coordinate_rows"],
            "prior incoming reconstruction or rank certificate is inconsistent")
    saved = inc["coordinate"]
    values = saved["entry_mod_prime"]
    require(saved["rows"] == k and saved["cols"] == INCOMING
            and saved["entry_order"] == "row-major" and len(values) == k * INCOMING
            and all(type(value) is int and 0 <= value < PRIME for value in values),
            "prior incoming coordinate shape or residues disagree")
    coordinate = [values[2 * i:2 * i + 2] for i in range(k)]
    record = coordinate_record(coordinate)
    require(record["raw_float32_le_sha256"] == saved["raw_float32_le_sha256"],
            "prior incoming coordinate SHA256 disagrees with balanced float32 entries")
    minor = rank_two(coordinate)
    return coordinate, {
        "prior_coupling_certificate": p.record(prior_path),
        "prior_preparation_manifest": p.record(prior_manifest_path),
        "old_coefficient_binary": m["old_coefficient_binary"],
        "incoming_boundary_file": construction["file"],
        "degree_two_support_mask": construction["degree_two_support_mask"],
        "a_kernel_sha256": ka["sha256"], "incoming_rank": INCOMING,
        "prior_kernel_times_coordinate_equals_incoming": True,
        "a_coordinate": record, "a_coordinate_minor": minor,
    }, [prior_path, prior_manifest_path]


def project_incoming(residual, coordinate, k):
    require(residual["full_column_rank"], "two-sided residual has no one-sided incoming coordinates")
    h = residual["residual_dimension"]
    free = residual["free_a_coordinate_index"]
    require(len(free) == h and free == sorted(set(free))
            and all(0 <= i < k for i in free)
            and residual["free_rows_are_identity"] and residual["t_transpose_times_left_is_zero"],
            "residual free-coordinate identity is missing")
    left = [coordinate[i] for i in free]
    minor = rank_two(left)
    require(times_two(residual["left_kernel"], k, h, left) == coordinate,
            "LA times incoming residual coordinates does not equal C_A")
    return left, {
        "rank": INCOMING, "coordinate": coordinate_record(left), "coordinate_minor": minor,
        "free_a_coordinate_index": free, "left_kernel": residual["left_kernel"],
        "coordinate_identity": "C_L=C_A[free_a_coordinate_index,:]; LA*C_L=C_A",
        "left_kernel_times_coordinate_equals_a_coordinate": True,
    }


def load_stage(path, stage, manifest_hash, closed):
    value = p.read_json(path)
    require(value.get("stage") == stage and value.get("two_kernel_stage_metadata_complete")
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
    require(m["rows"] == 41524 and m["columns"] == 36488 and m["prime"] == PRIME
            and m["row_old_character"] == 88 and m["column_old_character"] == 1089
            and m["incoming_degree_two_dimension"] == INCOMING,
            "literal 88/1089 manifest dimensions or incoming dimension disagree")
    a_path = WORK / "nonic-mixed-second-order-88-kernel.json"
    d_path = WORK / "nonic-mixed-second-order-111-kernel.json"
    schur_path = WORK / "nonic-mixed-chi88-schur.json"
    a_rank_path = WORK / "nonic-mixed-chi88-rank.json"
    d_rank_path = WORK / "nonic-finite-case-111-rank.json"
    a, d, schur, a_rank, d_rank = map(p.read_json, (a_path, d_path, schur_path, a_rank_path, d_rank_path))
    ka, kd = a["kernel_file"], d["kernel_file"]
    inspect(ka); inspect(kd)
    k, j = schur["residual_nullity"], d["kernel_dimension"]
    n_a, n_d = m["rows"], m["columns"]
    require(a["kernel"]["rows"] == n_a and a["kernel"]["cols"] == k
            and a["kernel"]["sha256"] == ka["sha256"]
            and a["known_wall_rank"] == schur["physical_wall_rank"] == n_a - k
            and a["base_schur_certificate"]["sha256"] == p.sha(schur_path)
            and m.get("row_old_wall_nullity") in (None, k),
            "actual A kernel and Schur certificate disagree")
    require(d["kernel"]["rows"] == n_d and d["kernel"]["cols"] == j == 312
            and d["kernel"]["sha256"] == kd["sha256"]
            and d["size"] == 18244 and d["rank"] == d_rank["rank"] == 18088
            and d["known_wall_rank"] == n_d - j == 36176
            and d["rank_certificate_sha256"] == p.sha(d_rank_path),
            "retained old111 kernel or minor certificate disagrees")
    for old in (a_rank, d_rank):
        require(old["metadata"]["coefficient_sha256"] == m["old_coefficient_json"]["sha256"],
                "old rank certificate uses another C0")
    basis_guard(m["row_basis"], n_a, a_rank)
    basis_guard(m["column_basis"], n_d, d_rank)
    coordinate, incoming, incoming_path = load_incoming(m, a, a_path, ka, k)
    predecessor = [manifest_path, a_path, d_path, schur_path, a_rank_path, d_rank_path, *incoming_path]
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
    old_sum = n_a - k + n_d - j
    if stage == "cross":
        fresh(g_path)
        command = [p.build("nonic-mixed-cross-stream.cpp"), *planned]
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        require(construction["rows"] == n_a and construction["columns"] == n_d,
                "generated cross dimensions disagree")
        result = {"status": "literal two-kernel cross stream generated",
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
        r = result["rank"]
        require(0 <= r <= min(k, j) and result["a_cols"] == k and result["d_cols"] == j
                and result["full_column_rank"] == (r == j)
                and result["residual_dimension"] == k - r,
                "first-order rank certificate dimensions disagree")
        if result["full_column_rank"]:
            left, projection = project_incoming(result, coordinate, k)
            incoming["residual_projection"] = projection
            target = len(left) - INCOMING - ((len(left) - INCOMING) % 2)
            result["target_second_order_rank"] = target
        else:
            require(result["status"] == "needs_two_sided"
                    and result["left_kernel"] is None and result["residual"] is None,
                    "rank-deficient T must stop without a one-sided residual")
        result.update({
            "cross_certificate": p.record(cross_path), "old_wall_rank_sum": old_sum,
            "formal_wall_rank_lower_bound": old_sum + 2 * r,
            "formal_wall_nullity_upper_bound": k + j - 2 * r,
            "cohomology_upper_bound": k + j - 2 * r - INCOMING,
            "weighted_cohomology_upper_bound": WEIGHT * (k + j - 2 * r - INCOMING),
            "formal_identity": "rank >= rank A + rank D + 2 rank T; incoming boundary rank is two",
        })
    else:
        residual_path = WORK / f"{PREFIX}-residual.json"
        residual = load_stage(residual_path, "residual", manifest["sha256"], closed)
        require(residual["full_column_rank"] and residual["rank"] == j,
                "first-order result requires a two-sided reduction; no coupling stage launched")
        h = k - residual["rank"]
        require(h == residual["residual_dimension"] and h > INCOMING,
                "invalid actual residual dimension")
        # The preceding residual stage already checked LA*C_L=C_A. Bind that
        # exact certificate and reuse its two-column coordinates without rerun.
        incoming = residual["incoming_consistency"]
        projection = incoming["residual_projection"]
        require(projection["left_kernel_times_coordinate_equals_a_coordinate"]
                and projection["rank"] == INCOMING
                and projection["left_kernel"]["sha256"] == residual["left_kernel"]["sha256"],
                "residual incoming projection is incomplete")
        saved = projection["coordinate"]
        require(saved["rows"] == h and saved["cols"] == INCOMING, "incoming residual shape disagrees")
        values = saved["entry_mod_prime"]
        require(len(values) == 2 * h, "incoming residual coordinate length disagrees")
        left = [values[2 * i:2 * i + 2] for i in range(h)]
        require(coordinate_record(left) == saved, "incoming residual coordinate hash disagrees")
        rhs = residual["residual"]
        inspect(rhs)
        factor, x, y = d["factorization"], d["right_compact"], d["left_compact"]
        row = p.TMP / f"{PREFIX}-minor-local-row.u32"
        col = p.TMP / f"{PREFIX}-minor-local-column.u32"
        pivot_row = p.TMP / f"{PREFIX}-minor-physical-row.u32"
        pivot_col = p.TMP / f"{PREFIX}-minor-physical-column.u32"
        fresh(row, col, pivot_row, pivot_col)
        p.index_file(row, factor["row_order"]); p.index_file(col, factor["column_order"])
        p.index_file(pivot_row, d["pivot_rows"]["index"])
        p.index_file(pivot_col, d["pivot_columns"]["index"])
        binary, interface_check, native_hashes = checked_binary("nonic-spectator-projected")
        command = [
            binary, "--size", d["size"], "--rank", d["rank"], "--rhs-width", h, "--prime", PRIME,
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
        q = result["rank"]
        target = h - INCOMING - ((h - INCOMING) % 2)
        require(result["status"] == "exact_projected_singular_spectator_form"
                and result["rhs_width"] == h and result["rhs"]["sha256"] == rhs["sha256"]
                and result["known_wall_rank"] == n_d - j
                and result["compatibility_left_verified"] and result["compatibility_right_verified"]
                and result["projected_alternating_by_construction"] and q % 2 == 0
                and 0 <= q <= target, "projected form dimensions, compatibility or rank bound disagree")
        require(not any(map(any, times_two(result["form"], h, h, left))),
                "H2 does not annihilate the two actual incoming coordinates")
        incoming["second_order_times_residual_coordinate_is_zero"] = True
        incoming["second_order_rank_upper_bound"] = h - INCOMING
        incoming["second_order_form"] = result["form"]
        rank_lower = old_sum + 2 * residual["rank"] + q
        nullity = n_a + n_d - rank_lower
        result.update({
            "first_order_certificate": p.record(residual_path), "first_order_rank": residual["rank"],
            "residual_dimension": h, "old_wall_rank_sum": old_sum,
            "formal_wall_rank_lower_bound": rank_lower, "formal_wall_nullity_upper_bound": nullity,
            "cohomology_upper_bound": nullity - INCOMING,
            "weighted_cohomology_upper_bound": WEIGHT * (nullity - INCOMING),
            "target_rank": target, "target_met": q == target,
            "formal_identity": "rank >= rank A + rank D + 2 rank T + rank H2 on ker T^T; cohomology <= raw nullity - 2",
        })
    require(closed == {str(path): p.sha(path) for path in predecessor},
            "closed input certificate changed during the stage")
    result.update({
        "stage": stage, "prefix": PREFIX, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed, "preparation_manifest": manifest,
        "a_kernel_certificate": p.record(a_path), "d_kernel_certificate": p.record(d_path),
        "base_schur_certificate": p.record(schur_path), "actual_old_wall_nullity": k,
        "actual_spectator_kernel_dimension": j, "incoming_dimension": INCOMING,
        "incoming_consistency": incoming, "orbit_weight": WEIGHT, "formal_wall_dimension": n_a + n_d,
        "closed_certificate_sha256": closed, "closed_certificate_unchanged": True,
        "source_sha256": {**p.source_digest(), **native_hashes},
        "wrapper_sha256": p.sha(Path(__file__)), "two_kernel_stage_metadata_complete": True,
        "scope": "literal 88/1089 mixed orbit (01,b=1), with two actual incoming boundaries",
    })
    if interface_check:
        result["new_interface_check"] = interface_check
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "full_column_rank", "actual_old_wall_nullity",
        "residual_dimension", "target_met", "formal_wall_nullity_upper_bound",
        "cohomology_upper_bound", "weighted_cohomology_upper_bound", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
