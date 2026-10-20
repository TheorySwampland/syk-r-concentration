"""Check the already-saved H2 factor once; never refactor or overwrite evidence.

    uv run --no-project python work/nonic-mixed-compatible-27-rank-adopt.py --stage run
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import struct
import time


WORK = Path(__file__).resolve().parent
PREFIX = "nonic-mixed-compatible-27-rank-adoption"
WRAPPER = WORK / "nonic-mixed-compatible-27-certified.py"
WRAPPER_HASH = "791f88cc0d2daa8cf5a556c893ffb02de1014078a8e12a38c234b007df9f0db7"
assert hashlib.sha256(WRAPPER.read_bytes()).hexdigest() == WRAPPER_HASH
spec = importlib.util.spec_from_file_location("closed_compatible_pipeline", WRAPPER)
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
h = w.h
N, PRIME = 744, 251
MANIFEST_HASH = "c205b38afc67bfc716600cc9eaef3b65b954d6d045f6910e1bb2b866c7d98612"
VERIFY_HASH = "819ec5ff728bd7ebe269491182a893e5966ab49c2b5fa03590b3c4c95bb10a96"
FACTOR_JSON_HASH = "dc6bfe326a2244cdf7bc49cc53ddafc1b5db719606978b85f743056552a8e721"


def run():
    native_path = WORK / f"{PREFIX}-residual.json"
    report_path = WORK / f"{PREFIX}-report.json"
    residual_path = w.TMP / f"{PREFIX}-residual.bin"
    lock = w.TMP / f"{PREFIX}.lock"
    h.fresh(native_path, report_path, residual_path, lock)
    for filename, digest in (
        ("nonic-mixed-compatible-27-certified-manifest.json", MANIFEST_HASH),
        ("nonic-mixed-compatible-27-certified-verify-report.json", VERIFY_HASH),
        ("nonic-mixed-compatible-27-certified-rank-factor-native.json", FACTOR_JSON_HASH),
    ):
        h.require(h.sha(WORK / filename) == digest, f"closed record changed: {filename}")
    manifest = w.preflight()
    verified = w.predecessor("verify", "physical_solve_and_second_order_form_verified")
    factor_path = WORK / "nonic-mixed-compatible-27-certified-rank-factor-native.json"
    factor = h.read(factor_path)
    form, rank = verified["h2"], factor["rank"]
    h.require(factor["status"] == "candidate_factor_saved" and factor["prime"] == PRIME
              and factor["rows"] == factor["cols"] == factor["input_rows"] == factor["input_cols"] == N
              and type(rank) is int and 0 <= rank <= N
              and factor["rank_certified"] is False and factor["all_entry_residual_pending"] is True
              and factor["input_sha256"] == form["sha256"]
              and h.resolve(factor["input_path"]).resolve() == h.resolve(form["path"]).resolve(),
              "saved candidate is not the verified full H2 factor")
    identity_hash = hashlib.sha256(struct.pack(f"<{N}I", *range(N))).hexdigest()
    for name in ("selected_rows", "selected_columns"):
        selector = factor[name]
        h.require(selector["path"] is None and selector["implicit_identity"] is True
                  and selector["injective"] is True and selector["given_order_preserved"] is True
                  and selector["format"] == "uint32-le"
                  and selector["length"] == selector["source_dimension"] == N
                  and selector["sha256"] == identity_hash, "invalid implicit full-source selector")
    # These four descriptors have real paths. Never recursively inspect null selectors.
    h.inspect([form, factor["factor"], factor["row_order"], factor["column_order"]])
    w.shape(factor["factor"], N, N)
    for name in ("row_order", "column_order"):
        order = factor[name]
        values = h.index(order, N)
        h.require(order["format"] == "uint32-le"
                  and order["byte_count"] == 4 * N and sorted(values) == list(range(N)),
                  "saved factor order is not a mathematical permutation")
    common = ["--rows", N, "--cols", N, "--input-rows", N, "--input-cols", N,
              "--prime", PRIME, "--input", form["path"], "--input-sha256", form["sha256"]]
    command = [manifest["binary"]["residual"]["path"], *common, "--rank", rank,
               "--factor-input", factor["factor"]["path"], "--factor-format", "float32-le-row-major",
               "--factor-sha256", factor["factor"]["sha256"],
               *w.hashed("row-order", factor["row_order"]),
               *w.hashed("column-order", factor["column_order"]),
               "--row-panel", 256, "--column-tile", 1024,
               "--residual-output", residual_path, "--output", native_path]
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "stage": "saved-factor-full-oracle"}) + "\n")
    start = time.monotonic()
    h.PREFIX = PREFIX
    try:
        execution = h.bounded_run(command, "check", start + 300)
        result = h.read(native_path)
        h.inspect(result["residual"])
        h.require(result["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed")
                  and result["rows"] == result["cols"] == result["input_rows"] == result["input_cols"] == N
                  and result["claimed_rank"] == rank and result["input_sha256"] == form["sha256"]
                  and result["factor_sha256"] == factor["factor"]["sha256"]
                  and result["row_order_sha256"] == factor["row_order"]["sha256"]
                  and result["column_order_sha256"] == factor["column_order"]["sha256"]
                  and result["all_expected_input_sha256_verified"] is True
                  and result["source_selectors_present"] is False
                  and result["source_selectors_injective"] is True
                  and result["all_entries_checked"] is True and result["checked_entries"] == N * N
                  and result["single_array_byte_cap"] == 3 << 30
                  and result["resident_byte_cap"] == 8 << 30
                  and result["peak_resident_bytes"] < 8 << 30
                  and result["planned_peak_with_workspace_reserve_bytes"] < 8 << 30,
                  "oracle output is not the complete saved H2 comparison")
        exact = (result["factorization_verified"] is True
                 and result["rank_certified_by_full_identity"] is True
                 and result["certified_rank"] == rank and result["nonzero_residual_count"] == 0
                 and result["nonzero_u_diagonal_count"] == rank
                 and result["permutation_bijective"] is True
                 and result["normalized_residue_valid"] is True)
        # Mathematical consistency follows the full oracle, never the candidate alone.
        consistent = exact and rank % 2 == 0 and rank <= 742
        h.inspect([form, factor["factor"], factor["row_order"], factor["column_order"]])
        h.require(time.monotonic() - start < 300, "adoption oracle exceeded its 300-second budget")
        status = ("exact_compatible27_second_order_rank_certified" if consistent
                  else "saved_compatible27_factor_identity_or_rank_consistency_failed")
        report = {
            "status": status, "prime": PRIME, "rows": N, "cols": N,
            "manifest": h.record(w.path("manifest")),
            "physical_verify_report": h.record(w.path("verify-report")),
            "adopted_candidate_certificate": h.record(factor_path),
            "exact_factor_residual_certificate": h.record(native_path),
            "source": h.record(Path(__file__)), "frozen_pipeline_source": h.record(WRAPPER),
            "checker_binary": manifest["binary"]["residual"],
            "h2": form, "factor": factor["factor"],
            "row_order": factor["row_order"], "column_order": factor["column_order"],
            "implicit_source_identity_sha256": identity_hash, "candidate_rank": rank,
            "full_factor_identity_passed": exact, "mathematical_rank_consistency_passed": consistent,
            "second_order_rank": rank if exact else None,
            "full_factor_identity_checked_entries": result["checked_entries"],
            "nonzero_residual_count": result["nonzero_residual_count"],
            "raw_nullity_upper_bound": 745 - rank if consistent else None,
            "cohomology_upper_bound": 742 - rank if consistent else None,
            "weight": 12, "target_rank": 742, "target_attained": consistent and rank == 742,
            "factorization_performed": False, "checker_invocation_count": 1,
            "recovery_reason": "Original wrapper stopped after saving its factor because it recursively inspected a null path in an implicit identity selector.",
            "original_factor_stdout": h.record(w.TMP / "nonic-mixed-compatible-27-certified-rank-factor.stdout"),
            "original_factor_stderr": h.record(w.TMP / "nonic-mixed-compatible-27-certified-rank-factor.stderr"),
            "execution": execution, "wall_seconds": time.monotonic() - start,
            "numerical_limit_seconds": 300, "single_array_byte_cap": 3 << 30,
            "resident_byte_cap": 8 << 30, "ledger_changed": False,
        }
        h.publish(report_path, report)
        print(json.dumps({"status": status, "report": h.record(report_path),
                          "second_order_rank": report["second_order_rank"]}, indent=2))
        h.require(consistent, "full saved-factor identity or mathematical rank consistency failed")
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("run",), required=True)
    parser.parse_args()
    run()
