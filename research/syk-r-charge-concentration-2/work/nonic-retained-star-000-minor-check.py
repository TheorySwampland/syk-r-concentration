"""Bind and certify the original ordered old000 S minor without recovering K.

    uv run --no-project python work/nonic-retained-star-000-minor-check.py --stage prepare
    uv run --no-project python work/nonic-retained-star-000-minor-check.py --stage factor
    uv run --no-project python work/nonic-retained-star-000-minor-check.py --stage check

Prepare reads bounded metadata and builds the frozen native implementations.
It never reads or hashes saved matrix bytes. Factor and check each have a
separate 300-second native allowance and require the accepted S predecessor.
Every valid candidate, including a deficient one, goes to the complete minor
identity. A launch record prevents any repeated factor or checker invocation.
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
PREFIX = "nonic-retained-star-000-minor"
HELPER = WORK / "nonic-retained-schur-minor-check.py"
HELPER_SHA = "e644f6be1b719d548d747e9fd801d56f8eef95c9c28ecf5bd10b08a25a8f5a4a"
ORIGINAL = WORK / "nonic-finite-case-000-schur-rank.json"
PREDECESSOR = WORK / "nonic-retained-star-000-schur-report.json"
PREDECESSOR_NATIVE = WORK / "nonic-retained-star-000-schur.json"
SOURCE_PATH = TMP / "nonic-finite-case-000-schur.f32"
SOURCE_SHA = "7eb9cb99537e7be88c16312155af61df1db5899e71ebde2ed8636cecc009d343"
N, M, PRIME = 10972, 10962, 251
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
SMALL_CAP, DISK_RESERVE = 16 << 20, 16 << 30
PANEL, TILE = 256, 1024
ENVIRONMENT = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
PREDECESSOR_CONTRACT = {
    "status": "retained_legacy_star_schur_verified",
    "prime": PRIME,
    "source_size": N,
    "saved_S_physical_provenance_established": True,
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def resolve(path):
    require(isinstance(path, (str, Path)), "artifact path is absent or invalid")
    value = Path(path)
    return (value if value.is_absolute() else UNIT / value).resolve()


def small_bytes(path):
    path = resolve(path)
    require(path.is_file() and path.stat().st_size <= SMALL_CAP,
            f"bounded source or metadata file is absent or too large: {path}")
    raw = path.read_bytes()
    require(len(raw) <= SMALL_CAP, f"bounded file grew while reading: {path}")
    return raw


def small_record(path):
    path = resolve(path)
    raw = small_bytes(path)
    return {"path": str(path), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def read(path):
    require(resolve(path).suffix == ".json", "JSON reader refuses non-JSON artifacts")
    return json.loads(small_bytes(path))


def verify_small(item):
    require(small_record(item["path"]) ==
            {key: item[key] for key in ("path", "bytes", "sha256")},
            "bounded source or metadata binding changed")


def stat_artifact(item):
    path = resolve(item["path"])
    count = item.get("byte_count", item.get("bytes"))
    require(path.is_file() and count is not None and path.stat().st_size == count,
            f"artifact size changed: {path}")
    return path


def helper():
    require(small_record(HELPER)["sha256"] == HELPER_SHA, "frozen dense adapter changed")
    spec = importlib.util.spec_from_file_location("old000_frozen_dense_helper", HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def paths():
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
    require(len(values) == count and all(type(v) is int and 0 <= v < bound for v in values)
            and len(set(values)) == count, "invalid ordered source selector")
    require(not permutation or sorted(values) == list(range(count)),
            "local factor order is not a complete mathematical gather permutation")
    return struct.pack(f"<{count}I", *values)


def shape():
    original = read(ORIGINAL)
    minor, source = original["minor"], original["matrix"]
    require(original["prime"] == PRIME and original["residual_dimension"] == N
            and minor["size"] == M and minor.get("index_base", 0) == 0
            and minor["order"] == "factorization_order_not_sorted",
            "original old000 ordered minor metadata changed")
    require(resolve(source["path"]) == SOURCE_PATH and source["sha256"] == SOURCE_SHA
            and source["format"] == "float32-le-row-major"
            and source["byte_count"] == 4 * N * N,
            "original saved old000 S descriptor changed")
    source = {"path": str(SOURCE_PATH), "sha256": SOURCE_SHA, "rows": N, "cols": N,
              "byte_count": 4 * N * N, "format": "float32-le-row-major"}
    stat_artifact(source)
    raw = {key: index_bytes(minor[old], M, N)
           for key, old in (("selected_rows", "row_index"), ("selected_columns", "column_index"))}
    selectors = {
        key: {"path": str(paths()[key]), "bytes": len(value),
              "sha256": hashlib.sha256(value).hexdigest(), "format": "uint32-le",
              "count": M, "source_dimension": N, "order": "given order, not sorted"}
        for key, value in raw.items()
    }
    return {
        "prime": PRIME, "source_size": N, "minor_size": M, "source_schur": source,
        "original_schur_metadata": small_record(ORIGINAL), "selector": selectors,
        "source_minor_identity": "M[i,j]=S[R[i],C[j]], preserving the original JSON order",
        "new_factor_identity": "S[R[P[i]],C[Q[j]]]=(L*Upper)[i,j] modulo 251",
        "local_factor_order_definition": "P/Q map factor indices to local M indices",
        "native_source_encoding": "integral little-endian float32 in [-125,250], normalized modulo 251",
        "legacy_rank_or_determinant_assumed": False,
        "predecessor_report_path": str(PREDECESSOR),
        "predecessor_native_path": str(PREDECESSOR_NATIVE),
        "predecessor_contract": PREDECESSOR_CONTRACT,
        "prepare_reads_or_hashes_matrix_bytes": False,
    }, raw


def resource():
    arrays = {
        "source_mapping": 4 * N * N, "minor_factor": 4 * M * M,
        "safe_factor_temporary": 4 * (M // 2) * M, "source_row_buffer": 4 * N,
        "L_panel": 8 * min(PANEL, M) * M, "U_tile": 8 * M * min(TILE, M),
        "product_panel": 8 * min(PANEL, M) * min(TILE, M),
        "index_and_IO_allowance": 64 * (2 * M + 2 * N) + (8 << 20),
    }
    peak = sum(arrays.values()) + (2 << 30)
    require(max(arrays.values()) < ARRAY_CAP and peak < RSS_CAP, "minor resource cap exceeded")
    outputs = 14 * M * M + 24 * M + (64 << 20)
    return {
        "array_bytes": arrays, "workspace_reserve_bytes": 2 << 30,
        "planned_peak_byte_bound": peak, "single_array_byte_cap": ARRAY_CAP,
        "measured_resident_byte_cap": RSS_CAP, "native_stage_time_limit_seconds": TIME_CAP,
        "full_identity_entry_count": M * M, "maximum_complete_residual_bytes": 10 * M * M,
        "new_binary_output_byte_bound": 14 * M * M + 24 * M,
        "output_and_metadata_allowance_bytes": outputs, "free_disk_reserve_bytes": DISK_RESERVE,
        "minimum_free_before_each_stage_bytes": outputs + DISK_RESERVE,
        "dense_integer_dot_bound": M * 250 * 250, "binary64_exact_limit": 1 << 53,
    }


def sources(h):
    result = h.source_record()
    for path in (Path(__file__), HELPER):
        result[str(path.resolve())] = small_record(path)
    return result


def build_guard(manifest):
    h = helper()
    require(sources(h) == manifest["source"], "minor implementation changed after preparation")
    for kind, binary in manifest["binary"].items():
        require(h.record(binary["path"]) ==
                {key: binary[key] for key in ("path", "bytes", "sha256")},
                "prepared native executable changed")
        verify_small(binary["receipt"])
        receipt = read(binary["receipt"]["path"])
        require(receipt["material"] == {"kind": kind, "source": manifest["source"],
                                        "toolchain": manifest["toolchain"]}
                and receipt["build_key_sha256"] == binary["build_key_sha256"],
                "native build receipt does not bind this source and toolchain")
    require(h.toolchain(("factor", "residual")) == manifest["toolchain"],
            "compiler, header, library, or runtime provenance changed")
    return h


def stage_marker(stage):
    return WORK / f"{PREFIX}-{stage}-launch.json"


def stage_lock(stage):
    return TMP / f"{PREFIX}-{stage}.lock"


def prepare():
    h, f = helper(), paths()
    h.fresh(*(path for key, path in f.items() if key != "prefix"))
    h.fresh(*(stage_marker(stage) for stage in ("factor", "check")),
            *(stage_lock(stage) for stage in ("prepare", "factor", "check")))
    require(not list(TMP.glob(PREFIX + "*")), "exclusive minor output prefix already exists")
    lock = stage_lock("prepare")
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "stage": "prepare"}) + "\n")
    try:
        d, raw = shape()
        src, chain = sources(h), h.toolchain(("factor", "residual"))
        binary = {kind: h.build(kind, src, chain) for kind in ("factor", "residual")}
        for key, value in raw.items():
            with f[key].open("xb") as stream:
                stream.write(value)
                stream.flush()
                os.fsync(stream.fileno())
            verify_small(d["selector"][key])
        h.publish(f["manifest"], {
            "status": "old000_specified_S_minor_prepared_not_certified", "binding": d,
            "source": src, "toolchain": chain, "binary": binary, "resource": resource(),
            "environment": ENVIRONMENT, "output": {key: str(value) for key, value in f.items()},
            "predecessor_required_before_native_launch": True,
            "source_selectors_distinct_from_local_factor_permutations": True,
            "every_valid_candidate_requires_complete_identity": True,
            "separate_native_stage_allowance_seconds": {"factor": TIME_CAP, "check": TIME_CAP},
            "native_run_started": False, "rank_or_orbit_claim": False,
            "kernel_recovery_performed": False,
        })
    finally:
        lock.unlink()
    print(json.dumps({"status": "prepared_not_certified", "manifest": str(f["manifest"]),
                      "minor_size": M, "native_run_started": False}))


def prepared():
    manifest = read(paths()["manifest"])
    d, _ = shape()
    require(manifest["status"] == "old000_specified_S_minor_prepared_not_certified"
            and manifest["binding"] == d and manifest["resource"] == resource()
            and manifest["environment"] == ENVIRONMENT,
            "prepared minor binding or resource plan changed")
    h = build_guard(manifest)
    for value in d["selector"].values():
        verify_small(value)
    return h, manifest, d


def predecessor_binding(d):
    """Bind the root's accepted physical-S report without replaying its proof."""
    report = read(PREDECESSOR)
    require(all(report.get(key) == value for key, value in PREDECESSOR_CONTRACT.items()),
            "accepted old000 physical S predecessor is required before a native minor launch")
    require(report["source_schur"] == d["source_schur"]
            and resolve(report["native_result"]["path"]) == PREDECESSOR_NATIVE,
            "predecessor certifies another saved S or native result")
    for key in ("native_result", "preparation_manifest"):
        require(resolve(report[key]["path"]).suffix == ".json",
                "predecessor evidence must be bounded JSON metadata")
        verify_small(report[key])
    stat_artifact(d["source_schur"])
    return {"report": small_record(PREDECESSOR), "native_result": report["native_result"],
            "preparation_manifest": report["preparation_manifest"],
            "source_schur": d["source_schur"], "proof_replayed": False}


