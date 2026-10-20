"""Restore retained singular physical stars through five separately bounded gates.

    uv run --no-project python work/nonic-retained-singular-star-check.py --case 344 --stage prepare

After preparation, the required separate stages are b, x, schur, minor, kernel.
Cases 88, 020 and 010 use the same interface. Preparation reads bounded metadata,
basis and source files, stats retained arrays, and compiles frozen native checkers.
It does not run numerical checks or hash large retained research artifacts.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import sys


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
DISK_RESERVE = 16 << 30
PANEL, TILE = 256, 1024
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
STAGES = ("b", "x", "schur", "minor", "kernel")
FROZEN = {
    "nonic-retained-invertible-star-check.py": "fb1b22ce0aa84765b4eda492ba324f7e9162fb8884371b51a515eb0ea770a4dc",
    "nonic-retained-star-kernel-check.py": "fa0a243d39424eccd5822e0244cc38d1cbdebe04702d6ce242e32681565c2d75",
    "nonic-star-kernel-residual-engine.cpp": "ae44a7539f841369bcf3d2ce32a4e694cade3d22c7d80bfc6acc128dd1fa08d9",
}
CASE = {
    "344": {"prefix": "nonic-mixed-chi344", "solve_prefix": "nonic-mixed-chi344",
            "schur": "nonic-mixed-chi344-schur.json",
            "d": "nonic-mixed-chi344-D-construction.json",
            "kernel": "nonic-mixed-second-order-344-kernel.json",
            "rows": 15880, "cols": 26728, "kernel_cols": 1824, "character": 344},
    "88": {"prefix": "nonic-mixed-chi88", "solve_prefix": "nonic-mixed-chi88",
           "schur": "nonic-mixed-chi88-schur.json",
           "d": "nonic-mixed-chi88-D-construction.json",
           "kernel": "nonic-mixed-second-order-88-kernel.json",
           "rows": 15316, "cols": 26208, "kernel_cols": 1400, "character": 88},
    "020": {"prefix": "nonic-finite-case-020", "solve_prefix": "nonic-mixed-second-order-020",
            "schur": "nonic-mixed-second-order-020-schur.json",
            "d": "nonic-mixed-second-order-020-D-construction.json",
            "kernel": "nonic-mixed-second-order-020-kernel.json",
            "rows": 14752, "cols": 25688, "kernel_cols": 1068, "character": 320},
    "010": {"prefix": "nonic-finite-case-010", "solve_prefix": "nonic-finite-case-010",
            "schur": "nonic-finite-case-010-schur-rank.json",
            "d": "nonic-finite-case-010-schur-provenance.json",
            "kernel": "nonic-mixed-second-order-kernel.json",
            "rows": 14108, "cols": 25098, "kernel_cols": 452, "character": 64},
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def load(name, filename):
    path = WORK / filename
    require(path.stat().st_size < (16 << 20)
            and hashlib.sha256(path.read_bytes()).hexdigest() == FROZEN[filename],
            f"frozen helper changed: {filename}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


inv = load("singular_invertible_utility", "nonic-retained-invertible-star-check.py")
ker = load("singular_kernel_utility", "nonic-retained-star-kernel-check.py")
h, v = inv.h, inv.v
read, small_record, inspect_small = inv.read, inv.small_record, inv.inspect_small
descriptor, same, unit_path, index = inv.descriptor, inv.same, inv.unit_path, inv.index
fresh, publish, publish_bytes, record = inv.fresh, inv.publish, inv.publish_bytes, inv.record


def paths(case):
    name = f"nonic-retained-singular-star-{case}"
    result = {"name": name, "manifest": WORK / f"{name}-manifest.json"}
    for key in ("column_order", "b_row_order", "b_column_order", "s_row_order",
                "s_column_order", "selected_rows", "selected_columns", "identity_rows"):
        result[key] = TMP / f"{name}-{key.replace('_', '-')}.u32"
    for stage in STAGES:
        for suffix, directory, extension in (
            ("result", WORK, ".json"), ("report", WORK, "-report.json"),
            ("launch", WORK, "-launch.json"), ("residual", TMP, "-residual.bin"),
            ("stdout", TMP, ".stdout"), ("stderr", TMP, ".stderr"),
        ):
            result[f"{stage}_{suffix}"] = directory / f"{name}-{stage}{extension}"
    return result


def selector(values, size, bound):
    require(len(values) == size and all(type(value) is int and 0 <= value < bound for value in values)
            and len(set(values)) == size, "ordered source selector is not injective or has wrong bounds")
    return struct.pack(f"<{size}I", *values)


def command_input(command, flag, path):
    require(command.count(flag) == 1
            and unit_path(command[command.index(flag) + 1]) == unit_path(path),
            f"physical constructor argument differs: {flag}")


def physical_binding(case, rank, solve, schur, dc, source):
    fixed = CASE[case]
    m, n, prefix = fixed["rows"], fixed["cols"], fixed["prefix"]
    physical = {
        "row_basis": small_record(WORK / f"{prefix}-row-mask.bin"),
        "column_basis": small_record(WORK / f"{prefix}-column-mask.bin"),
        "coefficient_json": small_record(WORK / "nonic-finite-star-coefficient.json"),
        "coefficient_binary": small_record(WORK / "nonic-finite-star-coefficient.bin"),
    }
    require(physical["row_basis"]["bytes"] == 4 * m and physical["column_basis"]["bytes"] == 4 * n
            and physical["row_basis"]["sha256"] == rank["metadata"]["row_basis_sha256"]
            and physical["column_basis"]["sha256"] == rank["metadata"]["column_basis_sha256"]
            and physical["coefficient_json"]["sha256"] == rank["metadata"]["coefficient_sha256"],
            "original physical basis or unchanged coefficient differs from B metadata")
    mp = WORK / f"{prefix}-manifest.json"
    manifest = read(mp)
    source["physical_preparation"] = small_record(mp)
    require(manifest["prime"] == PRIME and manifest["row_count"] == m
            and manifest["column_count"] == n and manifest["coordinate"] == 0,
            "original physical preparation dimensions, field or coordinate differ")
    if case in ("344", "88"):
        require(manifest["literal_character"] == fixed["character"]
                and manifest["coefficient_resampled"] is False,
                "literal original character or coefficient differs")
        for key in physical:
            mk = key if key.endswith("basis") else f"old_{key}"
            require(same(manifest[mk], physical[key]), "literal prepared physical input differs")
        preparation = dc["preparation_manifest"]
        inspect_small(preparation)
        require(same(preparation, source["physical_preparation"])
                and rank["preparation_manifest"] == solve["preparation_manifest"]
                == schur["preparation_manifest"] == preparation,
                "literal B/X/S/D do not share the original preparation")
        bc_path = WORK / f"{prefix}-B-construction.json"
        bc = read(bc_path)
        source["physical_b_construction"] = small_record(bc_path)
        require(bc["preparation_manifest"] == preparation, "literal B constructor preparation differs")
        for item in (rank, solve, schur, bc, dc):
            for key in physical:
                require(same(item["physical_provenance"][key], physical[key]),
                        "literal physical source provenance differs")
        for item in (bc, dc):
            inspect_small(item["generator_source"])
            inspect_small(item["included_source"])
        b_summary, b_raw = bc["construction"], bc["matrix"]
        d_summary, d_raw = dc["construction"], dc["matrix"]
        command_input(bc["command"], "--row-basis", physical["row_basis"]["path"])
        command_input(bc["command"], "--column-basis", physical["column_basis"]["path"])
        command_input(bc["command"], "--coeff", physical["coefficient_binary"]["path"])
    else:
        require(manifest["case"] == case and manifest["canonical_character"] == fixed["character"]
                and manifest["same_coefficient_as_historical_character_329"] is True,
                "original finite-case physical character or coefficient differs")
        for key, mk in (("row_basis", "row_mask"), ("column_basis", "column_mask"),
                        ("coefficient_json", "coefficient_json"),
                        ("coefficient_binary", "coefficient_binary")):
            require(same(manifest["file"][mk], physical[key]), "finite-case physical input differs")
        inspect_small(manifest["file"]["constructor_source"])
        b_summary, b_raw = manifest["construction"], manifest["file"]["cross_block"]
        source["physical_b_construction"] = source["physical_preparation"]
        if case == "020":
            preparation = dc["preparation_manifest"]
            inspect_small(preparation)
            mixed = read(preparation["path"])
            source["d_preparation"] = small_record(preparation["path"])
            require(mixed["prime"] == PRIME and mixed["row_case"] == case
                    and mixed["row_old_character"] == fixed["character"]
                    and mixed["coefficient_resampled"] is False
                    and mixed["old_coefficient_preserved"] is True
                    and same(mixed["old_row_manifest"], source["physical_preparation"])
                    and same(mixed["old_row_rank_certificate"], source["rank_certificate"]),
                    "old020 D preparation binds another physical star")
            for key in ("coefficient_json", "coefficient_binary"):
                require(same(mixed[f"old_{key}"], physical[key]), "old020 D coefficient differs")
            for key, mk in (("row_basis", "original_W"), ("column_basis", "original_U")):
                require(same(mixed["row_basis"][mk], physical[key]), "old020 D physical basis differs")
            provenance = schur["coefficient_provenance"]
            for key, pk in (("row_basis", "row_basis_sha256"),
                            ("column_basis", "column_basis_sha256"),
                            ("coefficient_json", "coefficient_sha256")):
                require(provenance[pk] == physical[key]["sha256"], "old020 Schur physical input differs")
            inspect_small(dc["source"])
            inspect_small(dc["included_source"])
            require(same(dc["source"], mixed["D_generator_source"])
                    and same(dc["included_source"], mixed["included_generator_source"]),
                    "old020 retained D generator differs")
            d_summary, d_raw = dc["construction"], dc["matrix"]
        else:
            require(schur["physical_provenance"] == dc
                    and schur["physical_provenance_record_sha256"] == source["d_certificate"]["sha256"],
                    "old010 Schur physical D provenance differs")
            for key in ("coefficient_json", "coefficient_binary", "column_basis"):
                require(dc[f"{key}_sha256"] == physical[key]["sha256"],
                        "old010 physical D input differs")
            for filename, key in (("nonic-wall-D-stream.cpp", "D_constructor_sha256"),
                                  ("nonic-wall-star-stream.cpp", "included_B_constructor_sha256")):
                item = small_record(WORK / filename)
                require(item["sha256"] == dc[key], "old010 D constructor source differs")
                source[key] = item
            d_summary = dc["construction"]
            d_raw = {"path": dc["D_input_path"], "sha256": dc["D_input_sha256"],
                     "bytes": d_summary["matrix_bytes"]}
    if case != "010":
        command_input(dc["command"], "--basis", physical["column_basis"]["path"])
        command_input(dc["command"], "--coeff", physical["coefficient_binary"]["path"])
        command_input(dc["command"], "--output", d_raw["path"])
    require(b_summary["prime"] == PRIME and b_summary["rows"] == m and b_summary["columns"] == n
            and b_summary["coordinate"] == 0 and b_raw["sha256"] == rank["input_sha256"]
            and unit_path(b_raw["path"]) == unit_path(rank["input_path"])
            and b_raw["bytes"] == 10 * rank["input_record_count"],
            "original retained B differs from its physical construction")
    require(d_summary["prime"] == PRIME and d_summary["rows"] == n and d_summary["columns"] == n
            and d_summary["coordinate"] == 0 and d_summary["both_skew_entries_emitted"] is True
            and d_raw["sha256"] == schur["d_sha256"]
            and unit_path(d_raw["path"]) == unit_path(schur["d_input_path"])
            and d_raw["bytes"] == 10 * schur["d_input_record_count"],
            "retained alternating D differs from its original physical construction")
    return physical


def expected(case):
    fixed, f = CASE[case], paths(case)
    source_path = {
        "rank_certificate": WORK / f"{fixed['prefix']}-rank.json",
        "solve_certificate": WORK / f"{fixed['solve_prefix']}-solve.json",
        "schur_certificate": WORK / fixed["schur"],
        "d_certificate": WORK / fixed["d"],
        "kernel_certificate": WORK / fixed["kernel"],
    }
    source = {key: small_record(path) for key, path in source_path.items()}
    rank, solve, schur, dc, kernel = (read(path) for path in source_path.values())
    m, n, k = fixed["rows"], fixed["cols"], fixed["kernel_cols"]
    q, w, r = n - m, m + n, n - m - k
    require((rank["rows"], rank["cols"], rank["rank"]) == (m, n, m)
            and (solve["rows"], solve["cols"], solve["rank"], solve["kernel_dimension"]) == (m, n, m, q)
            and rank["prime"] == solve["prime"] == schur["prime"] == kernel["prime"] == PRIME
            and (kernel["pivot_size"], kernel["free_size"], kernel["kernel_dimension"]) == (m, q, k)
            and kernel["known_schur_rank"] == r and kernel["known_wall_rank"] == 2 * m + r == w - k,
            "retained singular-star candidate dimension or field differs")
    require(unit_path(solve["factor_certificate"]) == source_path["rank_certificate"]
            and solve["metadata"]["factor_certificate_sha256"] == source["rank_certificate"]["sha256"]
            and unit_path(schur["rank_certificate"]) == source_path["rank_certificate"]
            and schur["rank_certificate_sha256"] == source["rank_certificate"]["sha256"]
            and unit_path(schur["solve_certificate"]) == source_path["solve_certificate"]
            and schur["solve_certificate_sha256"] == source["solve_certificate"]["sha256"]
            and (schur["pivot_size"], schur["residual_dimension"]) == (m, q),
            "retained X/S certificates are not bound to the exact original B and actual solve")
    if "base_schur_certificate" in kernel:
        require(same(kernel["base_schur_certificate"], source["schur_certificate"]),
                "retained physical K binds another Schur certificate")
    for key in ("rank_certificate", "solve_certificate", "schur_certificate"):
        require(kernel["closed_certificate_sha256"][str(source_path[key])] == source[key]["sha256"],
                "retained physical K binds another original star certificate")
    inspect_small(kernel["preparation_manifest"])
    source["kernel_preparation"] = small_record(kernel["preparation_manifest"]["path"])
    b = descriptor({"path": rank["input_path"], "bytes": 10 * rank["input_record_count"],
                    "sha256": rank["input_sha256"]})
    b.update(rows=m, cols=n)
    bf = descriptor(rank["factorization"], m, n)
    x = descriptor(solve["kernel_coefficient"], m, q)
    s = descriptor(schur["matrix"], q, q)
    d = descriptor({"path": schur["d_input_path"], "bytes": 10 * schur["d_input_record_count"],
                    "sha256": schur["d_sha256"]})
    d.update(rows=n, cols=n)
    minor = kernel["schur_minor_factorization"]
    sf = descriptor(minor, r, r)
    km = descriptor(kernel["kernel"], w, k)
    require(kernel["kernel"]["row_order"]
            == "original W row-mask order followed by original U column-mask order"
            and same(kernel["kernel_file"], km) and kernel["kernel_file"]["bytes"] == km["bytes"]
            and minor["rank"] == r and minor["diagonal_mode"] == "FflasNonUnit"
            and solve["physical_input_sha256"] == schur["physical_B_input_sha256"] == b["sha256"]
            and solve["factor_sha256"] == bf["sha256"] and schur["x_sha256"] == x["sha256"],
            "retained B/X/S/minor/K descriptors disagree")
    for key, item in (("b_factor", bf), ("x", x), ("d", d), ("schur", s)):
        require(kernel["input_sha256"][key] == item["sha256"],
                "retained physical K belongs to another underlying star")
    require(minor["schur_row_index"] == schur["minor"]["row_index"]
            and minor["schur_column_index"] == schur["minor"]["column_index"]
            and schur["minor"]["size"] == r, "saved minor source selectors differ from original S metadata")
    orders = {
        "b_row_order": index(rank["factorization"]["row_order"], m),
        "b_column_order": index(rank["factorization"]["column_order"], n),
        "column_order": index(solve["kernel_column_order"], n),
        "s_row_order": index(minor["row_order"], r),
        "s_column_order": index(minor["column_order"], r),
        "selected_rows": selector(minor["schur_row_index"], r, q),
        "selected_columns": selector(minor["schur_column_index"], r, q),
        "identity_rows": selector(kernel["kernel_coordinate_rows"], k, w),
    }
    for key, mk in (("b_row_order", "b_row_order"), ("b_column_order", "b_column_order"),
                    ("selected_rows", "schur_pivot_rows"), ("selected_columns", "schur_pivot_columns")):
        require(hashlib.sha256(orders[key]).hexdigest() == kernel["input_sha256"][mk],
                "saved physical K producer order differs from retained metadata")
    physical = physical_binding(case, rank, solve, schur, dc, source)
    order = orders["column_order"]
    return {
        "name": f["name"], "case": case, "character": fixed["character"], "prime": PRIME,
        "rows": m, "cols": n, "free_size": q, "wall_rows": w, "kernel_cols": k,
        "minor_rank": r, "candidate_wall_rank": 2 * m + r, "symmetry": "alternating",
        "source_metadata": source, "physical_binding": physical,
        "B": b, "B_factor": bf, "X": x, "D": d, "S": s, "S_factor": sf, "K": km,
        "basis_sha256": {"W": physical["row_basis"]["sha256"], "U": physical["column_basis"]["sha256"]},
        "layout": {
            "source": "solve_certificate.kernel_column_order",
            "source_certificate_sha256": source["solve_certificate"]["sha256"],
            "column_order_sha256": hashlib.sha256(order).hexdigest(),
            "column_order_bytes": len(order),
            "pivot_order_sha256": hashlib.sha256(order[:4 * m]).hexdigest(),
            "pivot_order_bytes": 4 * m,
            "free_order_sha256": hashlib.sha256(order[4 * m:]).hexdigest(),
            "free_order_bytes": 4 * q,
            "rank_factor_order_used_for_layout": False,
            "minor_local_orders_distinct_from_source_selectors": True,
            "physical_order": "original W followed by original U; S axes follow actual solve free order",
        },
        "order": {key: {"path": str(f[key]), "bytes": len(raw),
                        "sha256": hashlib.sha256(raw).hexdigest(), "format": "uint32-le-ordered-index"}
                  for key, raw in orders.items()},
        "historical_rank_used_only_as_candidate": True,
        "all_gate_proofs_pending_at_prepare": True,
        "large_input_hashes_checked_by_prepare": False,
    }, orders


def source_record():
    result = inv.source_record()
    for name, digest in FROZEN.items():
        item = small_record(WORK / name)
        require(item["sha256"] == digest, f"frozen source changed: {name}")
        result[name] = item
    result["adapter"] = small_record(__file__)
    return result


def builds():
    source = source_record()
    _, binary = inv.builds()
    chain = ker.toolchain()
    binary["kernel"] = {**ker.build(chain), "material": ker.material(chain)}
    require(source_record() == source, "source changed during compilation")
    return source, binary


def resources(d):
    m, n, q, r = d["rows"], d["cols"], d["free_size"], d["minor_rank"]
    plans = {"b": h.resource_plan({"rows": m, "cols": n, "candidate_rank": m, "original_B": d["B"]}),
             **v.resource_plan(d), "kernel": ker.resource_plan(d)}
    arrays = {"source_S_mapping": 4 * q * q, "saved_minor_factor_mapping": 4 * r * r,
              "L_panel": 8 * min(PANEL, r) * r, "U_tile": 8 * r * min(TILE, r),
              "product_panel": 8 * min(PANEL, r) * min(TILE, r)}
    allowance = 64 * (2 * r) + (8 << 20)
    base = sum(arrays.values()) + allowance
    plans["minor"] = {
        "array_bytes": arrays, "index_allowance_bytes": allowance, "base_bytes": base,
        "workspace_reserve_bytes": 1 << 30, "planned_peak_bytes": base + (1 << 30),
        "checked_entries": r * r, "integer_dot_bound": r * 250 * 250, "integer_exact_limit": 1 << 53,
    }
    for stage, value in plans.items():
        require(max(value["array_bytes"].values()) < ARRAY_CAP
                and value["planned_peak_bytes"] < RSS_CAP, "stage memory reaches hard cap")
        value["maximum_failure_stream_bytes"] = 10 * value["checked_entries"]
        value["disk_reserve_bytes"] = DISK_RESERVE
        value["minimum_free_disk_before_launch_bytes"] = value["maximum_failure_stream_bytes"] + DISK_RESERVE
        value["time_limit_seconds"] = TIME_CAP
    return plans


def prepare(case):
    f = paths(case)
    fresh(*(value for key, value in f.items() if key != "name"))
    d, _ = expected(case)
    source, binary = builds()
    publish(f["manifest"], {
        "status": "retained_singular_star_prepared_all_gates_pending",
        "binding": d, "source": source, "binary": binary, "resource": resources(d),
        "gate_order": list(STAGES), "gate_status_at_prepare": {stage: "pending" for stage in STAGES},
        "prior_full_gate_pass_required": True, "no_placeholder_identity_certificate": True,
        "row_panel": PANEL, "column_tile": TILE, "environment": ENV,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "time_limit_seconds_per_stage": TIME_CAP, "output": {key: str(value) for key, value in f.items()},
        "numerical_run_started": False, "large_input_hashes_checked": False,
        "scope": "Original physical star and retained complete K only; no mixed pairing, aggregate or ledger release.",
    })
    print(json.dumps({"status": "prepared_all_gates_pending", "case": case,
                      "manifest": str(f["manifest"]), "resource": resources(d)}, indent=2))


def prepared(case):
    f = paths(case)
    manifest = read(f["manifest"])
    d, orders = expected(case)
    require(manifest["status"] == "retained_singular_star_prepared_all_gates_pending"
            and manifest["binding"] == d and manifest["resource"] == resources(d)
            and manifest["source"] == source_record(), "prepared source or metadata changed")
    for info in manifest["binary"].values():
        require(record(info["path"]) == {key: info[key] for key in ("path", "bytes", "sha256")}
                and record(info["receipt"]["path"]) == info["receipt"], "cached native executable changed")
        receipt = json.loads(Path(info["receipt"]["path"]).read_text())
        require(receipt["material"] == info["material"]
                and receipt["build_key_sha256"] == info["build_key_sha256"], "native build provenance changed")
    return manifest, d, orders


def validate_minor(result, d):
    r, q, f = d["minor_rank"], d["free_size"], paths(d["case"])
    require(result["prime"] == PRIME and result["rows"] == result["cols"] == result["claimed_rank"] == r
            and result["input_rows"] == result["input_cols"] == q
            and result["checked_entries"] == r * r and result["all_entries_checked"] is True
            and result["all_four_expected_sha256_verified"] is True
            and result["all_expected_input_sha256_verified"] is True
            and result["input_sha256_verified_before_and_after"] is True
            and result["factor_sha256_verified_before_and_after"] is True
            and result["input_sha256"] == d["S"]["sha256"]
            and result["factor_sha256"] == d["S_factor"]["sha256"]
            and unit_path(result["input_path"]) == unit_path(d["S"]["path"])
            and unit_path(result["factor_input"]) == unit_path(d["S_factor"]["path"])
            and result["selection_mode"] == "explicit_ordered_indices"
            and result["source_selectors_present"] is True and result["source_selectors_injective"] is True
            and result["source_selector_order_preserved"] is True
            and result["all_source_entries_range_checked"] is True
            and result["single_array_byte_cap"] == ARRAY_CAP and result["resident_byte_cap"] == RSS_CAP
            and result["peak_resident_bytes"] < RSS_CAP
            and result["planned_base_array_bytes"] == resources(d)["minor"]["base_bytes"]
            and result["planned_peak_with_workspace_reserve_bytes"] == resources(d)["minor"]["planned_peak_bytes"],
            "retained specified-minor checker differs from prepared complete comparison")
    for native, key in (("row_order", "s_row_order"), ("column_order", "s_column_order"),
                        ("selected_rows", "selected_rows"), ("selected_columns", "selected_columns")):
        require(result[f"{native}_sha256"] == d["order"][key]["sha256"]
                and unit_path(result[f"{native}_path"]) == f[key],
                "retained specified-minor checker used another ordered index")
    require(result["selected_rows_count"] == result["selected_columns_count"] == r
            and result["selected_rows_bound"] == result["selected_columns_bound"] == q,
            "specified minor selector dimensions differ")
    return (result["factorization_verified"] is True and result["rank_certified_by_full_identity"] is True
            and result["certified_rank"] == r and result["nonzero_u_diagonal_count"] == r
            and result["nonzero_residual_count"] == 0 and result["permutation_bijective"] is True
            and result["normalized_residue_valid"] is True)


def validate_kernel(result, d):
    w, k = d["wall_rows"], d["kernel_cols"]
    require(result["prime"] == PRIME and result["rows"] == d["rows"] and result["cols"] == d["cols"]
            and result["wall_rows"] == w and result["kernel_cols"] == k
            and result["checked_entries"] == w * k and result["all_entries_checked"] is True
            and result["identity_entries_checked"] == k * k
            and result["identity_rows_distinct"] is True
            and result["identity_rows_prescribed_order_preserved"] is True
            and result["all_input_hashes_verified"] is True
            and result["all_expected_sha256_verified_before_and_after"] is True
            and result["symmetry"] == "alternating" and result["transpose_block_sign"] == -1
            and result["kernel_encoding"]["finite_integral_verified"] is True
            and result["kernel_encoding"]["absolute_integer_lift_limit"] == 1 << 53
            and result["kernel_encoding"]["entries_checked"] == w * k
            and result["single_array_byte_cap"] == ARRAY_CAP and result["resident_byte_cap"] == RSS_CAP
            and result["peak_resident_bytes"] < RSS_CAP
            and result["planned_base_array_bytes"] == resources(d)["kernel"]["base_bytes"]
            and result["planned_peak_with_workspace_reserve_bytes"] == resources(d)["kernel"]["planned_peak_bytes"],
            "physical kernel checker differs from prepared complete comparison")
    for native_hash, native_path, item in (
        ("input_sha256", "input_path", d["B"]), ("d_sha256", "d_input_path", d["D"]),
        ("kernel_sha256", "kernel_input", d["K"]),
        ("identity_rows_sha256", "identity_rows_path", d["order"]["identity_rows"]),
    ):
        require(result[native_hash] == item["sha256"] and unit_path(result[native_path]) == unit_path(item["path"]),
                "physical kernel checker used another input or prescribed identity order")
    return (result["status"] == "exact_star_kernel_verified" and result["annihilation_verified"] is True
            and result["identity_submatrix_verified"] is True and result["kernel_columns_independent"] is True
            and result["nonzero_residual_count"] == 0 and result["identity_nonzero_residual_count"] == 0
            and result["d_closure_verified"] is True)


def validate(result, stage, d):
    if stage == "b":
        return inv.validate_factor(result, "b", d)
    if stage in ("x", "schur"):
        return v.validate_native(result, stage, d)
    return validate_minor(result, d) if stage == "minor" else validate_kernel(result, d)


def predecessor(case, stage, d):
    f, earlier = paths(case), {}
    for previous in STAGES[:STAGES.index(stage)]:
        report_path, native_path = f[f"{previous}_report"], f[f"{previous}_result"]
        report, native = read(report_path), read(native_path)
        require(report["status"] == f"retained_singular_star_{previous}_verified"
                and report["verified"] is True and report["case"] == case
                and report["preparation_manifest"] == small_record(f["manifest"])
                and report["native_result"] == small_record(native_path)
                and report["predecessor"] == earlier and validate(native, previous, d),
                f"{stage} requires full verified preceding gate {previous}")
        earlier[previous] = {"report": small_record(report_path), "native_result": small_record(native_path)}
    return earlier


def command_for(stage, manifest, d, f):
    m, n, q, r = d["rows"], d["cols"], d["free_size"], d["minor_rank"]
    if stage in ("b", "minor"):
        rows, cols, rank = (m, n, m) if stage == "b" else (r, r, r)
        original, packed = (d["B"], d["B_factor"]) if stage == "b" else (d["S"], d["S_factor"])
        row, column = ("b_row_order", "b_column_order") if stage == "b" else ("s_row_order", "s_column_order")
        command = [
            manifest["binary"]["b" if stage == "b" else "factor"]["path"],
            "--rows", rows, "--cols", cols, "--rank", rank, "--prime", PRIME,
            "--input", original["path"], "--input-sha256", original["sha256"],
            "--factor-input", packed["path"], "--factor-format", "float32-le-row-major",
            "--factor-sha256", packed["sha256"],
            "--row-order", f[row], "--row-order-sha256", d["order"][row]["sha256"],
            "--column-order", f[column], "--column-order-sha256", d["order"][column]["sha256"],
        ]
        if stage == "minor":
            command.extend(["--input-rows", q, "--input-cols", q,
                            "--selected-rows", f["selected_rows"],
                            "--selected-rows-sha256", d["order"]["selected_rows"]["sha256"],
                            "--selected-columns", f["selected_columns"],
                            "--selected-columns-sha256", d["order"]["selected_columns"]["sha256"]])
    elif stage in ("x", "schur"):
        command = [
            manifest["binary"]["provenance"]["path"], "--stage", stage, "--rows", m, "--cols", n,
            "--prime", PRIME, "--column-order", f["column_order"],
            "--column-order-sha256", d["layout"]["column_order_sha256"],
            "--x-input", d["X"]["path"], "--x-sha256", d["X"]["sha256"],
        ]
        if stage == "x":
            command.extend(["--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"]])
        else:
            command.extend(["--d-input", d["D"]["path"], "--d-sha256", d["D"]["sha256"],
                            "--schur-input", d["S"]["path"], "--schur-sha256", d["S"]["sha256"],
                            "--symmetry", "alternating"])
    else:
        command = [
            manifest["binary"]["kernel"]["path"], "--rows", m, "--cols", n,
            "--kernel-cols", d["kernel_cols"], "--prime", PRIME,
            "--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"],
            "--d-input", d["D"]["path"], "--d-sha256", d["D"]["sha256"],
            "--kernel-input", d["K"]["path"], "--kernel-sha256", d["K"]["sha256"],
            "--identity-rows", f["identity_rows"],
            "--identity-rows-sha256", d["order"]["identity_rows"]["sha256"], "--symmetry", "alternating",
        ]
    if stage != "kernel":
        command.extend(["--row-panel", PANEL, "--column-tile", TILE])
    command.extend(["--residual-output", f[f"{stage}_residual"], "--output", f[f"{stage}_result"]])
    return command


def run(case, stage):
    f = paths(case)
    manifest, d, orders = prepared(case)
    prior = predecessor(case, stage, d)
    fresh(*(f[f"{stage}_{key}"] for key in ("result", "report", "launch", "residual", "stdout", "stderr")))
    budget = manifest["resource"][stage]
    require(shutil.disk_usage(UNIT).free > budget["minimum_free_disk_before_launch_bytes"],
            "insufficient disk for complete failure stream plus 16 GiB reserve")
    written = {"b": ("b_row_order", "b_column_order"), "x": ("column_order",), "schur": (),
               "minor": ("s_row_order", "s_column_order", "selected_rows", "selected_columns"),
               "kernel": ("identity_rows",)}[stage]
    for key in written:
        fresh(f[key])
    if stage == "schur":
        inspect_small(d["order"]["column_order"])
    command = command_for(stage, manifest, d, f)
    publish(f[f"{stage}_launch"], {
        "status": "launch_requested", "case": case, "stage": stage, "pid": os.getpid(),
        "preparation_manifest": small_record(f["manifest"]), "predecessor": prior,
        "command": list(map(str, command)), "time_limit_seconds": TIME_CAP,
        "resident_byte_cap": RSS_CAP, "partial_output_preserved": True,
    })
    for key in written:
        publish_bytes(f[key], orders[key])
    execution = h.bounded_run(command, {"stdout": f[f"{stage}_stdout"], "stderr": f[f"{stage}_stderr"]})
    result = read(f[f"{stage}_result"])
    verified = validate(result, stage, d)
    residual = result["residual"]
    require(unit_path(residual["path"]) == f[f"{stage}_residual"]
            and residual["records"] == result["nonzero_residual_count"]
            and residual["byte_count"] == 10 * residual["records"]
            and residual["byte_count"] <= budget["maximum_failure_stream_bytes"]
            and f[f"{stage}_residual"].stat().st_size == residual["byte_count"],
            "complete failure-stream descriptor or byte count disagrees")
    require(expected(case)[0] == d and source_record() == manifest["source"],
            "source or retained metadata changed during numerical gate")
    complete = stage == "kernel" and verified
    publish(f[f"{stage}_report"], {
        "status": f"retained_singular_star_{stage}_{'verified' if verified else 'failed'}",
        "case": case, "literal_old_character": d["character"], "stage": stage, "prime": PRIME,
        "verified": verified, "preparation_manifest": small_record(f["manifest"]),
        "native_result": small_record(f[f"{stage}_result"]), "predecessor": prior,
        "launch": small_record(f[f"{stage}_launch"]), "execution": execution,
        "checked_entries": result["checked_entries"],
        "nonzero_residual_count": result["nonzero_residual_count"], "complete_residual_stream": residual,
        "residual_hash_source": "frozen native full streamed output",
        "layout": d["layout"], "source_metadata": d["source_metadata"],
        "source_kernel_metadata": d["source_metadata"]["kernel_certificate"],
        "physical_input_binding": {**{key: d[key] for key in ("K", "B", "D")},
                                   "basis_sha256": d["basis_sha256"]},
        "physical_kernel_complete": complete,
        "wall_dimension": d["wall_rows"],
        "physical_wall_rank": d["candidate_wall_rank"] if complete else None,
        "complete_kernel_dimension": d["kernel_cols"] if complete else None,
        "wall_rank_lower_bound": 2 * d["rows"] + d["minor_rank"] if stage in ("minor", "kernel") and verified else None,
        "rank_lower_bound_proof": "Full-row-rank B, actual X/S provenance, and invertible specified S minor give rank(A)>=2*M+r.",
        "rank_upper_bound_proof": "Physical A*K=0 and prescribed K coordinate identity give rank(A)<=wall-k.",
        "matching_rank_bounds": complete,
        "rank_recomputed": False, "factorization_performed": False, "kernel_rebuilt": False,
        "refactor_on_failure": False, "ledger_changed": False, "mixed_orbit_restored": False,
        "scope": manifest["scope"],
    })
    print(json.dumps({"status": "verified" if verified else "failed", "case": case, "stage": stage,
                      "report": str(f[f"{stage}_report"]), "checked_entries": result["checked_entries"],
                      "physical_kernel_complete": complete}, indent=2))
    if not verified:
        raise SystemExit(2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CASE), required=True)
    parser.add_argument("--stage", choices=("prepare", *STAGES), required=True)
    argument = parser.parse_args()
    if argument.stage == "prepare":
        prepare(argument.case)
    else:
        run(argument.case, argument.stage)
