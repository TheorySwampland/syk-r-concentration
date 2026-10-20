"""Adopt the existing 050 safe B factor and launch its one full identity check.

    uv run --no-project python <this.py> --stage check

This entry never prepares, constructs, factors, solves, or retries a matrix.
It accepts any valid candidate rank from zero through 14220. A deficient rank
is certified only after the same complete independent identity check succeeds.
"""

import argparse
from datetime import datetime, timezone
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
UNIT = WORK.parent
A = UNIT / "tmp/undecic-pilot-050"
J = WORK / "undecic-pilot-050"
ROWS, COLS, PRIME, SEED = 14220, 27365, 251, 202610200351211251
ENTRIES = 389130300
DISK_GATE = 24846511688
CHECKER_SHA = "52e13029a7185d3edaa7fb95dda088cb4898a69428e86f4ec7e21199b8b3bfe2"
CHECKER_CPP_SHA = "827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321"
FROZEN_SOURCE = {
    "undecic-star-prepare.py": "2519cad7ad4fb82ab46abe8dd525ae0de65a4fb74631eece8fd3087fc589ca07",
    "undecic-wall-stream.cpp": "9cce88f493547af162e02633c8899bb21cc6bed5073b58a5047f8565652ce76f",
    "undecic-wall-stream.py": "23d25b36994aa491286489ef4816e36b5969127443e2437d2f861217147d09a9",
}
SPEC = importlib.util.spec_from_file_location("undecic_safe_backend", WORK / "undecic-safe-backend.py")
b = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(b)


def path(prefix, suffix):
    return prefix.with_name(prefix.name + suffix)


PREP = path(A, "-manifest.json")
CONSTRUCTION = path(J, "-B-construction.json")
RANK = path(J, "-B-rank.json")
FACTOR = path(A, "-B-factor.f32")
INPUT = path(A, "-B.bin")
CHECK = path(J, "-B-factor-identity.json")
RESIDUAL = path(A, "-B-factor-residual.bin")
LAUNCH = path(J, "-B-check-launch.json")
STAGE = path(J, "-B-check-stage.json")
CERTIFICATE = path(J, "-B-certificate.json")
ROW_ORDER = path(A, "-row-order.u32")
COLUMN_ORDER = path(A, "-column-order.u32")


def now():
    return datetime.now(timezone.utc).isoformat()


def publish_once(destination, value):
    """Exclusive durable creation also blocks a retry after an interrupted write."""
    with Path(destination).open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def verify(item, expected_path=None, hash_contents=True):
    actual = Path(item["path"]).resolve()
    if expected_path is not None:
        b.require(actual == Path(expected_path).resolve(), f"unexpected artifact path: {actual}")
    count = item.get("byte_count", item.get("bytes"))
    b.require(count is not None and actual.stat().st_size == count,
              f"artifact byte count changed: {actual}")
    if hash_contents:
        b.require(b.digest(actual) == item["sha256"], f"artifact digest changed: {actual}")
    return actual