def common(d):
    out = ["--rows", M, "--cols", M, "--input-rows", N, "--input-cols", N, "--prime", PRIME,
           "--input", d["source_schur"]["path"], "--input-sha256", d["source_schur"]["sha256"]]
    for key, flag in (("selected_rows", "selected-rows"), ("selected_columns", "selected-columns")):
        out.extend([f"--{flag}", d["selector"][key]["path"],
                    f"--{flag}-sha256", d["selector"][key]["sha256"]])
    return out


def disk_guard():
    require(shutil.disk_usage(UNIT).free >= resource()["minimum_free_before_each_stage_bytes"],
            "insufficient disk for factor, every residual entry, metadata, and a 16 GiB reserve")


def launch(h, stage, command, outputs):
    marker, lock = stage_marker(stage), stage_lock(stage)
    logs = [TMP / f"{PREFIX}-{stage}.{suffix}" for suffix in ("stdout", "stderr")]
    h.fresh(marker, lock, *logs, *outputs)
    disk_guard()
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "stage": stage}) + "\n")
    try:
        h.publish(marker, {
            "status": "launch_requested_no_repeat", "stage": stage, "pid": os.getpid(),
            "command": list(map(str, command)), "manifest": small_record(paths()["manifest"]),
            "native_stage_time_limit_seconds": TIME_CAP,
            "partial_output_preserved": True, "retry_or_refactor_allowed": False,
        })
        h.h.PREFIX = PREFIX
        execution = h.h.bounded_run(command, stage, time.monotonic() + TIME_CAP)
        require(execution["wall_seconds"] < TIME_CAP, "native stage exceeded its 300-second allowance")
        return {**execution, "launch": small_record(marker)}
    finally:
        lock.unlink()


