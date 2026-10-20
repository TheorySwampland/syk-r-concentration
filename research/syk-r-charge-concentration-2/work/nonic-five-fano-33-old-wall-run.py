"""Run one explicitly selected stage of the reduced old-H2 physical pilot.

Preparation is the only source-generation stage. Construction, safe PLUQ, and
the complete physical factor oracle are separate, manually selected stages.
No stage advances automatically and retained launch markers prohibit retries.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
NAME = "nonic-five-fano-33-old-wall-pilot"
PREFIX = TMP / NAME
DIMENSION = 9365
SEED = 202610200332912251
PRIME = 251
TIME_CAP = 300
RSS_CAP = 8 << 30
ARRAY_CAP = 3 << 30
SOURCE_TIME_CAP = 60
SOURCE_RSS_CAP = 512 << 20
RESERVE = 16 << 30
SOURCE_ALLOWANCE = 16 << 20
TEXT_ALLOWANCE = 64 << 20
RECORD_BOUND = 3190 * 3116 + 6175 * 4175
PIN = {
    "undecic-wall-stream.py": "23d25b36994aa491286489ef4816e36b5969127443e2437d2f861217147d09a9",
    "undecic-wall-stream.cpp": "9cce88f493547af162e02633c8899bb21cc6bed5073b58a5047f8565652ce76f",
    "undecic-star-prepare.py": "2519cad7ad4fb82ab46abe8dd525ae0de65a4fb74631eece8fd3087fc589ca07",
    "undecic-safe-backend.py": "b512adfacac5dcf7634a460c52bcf5ad5fc51e3dfec32810a83d65045accb1e2",
    "undecic-wall-safe-rank-engine.py": "6acf850a6c95fe477a3703702f41d8a380cbe84317355c46a4fb5239fa3bd564",
    "undecic-wall-safe-rank-engine.cpp": "cf2e6bc64f2d9e558f5803a92867257c3a682835a33f4367c64179f05ce03bbe",
    "undecic-pluq-safe-adapter.h": "b29bfe5d0261113433a92330e953b72b82e3f9c02a4d05e6e5df6b7a0789a565",
    "nonic-pluq-safe-st.inl": "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31",
    "nonic-pluq-safe-full-residual-engine.cpp": "827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321",
    "nonic-retained-star-factor-check.py": "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
    "nonic-five-fano-33-old-wall-plan.md": "b8be3e85b2a6e71dec2012477fc3a19dd118cfd3004b420e6cd52514f0885e8e",
    "nonic-five-fano-33-old-wall-source-note.md": "3ab3e64be091d0a0158f490e7d6212b75adb09c93f30e3313753e76f08aa9a23",
}
NEW_SOURCE = (
    "nonic-five-fano-33-old-wall-prepare.py",
    "nonic-five-fano-33-old-wall-factor-check.py",
    "nonic-five-fano-33-old-wall-run.py",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha(path: Path) -> str:
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def record(path: Path) -> dict:
    path = Path(path).resolve()
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": sha(path)}


def read(path: Path) -> dict:
    return json.loads(Path(path).read_bytes())


def fresh(*paths: Path) -> None:
    for path in paths:
        require(not os.path.lexists(path), f"retained output prohibits overwrite/retry: {path}")
        require(not list(path.parent.glob(path.name + ".partial.*")),
                f"partial output prohibits retry: {path}")


def publish(path: Path, value: dict) -> None:
    fresh(path)
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def verify(item: dict, expected: Path | None = None) -> Path:
    path = Path(item["path"]).resolve()
    require(path.is_relative_to(UNIT), f"artifact leaves research unit: {path}")
    require(expected is None or path == expected.resolve(), f"artifact path differs: {path}")
    require(path.stat().st_size == item.get("bytes", item.get("byte_count")),
            f"artifact length differs: {path}")
    require(sha(path) == item["sha256"], f"artifact SHA256 differs: {path}")
    return path


def paths() -> dict[str, Path]:
    return {
        "plan": WORK / f"{NAME}-run-plan.json",
        "preparation": TMP / f"{NAME}-manifest.json",
        "matrix": TMP / f"{NAME}-Q.bin",
        "construction": WORK / f"{NAME}-Q-construction.json",
        "factor": TMP / f"{NAME}-Q-factor.f32",
        "rank": WORK / f"{NAME}-Q-rank.json",
        "check_prefix": TMP / f"{NAME}-Q-check",
        "identity": TMP / f"{NAME}-Q-check-identity.json",
        "certificate": TMP / f"{NAME}-Q-check-certificate.json",
        "residual": TMP / f"{NAME}-Q-check-residual.bin",
    }


def source_record() -> dict:
    result = {}
    for name in (*PIN, *NEW_SOURCE):
        item = record(WORK / name)
        if name in PIN:
            require(item["sha256"] == PIN[name], f"frozen source changed: {name}")
        result[name] = item
    return result


def resource_plan() -> dict:
    d = DIMENSION
    factor = 4 * d * d
    sparse = 10 * RECORD_BOUND
    orders = 8 * d
    failure = 10 * d * d
    normal = sparse + factor + orders + SOURCE_ALLOWANCE
    checker_array = {
        "factor_mapping": factor,
        "L_panel": 8 * 256 * d,
        "U_tile": 8 * d * 1024,
        "output_panel": 8 * 256 * 1024,
        "csr_column": 4 * RECORD_BOUND,
        "csr_value": 2 * RECORD_BOUND,
    }
    checker_base = sum(checker_array.values()) + 64 * (2 * d) + (8 << 20)
    require(max(checker_array.values()) < ARRAY_CAP, "checker array exceeds fixed cap")
    require(checker_base + (1 << 30) < RSS_CAP, "checker peak plan exceeds fixed cap")
    return {
        "dimension": d,
        "prime": PRIME,
        "physical_record_bound": RECORD_BOUND,
        "physical_record_bound_derivation": "3190*3116 + 6175*4175; a z-column excludes all z-coefficients",
        "physical_triplet_bytes_bound": sparse,
        "factor_bytes": factor,
        "mathematical_order_bytes": orders,
        "source_raw_allowance_bytes": SOURCE_ALLOWANCE,
        "complete_normal_raw_bytes_bound": normal,
        "one_worst_failed_identity_residual_bytes": failure,
        "metadata_allowance_bytes": TEXT_ALLOWANCE,
        "free_reserve_bytes": RESERVE,
        "initial_free_bytes_required": RESERVE + normal + failure + TEXT_ALLOWANCE,
        "source_limit_seconds": SOURCE_TIME_CAP,
        "source_process_tree_rss_cap_bytes": SOURCE_RSS_CAP,
        "native_limit_seconds": TIME_CAP,
        "native_process_tree_rss_cap_bytes": RSS_CAP,
        "single_array_byte_cap": ARRAY_CAP,
        "factor_peak_plan_bytes": factor + ARRAY_CAP + TEXT_ALLOWANCE,
        "factor_workspace_reserve_bytes": ARRAY_CAP,
        "checker_array_bytes_at_worst_rank": checker_array,
        "checker_index_allowance_bytes": 64 * (2 * d) + (8 << 20),
        "checker_base_bytes_at_worst_rank": checker_base,
        "checker_workspace_reserve_bytes": 1 << 30,
        "checker_peak_plan_bytes_at_worst_rank": checker_base + (1 << 30),
        "checker_compared_entries": d * d,
        "checker_integer_dot_bound": d * 250 * 250,
        "integer_exact_limit": 1 << 53,
        "one_heavy_stage_at_a_time": True,
        "failed_artifacts_retained": True,
        "no_retry": True,
        "no_kernel_or_perturbation_stage_authorized_by_this_plan": True,
    }


def make_plan() -> dict:
    p = paths()
    sources, resource = source_record(), resource_plan()
    literal = {
        "full_ambient_dimension": 33, "ambient_dimension": 29,
        "source_degree": 10, "coefficient_degree": 9,
        "full_old_character": [1, 1, 2, 2, 1],
        "full_old_wall_dimension": 37748, "full_old_common_dimension": 288,
        "full_old_incoming_dimension": 0, "tensor_multiplicity": 4,
        "complete_source_dimension": 9437, "common_dimension": 72,
        "reduced_source_dimension": DIMENSION,
        "full_coefficient_count": 6664, "projected_coefficient_count": 4175,
        "prime": PRIME, "seed": SEED,
    }
    value = {
        "schema": "nonic-five-fano-33-old-wall-run-plan-v1",
        "status": "immutable_plan_no_native_stage_launched",
        "source": sources, "literal": literal, "resource": resource,
        "path": {key: str(path) for key, path in p.items()},
        "stage_order": ["prepare", "construct", "factor", "check-factor"],
        "manual_stage_selection_required": True,
        "matrix_rank_is_not_assumed": True,
        "coarse_profile": {
            "known_forced_rows": 666, "available_opposite_character_columns": 3304,
            "this_cut_has_no_deficiency": True,
            "global_Hall_claimed": False,
            "global_Hall_not_required_for_direct_square": True,
        },
    }
    if p["plan"].exists():
        require(read(p["plan"]) == value, "immutable run plan or its sources changed")
    else:
        publish(p["plan"], value)
    return value


def check_preparation() -> dict:
    p = paths()
    prep = read(p["preparation"])
    require(prep["schema"] == "nonic-five-fano-33-old-wall-preparation-v1",
            "unexpected preparation schema")
    require(prep["seed"] == SEED and prep["prime"] == PRIME,
            "literal seed or prime differs")
    require(prep["row_count"] == prep["column_count"] == DIMENSION,
            "direct-square dimensions differ")
    require(prep["star_row_count"] == 3190 and prep["star_column_count"] == 6175,
            "source split differs")
    for item in prep["file"].values():
        verify(item)
    for category in ("source_file", "input_file"):
        for item in prep.get(category, {}).values():
            verify(item)
    expected = {
        "source_mask": 8 * DIMENSION,
        "complete_source_mask": 8 * 9437,
        "common_source_mask": 8 * 72,
        "coefficient_binary": 10 * 4175,
        "full_coefficient_binary": 10 * 6664,
    }
    for name, size in expected.items():
        require(prep["file"][name].get("bytes", prep["file"][name].get("byte_count")) == size,
                f"prepared artifact length differs: {name}")
    return prep


def accepted_stage(name: str) -> dict:
    value = read(WORK / f"{NAME}-{name}-stage.json")
    require(value["status"] == "completed" and value["accepted"] is True
            and value["failure"] is None, f"preceding stage is not accepted: {name}")
    require(value["run_plan"] == record(paths()["plan"]), "preceding stage uses another plan")
    return value


def check_construction(prep: dict) -> dict:
    p = paths()
    value = read(p["construction"])
    require(value["status"] == "exact physical pairing generated"
            and value["mode"] == "pair" and value["ambient_dimension"] == 29
            and value["source_degree"] == 10 and value["coefficient_degree"] == 9
            and value["prime"] == PRIME, "physical constructor parameters differ")
    require(value["row_count"] == value["column_count"] == DIMENSION,
            "physical square dimension differs")
    require(value["row_basis_sha256"] == value["column_basis_sha256"]
            == prep["file"]["source_mask"]["sha256"]
            and value["coefficient_sha256"] == prep["file"]["coefficient_binary"]["sha256"],
            "physical constructor used a different source or coefficient")
    require(value["constructor_cpp_sha256"] == PIN["undecic-wall-stream.cpp"]
            and value["constructor_wrapper_sha256"] == PIN["undecic-wall-stream.py"],
            "physical constructor source pin differs")
    require(value["outside_row_basis"] == 0, "pair constructor omitted complementary source rows")
    require(0 <= value["nonzero_records"] <= RECORD_BOUND
            and value["matrix_bytes"] == 10 * value["nonzero_records"],
            "physical record count exceeds plan")
    verify(value["output"], p["matrix"])
    require(value["output_sha256"] == value["output"]["sha256"],
            "physical output digest fields disagree")
    return value


def check_rank(prep: dict, construction: dict) -> dict:
    p = paths()
    value = read(p["rank"])
    require(value["status"] == "exact_rank_and_ordered_minor"
            and value["safe_backend_contract"] == "undecic-unique-pluq-safe-st-v1"
            and value["safe_backend_stage"] == "rank" and value["pluq_executed"] is True,
            "factor result does not use the frozen unique safe PLUQ")
    require(value["rows"] == value["cols"] == DIMENSION and value["prime"] == PRIME
            and type(value["rank"]) is int and 0 <= value["rank"] <= DIMENSION,
            "factor dimension, field or candidate rank differs")
    require(value["input_sha256"] == construction["output_sha256"]
            and Path(value["input_path"]).resolve() == p["matrix"].resolve(),
            "factor used a different physical matrix")
    metadata = value["metadata"]
    require(metadata["coefficient_sha256"] == prep["file"]["coefficient_binary"]["sha256"]
            and metadata["row_basis_sha256"] == metadata["column_basis_sha256"]
            == prep["file"]["source_mask"]["sha256"]
            and metadata["coefficient_seed"] == str(SEED)
            and metadata["constructor_sha256"] == PIN["undecic-wall-stream.cpp"],
            "factor literal provenance differs")
    factor = value["factorization"]
    require(factor["format"] == "float32-le-row-major"
            and factor["rows"] == factor["cols"] == DIMENSION
            and factor["byte_count"] == 4 * DIMENSION * DIMENSION,
            "factor representation differs")
    verify(factor, p["factor"])
    for key in ("row_order", "column_order"):
        require(sorted(factor[key]) == list(range(DIMENSION)),
                f"factor mathematical {key} is incomplete")
    return value


def command_for(stage: str) -> list[str]:
    p = paths()
    python = ["uv", "run", "--no-project", "python", "-B"]
    if stage == "prepare":
        fresh(p["preparation"])
        return [*python, str(WORK / NEW_SOURCE[0]), "--output-prefix", str(PREFIX)]
    prep = check_preparation()
    accepted_stage("prepare")
    if stage == "construct":
        fresh(p["matrix"], p["construction"])
        return [
            *python, str(WORK / "undecic-wall-stream.py"),
            "--mode", "pair", "--ambient", "29", "--source-degree", "10",
            "--coefficient-degree", "9", "--coordinate", "28", "--prime", "251",
            "--row-basis", prep["file"]["source_mask"]["path"],
            "--column-basis", prep["file"]["source_mask"]["path"],
            "--coeff", prep["file"]["coefficient_binary"]["path"],
            "--output", str(p["matrix"]), "--report", str(p["construction"]),
            "--timeout-seconds", str(TIME_CAP), "--peak-budget-bytes", str(RSS_CAP),
        ]
    accepted_stage("construct")
    construction = check_construction(prep)
    if stage == "factor":
        fresh(p["rank"], p["factor"])
        return [
            *python, str(WORK / "undecic-wall-safe-rank-engine.py"),
            "--rows", str(DIMENSION), "--cols", str(DIMENSION), "--prime", "251",
            "--input", str(p["matrix"]), "--output", str(p["rank"]),
            "--factor-output", str(p["factor"]),
            "--seed", str(SEED), "--source-sha256", PIN["undecic-wall-stream.cpp"],
            "--coefficient-sha256", prep["file"]["coefficient_binary"]["sha256"],
            "--row-basis-sha256", prep["file"]["source_mask"]["sha256"],
            "--column-basis-sha256", prep["file"]["source_mask"]["sha256"],
            "--timeout-seconds", str(TIME_CAP), "--max-peak-bytes", str(RSS_CAP),
            "--max-matrix-bytes", str(ARRAY_CAP),
        ]
    require(stage == "check-factor", "unknown numerical stage")
    accepted_stage("factor")
    check_rank(prep, construction)
    fresh(p["identity"], p["certificate"], p["residual"])
    return [
        *python, str(WORK / NEW_SOURCE[1]),
        "--prepare-manifest", str(p["preparation"]),
        "--construction-certificate", str(p["construction"]),
        "--rank-certificate", str(p["rank"]),
        "--output-prefix", str(p["check_prefix"]),
    ]


def process_tree(pid: int) -> tuple[set[int], int]:
    report = subprocess.run(
        ["ps", "-axo", "pid=,ppid=,rss="], capture_output=True, text=True,
        check=True, timeout=3,
    )
    rows = [tuple(map(int, line.split())) for line in report.stdout.splitlines()
            if len(line.split()) == 3]
    descendants = {pid}
    while True:
        expanded = descendants | {child for child, parent, _ in rows if parent in descendants}
        if expanded == descendants:
            break
        descendants = expanded
    return descendants, 1024 * sum(rss for child, _, rss in rows if child in descendants)


def stop_tree(child: subprocess.Popen, descendants: set[int]) -> None:
    for pid in sorted(descendants, reverse=True):
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    if child.poll() is None:
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    child.wait()


def run_bounded(command: list[str], stage: str, stdout: Path, stderr: Path) -> dict:
    seconds = SOURCE_TIME_CAP if stage == "prepare" else TIME_CAP
    limit = SOURCE_RSS_CAP if stage == "prepare" else RSS_CAP
    fresh(stdout, stderr)
    started = time.monotonic()
    peak, count, descendants, stopped = 0, 0, set(), None
    with stdout.open("x") as out, stderr.open("x") as err:
        child = subprocess.Popen(
            command, cwd=UNIT, stdout=out, stderr=err, start_new_session=True,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
                 "OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"},
        )
        try:
            while child.poll() is None:
                descendants, rss = process_tree(child.pid)
                peak = max(peak, rss)
                count += 1
                if rss > limit:
                    stopped = "sampled process-tree RSS exceeded stage cap"
                if time.monotonic() - started > seconds:
                    stopped = "outer stage time exceeded cap"
                if stopped:
                    stop_tree(child, descendants)
                    break
                time.sleep(0.05)
            returncode = child.wait()
        except BaseException:
            stop_tree(child, descendants)
            raise
    return {
        "returncode": returncode, "stop_reason": stopped,
        "elapsed_seconds": time.monotonic() - started,
        "sampled_process_tree_peak_rss_bytes": peak,
        "rss_sample_count": count, "rss_sample_interval_seconds": 0.05,
        "rss_scope": "selected subprocess and its current descendants",
        "sampled_rss_can_miss_transient_peaks": True,
        "time_limit_seconds": seconds, "rss_cap_bytes": limit,
        "stdout": record(stdout), "stderr": record(stderr),
    }


def validate_completion(stage: str) -> dict:
    p = paths()
    prep = check_preparation()
    if stage == "prepare":
        total = sum(item.get("bytes", item.get("byte_count")) for item in prep["file"].values())
        require(total <= SOURCE_ALLOWANCE, "source artifacts exceed resource allowance")
        return {"preparation": record(p["preparation"]), "source_raw_bytes": total,
                "physical_matrix_generated": False, "rank_computed": False}
    construction = check_construction(prep)
    if stage == "construct":
        return {"construction": record(p["construction"]), "physical_matrix": construction["output"],
                "rank_computed": False}
    rank = check_rank(prep, construction)
    if stage == "factor":
        return {"rank_candidate": record(p["rank"]), "factor": record(p["factor"]),
                "candidate_rank": rank["rank"], "exact_rank_accepted": False,
                "pending_gate": "complete physical matrix versus retained factor identity"}
    identity = read(p["identity"])
    certificate = read(p["certificate"])
    require(identity["status"] == "exact_factor_identity_verified"
            and identity["rank_certified_by_full_identity"] is True
            and identity["certified_rank"] == identity["claimed_rank"] == rank["rank"]
            and identity["nonzero_residual_count"] == 0,
            "complete physical factor identity failed")
    require(certificate.get("accepted") is True,
            "factor-oracle adapter did not accept its complete chain")
    nullity = DIMENSION - rank["rank"]
    return {
        "identity": record(p["identity"]), "certificate": record(p["certificate"]),
        "field": "F_251",
        "certified_reduced_rank_over_F251": rank["rank"],
        "certified_reduced_nullity_over_F251": nullity,
        "certified_original_wall_rank_over_F251": 4 * rank["rank"],
        "certified_original_wall_nullity_over_F251": 288 + 4 * nullity,
        "integer_lift_original_wall_rank_lower_bound": 4 * rank["rank"],
        "integer_lift_original_wall_nullity_upper_bound": 288 + 4 * nullity,
        "characteristic_zero_common_kernel_saturation": nullity == 0,
        "actual_kernel_extracted": False,
        "scope": "one literal old-H2 character block only; no perturbative rank or RC claim",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True,
                        choices=("plan", "prepare", "construct", "factor", "check-factor"))
    args = parser.parse_args()
    require(TMP.is_dir(), "unit temporary directory does not exist")
    plan = make_plan()
    if args.stage == "plan":
        print(json.dumps({"plan": str(paths()["plan"]), "resource": plan["resource"],
                          "native_stage_started": False}, indent=2))
        return
    stage = args.stage
    launch = WORK / f"{NAME}-{stage}-launch.json"
    terminal = WORK / f"{NAME}-{stage}-stage.json"
    stdout, stderr = TMP / f"{NAME}-{stage}.stdout", TMP / f"{NAME}-{stage}.stderr"
    fresh(launch, terminal, stdout, stderr)
    command = command_for(stage)
    available = shutil.disk_usage(UNIT).free
    required = plan["resource"]["initial_free_bytes_required"]
    require(available >= required,
            f"free disk {available} is below complete-stage retention guard {required}")
    publish(launch, {
        "schema": "nonic-five-fano-33-old-wall-launch-v1", "stage": stage,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "run_plan": record(paths()["plan"]), "command": command,
        "cwd": str(UNIT), "fresh_free_bytes": available,
        "required_free_bytes": required, "resource": plan["resource"],
        "manual_stage_selection": True, "sole_heavy_launcher_required": stage != "prepare",
        "no_retry": True,
    })
    outcome, data, failure = None, None, None
    try:
        outcome = run_bounded(command, stage, stdout, stderr)
        require(outcome["returncode"] == 0 and outcome["stop_reason"] is None,
                outcome["stop_reason"] or f"stage exited {outcome['returncode']}; see {stderr}")
        require(source_record() == plan["source"], "a source changed during the stage")
        data = validate_completion(stage)
    except Exception as error:
        failure = str(error)
    result = {
        "schema": "nonic-five-fano-33-old-wall-stage-v1",
        "status": "completed" if failure is None else "failed_or_incomplete",
        "stage": stage, "accepted": failure is None, "failure": failure,
        "launch": record(launch), "run_plan": record(paths()["plan"]),
        "runtime": outcome, "data": data, "no_retry": True,
        "later_stage_started": False,
    }
    publish(terminal, result)
    print(json.dumps({"stage_record": str(terminal), "status": result["status"],
                      "data": data, "failure": failure}, indent=2))
    if failure:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