def parent_input():
    prep, prep_hash = b.read_json(PREP)
    expected = {
        "schema": "undecic-star-preparation-v1", "type_label": "050",
        "type": [0, 5, 0], "prime": PRIME, "seed": SEED,
        "ambient_dimension": 35, "coordinate_count": 35,
        "source_degree": 12, "coefficient_degree": 11, "star_coordinate": 1,
        "source_old_character": [4681, 0], "source_dimension": 41585,
        "row_count": ROWS, "column_count": COLS, "coefficient_space_dimension": 23320,
    }
    b.require(all(prep.get(key) == value for key, value in expected.items()),
              "preparation differs from the one authorized 050 pilot")
    for name, expected_hash in FROZEN_SOURCE.items():
        b.require(b.digest(WORK / name) == expected_hash, f"frozen source changed: {name}")
    names = {
        "coefficient_json": "-coefficient.json", "coefficient_binary": "-coefficient.bin",
        "source_mask": "-source-mask.bin", "row_mask": "-row-mask.bin",
        "column_mask": "-column-mask.bin",
    }
    for name, suffix in names.items():
        verify(prep["file"][name], path(A, suffix))
    for category in ("source_file", "input_file"):
        for item in prep[category].values():
            verify(item)
    construction, construction_hash = b.read_json(CONSTRUCTION)
    required = {
        "status": "exact physical pairing generated", "mode": "B",
        "ambient": 35, "source_degree": 12, "coefficient_degree": 11,
        "coordinate": 1, "prime": PRIME, "rows": ROWS, "columns": COLS,
        "row_count": ROWS, "column_count": COLS, "coefficient_records": 23320,
        "outside_row_basis": 0,
    }
    b.require(all(construction.get(key) == value for key, value in required.items()),
              "construction report is not the authorized complete physical B")
    b.require(construction["preparation"]["sha256"] == prep_hash
              and Path(construction["preparation"]["path"]).resolve() == PREP.resolve()
              and construction["preparation"]["manifest"] == prep,
              "construction preparation chain differs from the retained manifest")
    b.require(construction["process"]["returncode"] == 0
              and construction["process"]["stop_reason"] is None,
              "construction stage did not complete")
    for key, source in (
        ("constructor_cpp_sha256", "undecic-wall-stream.cpp"),
        ("constructor_wrapper_sha256", "undecic-wall-stream.py"),
        ("preparation_script_sha256", "undecic-star-prepare.py"),
    ):
        b.require(construction[key] == FROZEN_SOURCE[source], f"construction {key} mismatch")
    for name, digest in construction["source_sha256"].items():
        b.require(b.digest(WORK / name) == digest, f"construction source changed: {name}")
    for name, digest in construction["original_nonic_source_sha256"].items():
        b.require(b.digest(WORK / name) == digest, f"constructor origin changed: {name}")
    for constructor_key, prepare_key, field in (
        ("coefficient", "coefficient_binary", "coefficient_sha256"),
        ("row_basis", "row_mask", "row_basis_sha256"),
        ("column_basis", "column_mask", "column_basis_sha256"),
    ):
        item = construction["input"][constructor_key]
        verify(item, prep["file"][prepare_key]["path"])
        b.require(item["sha256"] == prep["file"][prepare_key]["sha256"] == construction[field],
                  f"construction {field} is not the literal preparation artifact")
    verify(construction["build"]["executable"], construction["command"][0])
    verify(construction["output"], INPUT)
    b.require(construction["output_sha256"] == construction["output"]["sha256"]
              and construction["matrix_bytes"] == construction["output"]["bytes"]
              and construction["matrix_bytes"] == 10 * construction["nonzero_records"],
              "physical B byte count or digest is inconsistent")
    result = {
        "preparation_manifest": b.record(PREP),
        "construction_report": b.record(CONSTRUCTION),
        "literal_input": prep["file"],
        "preparation_source": prep["source_file"],
        "preparation_dependency": prep["input_file"],
        "constructor_executable": construction["build"]["executable"],
        "constructor_source": {name: b.record(WORK / name) for name in FROZEN_SOURCE},
        "physical_B": b.record(INPUT),
    }
    preparation_run = path(J, "-preparation-run.json")
    if preparation_run.exists():
        result["external_preparation_run"] = b.record(preparation_run)
    return construction, result


def candidate(construction):
    rank, _ = b.read_json(RANK)
    b.require((rank["rows"], rank["cols"], rank["prime"]) == (ROWS, COLS, PRIME)
              and type(rank["rank"]) is int and 0 <= rank["rank"] <= ROWS,
              "candidate rank or dimensions are invalid")
    manifest = b.build_manifest("rank")
    _, executable = b.verify_cached_engine(manifest)
    factor_path = b.validate_parent(rank, manifest, executable)
    b.require(factor_path == FACTOR.resolve(), "candidate factor path is not the fixed pilot artifact")
    b.require(Path(rank["input_path"]).resolve() == INPUT.resolve()
              and rank["input_sha256"] == construction["output_sha256"],
              "candidate factor is not for the constructed physical B")
    expected_metadata = {
        "coefficient_seed": str(SEED),
        "constructor_sha256": construction["constructor_cpp_sha256"],
        "coefficient_sha256": construction["coefficient_sha256"],
        "row_basis_sha256": construction["row_basis_sha256"],
        "column_basis_sha256": construction["column_basis_sha256"],
    }
    b.require(all(rank["metadata"].get(key) == value for key, value in expected_metadata.items()),
              "candidate factor metadata does not bind the physical coefficient and bases")
    b.require(rank["runtime"]["returncode"] == 0
              and rank["runtime"]["process_limit_seconds"] <= 300
              and rank["runtime"]["process_peak_byte_cap"] <= 8 << 30
              and rank["peak_resident_bytes"] < 8 << 30,
              "candidate factor stage failed or violated its resource budget")
    return rank, {
        "origin": "adopt_external_safe_rank",
        "rank_certificate": b.record(RANK),
        "factor": rank["factorization"],
        "safe_pluq_trace": rank["pluq_trace"],
        "safe_executable": executable,
        "safe_build_cache_key": manifest["cache_key_sha256"],
        "safe_source": manifest["code"],
        "native_runtime": rank["runtime"],
        "native_peak_resident_bytes": rank["peak_resident_bytes"],
        "factor_contents_hash_check": "independent checker verifies before and after full identity",
    }


