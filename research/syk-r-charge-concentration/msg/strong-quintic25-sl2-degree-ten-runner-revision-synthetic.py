#!/usr/bin/env python3
"""Focused nonphysical tests of the revised degree-ten Python runner.

Only this runner source and its source-review document are read from the
research workspace. All certificate fixtures and fake process files live in
temporary directories. No generator, coefficient, tuple, candidate, bank,
rank computation, build, physical entry point, or verifier is invoked.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
from typing import Any, Callable


HERE = Path(__file__).resolve().parent
PREFIX = "strong-quintic25-sl2-degree-ten"
RUNNER = HERE / f"{PREFIX}.py"
REVIEW = HERE / f"{PREFIX}-source-review.md"
REPORT = HERE / f"{PREFIX}-runner-revision-synthetic.json"
EXPECTED_RUNNER_SHA256 = "144b85aa5bd7d97a7ab4d0f47813289acfa28695b0698a3298d11ec907f054f2"
SPINS = [75, *range(73, -1, -1)]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def import_runner():
    if digest(RUNNER) != EXPECTED_RUNNER_SHA256:
        raise AssertionError("Runner differs from the revision frozen for these tests")
    spec = importlib.util.spec_from_file_location("synthetic_only_degree_ten_runner", RUNNER)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def artificial_fixture(root: Path, *, completed: int = 75, zero_last: bool = False):
    """Create tiny metadata and zero-byte-content placeholders, never tuples."""
    root.mkdir()
    blocks = [{
        "spin": j,
        "raw_weight_dimension": 4 + j % 2,
        "required_quotient_rank": 2 + j % 2,
        "multiplicity": 3 + j % 2,
        "incoming_multiplicity": 1,
        "projector_updates_per_candidate_upper": 1000,
    } for j in SPINS]
    plan = {
        "prime": 65521,
        "coefficient_tuple": [1] * 5,
        "block": blocks,
        "candidate_recipe": {"seed_ascii": "SYNTHETIC-ONLY-PLACEHOLDER"},
        "degree_five_import": {"observed_modular_support": 2},
        "cost": {
            "candidate_vectors": sum(b["required_quotient_rank"] for b in blocks),
            "physical_rank_target": sum((2 * b["spin"] + 1) * b["required_quotient_rank"] for b in blocks),
        },
    }
    binary_total = sum(
        4 * b["raw_weight_dimension"] * (1 + b["required_quotient_rank"])
        + 2 * b["required_quotient_rank"] * (b["required_quotient_rank"] + 1)
        for b in blocks
    )
    contract = {
        "execution_recipe": {
            "backend": "SYNTHETIC-ONLY-NO-NUMERICAL-BACKEND",
            "workers": 1, "projector_batch": 1,
        },
        "memory_bytes": {"basis_total_payload": 128, "complete_binary_archive_bytes": binary_total},
    }
    weights = {b["spin"]: b["raw_weight_dimension"] for b in blocks}
    weights[74] = 1
    totals = dict.fromkeys((
        "projector_and_EH_sparse_updates", "projector_scalar_updates",
        "sparse_image_updates", "full_gram_multiply_accumulates",
    ), 0)
    weighted_rank = 0
    names = []
    for position, block in enumerate(blocks[:completed]):
        j, w, n = (block[k] for k in ("spin", "raw_weight_dimension", "required_quotient_rank"))
        name = f"spin-{j:03d}"
        names.append(name + ".json")
        zero = zero_last and position == completed - 1
        pivots = 1 if zero else n
        record = {
            "spin": j, "raw_weight_dimension": w,
            "source_multiplicity": block["multiplicity"],
            "incoming_multiplicity": block["incoming_multiplicity"],
            "required_quotient_rank": n, "candidate_count": n,
            "highest_weight_all_entries_checked": True,
            "physical_kernel_symmetry_checked": True, "Gram_symmetry_checked": True,
            "determinant_mod_65521": 0 if zero else 1,
            "first_zero_pivot_column": 1 if zero else -1,
            "rank_certified": None if zero else n,
            "pivot_rows": list(range(pivots)), "pivot_values": [1] * pivots,
            "kernel_nnz": w, "kernel_max_row_nnz": 1,
            "kernel_support_pair_checks": 2 * w,
            "kernel_allocated_bytes": 8 * w * w + 4 * (w + 1),
            "projector_and_EH_sparse_updates": n,
            "projector_scalar_updates": n * sum(weights[t] for t in range(j, 76)),
            "peak_projector_workspace_bytes": 32,
            "sparse_image_updates": w * n,
            "full_gram_multiply_accumulates": w * n * n,
            "elapsed_seconds": 0.001,
            "process_peak_rss_bytes": 64,
        }
        write_json(root / (name + ".json"), record)
        for suffix, size in {
            "-mask.u32le": 4 * w,
            "-H.u32le": 4 * w * n,
            "-Gram-upper.u32le": 2 * n * (n + 1),
        }.items():
            (root / (name + suffix)).write_bytes(bytes(size))
        if not zero:
            weighted_rank += (2 * j + 1) * n
        for field in totals:
            totals[field] += record[field]
    last = blocks[completed - 1]["spin"]
    summary = {
        "status": "zero-determinant-stop" if zero_last else "all-required-determinants-nonzero",
        "error": "No later block was generated" if zero_last else "",
        "prime": 65521, "coefficient_tuple": [1] * 5,
        "candidate_seed": plan["candidate_recipe"]["seed_ascii"],
        "processing_order": "descending75,73,...,0",
        "backend": contract["execution_recipe"]["backend"],
        "backend_workers": 1, "projector_batch": 1, "SmallRow_bytes": 52,
        "required_physical_rank": plan["cost"]["physical_rank_target"],
        "completed_blocks": completed, "block_record": names, "last_spin": last,
        "last_phase": "spin-determinant-zero-stop" if zero_last else "spin-determinant-nonzero",
        "basis_index_operator_allocated_bytes": 128,
        "operator_nonzero_entries": 1, "elapsed_seconds": 0.1,
        "peak_rss_bytes": 128,
        "certified_physical_rank_lower_bound": weighted_rank,
        **totals,
    }
    write_json(root / "generator-certificate.json", summary)
    return plan, contract


def change_json(root: Path, name: str, field: str, value: Any) -> None:
    path = root / name
    record = read_json(path)
    record[field] = value
    write_json(path, record)


def structure_cases(module, temporary: Path) -> list[dict[str, Any]]:
    results = []

    def run_case(name: str, mutation: Callable | None = None, *, reject: bool = False,
                 completed: int = 75, zero_last: bool = False) -> None:
        root = temporary / name
        plan, contract = artificial_fixture(root, completed=completed, zero_last=zero_last)
        if mutation is not None:
            mutation(root, plan, contract)
        try:
            result = module.validate_archive_structure(root, plan, contract, success=not zero_last)
        except (module.RunnerError, OSError, ValueError) as error:
            if not reject:
                raise
            results.append({"case": name, "passed": True, "rejected_as": type(error).__name__, "message": str(error).replace(str(temporary), "<temporary>")})
        else:
            if reject:
                raise AssertionError(f"Malformed synthetic fixture was accepted: {name}")
            assert result["generator_file_count"] == 4 * completed + 1
            assert result["completed_blocks"] == completed
            results.append({"case": name, "passed": True, "validation": result})

    def field(name: str, file: str, key: str, value: Any, **kwargs) -> None:
        run_case(name, lambda root, _p, _c: change_json(root, file, key, value), reject=True, **kwargs)

    summary = "generator-certificate.json"
    first = "spin-075.json"
    run_case("complete_75_block_success_301_files")
    run_case("missing_summary", lambda r, _p, _c: (r / summary).unlink(), reject=True)
    run_case("truncated_summary", lambda r, _p, _c: (r / summary).write_text('{"status":'), reject=True)
    run_case("nonobject_summary", lambda r, _p, _c: write_json(r / summary, []), reject=True)
    run_case("missing_block", lambda r, _p, _c: (r / first).unlink(), reject=True)
    run_case("missing_binary", lambda r, _p, _c: (r / "spin-075-H.u32le").unlink(), reject=True)
    run_case("extra_binary", lambda r, _p, _c: (r / "unexpected.u32le").write_bytes(b"fake"), reject=True)
    run_case("truncated_binary", lambda r, _p, _c: (r / "spin-075-H.u32le").write_bytes(b"fake"), reject=True)
    run_case("oversized_binary", lambda r, _p, _c: (r / "spin-075-mask.u32le").write_bytes(bytes(24)), reject=True)
    run_case("unexpected_directory", lambda r, _p, _c: (r / "unexpected").mkdir(), reject=True)
    run_case("symlink_entry", lambda r, _p, _c: (r / "alias").symlink_to(summary), reject=True)
    for name, key, value in [
        ("wrong_summary_status", "status", "incomplete"),
        ("incomplete_success", "completed_blocks", 74),
        ("wrong_summary_order", "processing_order", "ascending"),
        ("wrong_summary_file_list", "block_record", []),
        ("wrong_summary_last_spin", "last_spin", 1),
        ("wrong_summary_rank", "certified_physical_rank_lower_bound", 0),
        ("wrong_summary_work_total", "full_gram_multiply_accumulates", 0),
        ("wrong_summary_scalar_total", "projector_scalar_updates", 0),
        ("wrong_summary_worker", "backend_workers", 2),
        ("wrong_summary_basis_counter", "basis_index_operator_allocated_bytes", 127),
        ("nonfinite_summary_time", "elapsed_seconds", float("nan")),
    ]:
        field(name, summary, key, value)
    for name, key, value in [
        ("false_highest_check", "highest_weight_all_entries_checked", False),
        ("false_kernel_symmetry", "physical_kernel_symmetry_checked", False),
        ("false_gram_symmetry", "Gram_symmetry_checked", False),
        ("integer_as_boolean", "Gram_symmetry_checked", 1),
        ("wrong_block_dimension", "raw_weight_dimension", 6),
        ("wrong_candidate_count", "candidate_count", 4),
        ("wrong_rank_field", "rank_certified", 2),
        ("zero_success_determinant", "determinant_mod_65521", 0),
        ("noncanonical_determinant", "determinant_mod_65521", 65521),
        ("wrong_pivot_product", "determinant_mod_65521", 2),
        ("missing_pivot", "pivot_rows", [0, 1]),
        ("out_of_range_pivot", "pivot_rows", [3, 1, 2]),
        ("noncanonical_pivot_value", "pivot_values", [1, 0, 1]),
        ("wrong_success_zero_column", "first_zero_pivot_column", 0),
        ("inconsistent_sparse_count", "kernel_nnz", 6),
        ("wrong_support_count", "kernel_support_pair_checks", 0),
        ("insufficient_kernel_allocation", "kernel_allocated_bytes", 0),
        ("excess_projector_updates", "projector_and_EH_sparse_updates", 100000),
        ("wrong_scalar_updates", "projector_scalar_updates", 0),
        ("wrong_image_updates", "sparse_image_updates", 0),
        ("wrong_gram_updates", "full_gram_multiply_accumulates", 0),
        ("negative_elapsed", "elapsed_seconds", -1),
        ("block_rss_exceeds_summary", "process_peak_rss_bytes", 129),
    ]:
        field(name, first, key, value)
    run_case("wrong_plan_order", lambda _r, p, _c: p["block"][0].update(spin=74), reject=True)
    run_case("wrong_plan_candidate_total", lambda _r, p, _c: p["cost"].update(candidate_vectors=1), reject=True)
    run_case("wrong_plan_rank_total", lambda _r, p, _c: p["cost"].update(physical_rank_target=1), reject=True)
    run_case("wrong_contract_archive_bytes", lambda _r, _p, c: c["memory_bytes"].update(complete_binary_archive_bytes=1), reject=True)
    run_case("zero_determinant_prefix", completed=3, zero_last=True)
    field("zero_prefix_claims_rank", "spin-072.json", "rank_certified", 0, completed=3, zero_last=True)
    field("zero_prefix_wrong_pivots", "spin-072.json", "pivot_values", [], completed=3, zero_last=True)
    run_case("zero_prefix_extra_later_block", lambda r, _p, _c: write_json(r / "spin-071.json", {}), reject=True, completed=3, zero_last=True)
    return results


def wait_json(path: Path, seconds: float = 8.0) -> dict[str, Any]:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if path.exists():
            try:
                return read_json(path)
            except (json.JSONDecodeError, OSError):
                pass
        time.sleep(0.01)
    raise AssertionError(f"Timed out waiting for named synthetic process readiness: {path.name}")


def fake_grandchild(root: Path) -> int:
    def on_term(_signal, _frame):
        write_json(root / "fake-grandchild-term.json", {"pid": os.getpid(), "signal": signal.SIGTERM})
        raise SystemExit(143)
    signal.signal(signal.SIGTERM, on_term)
    write_json(root / "fake-grandchild-ready.json", {"pid": os.getpid(), "pgid": os.getpgrp()})
    while True:
        signal.pause()


def fake_child(root: Path) -> int:
    grandchild = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "--fake-grandchild", str(root)])
    grand = wait_json(root / "fake-grandchild-ready.json")
    assert grand["pgid"] == os.getpgrp()

    def on_term(_signal, _frame):
        # This child NEVER forwards the signal: the runner must signal the group.
        code = grandchild.wait(timeout=5)
        write_json(root / "fake-child-term.json", {"pid": os.getpid(), "grandchild_returncode": code})
        raise SystemExit(143)

    signal.signal(signal.SIGTERM, on_term)
    artifact = root / "artifact"
    artifact.mkdir()
    (artifact / "fake-partial-placeholder.txt").write_text("SYNTHETIC ONLY; no physical data.\n")
    write_json(root / "fake-child-ready.json", {"pid": os.getpid(), "pgid": os.getpgrp(), "grandchild_pid": grandchild.pid})
    print("SYNTHETIC_FAKE_CHILD_AND_GRANDCHILD_READY", flush=True)
    while True:
        signal.pause()


def fake_wrapper(root: Path, *, race: bool) -> int:
    module = import_runner()
    module.MSG = root
    module.ARTIFACT = root / "artifact"
    module.RUN_RECORD = root / "run.json"
    module.RUN_LOG = root / "run.log"
    record = {
        "status": "prepared", "physical_execution_started": False,
        "subprocess_returncode": None, "contract_sha256": "0" * 64,
        "binary_sha256": "1" * 64, "build_record_sha256": "2" * 64,
        "coefficient_import_check": {"synthetic_only": True},
    }
    contract = {"source_sha256": {}, "input_sha256": {}}
    plan = {"candidate_recipe": {"synthetic_only": True}, "projector": {}, "physical_pairing": {}}
    command = [sys.executable, str(Path(__file__).resolve()), "--fake-child", str(root)]
    handles = []
    real_popen = module.subprocess.Popen
    previous_handler = signal.getsignal(signal.SIGTERM)
    race_deferred = False
    with module.deferred_sigterm() as termination:
        def intercepted_popen(*args, **kwargs):
            nonlocal race_deferred
            process = real_popen(*args, **kwargs)
            handles.append(process)
            if race:
                wait_json(root / "fake-child-ready.json")
                os.kill(os.getpid(), signal.SIGTERM)
                race_deferred = termination.signum == signal.SIGTERM
                assert race_deferred
            return process
        module.subprocess.Popen = intercepted_popen
        try:
            code = module.execute_claimed_recipe(record, command, contract, plan, time.monotonic(), termination)
        finally:
            module.subprocess.Popen = real_popen
    assert len(handles) == 1
    process = handles[0]
    reaped = False
    try:
        os.waitpid(process.pid, os.WNOHANG)
    except ChildProcessError:
        reaped = True
    write_json(root / "fake-wrapper-observation.json", {
        "pid": os.getpid(), "child_pid": process.pid,
        "direct_child_returncode": process.returncode, "direct_child_reaped": reaped,
        "handler_restored": signal.getsignal(signal.SIGTERM) == previous_handler,
        "race_signal_deferred_before_popen_return": race_deferred,
        "returned_code": code,
    })
    return code


def group_exists(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False


def signal_case(temporary: Path, *, race: bool) -> dict[str, Any]:
    root = temporary / ("signal_during_popen_return" if race else "signal_while_streaming")
    root.mkdir()
    command = [sys.executable, str(Path(__file__).resolve()), "--fake-wrapper", str(root)]
    if race:
        command.append("--race")
    wrapper = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    child = None
    outer_cleanup = False
    try:
        child = wait_json(root / "fake-child-ready.json")
        assert child["pgid"] == child["pid"] != wrapper.pid
        if not race:
            os.kill(wrapper.pid, signal.SIGTERM)  # Deliberately signal ONLY the wrapper.
        stdout, stderr = wrapper.communicate(timeout=20)
        assert wrapper.returncode == 143, (wrapper.returncode, stdout, stderr)
        observation = read_json(root / "fake-wrapper-observation.json")
        record = read_json(root / "run.json")
        index = read_json(root / "artifact" / "certificate-index.json")
        assert observation["direct_child_reaped"] is True
        assert observation["handler_restored"] is True
        assert observation["child_pid"] == child["pid"] == record["pid"]
        assert observation["direct_child_returncode"] == record["subprocess_returncode"] == 143
        assert observation["returned_code"] == 143
        assert observation["race_signal_deferred_before_popen_return"] is race
        assert record["status"] == "interrupted" and record["termination_signal"] == signal.SIGTERM
        assert record["physical_execution_started"] is True and record["failed_artifacts_preserved"] is True
        assert index["complete_generator_success"] is False and index["status"] == "interrupted"
        assert (root / "run.log").exists()
        assert record["run_log_sha256"] == digest(root / "run.log")
        assert (root / "artifact" / "fake-partial-placeholder.txt").exists()
        assert read_json(root / "fake-grandchild-term.json")["pid"] == child["grandchild_pid"]
        assert read_json(root / "fake-child-term.json")["grandchild_returncode"] == 143
        assert not group_exists(child["pgid"]), "Named cooperative fake process group survived"
        return {
            "case": root.name, "passed": True, "wrapper_exit": wrapper.returncode,
            "record_status": record["status"], "termination_signal": record["termination_signal"],
            "direct_child_reaped": True, "cooperative_group_gone": True,
            "child_did_not_forward_signal": True, "log_and_partial_artifact_preserved": True,
            "index_complete_generator_success": False,
            "race_signal_deferred_before_popen_return": race,
            "outer_cleanup_needed": False,
        }
    finally:
        # Cleanup is restricted to the process groups created by this test.
        if child is None and (root / "fake-child-ready.json").exists():
            child = read_json(root / "fake-child-ready.json")
        if child is not None and group_exists(child["pgid"]):
            outer_cleanup = True
            os.killpg(child["pgid"], signal.SIGKILL)
        if wrapper.poll() is None:
            outer_cleanup = True
            os.killpg(wrapper.pid, signal.SIGKILL)
        wrapper.wait(timeout=5)
        if outer_cleanup:
            print("Synthetic watchdog cleanup was needed; the signal case did not pass.", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fake-wrapper", type=Path)
    parser.add_argument("--fake-child", type=Path)
    parser.add_argument("--fake-grandchild", type=Path)
    parser.add_argument("--race", action="store_true")
    arguments = parser.parse_args()
    if arguments.fake_wrapper is not None:
        return fake_wrapper(arguments.fake_wrapper, race=arguments.race)
    if arguments.fake_child is not None:
        return fake_child(arguments.fake_child)
    if arguments.fake_grandchild is not None:
        return fake_grandchild(arguments.fake_grandchild)
    started = time.monotonic()
    module = import_runner()
    with tempfile.TemporaryDirectory(prefix="quintic25-runner-synthetic-only-") as directory:
        temporary = Path(directory)
        structure = structure_cases(module, temporary)
        signals = [signal_case(temporary, race=False), signal_case(temporary, race=True)]
    assert digest(RUNNER) == EXPECTED_RUNNER_SHA256, "Runner changed during focused tests"
    report = {
        "status": "passed", "scope": "Focused synthetic archive-validation and cooperative SIGTERM cleanup tests only",
        "completed_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "runner_sha256": EXPECTED_RUNNER_SHA256,
        "synthetic_source_sha256": digest(Path(__file__).resolve()),
        "initial_source_review_sha256": digest(REVIEW),
        "python_version": sys.version,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "structural_case_count": len(structure), "signal_case_count": len(signals),
        "all_cases_passed": True, "structural_cases": structure, "signal_cases": signals,
        "prohibited_work_performed": {
            "physical_generator_or_build": False, "physical_coefficient_or_tuple_read": False,
            "actual_candidate_or_bank_generation": False, "physical_rank_computation": False,
            "independent_physical_verifier_read_or_execution": False,
        },
        "limitation": "SIGTERM is sent to the group while its leader is running; direct-child termination and reaping are tested. Forced group SIGKILL occurs only if that leader exceeds the runner timeout. No guarantee for detached or SIGTERM-ignoring descendants, and no late-finalization signal test, is claimed.",
        "fixture_notice": "All 75-spin dimensions, counters and placeholder binary contents are tiny artificial data. No physical certificate is validated by this report.",
    }
    write_json(REPORT, report)
    print(json.dumps({"status": report["status"], "structural_cases": len(structure), "signal_cases": len(signals), "report": str(REPORT)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