def candidate_guard(d, candidate):
    f = paths()
    require(candidate["status"] == "candidate_factor_saved" and candidate["prime"] == PRIME
            and candidate["rows"] == candidate["cols"] == M
            and candidate["input_rows"] == candidate["input_cols"] == N
            and candidate["input_sha256"] == d["source_schur"]["sha256"]
            and resolve(candidate["input_path"]) == SOURCE_PATH
            and candidate["input_sha256_verified"] is True and candidate["input_entry_count"] == N * N
            and candidate["rank_certified"] is False and candidate["all_entry_residual_pending"] is True
            and type(candidate["rank"]) is int and 0 <= candidate["rank"] <= M
            and candidate["entry_function"] == "FFPACK::_PLUQ_nonic_safe_st"
            and candidate["direct_unique_recursive_entry"] is True
            and candidate["basecase_threshold"] == 256
            and candidate["single_array_byte_cap"] == ARRAY_CAP
            and candidate["measured_resident_byte_cap"] == RSS_CAP
            and candidate["planned_peak_bytes"] < RSS_CAP
            and candidate["peak_resident_bytes"] < RSS_CAP
            and candidate["factor_order_coordinate_system"] == "local working-matrix rows and columns",
            "candidate does not bind the original prescribed old000 S minor")
    for key in ("selected_rows", "selected_columns"):
        value, expected = candidate[key], d["selector"][key]
        require(value["implicit_identity"] is False and value["injective"] is True
                and value["given_order_preserved"] is True and value["length"] == M
                and value["source_dimension"] == N and value["format"] == "uint32-le"
                and resolve(value["path"]) == resolve(expected["path"])
                and value["sha256"] == expected["sha256"],
                "candidate changed the original ordered source selector")
        verify_small(expected)
    for key in ("row_order", "column_order", "row_lapack", "column_lapack"):
        value = candidate[key]
        require(resolve(value["path"]) == f[key] and value["byte_count"] == 4 * M
                and value["format"] == "uint32-le", "candidate factor-order output changed")
        raw = small_bytes(value["path"])
        require(hashlib.sha256(raw).hexdigest() == value["sha256"], "candidate factor-order hash changed")
        if key in ("row_order", "column_order"):
            index_bytes(list(struct.unpack(f"<{M}I", raw)), M, M, permutation=True)
    packed = candidate["factor"]
    require(resolve(packed["path"]) == f["packed"]
            and packed["rows"] == packed["cols"] == M and packed["byte_count"] == 4 * M * M
            and packed["format"] == "float32-le-row-major", "candidate packed-factor shape changed")
    stat_artifact(packed)  # The checker hashes the large factor during its own input pass.


