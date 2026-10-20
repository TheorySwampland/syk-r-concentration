"""Restore retained invertible star roots through four separate exact gates.

    uv run --no-project python work/nonic-retained-invertible-star-check.py --case 91 --stage prepare
    uv run --no-project python work/nonic-retained-invertible-star-check.py --case 91 --stage b
    uv run --no-project python work/nonic-retained-invertible-star-check.py --case 91 --stage x
    uv run --no-project python work/nonic-retained-invertible-star-check.py --case 91 --stage schur
    uv run --no-project python work/nonic-retained-invertible-star-check.py --case 91 --stage factor

Case 220 uses the same stages. Prepare only reads bounded metadata, basis and
source files, stats large inputs, and compiles frozen checkers. Every gate is
pending at preparation. Numerical gates require the complete preceding gate
certificate, have separate 300-second/8-GiB limits, and preserve all outputs.
No factor, X, S, coefficient, kernel or rank is regenerated.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import shutil
import struct
import subprocess
import sys
import tempfile


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
PANEL, TILE, SMALL_CAP = 256, 1024, 16 << 20
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
STAGES = ("b", "x", "schur", "factor")
FROZEN = {
    "nonic-retained-star-factor-check.py": "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
    "nonic-star-provenance.py": "3eca2c5b87ad11ea110654257bac69f03d913cabe18958bbefc7e6ac9fec8ac2",
    "nonic-pluq-safe-full-residual-engine.cpp": "827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321",
    "nonic-star-provenance-engine.cpp": "d813edd849084be43ddd36d30296355a6a6eff6f44bed6a3d15109c91da79105",
    "nonic-pluq-safe-dense-residual-engine.cpp": "b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e",
}
SOURCE = {
    "b": WORK / "nonic-pluq-safe-full-residual-engine.cpp",
    "provenance": WORK / "nonic-star-provenance-engine.cpp",
    "factor": WORK / "nonic-pluq-safe-dense-residual-engine.cpp",
}
CASE = {
    "91": {"prefix": "nonic-mixed-chi91", "rows": 16078, "cols": 27508, "character": 91,
           "coordinate": 21, "schur": "nonic-mixed-chi91-schur.json",
           "coupling": "nonic-mixed-second-order-111-coupling.json"},
    "220": {"prefix": "nonic-finite-star", "rows": 15808, "cols": 28756, "character": 329,
            "coordinate": 0, "schur": "nonic-finite-star-schur-rank.json",
            "coupling": "nonic-mixed-second-order-1346-coupling.json"},
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves research unit: {path}")
    return path


def small_record(path):
    path = unit_path(path)
    require(path.is_file() and path.stat().st_size < SMALL_CAP,
            f"bounded metadata/source inspection exceeded: {path}")
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": sha(path)}


def read(path):
    path = unit_path(path)
    small_record(path)
    return json.loads(path.read_text())


def inspect_small(value):
    actual = small_record(value["path"])
    require(actual["sha256"] == value["sha256"]
            and actual["bytes"] == value.get("bytes", value.get("byte_count", actual["bytes"])),
            f"metadata/source/basis changed: {actual['path']}")
    return unit_path(value["path"])


def descriptor(value, rows=None, cols=None):
    path = unit_path(value["path"])
    size = value.get("bytes", value.get("byte_count"))
    require(type(size) is int and size >= 0 and path.is_file() and path.stat().st_size == size,
            f"retained input missing or size changed: {path}")
    require(isinstance(value["sha256"], str) and len(value["sha256"]) == 64,
            "invalid retained-input SHA256")
    result = {"path": str(path), "bytes": size, "sha256": value["sha256"],
              "hash_checked_by_prepare": False}
    if rows is not None:
        require(value["format"] == "float32-le-row-major" and size == 4 * rows * cols
                and value.get("rows", rows) == rows and value.get("cols", cols) == cols
                and size < ARRAY_CAP, "unsupported retained dense shape or encoding")
        result.update(rows=rows, cols=cols, format="float32-le-row-major")
    return result


def same(left, right):
    return unit_path(left["path"]) == unit_path(right["path"]) and left["sha256"] == right["sha256"]


def index(values, dimension):
    require(len(values) == dimension and all(type(v) is int for v in values)
            and sorted(values) == list(range(dimension)), "invalid full mathematical gather order")
    return struct.pack(f"<{dimension}I", *values)


def load(name, filename):
    path = WORK / filename
    require(small_record(path)["sha256"] == FROZEN[filename], f"frozen helper changed: {filename}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h = load("invertible_star_build", "nonic-retained-star-factor-check.py")
v = load("invertible_star_provenance", "nonic-star-provenance.py")
fresh, publish, publish_bytes, record = h.fresh, h.publish, h.publish_bytes, h.record


def paths(case):
    name = f"nonic-retained-invertible-star-{case}"
    result = {
        "name": name, "manifest": WORK / f"{name}-manifest.json",
        "column_order": TMP / f"{name}-column-order.u32",
        "b_row_order": TMP / f"{name}-b-row-order.u32",
        "b_column_order": TMP / f"{name}-b-column-order.u32",
        "s_row_order": TMP / f"{name}-s-row-order.u32",
        "s_column_order": TMP / f"{name}-s-column-order.u32",
    }
    for stage in STAGES:
        result.update({
            f"{stage}_result": WORK / f"{name}-{stage}.json",
            f"{stage}_report": WORK / f"{name}-{stage}-report.json",
            f"{stage}_launch": WORK / f"{name}-{stage}-launch.json",
            f"{stage}_residual": TMP / f"{name}-{stage}-residual.bin",
            f"{stage}_stdout": TMP / f"{name}-{stage}.stdout",
            f"{stage}_stderr": TMP / f"{name}-{stage}.stderr",
        })
    return result


def physical_binding(case, rank, solve, schur, dc, source):
    fixed = CASE[case]
    m, n = rank["rows"], rank["cols"]
    prefix = fixed["prefix"]
    physical = {
        "row_basis": small_record(WORK / f"{prefix}-row-mask.bin"),
        "column_basis": small_record(WORK / f"{prefix}-column-mask.bin"),
        "coefficient_json": small_record(WORK / "nonic-finite-star-coefficient.json"),
        "coefficient_binary": small_record(WORK / "nonic-finite-star-coefficient.bin"),
    }
    require(physical["row_basis"]["bytes"] == 4 * m
            and physical["column_basis"]["bytes"] == 4 * n
            and physical["row_basis"]["sha256"] == rank["metadata"]["row_basis_sha256"]
            and physical["column_basis"]["sha256"] == rank["metadata"]["column_basis_sha256"]
            and physical["coefficient_json"]["sha256"] == rank["metadata"]["coefficient_sha256"],
            "physical original B basis or unchanged coefficient differs from metadata")
    if case == "91":
        preparation = dc["preparation_manifest"]
        inspect_small(preparation)
        require(rank["preparation_manifest"] == solve["preparation_manifest"]
                == schur["preparation_manifest"] == preparation,
                "literal chi91 B/X/S/D do not share one physical preparation")
        manifest = read(preparation["path"])
        require(manifest["literal_character"] == fixed["character"]
                and manifest["coordinate"] == fixed["coordinate"]
                and manifest["row_count"] == m and manifest["column_count"] == n
                and manifest["coefficient_resampled"] is False,
                "literal chi91 physical preparation differs")
        for key in ("row_basis", "column_basis"):
            require(same(manifest[key], physical[key]), "literal preparation basis changed")
        for key in ("coefficient_json", "coefficient_binary"):
            require(same(manifest[f"old_{key}"], physical[key]), "literal coefficient changed")
        for key in ("row_basis", "column_basis", "coefficient_json", "coefficient_binary"):
            require(same(schur["physical_provenance"][key], physical[key]),
                    "literal Schur physical provenance changed")
        require(same(schur["physical_provenance"]["D_construction"], source["d_certificate"]),
                "literal Schur uses another D construction")
        construction, raw = dc["construction"], dc["matrix"]
        for key in ("generator_source", "included_source"):
            inspect_small(dc[key])
        source["physical_preparation"] = small_record(preparation["path"])
        b_construction_path = WORK / f"{prefix}-B-construction.json"
        bc = read(b_construction_path)
        require(bc["preparation_manifest"] == preparation,
                "literal physical B construction uses another preparation")
        b_raw, b_summary = bc["matrix"], bc["construction"]
        inspect_small(bc["generator_source"])
    else:
        manifest_path = WORK / "nonic-finite-star-manifest.json"
        manifest = read(manifest_path)
        require(manifest["source_character"] == fixed["character"]
                and manifest["star_coordinate"] == fixed["coordinate"]
                and manifest["prime"] == PRIME
                and manifest["row_count"] == m and manifest["column_count"] == n,
                "old220 original physical character or star coordinate differs")
        for key, old_key in (("row_basis", "row_mask"), ("column_basis", "column_mask"),
                             ("coefficient_json", "coefficient_json"),
                             ("coefficient_binary", "coefficient_binary")):
            legacy = dict(manifest["file"][old_key])
            legacy["path"] = str((WORK / legacy["path"]).resolve())
            require(same(legacy, physical[key]), "old220 original preparation input differs")
            inspect_small(legacy)
        source["physical_preparation"] = small_record(manifest_path)
        b_construction_path = WORK / "nonic-finite-star-construction.json"
        bc = read(b_construction_path)
        b_raw = dict(bc["triplet_file"])
        require(b_raw["path_base"] == "directory containing this construction record",
                "unexpected original B construction path base")
        b_raw["path"] = str((WORK / b_raw["path"]).resolve())
        b_summary = bc
        constructor = dict(bc["constructor_source"])
        constructor["path"] = str((WORK / constructor["path"]).resolve())
        inspect_small(constructor)
        provenance_path = WORK / "nonic-finite-star-schur-provenance.json"
        provenance = read(provenance_path)
        source["physical_provenance_record"] = small_record(provenance_path)
        require(schur["physical_provenance"] == provenance
                and schur["physical_provenance_record_sha256"]
                == source["physical_provenance_record"]["sha256"],
                "old220 Schur physical provenance record changed")
        for key in ("coefficient_json", "coefficient_binary", "column_basis"):
            require(provenance[f"{key}_sha256"] == physical[key]["sha256"],
                    "old220 unchanged coefficient or physical U basis changed")
        require(same(dc["basis"], physical["column_basis"])
                and same(dc["coefficient"], physical["coefficient_binary"])
                and provenance["D_input_sha256"] == schur["d_sha256"],
                "old220 D input differs from the physical C0/U basis")
        for key, name in (("constructor_source", "D_constructor_sha256"),
                          ("included_constructor_source", "included_B_constructor_sha256")):
            inspect_small(dc[key])
            require(dc[key]["sha256"] == provenance[name], "old220 D constructor changed")
        construction, raw = dc, dc["triplet_file"]
    source["physical_b_construction"] = small_record(b_construction_path)
    require(b_summary["prime"] == PRIME and b_summary["rows"] == m
            and b_summary["columns"] == n and b_summary["coordinate"] == fixed["coordinate"]
            and b_raw["sha256"] == rank["input_sha256"]
            and unit_path(b_raw["path"]) == unit_path(rank["input_path"])
            and b_raw["bytes"] == 10 * rank["input_record_count"],
            "retained original B differs from its physical construction record")
    require(construction["prime"] == PRIME and construction["rows"] == n
            and construction["columns"] == n and construction["coordinate"] == fixed["coordinate"]
            and construction["both_skew_entries_emitted"] is True
            and raw["sha256"] == schur["d_sha256"]
            and unit_path(raw["path"]) == unit_path(schur["d_input_path"])
            and raw["bytes"] == 10 * schur["d_input_record_count"],
            "physical alternating D descriptor or constructor coordinate differs")
    return physical


def expected(case):
    fixed, f = CASE[case], paths(case)
    prefix = fixed["prefix"]
    source_path = {
        "rank_certificate": WORK / f"{prefix}-rank.json",
        "solve_certificate": WORK / f"{prefix}-solve.json",
        "schur_certificate": WORK / fixed["schur"],
        "d_certificate": WORK / f"{prefix}-D-construction.json",
        "saved_s_factor_metadata": WORK / fixed["coupling"],
    }
    source = {key: small_record(path) for key, path in source_path.items()}
    rank, solve, schur, dc, coupling = (read(source_path[key]) for key in source_path)
    m, n = solve["rows"], solve["cols"]
    q = n - m
    require((m, n) == (fixed["rows"], fixed["cols"]) and q > 0
            and rank["rows"] == m and rank["cols"] == n and rank["rank"] == m
            and rank["prime"] == solve["prime"] == schur["prime"] == coupling["prime"] == PRIME
            and solve["rank"] == m and solve["kernel_dimension"] == q,
            "retained star candidate dimensions or field differ")
    require(unit_path(solve["factor_certificate"]) == source_path["rank_certificate"]
            and solve["metadata"]["factor_certificate_sha256"] == source["rank_certificate"]["sha256"]
            and unit_path(schur["rank_certificate"]) == source_path["rank_certificate"]
            and schur["rank_certificate_sha256"] == source["rank_certificate"]["sha256"]
            and unit_path(schur["solve_certificate"]) == source_path["solve_certificate"]
            and schur["solve_certificate_sha256"] == source["solve_certificate"]["sha256"]
            and schur["pivot_size"] == m and schur["residual_dimension"] == q,
            "retained X/S metadata is not bound to the exact B and actual solve")
    b = descriptor({"path": rank["input_path"], "bytes": 10 * rank["input_record_count"],
                    "sha256": rank["input_sha256"]})
    bf = descriptor(rank["factorization"], m, n)
    x = descriptor(solve["kernel_coefficient"], m, q)
    s = descriptor(schur["matrix"], q, q)
    d = descriptor({"path": schur["d_input_path"], "bytes": 10 * schur["d_input_record_count"],
                    "sha256": schur["d_sha256"]})
    sf = descriptor(coupling["schur_factorization"], q, q)
    require(solve["physical_input_sha256"] == schur["physical_B_input_sha256"] == b["sha256"]
            and solve["factor_sha256"] == bf["sha256"]
            and schur["x_sha256"] == x["sha256"]
            and coupling["schur_factorization"]["rank"] == q
            and coupling["schur_factorization"]["diagonal_mode"] == "FflasNonUnit"
            and coupling["pivot_size"] == m and coupling["free_size"] == q,
            "retained B/X/D/S/full-S-factor metadata disagree")
    for key, data in (("b_factor", bf), ("x", x), ("f", d), ("schur", s)):
        require(coupling["input_sha256"][key] == data["sha256"],
                "saved full S factor belongs to another underlying star")
    for key in ("rank_certificate", "solve_certificate", "schur_certificate"):
        require(coupling["closed_certificate_sha256"][str(source_path[key])]
                == source[key]["sha256"], "saved S factor metadata binds another certificate")
    physical = physical_binding(case, rank, solve, schur, dc, source)
    orders = {
        "b_row_order": index(rank["factorization"]["row_order"], m),
        "b_column_order": index(rank["factorization"]["column_order"], n),
        "column_order": index(solve["kernel_column_order"], n),
        "s_row_order": index(coupling["schur_factorization"]["row_order"], q),
        "s_column_order": index(coupling["schur_factorization"]["column_order"], q),
    }
    for key in ("b_row_order", "b_column_order"):
        require(hashlib.sha256(orders[key]).hexdigest() == coupling["input_sha256"][key],
                "saved S-factor producer B gather metadata differs")
    order = orders["column_order"]
    layout = {
        "source": "solve_certificate.kernel_column_order",
        "source_certificate_sha256": source["solve_certificate"]["sha256"],
        "column_order_sha256": hashlib.sha256(order).hexdigest(),
        "column_order_bytes": len(order),
        "pivot_order_sha256": hashlib.sha256(order[:4 * m]).hexdigest(),
        "pivot_order_bytes": 4 * m,
        "free_order_sha256": hashlib.sha256(order[4 * m:]).hexdigest(),
        "free_order_bytes": 4 * q,
        "rank_factor_order_used_for_layout": False,
        "s_factor_local_orders_distinct_from_physical_solve_layout": True,
        "physical_order": "original W followed by original U; S axes follow actual solve free order",
    }
    return {
        "name": f["name"], "case": case, "character": fixed["character"], "prime": PRIME,
        "rows": m, "cols": n, "free_size": q, "symmetry": "alternating",
        "source_metadata": source, "physical_binding": physical,
        "B": b, "B_factor": bf, "X": x, "D": d, "S": s, "S_factor": sf,
        "layout": layout,
        "order": {key: {"path": str(f[key]), "bytes": len(raw),
                        "sha256": hashlib.sha256(raw).hexdigest(),
                        "format": "uint32-le-mathematical-gather"}
                  for key, raw in orders.items()},
        "historical_rank_used_only_as_candidate": True,
        "b_full_rank_proof_pending_at_prepare": True,
        "large_input_hashes_checked_by_prepare": False,
    }, orders


def source_record():
    result = {}
    for name, digest in FROZEN.items():
        item = small_record(WORK / name)
        require(item["sha256"] == digest, f"frozen source changed: {name}")
        result[name] = item
    result["adapter"] = small_record(__file__)
    return result


def builds():
    sources = source_record()
    common = h.toolchain()
    result = {}
    for kind, source in SOURCE.items():
        chain = dict(common)
        dependency = h.output([chain["compiler"]["path"], *chain["flags"],
                               "-M", "-MT", "invertible_star", source])
        require(dependency.startswith("invertible_star:"), "unexpected compiler dependency output")
        names = shlex.split(dependency.split(":", 1)[1].replace("\\\n", " "))
        headers = sorted({Path(name).resolve() for name in names if Path(name).resolve() != source})
        chain["resolved_header"] = [record(path) for path in headers]
        material = {"source": small_record(source), "adapter_and_helper": sources, "toolchain": chain}
        key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
        binary = Path(tempfile.gettempdir()) / f"nonic-invertible-star-{kind}-{key[:24]}"
        receipt = binary.with_name(binary.name + ".build.json")
        if binary.exists() or receipt.exists():
            require(binary.is_file() and receipt.is_file(), "incomplete native build cache")
            saved = json.loads(receipt.read_text())
            require(saved["material"] == material and saved["binary"] == record(binary),
                    "cached native build changed")
        else:
            temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
            fresh(binary, receipt, temporary)
            command = [chain["compiler"]["path"], source, "-o", temporary, *chain["flags"]]
            subprocess.run(list(map(str, command)), cwd=UNIT, env={**os.environ, **ENV},
                           timeout=180, check=True, capture_output=True, text=True)
            require(source_record() == sources, "source changed during checker compilation")
            os.link(temporary, binary)
            temporary.unlink()
            publish(receipt, {"material": material, "binary": record(binary),
                              "build_key_sha256": key, "command": list(map(str, command)),
                              "dynamic_link": h.output(["otool", "-L", binary])})
        result[kind] = {**record(binary), "receipt": record(receipt),
                        "build_key_sha256": key, "material": material}
    return sources, result


def resources(d):
    m, n, q = d["rows"], d["cols"], d["free_size"]
    b = h.resource_plan({"rows": m, "cols": n, "candidate_rank": m, "original_B": d["B"]})
    plans = {"b": b, **v.resource_plan(d)}
    arrays = {"source_S_mapping": 4 * q * q, "saved_factor_mapping": 4 * q * q,
              "L_panel": 8 * min(PANEL, q) * q, "U_tile": 8 * q * min(TILE, q),
              "product_panel": 8 * min(PANEL, q) * min(TILE, q)}
    allowance = 64 * (2 * q) + (8 << 20)
    base = sum(arrays.values()) + allowance
    plans["factor"] = {
        "array_bytes": arrays, "index_allowance_bytes": allowance, "base_bytes": base,
        "workspace_reserve_bytes": 1 << 30, "planned_peak_bytes": base + (1 << 30),
        "checked_entries": q * q, "integer_dot_bound": q * 250 * 250,
        "integer_exact_limit": 1 << 53,
    }
    for stage, value in plans.items():
        require(max(value["array_bytes"].values()) < ARRAY_CAP
                and value["planned_peak_bytes"] < RSS_CAP, "stage memory reaches hard cap")
        value["maximum_failure_stream_bytes"] = 10 * value["checked_entries"]
        value["minimum_free_disk_before_launch_bytes"] = value["maximum_failure_stream_bytes"] + (1 << 30)
        value["time_limit_seconds"] = TIME_CAP
    return plans


def prepare(case):
    f = paths(case)
    fresh(*(value for key, value in f.items() if key != "name"))
    d, _ = expected(case)
    source, binary = builds()
    publish(f["manifest"], {
        "status": "retained_invertible_star_prepared_all_gates_pending",
        "binding": d, "source": source, "binary": binary, "resource": resources(d),
        "gate_order": list(STAGES), "gate_status_at_prepare": {stage: "pending" for stage in STAGES},
        "prior_full_gate_pass_required": True, "no_placeholder_identity_certificate": True,
        "row_panel": PANEL, "column_tile": TILE, "environment": ENV,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "time_limit_seconds_per_stage": TIME_CAP,
        "output": {key: str(value) for key, value in f.items()},
        "numerical_run_started": False, "large_input_hashes_checked": False,
        "scope": "Original star B/X/S and saved full S factor only; no mixed orbit or ledger release.",
    })
    print(json.dumps({"status": "prepared_all_gates_pending", "case": case,
                      "manifest": str(f["manifest"]), "resource": resources(d)}, indent=2))


def prepared(case):
    f = paths(case)
    manifest = read(f["manifest"])
    d, orders = expected(case)
    require(manifest["status"] == "retained_invertible_star_prepared_all_gates_pending"
            and manifest["binding"] == d and manifest["resource"] == resources(d)
            and manifest["source"] == source_record(), "prepared source or retained metadata changed")
    for info in manifest["binary"].values():
        require(record(info["path"]) == {key: info[key] for key in ("path", "bytes", "sha256")}
                and record(info["receipt"]["path"]) == info["receipt"], "cached executable changed")
        receipt = json.loads(Path(info["receipt"]["path"]).read_text())
        require(receipt["material"] == info["material"]
                and receipt["build_key_sha256"] == info["build_key_sha256"],
                "native build provenance changed")
    return manifest, d, orders


def validate_factor(result, stage, d):
    q = d["free_size"]
    m, n, rank = (d["rows"], d["cols"], d["rows"]) if stage == "b" else (q, q, q)
    original, packed = (d["B"], d["B_factor"]) if stage == "b" else (d["S"], d["S_factor"])
    row, column = (("b_row_order", "b_column_order") if stage == "b"
                   else ("s_row_order", "s_column_order"))
    require(result["prime"] == PRIME and result["rows"] == m and result["cols"] == n
            and result["claimed_rank"] == rank and result["checked_entries"] == m * n
            and result["all_entries_checked"] is True
            and result["all_four_expected_sha256_verified"] is True
            and result["input_sha256"] == original["sha256"]
            and result["factor_sha256"] == packed["sha256"]
            and unit_path(result["input_path"]) == unit_path(original["path"])
            and unit_path(result["factor_input"]) == unit_path(packed["path"])
            and result["row_order_sha256"] == d["order"][row]["sha256"]
            and result["column_order_sha256"] == d["order"][column]["sha256"]
            and result["single_array_byte_cap"] == ARRAY_CAP
            and result["peak_resident_bytes"] < RSS_CAP,
            "retained full-factor checker does not match prepared input, order or complete comparison")
    if stage == "factor":
        require(result["input_rows"] == q and result["input_cols"] == q
                and result["selection_mode"] == "identity"
                and result["source_selectors_present"] is False
                and result["all_expected_input_sha256_verified"] is True
                and result["input_sha256_verified_before_and_after"] is True
                and result["factor_sha256_verified_before_and_after"] is True,
                "S-factor checker used a selection or another original S")
    return (result["factorization_verified"] is True
            and result["rank_certified_by_full_identity"] is True
            and result["certified_rank"] == rank and result["nonzero_residual_count"] == 0
            and result["nonzero_u_diagonal_count"] == rank
            and result["permutation_bijective"] is True and result["normalized_residue_valid"] is True)


def validate(result, stage, d):
    if stage in ("b", "factor"):
        return validate_factor(result, stage, d)
    return v.validate_native(result, stage, d)


def predecessor(case, stage, d):
    f = paths(case)
    earlier = {}
    for previous in STAGES[:STAGES.index(stage)]:
        report_path, native_path = f[f"{previous}_report"], f[f"{previous}_result"]
        report, native = read(report_path), read(native_path)
        require(report["status"] == f"retained_invertible_star_{previous}_verified"
                and report["verified"] is True
                and report["preparation_manifest"] == small_record(f["manifest"])
                and report["native_result"] == small_record(native_path)
                and report["predecessor"] == earlier
                and validate(native, previous, d),
                f"{stage} requires complete verified preceding gate {previous}")
        earlier[previous] = {"report": small_record(report_path), "native_result": small_record(native_path)}
    return earlier


def run(case, stage):
    f = paths(case)
    manifest, d, orders = prepared(case)
    prior = predecessor(case, stage, d)
    outputs = [f[f"{stage}_{key}"] for key in ("result", "report", "launch", "residual", "stdout", "stderr")]
    fresh(*outputs)
    budget = manifest["resource"][stage]
    require(shutil.disk_usage(UNIT).free > budget["minimum_free_disk_before_launch_bytes"],
            "insufficient disk for complete failure stream plus 1 GiB reserve")
    written = ("b_row_order", "b_column_order") if stage == "b" else (
        ("column_order",) if stage == "x" else (("s_row_order", "s_column_order") if stage == "factor" else ())
    )
    for key in written:
        fresh(f[key])
    if stage == "schur":
        inspect_small(d["order"]["column_order"])
    if stage in ("b", "factor"):
        q = d["free_size"]
        m, n, rank = (d["rows"], d["cols"], d["rows"]) if stage == "b" else (q, q, q)
        original, packed = (d["B"], d["B_factor"]) if stage == "b" else (d["S"], d["S_factor"])
        row, column = ("b_row_order", "b_column_order") if stage == "b" else ("s_row_order", "s_column_order")
        command = [
            manifest["binary"][stage]["path"], "--rows", m, "--cols", n, "--rank", rank, "--prime", PRIME,
            "--input", original["path"], "--input-sha256", original["sha256"],
            "--factor-input", packed["path"], "--factor-format", "float32-le-row-major",
            "--factor-sha256", packed["sha256"],
            "--row-order", f[row], "--row-order-sha256", d["order"][row]["sha256"],
            "--column-order", f[column], "--column-order-sha256", d["order"][column]["sha256"],
        ]
        if stage == "factor":
            command.extend(["--input-rows", q, "--input-cols", q])
    else:
        command = [
            manifest["binary"]["provenance"]["path"], "--stage", stage,
            "--rows", d["rows"], "--cols", d["cols"], "--prime", PRIME,
            "--column-order", f["column_order"], "--column-order-sha256", d["layout"]["column_order_sha256"],
            "--x-input", d["X"]["path"], "--x-sha256", d["X"]["sha256"],
        ]
        if stage == "x":
            command.extend(["--input", d["B"]["path"], "--input-sha256", d["B"]["sha256"]])
        else:
            command.extend(["--d-input", d["D"]["path"], "--d-sha256", d["D"]["sha256"],
                            "--schur-input", d["S"]["path"], "--schur-sha256", d["S"]["sha256"],
                            "--symmetry", "alternating"])
    command.extend(["--row-panel", PANEL, "--column-tile", TILE,
                    "--residual-output", f[f"{stage}_residual"], "--output", f[f"{stage}_result"]])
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
            "full failure-stream descriptor or byte count disagrees")
    require(expected(case)[0] == d and source_record() == manifest["source"],
            "bounded source or retained metadata changed during numerical gate")
    full_wall = stage == "factor" and verified
    publish(f[f"{stage}_report"], {
        "status": f"retained_invertible_star_{stage}_{'verified' if verified else 'failed'}",
        "case": case, "character": d["character"], "stage": stage, "prime": PRIME,
        "verified": verified, "preparation_manifest": small_record(f["manifest"]),
        "native_result": small_record(f[f"{stage}_result"]), "predecessor": prior,
        "launch": small_record(f[f"{stage}_launch"]), "execution": execution,
        "checked_entries": result["checked_entries"],
        "nonzero_residual_count": result["nonzero_residual_count"],
        "complete_residual_stream": residual,
        "residual_hash_source": "frozen native full streamed output",
        "layout": d["layout"], "source_metadata": d["source_metadata"],
        "physical_wall_invertibility_certified": full_wall,
        "physical_wall_dimension": d["rows"] + d["cols"],
        "physical_wall_rank": d["rows"] + d["cols"] if full_wall else None,
        "physical_wall_nullity": 0 if full_wall else None,
        "wall_rank_identity": "rank([[0,B],[-B^T,D]])=2*rank(B)+rank(N^T*D*N)",
        "rank_recomputed": False, "factorization_performed": False,
        "refactor_on_failure": False, "ledger_changed": False,
        "mixed_orbit_restored": False,
        "scope": manifest["scope"],
    })
    print(json.dumps({"status": "verified" if verified else "failed", "case": case, "stage": stage,
                      "report": str(f[f"{stage}_report"]), "checked_entries": result["checked_entries"],
                      "physical_wall_invertibility_certified": full_wall}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CASE), required=True)
    parser.add_argument("--stage", choices=("prepare", *STAGES), required=True)
    argument = parser.parse_args()
    if argument.stage == "prepare":
        prepare(argument.case)
    else:
        run(argument.case, argument.stage)
