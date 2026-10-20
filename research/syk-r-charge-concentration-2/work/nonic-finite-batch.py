"""Run the authorized remaining sixteen finite-character cases sequentially.

The two completed cases 220 and 221 are reused, never rerun. Each numerical
stage has a 300-second process-group limit; no rank or coefficient retry exists.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TEMP = UNIT / "tmp"
REPORT = WORK / "nonic-finite-batch.json"
LOG = TEMP / "nonic-finite-batch.log"
STOP_FILE = TEMP / "nonic-finite-batch.stop"
PRIME = 251
SEED = 202610213111485251
MATRIX_CAP = 2**31
RESIDENT_CAP = 6 * 2**30
COEFFICIENT_JSON_DIGEST = "87217418e8a895c4abc28af6c1f40543b0c7ac10d47bfddbf99fd66276d8b831"
COEFFICIENT_BINARY_DIGEST = "df746488c9986775810838124fcd1e12f62af8c24367385db81d797b13c94961"
BACKEND_FILES = [
    "nonic-wall-rank-engine.py", "nonic-wall-rank-engine.cpp",
    "nonic-wall-schur-engine.py", "nonic-wall-schur-engine.cpp",
    "nonic-wall-star-stream.cpp", "nonic-wall-D-stream.cpp",
    "nonic-finite-case-prepare.py", "nonic-finite-star-prepare.py",
    "nonic-finite-star-census.json",
]


class RequestedStop(RuntimeError):
    pass


def digest(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    temporary = Path(path).with_name(Path(path).name + f".pending.{os.getpid()}")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def event(kind, **details):
    record = {
        "event": kind,
        "utc": datetime.now(timezone.utc).isoformat(),
        **details,
    }
    line = json.dumps(record, separators=(",", ":"))
    print(line, flush=True)
    with LOG.open("a") as handle:
        handle.write(line + "\n")


def check_frozen(frozen):
    for name, expected in frozen.items():
        if digest(WORK / name) != expected:
            raise RuntimeError(f"frozen input changed during batch: {name}")


def stage(case, name, command, frozen, timeout=300):
    if STOP_FILE.exists():
        raise RequestedStop(f"stop file present before case {case} stage {name}")
    check_frozen(frozen)
    event("stage_started", case=case, stage=name, limit_seconds=timeout)
    started = time.monotonic()
    process = subprocess.Popen(
        command, cwd=UNIT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, start_new_session=True,
    )
    try:
        output, _ = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGTERM)
        try:
            output, _ = process.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            output, _ = process.communicate()
        raise RuntimeError(f"case {case} stage {name} reached its {timeout}-second limit")
    elapsed = time.monotonic() - started
    with LOG.open("a") as handle:
        handle.write(f"\n[{case} {name} output]\n{output}\n")
    event(
        "stage_finished", case=case, stage=name, elapsed_seconds=elapsed,
        return_code=process.returncode,
        final_output_line=output.strip().splitlines()[-1] if output.strip() else "",
    )
    if process.returncode:
        raise RuntimeError(f"case {case} stage {name} failed with code {process.returncode}")
    return elapsed, output


def rank_command(manifest, prefix, retain_factor):
    files = manifest["file"]
    command = [
        sys.executable, str(WORK / "nonic-wall-rank-engine.py"),
        "--rows", str(manifest["row_count"]),
        "--cols", str(manifest["column_count"]), "--prime", str(PRIME),
        "--input", str(UNIT / files["cross_block"]["path"]),
        "--output", str(WORK / f"{prefix}-rank.json"),
        "--timeout-seconds", "300", "--seed", str(SEED),
        "--source-sha256", files["constructor_source"]["sha256"],
        "--coefficient-sha256", files["coefficient_json"]["sha256"],
        "--row-basis-sha256", files["row_mask"]["sha256"],
        "--column-basis-sha256", files["column_mask"]["sha256"],
    ]
    if retain_factor:
        command += ["--factor-output", str(TEMP / f"{prefix}-factor.f32")]
    return command


def peak_gate(report):
    peak = report.get("peak_resident_bytes", 0)
    if peak >= RESIDENT_CAP:
        raise MemoryError(f"recorded peak resident memory reached {peak} bytes")
    return peak


def case_summary(case, wall_rank, cross_rank, rank_record, schur_record=None, **extra):
    raw_nullity = case["source_dimension"] - wall_rank
    incoming = case["incoming_degree_two_dimension"]
    parity = case["forced_cohomology_parity"]
    if raw_nullity < incoming + parity:
        raise RuntimeError("rank certificate contradicts the structural incoming/parity bound")
    label = (
        f"{case['nonzero_full_block_count']}{case['nonzero_partial_block_count']}"
        f"{case['spectator_character']}"
    )
    orbit = case["character_orbit_size"]
    return {
        "case": label,
        "canonical_character": case["canonical_character"],
        "character_orbit_size": orbit,
        "source_dimension": case["source_dimension"],
        "incoming_degree_two_dimension": incoming,
        "forced_cohomology_parity": parity,
        "cross_block_rank": cross_rank,
        "physical_wall_rank_certificate": wall_rank,
        "raw_nullity_upper_bound_generic": raw_nullity,
        "cohomology_upper_bound_generic": raw_nullity - incoming,
        "weighted_raw_nullity_upper_bound": orbit * raw_nullity,
        "weighted_cohomology_upper_bound": orbit * (raw_nullity - incoming),
        "matches_incoming_plus_parity": raw_nullity == incoming + parity,
        "rank_record": str(Path(rank_record).relative_to(UNIT)),
        "rank_record_sha256": digest(rank_record),
        "schur_record": str(Path(schur_record).relative_to(UNIT)) if schur_record else None,
        "schur_record_sha256": digest(schur_record) if schur_record else None,
        **extra,
    }


def persist_batch(report):
    successful = [item for item in report["case"] if "physical_wall_rank_certificate" in item]
    report["completed_case_count"] = len(successful)
    report["completed_character_count"] = sum(item["character_orbit_size"] for item in successful)
    report["covered_weighted_raw_nullity_upper_bound"] = sum(
        item["weighted_raw_nullity_upper_bound"] for item in successful
    )
    report["covered_weighted_cohomology_upper_bound"] = sum(
        item["weighted_cohomology_upper_bound"] for item in successful
    )
    complete = len(successful) == 18
    report["all_character_cases_complete"] = complete
    report["weighted_raw_nullity_upper_bound"] = (
        report["covered_weighted_raw_nullity_upper_bound"] if complete else None
    )
    report["weighted_cohomology_upper_bound"] = (
        report["covered_weighted_cohomology_upper_bound"] if complete else None
    )
    report["target_raw_919_met"] = bool(
        complete and report["weighted_raw_nullity_upper_bound"] <= 919
    )
    report["target_cohomology_454_met"] = bool(
        complete and report["weighted_cohomology_upper_bound"] <= 454
    )
    write(REPORT, report)


def run_case(case, frozen):
    label = (
        f"{case['nonzero_full_block_count']}{case['nonzero_partial_block_count']}"
        f"{case['spectator_character']}"
    )
    prefix = f"nonic-finite-case-{label}"
    selected = case["preferred"]
    square = bool(case["spectator_character"])
    if selected["float_matrix_bytes"] > MATRIX_CAP:
        raise MemoryError("planned cross block exceeds matrix cap")
    stage_seconds = {}
    stage_seconds["prepare"], _ = stage(label, "prepare", [
        sys.executable, str(WORK / "nonic-finite-case-prepare.py"), "--case", label,
    ], frozen, timeout=30)
    manifest_path = WORK / f"{prefix}-manifest.json"
    manifest = read(manifest_path)
    if manifest["file"]["coefficient_json"]["sha256"] != COEFFICIENT_JSON_DIGEST:
        raise RuntimeError("coefficient tuple changed")
    rank_path = WORK / f"{prefix}-rank.json"
    stage_seconds["rank"], _ = stage(
        label, "cross_block_rank", rank_command(manifest, prefix, not square), frozen,
    )
    rank = read(rank_path)
    peak = peak_gate(rank)
    if square:
        result = case_summary(
            case, 2 * rank["rank"], rank["rank"], rank_path,
            status="square cross block complete",
            stage_seconds=stage_seconds, peak_resident_bytes=peak,
            expected_cross_block_nullity=case["incoming_degree_two_dimension"] // 2,
            observed_cross_block_nullity=rank["nullity"],
        )
        result["physical_wall_determinant_mod_prime"] = (
            rank["minor"]["determinant_mod_prime"]**2 % PRIME if rank["nullity"] == 0 else 0
        )
    elif rank["rank"] != rank["rows"]:
        event(
            "unexpected_star_deficiency", case=label, rank=rank["rank"],
            rows=rank["rows"], action="recorded without retry; independent cases may continue",
        )
        result = {
            "case": label, "status": "unexpected deficient star; Schur not launched",
            "canonical_character": case["canonical_character"],
            "rank": rank["rank"], "rows": rank["rows"],
            "rank_record": str(rank_path.relative_to(UNIT)),
            "rank_record_sha256": digest(rank_path),
            "stage_seconds": stage_seconds, "peak_resident_bytes": peak,
        }
    else:
        residual = rank["cols"] - rank["rows"]
        x_bytes = 4 * rank["rows"] * residual
        residual_bytes = 4 * residual**2
        if max(x_bytes, residual_bytes) > MATRIX_CAP or 2 * x_bytes + residual_bytes >= RESIDENT_CAP:
            raise MemoryError("planned Schur arrays exceed resource limits")
        solve_path = WORK / f"{prefix}-solve.json"
        stage_seconds["solve"], _ = stage(label, "factor_solve", [
            sys.executable, str(WORK / "nonic-wall-rank-engine.py"),
            "--solve-certificate", str(rank_path),
            "--kernel-output", str(TEMP / f"{prefix}-X.f32"),
            "--output", str(solve_path), "--timeout-seconds", "300",
        ], frozen)
        solve = read(solve_path)
        peak = max(peak, peak_gate(solve))
        d_path = TEMP / f"{prefix}-D.bin"
        stage_seconds["D"], d_output = stage(label, "physical_D", [
            "/tmp/nonic-wall-D-stream",
            "--basis", str(UNIT / manifest["file"]["column_mask"]["path"]),
            "--coeff", str(WORK / "nonic-finite-star-coefficient.bin"),
            "--prime", str(PRIME), "--coordinate", str(manifest["coordinate"]),
            "--output", str(d_path),
        ], frozen, timeout=30)
        d_construction = json.loads(d_output)
        provenance = {
            "status": "same coefficient and original U basis linked before physical Schur launch",
            "coefficient_json_sha256": COEFFICIENT_JSON_DIGEST,
            "coefficient_binary_sha256": COEFFICIENT_BINARY_DIGEST,
            "column_basis_sha256": manifest["file"]["column_mask"]["sha256"],
            "D_input_path": str(d_path.relative_to(UNIT)),
            "D_input_sha256": digest(d_path),
            "D_constructor_sha256": frozen["nonic-wall-D-stream.cpp"],
            "included_B_constructor_sha256": frozen["nonic-wall-star-stream.cpp"],
            "coefficient_seed": SEED,
            "pairing": manifest["pairing"],
            "construction": d_construction,
        }
        provenance_path = WORK / f"{prefix}-schur-provenance.json"
        write(provenance_path, provenance)
        schur_path = WORK / f"{prefix}-schur-rank.json"
        stage_seconds["schur"], _ = stage(label, "schur_rank", [
            sys.executable, str(WORK / "nonic-wall-schur-engine.py"),
            "--solve-certificate", str(solve_path), "--d-input", str(d_path),
            "--matrix-output", str(TEMP / f"{prefix}-schur.f32"),
            "--output", str(schur_path),
        ], frozen)
        schur = read(schur_path)
        peak = max(peak, peak_gate(schur))
        schur["physical_provenance"] = provenance
        schur["physical_provenance_record_sha256"] = digest(provenance_path)
        write(schur_path, schur)
        result = case_summary(
            case, schur["physical_wall_rank"], rank["rank"], rank_path, schur_path,
            status="star and Schur complete", residual_rank=schur["residual_rank"],
            residual_nullity=schur["residual_nullity"], stage_seconds=stage_seconds,
            peak_resident_bytes=peak,
            physical_wall_determinant_mod_prime=schur["physical_wall_determinant_mod_prime"],
        )
    write(WORK / f"{prefix}-result.json", result)
    manifest["status"] = result["status"]
    manifest["result_record"] = f"work/{prefix}-result.json"
    manifest["result_record_sha256"] = digest(WORK / f"{prefix}-result.json")
    write(manifest_path, manifest)
    event("case_completed", **result)
    if result.get("matches_incoming_plus_parity") is False:
        event(
            "unexpected_wall_deficiency", case=label,
            raw_nullity=result["raw_nullity_upper_bound_generic"],
            expected=case["incoming_degree_two_dimension"] + case["forced_cohomology_parity"],
            action="recorded without retry; independent cases may continue",
        )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan-only", action="store_true")
    arguments = parser.parse_args()
    census = read(WORK / "nonic-finite-star-census.json")
    cases = census["record"]
    remaining = [
        case for spectator in (1, 0) for case in cases
        if case["spectator_character"] == spectator
        and (case["nonzero_full_block_count"], case["nonzero_partial_block_count"]) != (2, 2)
    ]
    assert len(remaining) == 16
    if arguments.plan_only:
        print(json.dumps([{
            "character": case["canonical_character"],
            "coordinate": case["preferred"]["coordinate"],
            "rows": case["preferred"]["row_count"],
            "columns": case["preferred"]["column_count"],
            "spectator": case["spectator_character"],
        } for case in remaining], indent=2))
        return
    if REPORT.exists() and read(REPORT).get("validation_hold", {}).get("active"):
        raise SystemExit(
            "The finite rank batch is on backend-validation hold. Its numerical "
            "reports are historical/provisional; do not overwrite or restart it."
        )
    if REPORT.exists() or LOG.exists():
        raise SystemExit("batch already started; inspect its existing handle and report, never restart")
    if digest(WORK / "nonic-finite-star-coefficient.json") != COEFFICIENT_JSON_DIGEST:
        raise SystemExit("coefficient JSON changed")
    if digest(WORK / "nonic-finite-star-coefficient.bin") != COEFFICIENT_BINARY_DIGEST:
        raise SystemExit("coefficient binary changed")
    frozen = {name: digest(WORK / name) for name in BACKEND_FILES}
    report = {
        "status": "authorized remaining-sixteen sequential batch in progress",
        "prime": PRIME, "seed": SEED, "coefficient_json_sha256": COEFFICIENT_JSON_DIGEST,
        "single_heavy_process": True, "per_numerical_stage_limit_seconds": 300,
        "per_array_byte_cap": MATRIX_CAP, "resident_byte_limit": RESIDENT_CAP,
        "frozen_source": frozen, "batch_driver_sha256": digest(Path(__file__)),
        "case": [], "failure": [],
        "interpretation": (
            "Modular minors lift to characteristic-zero rank opens. Weighted generic "
            "cohomology bounds subtract the separately proved generic incoming dimension; "
            "they do not assert that every orbit character was ranked at the stored tuple."
        ),
    }
    for label in ("220", "221"):
        a, b, s = map(int, label)
        case = next(item for item in cases if (
            item["nonzero_full_block_count"], item["nonzero_partial_block_count"],
            item["spectator_character"],
        ) == (a, b, s))
        if label == "220":
            rank_path = WORK / "nonic-finite-star-rank.json"
            schur_path = WORK / "nonic-finite-star-schur-rank.json"
            rank, schur = read(rank_path), read(schur_path)
            result = case_summary(
                case, schur["physical_wall_rank"], rank["rank"], rank_path, schur_path,
                status="completed prior certificate reused; not rerun",
            )
        else:
            rank_path = WORK / "nonic-finite-case-221-rank.json"
            rank = read(rank_path)
            result = case_summary(
                case, 2 * rank["rank"], rank["rank"], rank_path,
                status="completed prior certificate reused; not rerun",
            )
        report["case"].append(result)
    started = time.monotonic()
    persist_batch(report)
    event("batch_started", remaining_case_count=16, frozen_source=frozen)
    for case in remaining:
        try:
            result = run_case(case, frozen)
            report["case"].append(result)
        except RequestedStop as error:
            report["status"] = "stopped at numerical-stage boundary by requested stop file"
            report.setdefault("partial_case", []).append({
                "canonical_character": case["canonical_character"],
                "reason": str(error),
                "existing_certificate": [
                    str(path.relative_to(UNIT))
                    for path in sorted(WORK.glob(
                        "nonic-finite-case-"
                        f"{case['nonzero_full_block_count']}{case['nonzero_partial_block_count']}"
                        f"{case['spectator_character']}-*.json"
                    ))
                ],
            })
            persist_batch(report)
            event("batch_stopped", reason=str(error), active_numerical_job_killed=False)
            return
        except MemoryError as error:
            report["failure"].append({"character": case["canonical_character"], "reason": str(error)})
            report["status"] = "stopped at resource limit; no retry"
            persist_batch(report)
            event("batch_stopped", reason=str(error))
            return
        except Exception as error:
            failure = {"character": case["canonical_character"], "reason": str(error)}
            report["failure"].append(failure)
            event("case_failed_without_retry", **failure)
        report["elapsed_seconds"] = time.monotonic() - started
        persist_batch(report)
    report["status"] = (
        "all eighteen canonical wall certificates complete"
        if report["all_character_cases_complete"] else "batch ended with recorded unresolved cases"
    )
    report["elapsed_seconds"] = time.monotonic() - started
    persist_batch(report)
    event(
        "batch_completed", status=report["status"],
        completed_case_count=report["completed_case_count"],
        weighted_raw_nullity_upper_bound=report["weighted_raw_nullity_upper_bound"],
        weighted_cohomology_upper_bound=report["weighted_cohomology_upper_bound"],
        elapsed_seconds=report["elapsed_seconds"],
    )


if __name__ == "__main__":
    main()