def factor():
    f = paths()
    h, manifest, d = prepared()
    h.fresh(f["candidate"])
    bound = predecessor_binding(d)
    command = [manifest["binary"]["factor"]["path"], *common(d),
               "--artifact-prefix", f["prefix"], "--output", f["factor"]]
    execution = launch(h, "factor", command, [
        f[key] for key in ("factor", "packed", "row_order", "column_order", "row_lapack", "column_lapack")
    ])
    candidate = read(f["factor"])
    candidate_guard(d, candidate)
    require(predecessor_binding(d) == bound, "accepted S predecessor changed during factor stage")
    build_guard(manifest)
    h.publish(f["candidate"], {
        "status": "old000_S_minor_candidate_awaiting_complete_identity",
        "preparation_manifest": small_record(f["manifest"]), "predecessor": bound,
        "candidate_factor": small_record(f["factor"]), "execution": execution,
        "candidate_rank": candidate["rank"], "rank_certified": False,
        "candidate_rank_below_target_still_requires_complete_identity": True,
        "factorization_invocation_count": 1, "refactor_on_failure": False,
        "checker_has_separate_native_allowance_seconds": TIME_CAP,
    })
    print(json.dumps({"status": "candidate_awaiting_complete_identity",
                      "candidate_rank": candidate["rank"], "receipt": str(f["candidate"])}))


