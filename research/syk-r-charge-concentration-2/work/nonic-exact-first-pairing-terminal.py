"""Factor the saved canonical first pairing and certify every factor entry.

    uv run --no-project python work/nonic-exact-first-pairing-terminal.py --stage build
    uv run --no-project python work/nonic-exact-first-pairing-terminal.py --stage plan
    uv run --no-project python work/nonic-exact-first-pairing-terminal.py --stage factor
    uv run --no-project python work/nonic-exact-first-pairing-terminal.py --stage check

Build/plan are source-only and may precede the first-pairing output. The two
numerical stages share a 300-second native wall-time allowance, excluding idle
time between invocations. The exact canonical T_transpose is passed directly to
both frozen native programs, with identity source selectors and no conversion.
Candidate rank is only reported as certified after a complete residual passes.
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
import time


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
PREFIX = "nonic-exact-first-pairing-24-terminal"
MAIN = WORK / "nonic-exact-first-pairing.py"
MAIN_SHA = "13bd4c81e9d8321ca07761f39144c8c0c1e2c4ca132b6d39e78d2311313ebf52"
HELPER = WORK / "nonic-retained-schur-minor-check.py"
HELPER_SHA = "e644f6be1b719d548d747e9fd801d56f8eef95c9c28ecf5bd10b08a25a8f5a4a"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
PANEL, TILE = 256, 1024


def load(name, path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError(f"frozen wrapper/helper source changed: {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


p = load("terminal_first_pairing", MAIN, MAIN_SHA)
require, read, record, small_record = p.require, p.read, p.record, p.small_record
fresh, publish, verify_record, same_file = p.fresh, p.publish, p.verify_record, p.same_file
unit_path = p.unit_path


def helper():
    return load("terminal_frozen_rank_helper", HELPER, HELPER_SHA)


def paths():
    prefix = TMP / f"{PREFIX}-candidate"
    return {
        "build": WORK / f"{PREFIX}-build.json",
        "plan": WORK / f"{PREFIX}-plan.json",
        "factor": WORK / f"{PREFIX}-factor.json",
        "candidate": WORK / f"{PREFIX}-candidate.json",
        "check": WORK / f"{PREFIX}-residual.json",
        "report": WORK / f"{PREFIX}-report.json",
        "residual": TMP / f"{PREFIX}-residual.bin",
        "prefix": prefix,
        "packed": prefix.with_name(prefix.name + "-factor.f32"),
        "row_order": prefix.with_name(prefix.name + "-row-order.u32"),
        "column_order": prefix.with_name(prefix.name + "-column-order.u32"),
        "row_lapack": prefix.with_name(prefix.name + "-row-lapack.u32"),
        "column_lapack": prefix.with_name(prefix.name + "-column-lapack.u32"),
    }


def shape():
    parent_path = p.paths()["plan"]
    parent = read(parent_path)
    d = parent["binding"]
    rows, cols = d["right_cols"], d["left_cols"]
    require(parent["status"] == "exact_first_pairing_prepared_not_computed"
            and parent["native_build_required_before_numerical_stage"] is True
            and d["prime"] == PRIME and d["output_representation"] == "canonical"
            and d["saved_t_shape"] == [rows, cols]
            and d["mathematical_t_shape"] == [cols, rows],
            "unexpected physical first-pairing preparation or orientation")
    return {
        "prime": PRIME, "rows": rows, "cols": cols,
        "parent_plan": small_record(parent_path),
        "parent_pairing_report_path": str(p.paths()["pairing"]),
        "parent_native_result_path": str(p.paths()["native"]),
        "input_path": str(p.paths()["t"]),
        "input_byte_count": 4 * rows * cols,
        "input_format": "float32-le-row-major-canonical",
        "row_label": "K101 columns in their certified prescribed order",
        "column_label": "K24 columns in their certified prescribed order",
        "physical_basis_reordered": False,
        "kernel_column_reordered": False,
        "saved_identity": d["saved_t_identity"],
        "mathematical_identity": d["mathematical_t_identity"],
        "mathematical_t_shape": d["mathematical_t_shape"],
        "rank_identity": "rank(T)=rank(T_transpose)",
        "left_kernel_metadata": d["left_kernel_metadata"],
        "right_kernel_metadata": d["right_kernel_metadata"],
    }


def resource(d):
    m, n = d["rows"], d["cols"]
    r = min(m, n)
    arrays = {
        "canonical_input_mapping": 4 * m * n, "candidate_factor": 4 * m * n,
        "safe_factor_temporary": 4 * (m // 2) * n,
        "source_row_buffer": 4 * n,
        "L_panel": 8 * min(PANEL, m) * r,
        "U_tile": 8 * r * min(TILE, n),
        "product_panel": 8 * min(PANEL, m) * min(TILE, n),
        "index_allowance": 64 * (2 * m + 2 * n) + (8 << 20),
    }
    require(max(arrays.values()) < ARRAY_CAP, "terminal array reaches 3 GiB")
    peak = sum(arrays.values()) + (2 << 30)
    require(peak < RSS_CAP, "terminal peak plan including 2 GiB reserve reaches 8 GiB")
    return {
        "array_bytes": arrays, "workspace_reserve_bytes": 2 << 30,
        "planned_peak_byte_bound": peak, "single_array_byte_cap": ARRAY_CAP,
        "measured_resident_byte_cap": RSS_CAP,
        "combined_native_wall_time_seconds": TIME_CAP,
        "all_entry_count": m * n, "maximum_residual_stream_bytes": 10 * m * n,
        "new_output_disk_byte_bound": 14 * m * n + 8 * (m + n) + (1 << 20),
        "integer_dot_bound": r * 250 * 250, "exact_binary64_limit": 1 << 53,
        "original_canonical_input_reused": True,
    }


def sources(h):
    result = h.source_record()
    for path in (Path(__file__), MAIN):
        result[str(path.resolve())] = small_record(path)
    return result


def build():
    f = paths()
    fresh(f["build"])
    h = helper()
    src, chain = sources(h), h.toolchain(("factor", "residual"))
    binaries = {kind: h.build(kind, src, chain) for kind in ("factor", "residual")}
    publish(f["build"], {
        "status": "source_only_terminal_build_complete",
        "source": src, "toolchain": chain, "binary": binaries,
        "native_run_started": False,
    })
    print(json.dumps({"status": "source_only_terminal_build_complete", "build": str(f["build"])}))


def build_guard():
    h = helper()
    b = read(paths()["build"])
    require(b["status"] == "source_only_terminal_build_complete"
            and b["source"] == sources(h), "terminal implementation changed after build")
    for kind, binary in b["binary"].items():
        require(record(binary["path"]) == {k: binary[k] for k in ("path", "bytes", "sha256")}
                and record(binary["receipt"]["path"]) == binary["receipt"],
                "terminal native executable or receipt changed")
        receipt = json.loads(Path(binary["receipt"]["path"]).read_text())
        require(receipt["material"] == {"kind": kind, "source": b["source"], "toolchain": b["toolchain"]}
                and receipt["build_key_sha256"] == binary["build_key_sha256"],
                "terminal native receipt does not bind the frozen implementation")
    return h, b


def plan():
    f = paths()
    fresh(f["plan"])
    _, b = build_guard()
    d = shape()
    publish(f["plan"], {
        "status": "terminal_first_pairing_rank_prepared_not_computed",
        "binding": d, "resource": resource(d), "build": small_record(f["build"]),
        "source": b["source"], "row_panel": PANEL, "column_tile": TILE,
        "output": {k: str(v) for k, v in f.items()},
        "parent_T_need_not_exist_during_plan": True,
        "source_selection": "identity on all rows and columns",
        "candidate_rank_requires_complete_residual": True,
        "native_run_started": False,
        "scope": "Only rank of the saved first pairing; no cohomology or orbit claim.",
    })
    print(json.dumps({"status": "terminal_rank_prepared_not_computed",
                      "plan": str(f["plan"]), "rows": d["rows"], "cols": d["cols"],
                      "resource": resource(d)}))


def prepared():
    plan_value = read(paths()["plan"])
    verify_record(plan_value["build"])
    h, b = build_guard()
    d = shape()
    require(plan_value["status"] == "terminal_first_pairing_rank_prepared_not_computed"
            and plan_value["binding"] == d and plan_value["resource"] == resource(d)
            and plan_value["source"] == b["source"],
            "terminal prepared input binding or implementation changed")
    return h, b, d


def input_binding(d):
    report = read(d["parent_pairing_report_path"])
    verify_record(report["plan"])
    native = p.certificate(report["native_result"])
    matrix = report["t_transpose"]
    require(report["status"] == "exact_first_pairing_computed"
            and report["prime"] == PRIME and report["rank_computed"] is False
            and report["plan"] == d["parent_plan"]
            and unit_path(report["native_result"]["path"]) == unit_path(d["parent_native_result_path"])
            and report["mathematical_t_is_transpose_of_saved_matrix"] is True
            and report["mathematical_t_shape"] == d["mathematical_t_shape"]
            and report["mathematical_t_identity"] == d["mathematical_identity"]
            and unit_path(matrix["path"]) == unit_path(d["input_path"])
            and matrix["rows"] == d["rows"] and matrix["cols"] == d["cols"]
            and matrix["bytes"] == d["input_byte_count"]
            and matrix["format"] == d["input_format"] and matrix["identity"] == d["saved_identity"],
            "completed physical first-pairing report does not bind this terminal matrix")
    require(native["completed"] is True and native["stage"] == "project"
            and native["prime"] == PRIME and native["output_representation"] == "canonical"
            and native["g_kernel_axis"] == "column" and native["rank_computed"] is False
            and native["t_entries_checked"] == d["rows"] * d["cols"]
            and same_file(native["t"], matrix)
            and native["t"]["rows"] == d["rows"] and native["t"]["cols"] == d["cols"]
            and native["t"]["format"] == d["input_format"]
            and native["t"]["output_hash_verified"] is True,
            "native first pairing does not bind the original canonical small matrix")
    verify_record(matrix)  # Only the small terminal matrix is hashed here.
    return {
        "parent_report": small_record(d["parent_pairing_report_path"]),
        "parent_native": report["native_result"],
        "matrix": matrix,
        "left_kernel_metadata": d["left_kernel_metadata"],
        "right_kernel_metadata": d["right_kernel_metadata"],
    }


def launch(h, stage, command, remaining, output):
    require(0 < remaining <= TIME_CAP, "combined terminal numerical allowance exhausted")
    marker = WORK / f"{PREFIX}-{stage}-launch.json"
    logs = [TMP / f"{PREFIX}-{stage}.{name}" for name in ("stdout", "stderr")]
    fresh(marker, *logs, *output)
    publish(marker, {
        "status": "launch_requested", "stage": stage, "pid": os.getpid(),
        "command": list(map(str, command)), "plan": small_record(paths()["plan"]),
        "remaining_combined_native_wall_seconds": remaining,
        "resident_byte_cap": RSS_CAP, "partial_output_preserved": True,
    })
    h.h.PREFIX = PREFIX
    result = h.h.bounded_run(command, stage, time.monotonic() + remaining)
    require(result["wall_seconds"] < remaining, "combined terminal numerical allowance exceeded")
    return {**result, "launch": small_record(marker)}


def common(d, matrix):
    return ["--rows", d["rows"], "--cols", d["cols"],
            "--input-rows", d["rows"], "--input-cols", d["cols"], "--prime", PRIME,
            "--input", matrix["path"], "--input-sha256", matrix["sha256"]]


def candidate_guard(d, bound, candidate):
    m, n = d["rows"], d["cols"]
    require(candidate["status"] == "candidate_factor_saved"
            and candidate["prime"] == PRIME
            and candidate["rows"] == candidate["input_rows"] == m
            and candidate["cols"] == candidate["input_cols"] == n
            and candidate["input_sha256"] == bound["matrix"]["sha256"]
            and unit_path(candidate["input_path"]) == unit_path(bound["matrix"]["path"])
            and candidate["rank_certified"] is False
            and candidate["all_entry_residual_pending"] is True
            and candidate["input_sha256_verified"] is True
            and 0 <= candidate["rank"] <= min(m, n)
            and candidate["single_array_byte_cap"] == ARRAY_CAP
            and candidate["peak_resident_bytes"] < RSS_CAP,
            "candidate factor does not match the complete original T_transpose")
    for key, length in (("row_order", m), ("column_order", n)):
        path = verify_record(candidate[key])
        values = list(struct.unpack(f"<{length}I", path.read_bytes()))
        p.index_bytes(values, length, length, permutation=True)
    for key, length in (("selected_rows", m), ("selected_columns", n)):
        require(candidate[key]["implicit_identity"] is True
                and candidate[key]["path"] is None
                and candidate[key]["length"] == length
                and candidate[key]["source_dimension"] == length
                and candidate[key]["sha256"] == p.index_sha(list(range(length)), length),
                "candidate unexpectedly selected an ordered minor")
    packed = candidate["factor"]
    require(packed["rows"] == m and packed["cols"] == n
            and packed["byte_count"] == 4 * m * n
            and packed["format"] == "float32-le-row-major",
            "candidate packed factor dimensions changed")
    verify_record(packed)


def factor():
    f = paths()
    fresh(f["candidate"])
    h, b, d = prepared()
    bound = input_binding(d)
    require(shutil.disk_usage(UNIT).free > resource(d)["new_output_disk_byte_bound"] + (1 << 30),
            "insufficient disk for terminal candidate and complete failure stream")
    command = [b["binary"]["factor"]["path"], *common(d, bound["matrix"]),
               "--artifact-prefix", f["prefix"], "--output", f["factor"]]
    execution = launch(h, "factor", command, TIME_CAP, [
        f[key] for key in ("factor", "packed", "row_order", "column_order", "row_lapack", "column_lapack")
    ])
    candidate = read(f["factor"])
    candidate_guard(d, bound, candidate)
    require(input_binding(d) == bound, "original terminal input changed during candidate factorization")
    publish(f["candidate"], {
        "status": "terminal_first_pairing_candidate_awaiting_full_residual",
        "plan": small_record(f["plan"]), "input_binding": bound,
        "candidate_factor": small_record(f["factor"]), "execution": execution,
        "native_wall_seconds_used": execution["wall_seconds"],
        "remaining_native_wall_seconds": TIME_CAP - execution["wall_seconds"],
        "candidate_rank": candidate["rank"], "certified_rank": None,
        "rank_certified": False, "refactor_on_failure": False,
    })
    print(json.dumps({"status": "candidate_awaiting_full_residual",
                      "candidate_rank": candidate["rank"], "report": str(f["candidate"])}))


def check():
    f = paths()
    fresh(f["report"])
    h, b, d = prepared()
    bound = input_binding(d)
    report = read(f["candidate"])
    require(report["status"] == "terminal_first_pairing_candidate_awaiting_full_residual"
            and report["plan"] == small_record(f["plan"])
            and report["input_binding"] == bound and report["rank_certified"] is False,
            "candidate stage does not bind this input and preparation")
    candidate = p.certificate(report["candidate_factor"])
    candidate_guard(d, bound, candidate)
    r = candidate["rank"]
    packed, rows, columns = (candidate[key] for key in ("factor", "row_order", "column_order"))
    remaining = TIME_CAP - report["native_wall_seconds_used"]
    require(remaining == report["remaining_native_wall_seconds"], "candidate budget receipt changed")
    command = [
        b["binary"]["residual"]["path"], *common(d, bound["matrix"]),
        "--rank", r, "--factor-input", packed["path"],
        "--factor-format", "float32-le-row-major", "--factor-sha256", packed["sha256"],
        "--row-order", rows["path"], "--row-order-sha256", rows["sha256"],
        "--column-order", columns["path"], "--column-order-sha256", columns["sha256"],
        "--row-panel", PANEL, "--column-tile", TILE,
        "--residual-output", f["residual"], "--output", f["check"],
    ]
    execution = launch(h, "check", command, remaining, [f["check"], f["residual"]])
    result = read(f["check"])
    require(result["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed")
            and result["prime"] == PRIME
            and result["rows"] == result["input_rows"] == d["rows"]
            and result["cols"] == result["input_cols"] == d["cols"]
            and result["claimed_rank"] == r
            and result["checked_entries"] == d["rows"] * d["cols"]
            and result["selection_mode"] == "identity"
            and result["source_selectors_present"] is False
            and result["all_entries_checked"] is True
            and result["all_expected_input_sha256_verified"] is True
            and result["input_sha256_verified_before_and_after"] is True
            and result["factor_sha256_verified_before_and_after"] is True
            and result["input_sha256"] == bound["matrix"]["sha256"]
            and result["factor_sha256"] == packed["sha256"]
            and result["row_order_sha256"] == rows["sha256"]
            and result["column_order_sha256"] == columns["sha256"]
            and result["single_array_byte_cap"] == ARRAY_CAP
            and result["resident_byte_cap"] == RSS_CAP
            and result["peak_resident_bytes"] < RSS_CAP
            and result["exact_integer_dot_bound"] < result["exact_integer_limit"] == 1 << 53,
            "full oracle does not certify the prepared complete comparison")
    residual = result["residual"]
    require(unit_path(residual["path"]) == f["residual"]
            and residual["rows"] == d["rows"] and residual["cols"] == d["cols"]
            and residual["records"] == result["nonzero_residual_count"]
            and residual["byte_count"] == 10 * residual["records"]
            and residual["byte_count"] <= resource(d)["maximum_residual_stream_bytes"]
            and residual["coordinate_order"] == "original source A rows and columns",
            "full residual stream is not in the original small-matrix coordinates")
    verify_record(residual)
    exact = (result["factorization_verified"] is True
             and result["rank_certified_by_full_identity"] is True
             and result["certified_rank"] == r
             and result["nonzero_residual_count"] == 0
             and result["nonzero_u_diagonal_count"] == r
             and result["permutation_bijective"] is True
             and result["normalized_residue_valid"] is True)
    require(input_binding(d) == bound, "original terminal input changed during the full oracle")
    combined = report["native_wall_seconds_used"] + execution["wall_seconds"]
    require(combined < TIME_CAP, "combined terminal numerical allowance exceeded")
    publish(f["report"], {
        "status": "exact_first_pairing_rank_certified" if exact else "first_pairing_factor_identity_failed",
        "prime": PRIME, "rows": d["rows"], "cols": d["cols"],
        "rank": r if exact else None, "candidate_rank": r, "rank_certified": exact,
        "left_nullity": d["rows"] - r if exact else None,
        "right_nullity": d["cols"] - r if exact else None,
        "parent_plan": d["parent_plan"], "terminal_plan": small_record(f["plan"]),
        "input_binding": bound, "candidate_stage": small_record(f["candidate"]),
        "native_full_residual": small_record(f["check"]), "factor": packed,
        "row_order": rows, "column_order": columns,
        "checked_entries": result["checked_entries"],
        "nonzero_residual_count": result["nonzero_residual_count"],
        "complete_residual_stream": residual, "first_mismatch": result["first_mismatch"],
        "execution": execution, "combined_native_wall_seconds": combined,
        "combined_native_wall_time_limit_seconds": TIME_CAP,
        "row_label": d["row_label"], "column_label": d["column_label"],
        "rank_identity": d["rank_identity"], "mathematical_t_shape": d["mathematical_t_shape"],
        "physical_basis_reordered": False, "kernel_column_reordered": False,
        "canonical_input_conversion_performed": False, "refactor_on_failure": False,
        "ledger_changed": False, "cohomology_bound_computed": False,
        "scope": "Only the exact rank of the saved first pairing and its transpose.",
    })
    print(json.dumps({"status": "rank_certified" if exact else "full_identity_failed",
                      "rank": r if exact else None, "checked_entries": result["checked_entries"],
                      "report": str(f["report"])}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("build", "plan", "factor", "check"), required=True)
    argument = parser.parse_args()
    {"build": build, "plan": plan, "factor": factor, "check": check}[argument.stage]()