def checker():
    manifest_path = WORK / "nonic-pluq-safe-full-manifest.json"
    manifest, _ = b.read_json(manifest_path)
    source, executable = manifest["code"]["residual"], manifest["binary"]["residual"]
    b.require(source["sha256"] == CHECKER_CPP_SHA and executable["sha256"] == CHECKER_SHA,
              "checker identity differs from the authorized retained generic checker")
    verify(source, WORK / "nonic-pluq-safe-full-residual-engine.cpp")
    verify(executable)
    return executable["path"], {
        "manifest": b.record(manifest_path),
        "source": source, "executable": executable,
        "build_command": manifest["build_command"]["residual"],
        "compiler": manifest["compiler"], "compiler_flags": manifest["compiler_flags"],
        "scope": "generic rectangular full identity; the historical fixed-case runner is not invoked",
    }


def order_record(destination, order):
    contents = b"".join(struct.pack("<I", value) for value in order)
    return contents, {
        "path": str(destination.resolve()),
        "sha256": hashlib.sha256(contents).hexdigest(),
        "byte_count": len(contents), "format": "uint32-le",
    }


def check_once():
    outputs = (LAUNCH, STAGE, CERTIFICATE, CHECK, RESIDUAL, ROW_ORDER, COLUMN_ORDER)
    b.fresh(*outputs)
    construction, inputs = parent_input()
    rank, adopted = candidate(construction)
    checker_path, checker_record = checker()
    free = shutil.disk_usage(UNIT).free
    b.require(free >= DISK_GATE, "free disk does not meet the fixed 24846511688-byte pilot guard")
    row_bytes, row_record = order_record(ROW_ORDER, rank["factorization"]["row_order"])
    column_bytes, column_record = order_record(COLUMN_ORDER, rank["factorization"]["column_order"])
    command = [
        checker_path, "--rows", str(ROWS), "--cols", str(COLS), "--rank", str(rank["rank"]),
        "--prime", "251", "--factor-input", str(FACTOR.resolve()),
        "--factor-format", "float32-le-row-major",
        "--factor-sha256", rank["factorization"]["sha256"],
        "--input", str(INPUT.resolve()), "--input-sha256", rank["input_sha256"],
        "--row-order", str(ROW_ORDER.resolve()), "--row-order-sha256", row_record["sha256"],
        "--column-order", str(COLUMN_ORDER.resolve()),
        "--column-order-sha256", column_record["sha256"],
        "--row-panel", "256", "--column-tile", "1024",
        "--residual-output", str(RESIDUAL.resolve()), "--output", str(CHECK.resolve()),
    ]
    marker = {
        "status": "one_independent_B_check_launch_reserved",
        "stage": "check", "created_utc": now(),
        "type": "050", "rows": ROWS, "cols": COLS, "prime": PRIME, "seed": SEED,
        "candidate_rank": rank["rank"], "adoption": adopted, "physical_input": inputs,
        "checker": checker_record, "command": command,
        "row_order": row_record, "column_order": column_record,
        "pilot_wrapper": b.record(__file__),
        "helper": b.record(WORK / "undecic-safe-backend.py"),
        "free_disk_bytes_at_launch": free, "free_disk_required_bytes": DISK_GATE,
        "process_limit_seconds": 300, "process_peak_byte_cap": 8 << 30,
        "single_array_byte_cap": 3 << 30,
        "no_retry": True, "no_refactor": True,
        "deficient_candidate_policy": "perform the same full identity before certifying its rank",
    }
    # This never-overwritten marker is committed before permutation output or
    # native launch. An interrupted/failed attempt is not eligible for a retry.
    publish_once(LAUNCH, marker)
    runtime = None
    check = None
    failure = None
    try:
        for destination, contents in ((ROW_ORDER, row_bytes), (COLUMN_ORDER, column_bytes)):
            with destination.open("xb") as stream:
                stream.write(contents)
                stream.flush()
                os.fsync(stream.fileno())
        bounded = b.bounded_runtime()
        try:
            runtime = bounded.run_limited(command, b.environment(), timeout=300, peak_bytes=8 << 30)
        except bounded.StageLimitError as error:
            runtime = error.report
            raise RuntimeError(str(error)) from error
        b.require(runtime["returncode"] == 0, "independent checker exited unsuccessfully")
        check, _ = b.read_json(CHECK)
        b.require(check["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed")
                  and (check["rows"], check["cols"], check["prime"], check["claimed_rank"])
                  == (ROWS, COLS, PRIME, rank["rank"])
                  and check["all_entries_checked"] is True and check["checked_entries"] == ENTRIES,
                  "checker did not complete the specified 389130300-entry comparison")
        for key in ("permutation_bijective", "normalized_residue_valid",
                    "factor_finite_integral_balanced_verified", "input_canonical_residue_verified",
                    "factor_sha256_verified_before_and_after", "all_four_expected_sha256_verified",
                    "product_finite_integer_bound_verified"):
            b.require(check[key] is True, f"checker contract failed: {key}")
        b.require(check["nonzero_u_diagonal_count"] == rank["rank"]
                  and check["ordered_pivot_minor_determinant_mod_prime"]
                  == rank["minor"]["determinant_mod_prime"],
                  "independent pivot count or ordered determinant differs from the candidate")
        b.require(check["factor_sha256"] == rank["factorization"]["sha256"]
                  and check["input_sha256"] == rank["input_sha256"]
                  and check["row_order_sha256"] == row_record["sha256"]
                  and check["column_order_sha256"] == column_record["sha256"],
                  "checker input/permutation hash binding differs from the reserved launch")
        b.require(check["exact_integer_dot_bound"] == rank["rank"] * 250 * 250
                  and check["exact_integer_dot_bound"] < 1 << 53
                  and check["peak_resident_bytes"] < 8 << 30,
                  "checker arithmetic or memory bound failed")
        verify(check["residual"], RESIDUAL)
        b.require(check["residual"]["records"] == check["nonzero_residual_count"]
                  and check["residual"]["byte_count"] == 10 * check["nonzero_residual_count"],
                  "full residual stream size/count is inconsistent")
        verify(row_record, ROW_ORDER)
        verify(column_record, COLUMN_ORDER)
        for item in (marker["pilot_wrapper"], marker["helper"], adopted["rank_certificate"],
                     inputs["preparation_manifest"], inputs["construction_report"],
                     checker_record["source"], checker_record["executable"]):
            verify(item)
    except Exception as error:
        failure = str(error)
    exact = bool(check is not None and failure is None
                 and check["status"] == "exact_factor_identity_verified"
                 and check["nonzero_residual_count"] == 0
                 and check["factorization_verified"] is True
                 and check["rank_certified_by_full_identity"] is True
                 and check["certified_rank"] == rank["rank"])
    full_row = exact and rank["rank"] == ROWS
    retained = {}
    for label, destination in (
        ("checker_report", CHECK), ("complete_residual_stream", RESIDUAL),
        ("row_order", ROW_ORDER), ("column_order", COLUMN_ORDER),
    ):
        if destination.exists():
            retained[label] = b.record(destination)
    stage = {
        "status": "completed" if failure is None else "incomplete_or_invalid",
        "completed_utc": now(), "launch": b.record(LAUNCH),
        "command": command, "runtime": runtime, "failure": failure,
        "retained_artifact": retained, "exact_rank_certified": exact,
        "native_peak_resident_bytes": check.get("peak_resident_bytes") if check else None,
        "no_retry": True,
    }
    publish_once(STAGE, stage)
    envelope = {
        "status": ("accepted" if full_row else "exact_rank_certified_direct_star_stopped"
                   if exact else "independent_B_check_not_accepted"),
        "accepted": full_row, "exact_rank_certified": exact,
        "full_row_rank": full_row, "direct_star_stopped": not full_row,
        "scope": "only the literal undecic 050 physical B; no solve, Schur or wall-rank claim",
        "type": "050", "rows": ROWS, "cols": COLS, "prime": PRIME, "seed": SEED,
        "candidate_rank": rank["rank"], "certified_rank": rank["rank"] if exact else None,
        "left_nullity": ROWS - rank["rank"] if exact else None,
        "right_nullity": COLS - rank["rank"] if exact else None,
        "checked_entries": check.get("checked_entries") if check else None,
        "nonzero_residual_count": check.get("nonzero_residual_count") if check else None,
        "physical_input": inputs, "adopted_candidate": adopted,
        "checker": checker_record, "launch": b.record(LAUNCH), "stage": b.record(STAGE),
        "retained_artifact": retained, "command": command, "runtime": runtime,
        "failure": failure,
        "rank_argument": "bijective gather orders, full B[P,Q]=LU identity, unit L and nonzero U pivots",
        "no_refactor": True, "no_retry": True,
    }
    publish_once(CERTIFICATE, envelope)
    print(json.dumps({
        "status": envelope["status"], "certificate": str(CERTIFICATE),
        "candidate_rank": rank["rank"], "exact_rank_certified": exact,
        "full_row_rank": full_row, "direct_star_stopped": not full_row,
    }, indent=2))
    if not exact:
        raise SystemExit(failure or "independent B identity failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("check",), required=True)
    parser.parse_args()
    check_once()


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-pilot-050: {error}") from error
