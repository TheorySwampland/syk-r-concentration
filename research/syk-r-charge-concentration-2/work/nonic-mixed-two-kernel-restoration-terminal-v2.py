"""Certify the original specified minor of a saved two-kernel physical H2.

    uv run --no-project python <this.py> --case <344|88> --stage prepare
    uv run --no-project python <this.py> --case <344|88> --stage factor --root-go --operator rank_engine_plan
    uv run --no-project python <this.py> --case <344|88> --stage check --root-go --operator rank_engine_plan

Prepare compiles the frozen dense factor/checker and binds bounded metadata;
it may precede the saved-product collect PASS and does not read or hash H2.
Factor and check require the completed saved-product collect certificate.
The original ordered source selectors R/C differ from the new local P/Q.
Every structurally valid candidate, including a rank below the target, goes
to the complete specified-minor identity. Only that identity certifies rank.
The factor and check native launches together have at most 300 seconds.
Both numerical stages require explicit root GO and the rank_engine_plan operator.
Preparation may be performed only after the root authorizes source/build work.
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
CASE, PREFIX = None, None
ROOT_GO, OPERATOR = False, None
CASE_INFO = {
    "344": {"source_size": 696, "minor_size": 696, "literal_old_character": 344,
            "partner_case": "121", "orbit": "01,b2",
            "original_prefix": "nonic-mixed-two-kernel-344"},
    "88": {"source_size": 1088, "minor_size": 1086, "literal_old_character": 88,
           "partner_case": "111", "orbit": "01,b1",
           "original_prefix": "nonic-mixed-two-kernel-88"},
}
MAIN = WORK / "nonic-mixed-two-kernel-restoration.py"
MAIN_SHA = "f909f13d159a913bb731f63cbfb4a482d2f734e106f22a0ed4a2452ac60e403c"
HELPER = WORK / "nonic-retained-schur-minor-check.py"
HELPER_SHA = "e644f6be1b719d548d747e9fd801d56f8eef95c9c28ecf5bd10b08a25a8f5a4a"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
PANEL, TILE = 256, 1024


def load(name, path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError(f"frozen source changed: {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


p = load("saved_H2_product_binding", MAIN, MAIN_SHA)
require, read, record, small_record = p.require, p.read, p.record, p.small_record
fresh, publish, verify, same_file = p.fresh, p.publish, p.verify, p.same_file
unit_path = p.unit_path


def select_case(case):
    global CASE, PREFIX
    require(case in CASE_INFO, "unsupported saved two-kernel terminal case")
    p.select_case(case)
    CASE, PREFIX = case, f"nonic-mixed-two-kernel-restoration-{case}-terminal-v2"


def helper():
    return load("saved_H2_frozen_dense_helper", HELPER, HELPER_SHA)


def paths():
    require(CASE is not None, "select a terminal case first")
    prefix = TMP / f"{PREFIX}-candidate"
    return {
        "manifest": WORK / f"{PREFIX}-manifest.json",
        "factor": WORK / f"{PREFIX}-factor.json",
        "candidate": WORK / f"{PREFIX}-candidate.json",
        "check": WORK / f"{PREFIX}-residual.json",
        "report": WORK / f"{PREFIX}-report.json",
        "selected_rows": TMP / f"{PREFIX}-source-row.u32",
        "selected_columns": TMP / f"{PREFIX}-source-column.u32",
        "residual": TMP / f"{PREFIX}-residual.bin",
        "prefix": prefix,
        "packed": prefix.with_name(prefix.name + "-factor.f32"),
        "row_order": prefix.with_name(prefix.name + "-row-order.u32"),
        "column_order": prefix.with_name(prefix.name + "-column-order.u32"),
        "row_lapack": prefix.with_name(prefix.name + "-row-lapack.u32"),
        "column_lapack": prefix.with_name(prefix.name + "-column-lapack.u32"),
    }


def index_bytes(values, count, bound, permutation=False):
    require(len(values) == count and len(set(values)) == count
            and all(type(v) is int and 0 <= v < bound for v in values), "invalid prescribed index order")
    require(not permutation or sorted(values) == list(range(count)), "invalid local factor permutation")
    return struct.pack(f"<{count}I", *values)


def shape():
    d = p.binding()
    c = p.certificate(d["original_coupling"])
    source, minor = c["form"], c["minor"]
    n, s = d["h"], minor["size"]
    fixed = CASE_INFO[CASE]
    require(d["case"] == CASE and d["literal_old_character"] == fixed["literal_old_character"]
            and d["partner_case"] == fixed["partner_case"] and d["orbit"] == fixed["orbit"]
            and unit_path(d["original_coupling"]["path"])
            == WORK / f"{fixed['original_prefix']}-coupling.json"
            and (n, s, minor.get("index_base", 0), minor["order"])
            == (fixed["source_size"], fixed["minor_size"], 0, "factorization_order_not_sorted")
            and same_file(source, d["artifact"]["h2"])
            and source["rows"] == source["cols"] == n and source["byte_count"] == 4 * n * n,
            "saved H2 or original ordered minor changed")
    raw = {key: index_bytes(minor[old], s, n)
           for key, old in (("selected_rows", "row_index"), ("selected_columns", "column_index"))}
    selectors = {key: {"path": str(paths()[key]), "bytes": len(value),
                       "sha256": hashlib.sha256(value).hexdigest(),
                       "count": s, "source_dimension": n, "order": "given order, not sorted"}
                 for key, value in raw.items()}
    return {
        "case": CASE, "prime": PRIME, "literal_old_character": d["literal_old_character"],
        "partner_case": d["partner_case"], "orbit": d["orbit"],
        "source_size": n, "minor_size": s, "source": d["artifact"]["h2"],
        "original_coupling": d["original_coupling"], "selector": selectors,
        "source_minor_identity": "M=H2[R,C], in the original coupling JSON selector order",
        "new_factor_identity": "H2[R[P],C[Q]]=L*Upper; P/Q are local mathematical gather permutations",
        "legacy_minor_determinant_mod_prime": minor["determinant_mod_prime"],
        "legacy_rank_or_determinant_assumed": False,
        "parent_collect_report_path": str(p.paths()["report"]),
        "source_selector_index_base": 0,
        "original_selector_index_base_implicit": "index_base" not in minor,
        "source_kernel_metadata": d["source_kernel_metadata"],
        "pending_root_gate": d["pending_root_gate"],
        "source_only_binding_reads_or_hashes_H2": False,
    }, raw


def resource(d):
    n, s = d["source_size"], d["minor_size"]
    arrays = {
        "H2_source_mapping": 4 * n * n, "minor_factor": 4 * s * s,
        "safe_factor_temporary": 4 * (s // 2) * s, "source_row_buffer": 4 * n,
        "L_panel": 8 * min(PANEL, s) * s, "U_tile": 8 * s * min(TILE, s),
        "product_panel": 8 * min(PANEL, s) * min(TILE, s),
        "index_and_IO_allowance": 64 * (2 * s + 2 * n) + (8 << 20),
    }
    planned = sum(arrays.values()) + (2 << 30)
    require(max(arrays.values()) < ARRAY_CAP and planned < RSS_CAP, "terminal resource cap exceeded")
    return {
        "array_bytes": arrays, "workspace_reserve_bytes": 2 << 30, "planned_peak_byte_bound": planned,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "combined_native_wall_time_limit_seconds": TIME_CAP, "full_identity_entry_count": s * s,
        "maximum_complete_residual_bytes": 10 * s * s,
        "new_binary_output_byte_bound": 14 * s * s + 24 * s,
        "minimum_free_before_stage_bytes": 14 * s * s + 24 * s + (64 << 20) + (16 << 30),
        "dense_integer_dot_bound": s * 250 * 250, "binary64_exact_limit": 1 << 53,
    }


def sources(h):
    result = h.source_record()
    for path in (Path(__file__), MAIN):
        result[str(path.resolve())] = small_record(path)
    return result


def build_guard(manifest):
    h = helper()
    require(sources(h) == manifest["source"], "terminal implementation changed after preparation")
    for kind, binary in manifest["binary"].items():
        require(record(binary["path"]) == {k: binary[k] for k in ("path", "bytes", "sha256")}
                and record(binary["receipt"]["path"]) == binary["receipt"],
                "terminal native executable or receipt changed")
        receipt = json.loads(Path(binary["receipt"]["path"]).read_text())
        require(receipt["material"] == {"kind": kind, "source": manifest["source"],
                                        "toolchain": manifest["toolchain"]}
                and receipt["build_key_sha256"] == binary["build_key_sha256"]
                and receipt["binary"] == {key: binary[key] for key in ("path", "bytes", "sha256")},
                "terminal native build provenance changed")
    return h


def prepare():
    f = paths()
    fresh(*(path for key, path in f.items() if key != "prefix"))
    d, raw = shape()
    h = helper()
    src, chain = sources(h), h.toolchain(("factor", "residual"))
    binaries = {kind: h.build(kind, src, chain) for kind in ("factor", "residual")}
    build_guard({"source": src, "toolchain": chain, "binary": binaries})
    for key, value in raw.items():
        with f[key].open("xb") as stream:
            stream.write(value)
            stream.flush()
            os.fsync(stream.fileno())
        require(record(f[key]) == {k: d["selector"][key][k] for k in ("path", "bytes", "sha256")},
                "prescribed source selector write mismatch")
    publish(f["manifest"], {
        "status": "saved_H2_specified_minor_prepared_not_certified", "binding": d,
        "source": src, "toolchain": chain, "binary": binaries, "resource": resource(d),
        "environment": p.ENV, "output": {key: str(value) for key, value in f.items()},
        "parent_collect_required_before_native_launch": True,
        "source_selectors_distinct_from_local_factor_permutations": True,
        "every_valid_candidate_requires_complete_identity": True,
        "native_run_started": False, "rank_or_orbit_claim": False,
        "native_launch_requires_root_go": True, "authorized_operator": "rank_engine_plan",
    })
    print(json.dumps({"status": "prepared_not_certified", "manifest": str(f["manifest"]),
                      "minor_size": d["minor_size"], "native_run_started": False}))


def prepared():
    manifest = read(paths()["manifest"])
    d, _ = shape()
    require(manifest["status"] == "saved_H2_specified_minor_prepared_not_certified"
            and manifest["binding"] == d and manifest["resource"] == resource(d)
            and manifest["environment"] == p.ENV, "terminal prepared source binding changed")
    h = build_guard(manifest)
    for value in d["selector"].values():
        verify(value)
    return h, manifest, d


def input_binding(d):
    """Bind the actual collected physical provenance; never repeat its numerics."""
    source_binding = p.binding()
    root_path = unit_path(d["parent_collect_report_path"])
    root = read(root_path)
    preparation = p.certificate(root["preparation_manifest"])
    roots = p.accepted_roots(source_binding)
    require(root["status"] == "saved_two_kernel_second_order_provenance_verified"
            and root["case"] == d["case"] == CASE
            and root["prime"] == PRIME
            and root["literal_old_character"] == d["literal_old_character"]
            and root["partner_case"] == d["partner_case"] and root["orbit"] == d["orbit"]
            and root["saved_H2_physical_provenance_established"] is True
            and root["artifact"] == source_binding["artifact"]
            and same_file(root["artifact"]["h2"], d["source"])
            and preparation["binding"]["source_kernel_metadata"] == d["source_kernel_metadata"]
            == source_binding["source_kernel_metadata"]
            and root["accepted_roots"] == roots
            and root["preparation_manifest"] == small_record(p.paths()["manifest"])
            and preparation["binding"] == source_binding
            and root["separate_terminal_gate"]["source_metadata"] == d["original_coupling"]
            and root["separate_terminal_gate"]["specified_minor_size"] == d["minor_size"]
            and root["rank_computed"] is False and root["H2_rank_certified"] is False,
            "completed saved two-kernel product physical provenance does not bind this original H2")
    require(set(root["identity_evidence"]) == set(p.IDENTITY), "collected physical identity set changed")
    for stage in p.IDENTITY:
        evidence = root["identity_evidence"][stage]
        report = p.certificate(evidence["report"])
        native = p.certificate(evidence["native"])
        require(report["status"] == "saved_two_kernel_product_identity_verified" and report["stage"] == stage
                and report["native_result"] == evidence["native"]
                and report["preparation_manifest"] == root["preparation_manifest"]
                and report["accepted_roots"] == roots
                and evidence["identity"] == p.IDENTITY[stage]
                and evidence["checked_entries"] == native["checked_entries"]
                and evidence["residual"] == native["residual"]
                and p.check_result(native, source_binding, stage, p.paths(stage)),
                f"collected physical {stage} identity changed")
        if stage == "h2":
            enc = native["encoding"]["h2"]
            require(enc["minimum"] >= -125 and enc["maximum"] <= 250,
                    "original saved H2 encoding is outside the frozen dense terminal input interval")
    verify(d["source"], content=False)  # Both native stages hash the original H2 bytes.
    return {"parent_collect": small_record(root_path), "parent_manifest": root["preparation_manifest"],
            "identity_evidence": root["identity_evidence"], "accepted_roots": roots,
            "source_kernel_metadata": source_binding["source_kernel_metadata"], "source_H2": d["source"]}


def common(d):
    s, n = d["minor_size"], d["source_size"]
    out = ["--rows", s, "--cols", s, "--input-rows", n, "--input-cols", n, "--prime", PRIME,
           "--input", d["source"]["path"], "--input-sha256", d["source"]["sha256"]]
    for key, flag in (("selected_rows", "selected-rows"), ("selected_columns", "selected-columns")):
        out.extend([f"--{flag}", d["selector"][key]["path"],
                    f"--{flag}-sha256", d["selector"][key]["sha256"]])
    return out


def launch(h, stage, command, remaining, output):
    require(ROOT_GO is True and OPERATOR == "rank_engine_plan",
            "native terminal launch requires explicit root GO and rank_engine_plan operator")
    require(0 < remaining <= TIME_CAP, "combined terminal native allowance exhausted")
    marker = WORK / f"{PREFIX}-{stage}-launch.json"
    logs = [TMP / f"{PREFIX}-{stage}.{suffix}" for suffix in ("stdout", "stderr")]
    fresh(marker, *logs, *output)
    publish(marker, {"status": "launch_requested_no_repeat", "stage": stage, "pid": os.getpid(),
                     "command": list(map(str, command)), "manifest": small_record(paths()["manifest"]),
                     "remaining_combined_native_wall_seconds": remaining, "partial_output_preserved": True,
                     "root_go": ROOT_GO, "operator": OPERATOR,
                     "rank_search_or_repeated_factorization_allowed": False})
    h.h.PREFIX = PREFIX
    result = h.h.bounded_run(command, stage, time.monotonic() + remaining)
    require(result["wall_seconds"] < remaining, "combined terminal numerical allowance exceeded")
    return {**result, "launch": small_record(marker)}


def candidate_guard(d, candidate):
    s, n = d["minor_size"], d["source_size"]
    require(candidate["status"] == "candidate_factor_saved" and candidate["prime"] == PRIME
            and candidate["rows"] == candidate["cols"] == s
            and candidate["input_rows"] == candidate["input_cols"] == n
            and candidate["input_sha256"] == d["source"]["sha256"]
            and unit_path(candidate["input_path"]) == unit_path(d["source"]["path"])
            and candidate["input_sha256_verified"] is True and candidate["input_entry_count"] == n * n
            and candidate["rank_certified"] is False and candidate["all_entry_residual_pending"] is True
            and 0 <= candidate["rank"] <= s and candidate["single_array_byte_cap"] == ARRAY_CAP
            and candidate["peak_resident_bytes"] < RSS_CAP
            and candidate["factor_order_coordinate_system"] == "local working-matrix rows and columns",
            "candidate does not bind the prescribed original H2 minor")
    for key in ("selected_rows", "selected_columns"):
        value = candidate[key]
        require(value["implicit_identity"] is False and value["injective"] is True
                and value["given_order_preserved"] is True and value["length"] == s
                and value["source_dimension"] == n and same_file(value, d["selector"][key]),
                "candidate changed the original ordered source selector")
        verify(d["selector"][key])
    for key in ("row_order", "column_order"):
        require(unit_path(candidate[key]["path"]) == paths()[key],
                "candidate local permutation output path changed")
        path = verify(candidate[key])
        values = list(struct.unpack(f"<{s}I", path.read_bytes()))
        index_bytes(values, s, s, permutation=True)
    packed = candidate["factor"]
    require(packed["rows"] == packed["cols"] == s and packed["byte_count"] == 4 * s * s
            and packed["format"] == "float32-le-row-major"
            and unit_path(packed["path"]) == paths()["packed"], "candidate packed factor shape changed")
    verify(packed)  # Numerical stage only; every new factor is below the metadata size cap.


def factor():
    f = paths()
    fresh(f["candidate"])
    h, manifest, d = prepared()
    bound = input_binding(d)
    require(shutil.disk_usage(UNIT).free >= resource(d)["minimum_free_before_stage_bytes"],
            "insufficient disk for complete residual and reserve")
    command = [manifest["binary"]["factor"]["path"], *common(d),
               "--artifact-prefix", f["prefix"], "--output", f["factor"]]
    execution = launch(h, "factor", command, TIME_CAP, [
        f[key] for key in ("factor", "packed", "row_order", "column_order", "row_lapack", "column_lapack")
    ])
    candidate = read(f["factor"])
    candidate_guard(d, candidate)
    require(input_binding(d) == bound, "accepted H2 provenance changed during factor stage")
    build_guard(manifest)
    publish(f["candidate"], {
        "status": "saved_H2_minor_candidate_awaiting_complete_identity",
        "preparation_manifest": small_record(f["manifest"]), "input_binding": bound,
        "candidate_factor": small_record(f["factor"]), "execution": execution,
        "native_wall_seconds_used": execution["wall_seconds"],
        "remaining_native_wall_seconds": TIME_CAP - execution["wall_seconds"],
        "candidate_rank": candidate["rank"], "rank_certified": False,
        "candidate_rank_below_target_still_requires_complete_identity": True,
        "refactor_on_failure": False,
    })
    print(json.dumps({"status": "candidate_awaiting_complete_identity",
                      "candidate_rank": candidate["rank"], "report": str(f["candidate"])}))


def check():
    f = paths()
    fresh(f["report"])
    h, manifest, d = prepared()
    bound = input_binding(d)
    prior = read(f["candidate"])
    require(prior["status"] == "saved_H2_minor_candidate_awaiting_complete_identity"
            and prior["preparation_manifest"] == small_record(f["manifest"])
            and prior["input_binding"] == bound and prior["rank_certified"] is False,
            "candidate receipt does not bind the accepted physical H2")
    candidate = p.certificate(prior["candidate_factor"])
    candidate_guard(d, candidate)
    r, s, n = candidate["rank"], d["minor_size"], d["source_size"]
    packed, rows, columns = (candidate[key] for key in ("factor", "row_order", "column_order"))
    remaining = TIME_CAP - prior["native_wall_seconds_used"]
    require(remaining == prior["remaining_native_wall_seconds"], "candidate time-budget receipt changed")
    require(shutil.disk_usage(UNIT).free >= resource(d)["minimum_free_before_stage_bytes"],
            "insufficient disk for complete residual and reserve")
    command = [
        manifest["binary"]["residual"]["path"], *common(d), "--rank", r,
        "--factor-input", packed["path"], "--factor-format", "float32-le-row-major",
        "--factor-sha256", packed["sha256"],
        "--row-order", rows["path"], "--row-order-sha256", rows["sha256"],
        "--column-order", columns["path"], "--column-order-sha256", columns["sha256"],
        "--row-panel", PANEL, "--column-tile", TILE,
        "--residual-output", f["residual"], "--output", f["check"],
    ]
    execution = launch(h, "check", command, remaining, [f["check"], f["residual"]])
    result = read(f["check"])
    require(result["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed")
            and result["prime"] == PRIME and result["rows"] == result["cols"] == s
            and result["input_rows"] == result["input_cols"] == n and result["claimed_rank"] == r
            and result["checked_entries"] == s * s and result["all_entries_checked"] is True
            and result["selection_mode"] == "explicit_ordered_indices"
            and result["source_selectors_present"] is True and result["source_selectors_injective"] is True
            and result["source_selector_order_preserved"] is True
            and result["all_expected_input_sha256_verified"] is True
            and result["input_sha256_verified_before_and_after"] is True
            and result["factor_sha256_verified_before_and_after"] is True
            and result["input_sha256"] == d["source"]["sha256"] and result["factor_sha256"] == packed["sha256"]
            and result["row_order_sha256"] == rows["sha256"] and result["column_order_sha256"] == columns["sha256"]
            and result["single_array_byte_cap"] == ARRAY_CAP and result["resident_byte_cap"] == RSS_CAP
            and result["peak_resident_bytes"] < RSS_CAP
            and result["exact_integer_dot_bound"] < result["exact_integer_limit"] == 1 << 53,
            "complete oracle does not bind the selected H2 factor identity")
    for key in ("selected_rows", "selected_columns"):
        require(result[f"{key}_sha256"] == d["selector"][key]["sha256"]
                and unit_path(result[f"{key}_path"]) == unit_path(d["selector"][key]["path"])
                and result[f"{key}_count"] == s and result[f"{key}_bound"] == n,
                "full oracle changed the prescribed source selector")
    residual = result["residual"]
    require(unit_path(residual["path"]) == f["residual"] and residual["rows"] == residual["cols"] == n
            and residual["records"] == result["nonzero_residual_count"]
            and residual["byte_count"] == 10 * residual["records"] <= resource(d)["maximum_complete_residual_bytes"]
            and residual["coordinate_order"] == "original source A rows and columns",
            "complete residual is not embedded in the original H2 coordinates")
    residual_path = verify(residual, content=False)
    # The explicit residual bound was checked above; hash this new output
    # only within the numerical stage, retaining any full failure stream.
    require(record(residual_path) == {"path": str(residual_path),
                                     "bytes": residual["byte_count"], "sha256": residual["sha256"]},
            "complete residual stream changed")
    exact = (result["status"] == "exact_factor_identity_verified"
             and result["factorization_verified"] is True and result["rank_certified_by_full_identity"] is True
             and result["certified_rank"] == r and result["nonzero_residual_count"] == 0
             and result["nonzero_u_diagonal_count"] == r and result["permutation_bijective"] is True
             and result["normalized_residue_valid"] is True)
    require(input_binding(d) == bound, "accepted H2 provenance changed during complete oracle")
    build_guard(manifest)
    combined = prior["native_wall_seconds_used"] + execution["wall_seconds"]
    require(combined < TIME_CAP, "combined numerical time allowance exceeded")
    full_minor = exact and r == s
    publish(f["report"], {
        "status": "saved_physical_H2_specified_minor_verified" if full_minor
                  else "saved_H2_minor_rank_certified_below_target" if exact else "saved_H2_minor_factor_identity_failed",
        "case": CASE, "prime": PRIME, "literal_old_character": d["literal_old_character"],
        "partner_case": d["partner_case"], "orbit": d["orbit"],
        "source_size": n, "specified_minor_size": s, "candidate_rank": r,
        "certified_minor_rank": r if exact else None, "specified_minor_nonsingular": full_minor,
        "physical_H2_rank_lower_bound": r if exact else None,
        "source_minor_determinant_mod_prime_in_new_local_order":
            result["ordered_pivot_minor_determinant_mod_prime"] if full_minor else None,
        "legacy_minor_determinant_assumed": False,
        "preparation_manifest": small_record(f["manifest"]), "input_binding": bound,
        "source_H2": d["source"], "source_selector": d["selector"],
        "local_factor_order": {"row_order": rows, "column_order": columns},
        "factor": packed, "candidate_stage": small_record(f["candidate"]),
        "native_full_residual": small_record(f["check"]),
        "checked_entries": result["checked_entries"], "nonzero_residual_count": result["nonzero_residual_count"],
        "complete_residual_stream": residual, "first_mismatch": result["first_mismatch"],
        "execution": execution, "combined_native_wall_seconds": combined,
        "combined_native_wall_time_limit_seconds": TIME_CAP,
        "source_selectors_distinct_from_local_factor_permutations": True,
        "original_H2_reused_without_conversion": True, "refactor_on_failure": False,
        "cohomology_bound_computed": False, "orbit_restored": False, "ledger_changed": False,
        "scope": "Only the prescribed minor rank of the exact saved physical H2; root derives any orbit consequence.",
    })
    print(json.dumps({"status": "specified_minor_verified" if full_minor
                      else "rank_below_target" if exact else "factor_identity_failed",
                      "certified_minor_rank": r if exact else None, "checked_entries": s * s,
                      "report": str(f["report"])}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, choices=tuple(CASE_INFO))
    parser.add_argument("--stage", required=True, choices=("prepare", "factor", "check"))
    parser.add_argument("--root-go", action="store_true")
    parser.add_argument("--operator", choices=("rank_engine_plan",))
    args = parser.parse_args()
    if args.stage != "prepare":
        require(args.root_go is True and args.operator == "rank_engine_plan",
                "numerical terminal stage requires --root-go --operator rank_engine_plan")
    ROOT_GO, OPERATOR = args.root_go, args.operator
    select_case(args.case)
    {"prepare": prepare, "factor": factor, "check": check}[args.stage]()