def check():
    f = paths()
    h, manifest, d = prepared()
    h.fresh(f["report"])
    bound = predecessor_binding(d)
    prior = read(f["candidate"])
    require(prior["status"] == "old000_S_minor_candidate_awaiting_complete_identity"
            and prior["preparation_manifest"] == small_record(f["manifest"])
            and prior["predecessor"] == bound and prior["rank_certified"] is False
            and prior["factorization_invocation_count"] == 1,
            "candidate receipt does not bind the accepted old000 S")
    verify_small(prior["candidate_factor"])
    candidate = read(prior["candidate_factor"]["path"])
    candidate_guard(d, candidate)
    rank = candidate["rank"]
    packed, rows, columns = (candidate[key] for key in ("factor", "row_order", "column_order"))
    command = [
        manifest["binary"]["residual"]["path"], *common(d), "--rank", rank,
        "--factor-input", packed["path"], "--factor-format", "float32-le-row-major",
        "--factor-sha256", packed["sha256"],
        "--row-order", rows["path"], "--row-order-sha256", rows["sha256"],
        "--column-order", columns["path"], "--column-order-sha256", columns["sha256"],
        "--row-panel", PANEL, "--column-tile", TILE,
        "--residual-output", f["residual"], "--output", f["check"],
    ]
    execution = launch(h, "check", command, [f["check"], f["residual"]])
    result = read(f["check"])
    require(result["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed")
            and result["prime"] == PRIME and result["rows"] == result["cols"] == M
            and result["input_rows"] == result["input_cols"] == N and result["claimed_rank"] == rank
            and result["checked_entries"] == M * M and result["all_entries_checked"] is True
            and result["selection_mode"] == "explicit_ordered_indices"
            and result["source_selectors_present"] is True and result["source_selectors_injective"] is True
            and result["source_selector_order_preserved"] is True
            and result["all_expected_input_sha256_verified"] is True
            and result["input_sha256_verified_before_and_after"] is True
            and result["factor_sha256_verified_before_and_after"] is True
            and result["input_sha256"] == SOURCE_SHA and result["factor_sha256"] == packed["sha256"]
            and result["row_order_sha256"] == rows["sha256"]
            and result["column_order_sha256"] == columns["sha256"]
            and result["single_array_byte_cap"] == ARRAY_CAP and result["resident_byte_cap"] == RSS_CAP
            and result["peak_resident_bytes"] < RSS_CAP
            and result["planned_peak_with_workspace_reserve_bytes"] < RSS_CAP
            and result["exact_integer_dot_bound"] < result["exact_integer_limit"] == 1 << 53
            and result["full_L_allocated"] is False and result["full_U_allocated"] is False,
            "checker output does not bind the complete prescribed old000 minor identity")
    for key in ("selected_rows", "selected_columns"):
        require(result[f"{key}_sha256"] == d["selector"][key]["sha256"]
                and resolve(result[f"{key}_path"]) == paths()[key]
                and result[f"{key}_count"] == M and result[f"{key}_bound"] == N,
                "checker changed the prescribed source selector")
    residual = result["residual"]
    require(resolve(residual["path"]) == f["residual"]
            and residual["rows"] == residual["cols"] == N
            and residual["records"] == result["nonzero_residual_count"]
            and residual["byte_count"] == 10 * residual["records"]
            <= resource()["maximum_complete_residual_bytes"]
            and residual["coordinate_order"] == "original source A rows and columns",
            "complete residual is not embedded in the original saved S coordinates")
    stat_artifact(residual)  # Native hashes the full residual as it writes it.
    exact = (result["factorization_verified"] is True
             and result["rank_certified_by_full_identity"] is True
             and result["certified_rank"] == rank and result["nonzero_residual_count"] == 0
             and result["nonzero_u_diagonal_count"] == rank
             and result["permutation_bijective"] is True
             and result["normalized_residue_valid"] is True)
    require(predecessor_binding(d) == bound, "accepted S predecessor changed during complete checker")
    build_guard(manifest)
    full_minor = exact and rank == M
    status = ("old000_specified_S_minor_verified" if full_minor
              else "old000_specified_S_minor_rank_certified_below_target" if exact
              else "old000_specified_S_minor_factor_identity_failed")
    h.publish(f["report"], {
        "status": status, "prime": PRIME, "source_size": N, "specified_minor_size": M,
        "candidate_rank": rank, "certified_minor_rank": rank if exact else None,
        "specified_minor_nonsingular": full_minor, "physical_S_rank_lower_bound": rank if exact else None,
        "full_factor_identity_passed": exact, "legacy_rank_or_determinant_assumed": False,
        "preparation_manifest": small_record(f["manifest"]), "predecessor": bound,
        "source_schur": d["source_schur"], "source_selector": d["selector"],
        "local_factor_order": {"row_order": rows, "column_order": columns},
        "raw_lapack_order": {key: candidate[key] for key in ("row_lapack", "column_lapack")},
        "factor": packed, "candidate_stage": small_record(f["candidate"]),
        "native_full_residual": small_record(f["check"]), "checked_entries": result["checked_entries"],
        "nonzero_residual_count": result["nonzero_residual_count"],
        "complete_residual_stream": residual, "first_mismatch": result["first_mismatch"],
        "execution": execution, "factorization_invocation_count": 1, "checker_invocation_count": 1,
        "separate_native_stage_allowance_seconds": {"factor": TIME_CAP, "check": TIME_CAP},
        "source_selectors_distinct_from_local_factor_permutations": True,
        "original_S_reused_without_conversion": True, "refactor_on_failure": False,
        "kernel_recovery_performed": False, "cohomology_bound_computed": False,
        "orbit_restored": False, "ledger_changed": False,
        "scope": "Only the original specified ordered minor of the accepted saved physical old000 S.",
    })
    print(json.dumps({"status": status, "certified_minor_rank": rank if exact else None,
                      "checked_entries": M * M, "report": str(f["report"])}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True, choices=("prepare", "factor", "check"))
    args = parser.parse_args()
    {"prepare": prepare, "factor": factor, "check": check}[args.stage]()
