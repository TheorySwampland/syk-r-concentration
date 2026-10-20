"""Restore saved singular square roots without refactoring any old matrix.

prepare reads bounded JSON/source and stat only for data, and builds frozen
checkers. Numerical stages are separate, exclusive-create, operator-only calls.
111/1345 export exactly M=B[R,C] as sparse triplets; the frozen LU checker then
uses the saved factor's LOCAL P/Q. 1346 checks the saved FULL B factor directly.
Each saved physical K is checked once using the frozen star checker and empty D.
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
from contextlib import contextmanager


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
CONTRACT = WORK / "nonic-retained-singular-square-source-contract.json"
LHELP = WORK / "nonic-retained-star-factor-check.py"
KHELP = WORK / "nonic-retained-star-kernel-check.py"
EXPORTER = WORK / "nonic-sparse-selected-minor-export.py"
HELPER_SHA = {
    LHELP: "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
    KHELP: "fa0a243d39424eccd5822e0244cc38d1cbdebe04702d6ce242e32681565c2d75",
}
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
EMPTY_SHA = hashlib.sha256(b"").hexdigest()
CHUNK_RECORDS = 65536


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def import_helper(path, name):
    require(sha(path) == HELPER_SHA[path], f"frozen helper changed: {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lu = import_helper(LHELP, "singular_square_lu")
kc = import_helper(KHELP, "singular_square_kernel")
record, publish, publish_bytes, fresh = lu.record, lu.publish, lu.publish_bytes, lu.fresh


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves research unit: {path}")
    return path


def read_json(path):
    path = unit_path(path)
    require(path.suffix == ".json" and path.stat().st_size < 64 << 20,
            f"expected bounded JSON metadata: {path}")
    return json.loads(path.read_text())


def descriptor(node):
    path = unit_path(node["path"])
    length = node.get("bytes", node.get("byte_count"))
    require(type(length) is int and length >= 0 and path.stat().st_size == length,
            f"retained file length changed: {path}")
    require(isinstance(node["sha256"], str) and len(node["sha256"]) == 64,
            "expected SHA256 is missing")
    return {"path": str(path), "bytes": length, "sha256": node["sha256"]}


def raw_index(values, count, bound, label, complete=False):
    require(len(values) == count
            and all(type(v) is int and 0 <= v < bound for v in values)
            and len(set(values)) == count, f"invalid ordered selector: {label}")
    if complete:
        require(count == bound and sorted(values) == list(range(bound)),
                f"not a complete local permutation: {label}")
    return struct.pack(f"<{count}I", *values)


def byte_descriptor(raw, meaning):
    return {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(), "meaning": meaning}


def paths(case, stage=None):
    stem = f"nonic-retained-singular-square-{case}"
    p = {
        "manifest": WORK / f"{stem}-manifest.json",
        "completion": WORK / f"{stem}-complete.json",
        "minor": TMP / f"{stem}-minor.bin",
        "selector_row": TMP / f"{stem}-selector-row.u32",
        "selector_column": TMP / f"{stem}-selector-column.u32",
        "row_order": TMP / f"{stem}-factor-row-order.u32",
        "column_order": TMP / f"{stem}-factor-column-order.u32",
        "identity_rows": TMP / f"{stem}-identity-row.u32",
        "empty_D": TMP / f"{stem}-empty-D.bin",
    }
    for s in ("export", "factor", "kernel"):
        for key, directory, suffix in (
            ("result", WORK, "-result.json"), ("report", WORK, "-report.json"),
            ("stdout", TMP, ".stdout"), ("stderr", TMP, ".stderr"),
            ("residual", TMP, "-residual.bin"),
        ):
            p[f"{s}_{key}"] = directory / f"{stem}-{s}{suffix}"
    if stage:
        return {**p, **{key: p[f"{stage}_{key}"]
                       for key in ("result", "report", "stdout", "stderr", "residual")}}
    return p


def expected(case):
    contract = read_json(CONTRACT)
    require(contract["prime"] == 251 and contract["status"] == "source_contract_only_not_certified",
            "wrong source contract")
    cfg = contract["case"][case]
    sources = cfg["source_metadata"]
    for node in list(sources.values()) + list(contract["producer_source"].values()):
        path = unit_path(node["path"])
        require(path.suffix in (".json", ".cpp") and path.stat().st_size < 64 << 20
                and record(path) == node, f"pinned metadata/source changed: {path}")
    old, family, kernel = (read_json(sources[key]["path"]) for key in ("rank", "family", "kernel"))
    n, r, k = cfg["size"], cfg["rank_lower_bound_target"], cfg["kernel_cols"]
    producer = "nonic-spectator-factor-kernel-engine.cpp" if case == "1346" else "nonic-spectator-kernel-engine.cpp"
    rank_link = "new_literal_rank_certificate" if case == "1346" else "old_rank_certificate"
    require((old["rows"], old["cols"], old["rank"], old["prime"]) == (n, n, r, 251)
            and old["input_format"] == "triplet-u32-u32-u16"
            and old["duplicate_triplet_rule"] == "addition_mod_prime",
            "original B descriptor changed")
    require((kernel["size"], kernel["rank"], kernel["kernel_dimension"], kernel["prime"])
            == (n, r, k, 251) and k == 2 * (n - r)
            and kernel["rank_certificate_sha256"] == sources["rank"]["sha256"]
            and kernel[rank_link] == sources["rank"]
            and kernel["source_sha256"][producer] == contract["producer_source"][producer]["sha256"]
            and kernel["wall_identity"] == "D=[[0,B],[-B^T,0]] in physical W then U order",
            "kernel is not bound to the intended old B")
    literal = family.get("literal_character", family.get("canonical_character"))
    require(literal == cfg["literal_old_character"] and family["coordinate"] == 28
            and family["prime"] == 251 and family["source_dimension"] == 2 * n
            and family["row_count"] == n and family["column_count"] == n
            and family["two_isotropic_spectator_halves"] is True
            and family["coefficient_seed"] == 202610213111485251,
            "wrong literal physical family")
    files = family["file"]
    physical = {key: descriptor(files[key]) for key in
                ("coefficient_json", "coefficient_binary", "row_mask", "column_mask", "source_mask")}
    require(physical["row_mask"]["bytes"] == physical["column_mask"]["bytes"] == 4 * n
            and physical["source_mask"]["bytes"] == 8 * n
            and old["metadata"]["row_basis_sha256"] == physical["row_mask"]["sha256"]
            and old["metadata"]["column_basis_sha256"] == physical["column_mask"]["sha256"]
            and old["metadata"]["coefficient_sha256"] == physical["coefficient_json"]["sha256"]
            and old["metadata"]["coefficient_seed"] == str(family["coefficient_seed"]),
            "physical basis or coefficient metadata mismatch")
    if case == "1346":
        construction_record = read_json(sources["construction"]["path"])
        construction = construction_record["construction"]
        b = descriptor(construction_record["matrix"])
        require(family["D_identically_zero"] is True
                and construction_record["preparation_manifest"] == sources["family"]
                and old["stage_input"]["B_construction"] == sources["construction"],
                "literal1346 construction link changed")
    else:
        construction = family["construction"]
        b = descriptor(files["cross_block"])
    require((construction["ambient_dimension"], construction["basis_degree"],
             construction["coefficient_degree"], construction["coordinate"], construction["prime"],
             construction["rows"], construction["columns"]) == (31, 11, 9, 28, 251, n, n)
            and construction["record_format"] == "little-endian packed <IIH>"
            and construction["nonzero_records"] == old["input_record_count"]
            and b["path"] == str(unit_path(old["input_path"]))
            and b["sha256"] == old["input_sha256"]
            and b["bytes"] == 10 * old["input_record_count"], "physical B source mismatch")
    raw, indices = {}, {}
    fminor = kernel["factorization"]
    for side, field, free_key, minor_key in (
        ("row", "pivot_rows", "free_row_index", "row_index"),
        ("column", "pivot_columns", "free_column_index", "column_index"),
    ):
        values = kernel[field]["index"]
        raw[f"selector_{side}"] = raw_index(values, r, n, field)
        require(hashlib.sha256(raw[f"selector_{side}"]).hexdigest() == kernel[field]["sha256"]
                and values == old["minor"][minor_key], "producer selector differs from ordered old minor")
        free = sorted(set(range(n)).difference(values))
        require(kernel[free_key] == free, "free coordinate order is not the ascending complement")
        local = fminor[f"{side}_order"]
        raw_index(local, r, r, f"minor local {side}", complete=True)
        require(fminor[f"physical_{side}_order"] == [values[i] for i in local],
                "factor physical order is not selector composed with local permutation")
        indices[f"selector_{side}"] = values
        indices[f"free_{side}"] = free
    coordinates = indices["free_row"] + [n + j for j in indices["free_column"]]
    require(kernel["coordinate_rows"] == coordinates,
            "K coordinate identity is not original W-free then U-free order")
    raw["identity_rows"] = raw_index(coordinates, k, 2 * n, "physical identity")
    saved_k = kernel["kernel"]
    require((saved_k["rows"], saved_k["cols"], saved_k["format"]) == (2 * n, k, "float32-le-row-major")
            and saved_k["row_order"] == "original W row order followed by original U column order"
            and saved_k["column_order"] == "left kernel in ascending free W order, then right kernel in ascending free U order"
            and saved_k["coordinate_identity"] == "K[coordinate_rows,:]=I",
            "wrong physical kernel convention")
    kd = descriptor(saved_k)
    require(kd == descriptor(kernel["kernel_file"]) and kd["bytes"] == 4 * 2 * n * k,
            "kernel descriptors disagree")
    full = case == "1346"
    factor = old["factorization"] if full else fminor
    size = n if full else r
    fd = descriptor(factor)
    require(factor["format"] == "float32-le-row-major"
            and factor["diagonal_convention"] == "unit L; stored U diagonal"
            and (factor["rows"], factor["cols"], fd["bytes"]) == (size, size, 4 * size * size),
            "wrong retained factor shape")
    for side in ("row", "column"):
        order = factor[f"{side}_order"]
        raw[f"{side}_order"] = raw_index(order, size, size, f"factor {side}", complete=True)
        if full:
            require(order[:r] == indices[f"selector_{side}"]
                    and kernel["full_input_factor"][f"{side}_order_sha256"]
                    == hashlib.sha256(raw[f"{side}_order"]).hexdigest(),
                    "full B factor order and K producer order disagree")
    if full:
        require(descriptor(kernel["full_input_factor"]) == fd
                and str(unit_path(kernel["input_path"])) == fd["path"]
                and kernel["input_sha256"] == fd["sha256"], "K1346 full-factor binding changed")
    else:
        require(fminor["meaning"] == "PLUQ of the ordered certified minor M=B[R,C]"
                and kernel["input_sha256"] == b["sha256"]
                and str(unit_path(kernel["input_path"])) == b["path"]
                and kernel["input_record_count"] == old["input_record_count"],
                "K minor producer is not bound to original B")
    p = paths(case)
    d = {
        "case": case, "literal_old_character": cfg["literal_old_character"], "prime": 251,
        "physical_size": n, "wall_rows": 2 * n, "kernel_cols": k,
        "rows": size, "cols": size, "candidate_rank": r, "factor_scope": cfg["factor_scope"],
        "source_contract": record(CONTRACT), "source_metadata": sources,
        "physical_family": physical, "physical_metadata": old["metadata"],
        "physical_wall": "[[0,B],[-B^T,0]] in original W order followed by original U order",
        "original_B": b, "retained_factor": fd, "K": kd,
        "D": {"path": str(p["empty_D"]), "bytes": 0, "sha256": EMPTY_SHA},
        "index": {key: byte_descriptor(value, {
            "selector_row": "minor row i maps to original B row R[i]",
            "selector_column": "minor column j maps to original B column C[j]",
            "row_order": "factor row maps to local minor row; original B row for full_B scope",
            "column_order": "factor column maps to local minor column; original B column for full_B scope",
            "identity_rows": "physical K row j in this list must equal coordinate e_j",
        }[key]) for key, value in raw.items()},
        "rank_logic": {"B_rank_lower_bound": r, "wall_rank_lower_bound": 2 * r,
                       "independent_kernel_columns": k, "completeness_identity": f"{2*n}-{2*r}={k}"},
        "basis_order": family["basis_order"], "large_input_hashes_checked": False,
    }
    return d, raw, indices


def material():
    return {"adapter": record(__file__), "contract": record(CONTRACT),
            "helper": {"LU": record(LHELP), "K": record(KHELP), "sparse_export": record(EXPORTER)},
            "python": {"executable": record(sys.executable), "version": sys.version}}


def chain(which):
    module = lu if which == "factor" else kc
    return {**module.toolchain(), "invoking_adapter_material": material()}


def resource_plan(d):
    # Minor record count is unknown before export. Original count is an exact upper bound.
    factor = lu.resource_plan(d)
    kernel = kc.resource_plan({**d, "rows": d["physical_size"], "cols": d["physical_size"],
                               "B": d["original_B"]})
    return {
        "factor_upper_bound": factor, "kernel": kernel,
        "export": {"sparse_input_chunk_bytes": 10 * CHUNK_RECORDS,
                   "sparse_output_chunk_bytes": 10 * CHUNK_RECORDS,
                   "selector_inverse_upper_bound_bytes": 128 * d["physical_size"],
                   "python_and_metadata_allowance_bytes": 256 << 20,
                   "planned_peak_bytes": (256 << 20) + 128 * d["physical_size"] + 30 * CHUNK_RECORDS,
                   "dense_matrix_allocated": False, "all_original_records_validated": True},
        "time_limit_seconds_per_stage": TIME_CAP, "single_array_byte_cap": ARRAY_CAP,
        "measured_resident_byte_cap": RSS_CAP, "one_heavy_process_at_a_time": True,
    }


def disk_plan(d):
    worst = 10 * (d["rows"] * d["cols"] + d["wall_rows"] * d["kernel_cols"])
    new_minor = 0 if d["factor_scope"] == "full_B" else d["original_B"]["bytes"]
    return {"maximum_sparse_minor_bytes": new_minor, "worst_failure_residual_bytes": worst,
            "new_dense_factor_bytes": 0, "free_space_reserve_bytes": 16 << 30,
            "minimum_free_before_run_bytes": worst + new_minor + (64 << 20) + (16 << 30)}


def prepare(case):
    p = paths(case)
    fresh(*p.values())
    d, _, _ = expected(case)
    disk = disk_plan(d)
    free = shutil.disk_usage(UNIT).free
    require(free >= disk["minimum_free_before_run_bytes"], "disk reserve unavailable")
    chains = {kind: chain(kind) for kind in ("factor", "kernel")}
    binaries = {"factor": lu.build(chains["factor"]), "kernel": kc.build(chains["kernel"])}
    manifest = {
        "status": "singular_square_prepared_not_certified", **d, "adapter_material": material(),
        "toolchain": chains, "binary": binaries, "resource": resource_plan(d), "disk": disk,
        "free_bytes_at_prepare": free,
        "environment": lu.ENV, "output": {key: str(value) for key, value in p.items()},
        "numerical_run_started": False, "data_or_index_file_written": False,
        "scope": "Saved B factor or selected minor identity and saved physical K; no H2 or orbit release.",
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "case": case, "manifest": str(p["manifest"]),
                      "resource": manifest["resource"], "disk": manifest["disk"]}, indent=2))


def prepared(case, which=None):
    d, raw, indices = expected(case)
    m = read_json(paths(case)["manifest"])
    require(m["status"] == "singular_square_prepared_not_certified"
            and all(m[key] == value for key, value in d.items())
            and m["adapter_material"] == material() and m["resource"] == resource_plan(d)
            and m["disk"] == disk_plan(d), "preparation no longer matches sources or inputs")
    if which:
        require(m["toolchain"][which] == chain(which), "prepared toolchain changed")
        binary = m["binary"][which]
        require({key: binary[key] for key in ("path", "bytes", "sha256")} == record(binary["path"])
                and binary["receipt"] == record(binary["receipt"]["path"]), "prepared binary changed")
        receipt = lu.read(binary["receipt"]["path"])
        module, helper = (lu, LHELP) if which == "factor" else (kc, KHELP)
        build_material = {"source": record(module.SOURCE), "adapter": record(helper),
                          "toolchain": m["toolchain"][which]}
        if which == "kernel":
            build_material["helper"] = record(LHELP)
        require(receipt["material"] == build_material
                and receipt["build_key_sha256"] == binary["build_key_sha256"], "build receipt changed")
    return d, raw, indices, m


@contextmanager
def lock(case, stage):
    locks = [TMP / "nonic-retained-star-factor-check.lock",
             TMP / "nonic-retained-star-kernel-check.lock"]
    held = []
    try:
        for path in locks:
            with path.open("x") as stream:
                stream.write(json.dumps({"pid": os.getpid(), "case": case, "stage": stage}) + "\n")
            held.append(path)
        yield
    finally:
        for path in reversed(held):
            path.unlink()


def export_internal(case):
    """Exact stream restriction. Output remains partial until the original hash passes."""
    d, _, _, manifest = prepared(case)
    require(d["factor_scope"] == "ordered_selected_minor", "full_B does not need a minor export")
    p = paths(case, "export")
    fresh(p["minor"], p["result"])
    for key in ("selector_row", "selector_column"):
        require(record(p[key]) == {"path": str(p[key]), **{
            k: d["index"][key][k] for k in ("bytes", "sha256")}}, "fresh selector bytes changed")
    spec = importlib.util.spec_from_file_location("singular_square_sparse_export", EXPORTER)
    worker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(worker)
    result = worker.export_selected_minor({
        "prime": 251, "original_rows": d["physical_size"], "original_columns": d["physical_size"],
        "original_B": d["original_B"],
        "row_selector": record(p["selector_row"]), "column_selector": record(p["selector_column"]),
        "minor_output": str(p["minor"]), "source_binding": record(p["manifest"]),
    })
    publish(p["result"], {**result, "case": case,
        "preparation_manifest": record(p["manifest"]), "adapter_material": manifest["adapter_material"],
        "exporter_source": record(EXPORTER),
    })


def export(case):
    d, raw, _, _ = prepared(case)
    require(d["factor_scope"] == "ordered_selected_minor", "1346 uses the full original B")
    p = paths(case, "export")
    fresh(p["report"], p["result"], p["minor"], p["selector_row"], p["selector_column"])
    require(shutil.disk_usage(UNIT).free >= disk_plan(d)["minimum_free_before_run_bytes"], "disk reserve unavailable")
    with lock(case, "export"):
        for key in ("selector_row", "selector_column"):
            publish_bytes(p[key], raw[key])
        command = [sys.executable, __file__, "--case", case, "--stage", "export-internal"]
        execution = lu.bounded_run(command, p)
        result = read_json(p["result"])
        require(result["status"] == "ordered_sparse_minor_export_verified"
                and result["original_B"] == d["original_B"]
                and result["preparation_manifest"] == record(p["manifest"])
                and result["peak_resident_bytes"] < RSS_CAP, "export result mismatch")
        publish(p["report"], {"status": "ordered_sparse_minor_export_verified", "case": case,
                              "result": record(p["result"]), "execution": execution,
                              "command": list(map(str, command)), "preparation_manifest": record(p["manifest"])})


def factor(case):
    d, raw, _, manifest = prepared(case, "factor")
    p = paths(case, "factor")
    fresh(p["report"], p["result"], p["residual"], p["row_order"], p["column_order"])
    target = d["original_B"]
    export_receipt = None
    if d["factor_scope"] == "ordered_selected_minor":
        ep = paths(case, "export")
        report, result = read_json(ep["report"]), read_json(ep["result"])
        require(report["status"] == result["status"] == "ordered_sparse_minor_export_verified"
                and report["result"] == record(ep["result"])
                and result["preparation_manifest"] == record(p["manifest"])
                and result["adapter_material"] == manifest["adapter_material"]
                and result["original_B"] == d["original_B"]
                and result["rows"] == result["cols"] == d["candidate_rank"]
                and result["all_original_coordinates_and_residues_checked"] is True
                and result["original_sha256_verified"] is True
                and result["selector_bijection_verified"] is True, "minor export provenance mismatch")
        target = descriptor(result["minor"])
        require(target["path"] == str(p["minor"]) and target["bytes"] <= d["original_B"]["bytes"],
                "wrong selected minor target")
        export_receipt = record(ep["report"])
    actual_resource = lu.resource_plan({**d, "original_B": target})
    require(actual_resource["planned_peak_bytes"] <= manifest["resource"]["factor_upper_bound"]["planned_peak_bytes"],
            "factor resources exceed preparation bound")
    require(shutil.disk_usage(UNIT).free >= disk_plan(d)["minimum_free_before_run_bytes"], "disk reserve unavailable")
    with lock(case, "factor"):
        for key in ("row_order", "column_order"):
            publish_bytes(p[key], raw[key])
        command = [
            manifest["binary"]["factor"]["path"], "--rows", d["rows"], "--cols", d["cols"],
            "--rank", d["candidate_rank"], "--prime", 251,
            "--input", target["path"], "--input-sha256", target["sha256"],
            "--factor-input", d["retained_factor"]["path"], "--factor-sha256", d["retained_factor"]["sha256"],
            "--factor-format", "float32-le-row-major",
            "--row-order", p["row_order"], "--row-order-sha256", d["index"]["row_order"]["sha256"],
            "--column-order", p["column_order"], "--column-order-sha256", d["index"]["column_order"]["sha256"],
            "--row-panel", lu.PANEL, "--column-tile", lu.TILE,
            "--residual-output", p["residual"], "--output", p["result"],
        ]
        execution = lu.bounded_run(command, p)
        result = read_json(p["result"])
        require((result["rows"], result["cols"], result["prime"], result["claimed_rank"])
                == (d["rows"], d["cols"], 251, d["candidate_rank"])
                and result["all_entries_checked"] is True
                and result["checked_entries"] == d["rows"] * d["cols"]
                and result["all_four_expected_sha256_verified"] is True
                and result["input_sha256"] == target["sha256"]
                and str(unit_path(result["input_path"])) == target["path"]
                and result["factor_sha256"] == d["retained_factor"]["sha256"]
                and str(unit_path(result["factor_input"])) == d["retained_factor"]["path"]
                and result["row_order_sha256"] == d["index"]["row_order"]["sha256"]
                and result["column_order_sha256"] == d["index"]["column_order"]["sha256"]
                and result["planned_base_array_bytes"] == actual_resource["base_bytes"]
                and result["single_array_byte_cap"] == ARRAY_CAP
                and result["resident_byte_cap"] == RSS_CAP
                and result["peak_resident_bytes"] < RSS_CAP, "full factor comparison provenance mismatch")
        verified = (result["factorization_verified"] is True
                    and result["rank_certified_by_full_identity"] is True
                    and result["certified_rank"] == d["candidate_rank"]
                    and result["nonzero_residual_count"] == 0)
        publish(p["report"], {
            "status": "singular_square_rank_lower_bound_verified" if verified else "singular_square_factor_failed",
            "case": case, "literal_old_character": d["literal_old_character"],
            "B_rank_lower_bound": d["candidate_rank"] if verified else None,
            "wall_rank_lower_bound": 2 * d["candidate_rank"] if verified else None,
            "factor_scope": d["factor_scope"], "input": target, "retained_factor": d["retained_factor"],
            "sparse_export_report": export_receipt, "preparation_manifest": record(p["manifest"]),
            "native_result": record(p["result"]), "command": list(map(str, command)),
            "execution": execution, "resource": actual_resource, "new_pluq_executed": False,
            "ledger_changed": False, "complete_kernel_certified": False,
        })
        print(json.dumps({"case": case, "stage": "factor", "verified": verified, "report": str(p["report"])}))


def kernel(case):
    d, raw, _, manifest = prepared(case, "kernel")
    p = paths(case, "kernel")
    fresh(p["report"], p["result"], p["residual"], p["empty_D"], p["identity_rows"])
    require(shutil.disk_usage(UNIT).free >= disk_plan(d)["minimum_free_before_run_bytes"], "disk reserve unavailable")
    with lock(case, "kernel"):
        publish_bytes(p["empty_D"], b"")
        publish_bytes(p["identity_rows"], raw["identity_rows"])
        command = [
            manifest["binary"]["kernel"]["path"], "--rows", d["physical_size"], "--cols", d["physical_size"],
            "--kernel-cols", d["kernel_cols"], "--prime", 251,
            "--input", d["original_B"]["path"], "--input-sha256", d["original_B"]["sha256"],
            "--d-input", p["empty_D"], "--d-sha256", EMPTY_SHA,
            "--kernel-input", d["K"]["path"], "--kernel-sha256", d["K"]["sha256"],
            "--identity-rows", p["identity_rows"], "--identity-rows-sha256", d["index"]["identity_rows"]["sha256"],
            "--symmetry", "alternating", "--residual-output", p["residual"], "--output", p["result"],
        ]
        execution = lu.bounded_run(command, p)
        result = read_json(p["result"])
        require((result["rows"], result["cols"], result["kernel_cols"], result["prime"])
                == (d["physical_size"], d["physical_size"], d["kernel_cols"], 251)
                and result["checked_entries"] == d["wall_rows"] * d["kernel_cols"]
                and result["all_entries_checked"] is True and result["all_input_hashes_verified"] is True
                and result["input_sha256"] == d["original_B"]["sha256"]
                and result["kernel_sha256"] == d["K"]["sha256"] and result["d_sha256"] == EMPTY_SHA
                and result["identity_rows_sha256"] == d["index"]["identity_rows"]["sha256"]
                and str(unit_path(result["input_path"])) == d["original_B"]["path"]
                and str(unit_path(result["kernel_input"])) == d["K"]["path"]
                and unit_path(result["d_input_path"]) == p["empty_D"]
                and unit_path(result["identity_rows_path"]) == p["identity_rows"]
                and result["symmetry"] == "alternating" and result["peak_resident_bytes"] < RSS_CAP
                and result["single_array_byte_cap"] == ARRAY_CAP and result["resident_byte_cap"] == RSS_CAP
                and result["planned_base_array_bytes"] == manifest["resource"]["kernel"]["base_bytes"]
                and result["planned_peak_with_workspace_reserve_bytes"]
                == manifest["resource"]["kernel"]["planned_peak_bytes"], "physical K result provenance mismatch")
        verified = (result["annihilation_verified"] is True
                    and result["identity_submatrix_verified"] is True
                    and result["kernel_columns_independent"] is True
                    and result["nonzero_residual_count"] == 0 and result["d_closure_verified"] is True)
        publish(p["report"], {
            "status": "singular_square_physical_kernel_verified" if verified else "singular_square_physical_kernel_failed",
            "case": case, "literal_old_character": d["literal_old_character"], "K": d["K"],
            "physical_B": d["original_B"], "physical_family": d["physical_family"],
            "independent_kernel_columns": d["kernel_cols"] if verified else None,
            "preparation_manifest": record(p["manifest"]), "native_result": record(p["result"]),
            "execution": execution, "command": list(map(str, command)),
            "complete_kernel_certified": False, "rank_recomputed": False, "ledger_changed": False,
        })
        print(json.dumps({"case": case, "stage": "kernel", "verified": verified, "report": str(p["report"])}))


def complete(case):
    d, _, _, _ = prepared(case)
    p = paths(case)
    fresh(p["completion"])
    rp, kp = paths(case, "factor"), paths(case, "kernel")
    rr, kr = read_json(rp["report"]), read_json(kp["report"])
    require(rr["status"] == "singular_square_rank_lower_bound_verified"
            and kr["status"] == "singular_square_physical_kernel_verified"
            and rr["case"] == kr["case"] == case
            and rr["preparation_manifest"] == kr["preparation_manifest"] == record(p["manifest"])
            and rr["native_result"] == record(rp["result"]) and kr["native_result"] == record(kp["result"])
            and rr["B_rank_lower_bound"] == d["candidate_rank"]
            and rr["wall_rank_lower_bound"] == 2 * d["candidate_rank"]
            and kr["independent_kernel_columns"] == d["kernel_cols"]
            and kr["K"] == d["K"] and kr["physical_B"] == d["original_B"]
            and d["wall_rows"] - 2 * d["candidate_rank"] == d["kernel_cols"],
            "complete-kernel premises are not established for the same physical matrix")
    publish(p["completion"], {
        "status": "singular_square_complete_kernel_verified", "case": case,
        "literal_old_character": d["literal_old_character"], "prime": 251,
        "preparation_manifest": record(p["manifest"]),
        "rank_report": record(rp["report"]), "kernel_report": record(kp["report"]),
        "B_rank": d["candidate_rank"], "physical_wall_rank": 2 * d["candidate_rank"],
        "physical_wall_nullity": d["kernel_cols"], "K": d["K"],
        "physical_B": d["original_B"], "physical_family": d["physical_family"],
        "proof": "rank(A)=2 rank(B)>=2r; AK=0 and prescribed K rows=I give k independent kernel columns; 2n-2r=k.",
        "raw_K_rechecked_by_completion": False, "new_pluq_executed": False, "ledger_changed": False,
        "scope": "This literal singular square root only; no coupling or orbit release.",
    })
    print(json.dumps({"case": case, "status": "singular_square_complete_kernel_verified",
                      "completion": str(p["completion"])}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("111", "1345", "1346"), required=True)
    parser.add_argument("--stage", choices=("prepare", "export", "export-internal", "factor", "kernel", "complete"),
                        required=True)
    argument = parser.parse_args()
    {"prepare": prepare, "export": export, "export-internal": export_internal,
     "factor": factor, "kernel": kernel, "complete": complete}[argument.stage](argument.case)
