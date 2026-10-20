"""Close a star-inverse case using bounded metadata; never run numerics.

    uv run --no-project python work/nonic-star-inverse-close.py --case 111|1346
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import sys


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
LIMIT = 16 << 20
WRAPPER_SHA = "fbb0fda70b8a2856a4cec26e4f9b5280a7adcd4085713e3f435ab538e52f8ce1"
MANIFEST_SHA = {
    "111": "7d20461061ed45402bad9e0b7e30f36a283a81f39c95fa512dc1d3f27fba83f6",
    "1346": "3f15cca7e93ee43f375644a5ea4a23bb1b5eeec028c50911c1a71ce96cc25399",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def record(path):
    path = Path(path).resolve()
    require(path.is_relative_to(UNIT) and path.is_file() and path.stat().st_size < LIMIT,
            f"not bounded local metadata: {path}")
    require(path.suffix in (".json", ".py", ".cpp", ".inl", ".md"),
            f"raw data must not be read during closure: {path}")
    raw = path.read_bytes()
    return {"path": str(path), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def read(path):
    record(path)
    return json.loads(Path(path).read_text())


def linked(item):
    require(record(item["path"]) == item, f"changed metadata: {item['path']}")
    return read(item["path"])


def main(case):
    wrapper = WORK / "nonic-star-inverse-restoration.py"
    require(record(wrapper)["sha256"] == WRAPPER_SHA, "frozen wrapper changed")
    spec = importlib.util.spec_from_file_location("star_inverse_closure_binding", wrapper)
    adapter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(adapter)
    paths = adapter.paths(case)
    destination = WORK / f"nonic-star-inverse-{case}-complete.json"
    require(not destination.exists(), "completion record already exists")
    manifest_record = record(paths["manifest"])
    require(manifest_record["sha256"] == MANIFEST_SHA[case], "prepared manifest changed")
    manifest = linked(manifest_record)
    d, inputs = manifest["binding"], manifest["binding"]["input"]
    require(manifest["source"] == adapter.source_record(), "frozen source closure changed")
    gates = adapter.root_gate(d)
    width, wall = d["width"], d["wall_rows"]
    reports, native, guards, launches = {}, {}, {}, {}
    execution_summary = {}
    for stage in ("project", "solve", "verify", "rank"):
        item = record(paths[f"{stage}_report"])
        report = linked(item)
        require(report["status"] == f"star_inverse_{stage}_verified"
                and report["stage"] == stage
                and report["preparation_manifest"] == manifest_record
                and report["root_gate"] == gates and report["ledger_changed"] is False,
                f"unclosed or unrelated {stage} report")
        reports[stage] = {"report": item, "native_result": report["native_result"]}
        native[stage] = linked(report["native_result"])
        guard_path = WORK / f"nonic-star-inverse-{case}-{stage}-campaign-disk-guard.json"
        guard = read(guard_path)
        resource = manifest["resource"][stage]
        threshold = resource["minimum_free_disk_bytes"] - (1 << 30) + (16 << 30)
        threshold += 8 * d["free"] * width + (64 << 20)
        require(guard["status"] == "campaign_prelaunch_disk_guard_passed"
                and guard["case"] == case and guard["stage"] == stage
                and guard["preparation_manifest_sha256"] == manifest_record["sha256"]
                and guard["frozen_manifest_minimum_free_disk_bytes"] == resource["minimum_free_disk_bytes"]
                and guard["replaced_disk_reserve_bytes"] == 1 << 30
                and guard["campaign_disk_reserve_bytes"] == 16 << 30
                and guard["additional_solve_intermediate_bytes"] == 8 * d["free"] * width
                and guard["text_log_allowance_bytes"] == 64 << 20
                and guard["required_free_disk_bytes"] == threshold
                and guard["free_disk_bytes"] > threshold
                and guard["admissible"] is True and guard["frozen_wrapper_unchanged"] is True,
                f"campaign disk guard failed: {stage}")
        guards[stage] = record(guard_path)
        execution = report["execution"]
        parts = ([(stage, execution)] if stage in ("project", "solve") else
                 [("verify", execution["physical"]), ("compare", execution["saved_form"])]
                 if stage == "verify" else
                 [("factor", execution["factor"]), ("rank", execution["full_identity"])])
        require(sum(part["wall_seconds"] for _, part in parts) < 300, "combined stage time exceeds cap")
        for substage, part in parts:
            launch = read(paths[f"{substage}_launch"])
            require(launch["status"] == "launch_requested" and launch["stage"] == substage
                    and launch["preparation_manifest"] == manifest_record and launch["root_gate"] == gates
                    and launch["command"] == part["command"]
                    and launch["time_limit_seconds"] == 300 and launch["resident_byte_cap"] == 8 << 30
                    and 0 < part["wall_seconds"] < launch["remaining_seconds"] <= 300
                    and part["sampled_peak_resident_bytes"] < 8 << 30,
                    f"launch/execution mismatch: {substage}")
            kind = {"project": "product", "compare": "product", "rank": "residual"}.get(substage, substage)
            require(part["command"][0] == manifest["binary"][kind]["path"], "different prepared executable")
            launches[substage] = record(paths[f"{substage}_launch"])
        execution_summary[stage] = {
            "summed_native_wall_seconds": sum(part["wall_seconds"] for _, part in parts),
            "sampled_peak_resident_bytes": max(part["sampled_peak_resident_bytes"] for _, part in parts),
            "guard_required_free_disk_bytes": threshold,
            "guard_observed_free_disk_bytes": guard["free_disk_bytes"],
        }

    project = linked(reports["project"]["report"])
    adapter.checked_integer(native["project"], "nonic-star-inverse-integer-v1", "project",
                            {"g": inputs["G"], "kernel": inputs["K"], "saved_u": inputs["U"]}, wall, width)
    require(native["project"]["projection_verified"] is True
            and native["project"]["projection_entries_checked"] == wall * width
            and project["U"] == inputs["U"] and project["checked_entries"] == wall * width,
            "full saved-U projection missing")
    solved = linked(reports["solve"]["report"])
    require(native["solve"]["status"] == "retained_compatible_solve_candidate_saved"
            and native["solve"]["factorization_call_count"] == 0
            and native["solve"]["all_expected_input_sha256_verified"] is True
            and native["solve"]["schur_rank"] == d["free"]
            and native["solve"]["rhs_width"] == width and native["solve"]["wall_size"] == wall
            and adapter.same(native["solve"]["solution"], solved["Y"])
            and adapter.same(native["solve"]["rhs"], inputs["U"])
            and native["solve"]["peak_resident_bytes"] < 8 << 30,
            "retained solve candidate binding failed")
    verified = linked(reports["verify"]["report"])
    adapter.checked_integer(native["verify"], "nonic-mixed-compatible-integer-v1", "verify",
                            {"b": inputs["B"], "d": inputs["D"], "u": inputs["U"], "v": solved["Y"]},
                            wall, width)
    require(native["verify"]["full_physical_solve_passed"] is True
            and native["verify"]["residual_complete"] is True
            and native["verify"]["residual_entries_checked"] == wall * width
            and native["verify"]["residual_nonzero_entries"] == 0
            and native["verify"]["h2_entries_computed"] == width * width
            and native["verify"]["h2_alternating"] is True and native["verify"]["h2_claim_valid"] is True
            and adapter.same(native["verify"]["h2"], verified["computed_H2"])
            and verified["H2"] == inputs["H2"], "positive physical inverse form is not closed")
    comparison = linked(verified["saved_form_comparison"])
    adapter.checked_integer(comparison, "nonic-star-inverse-integer-v1", "compare-form",
                            {"computed_h2": verified["computed_H2"], "saved_h2": inputs["H2"]}, width, width)
    require(comparison["form_equal"] is True and comparison["form_entries_checked"] == width * width,
            "positive form does not equal saved H2")
    ranked = linked(reports["rank"]["report"])
    candidate = linked(ranked["candidate_certificate"])
    q = ranked["second_order_rank"]
    require(type(q) is int and 0 <= q <= width and q % 2 == 0
            and candidate["rank"] == q and candidate["status"] == "candidate_factor_saved"
            and candidate["input_sha256"] == inputs["H2"]["sha256"]
            and candidate["rows"] == candidate["cols"] == candidate["input_rows"] == candidate["input_cols"] == width,
            "terminal factor does not cover full H2")
    identity_sha = hashlib.sha256(struct.pack(f"<{width}I", *range(width))).hexdigest()
    for selector in ("selected_rows", "selected_columns"):
        item = candidate[selector]
        require(item["path"] is None and item["implicit_identity"] is True
                and item["length"] == item["source_dimension"] == width and item["sha256"] == identity_sha,
                "terminal source selector is not full identity")
    rank = native["rank"]
    require(rank["status"] == "exact_factor_identity_verified"
            and rank["rank_certified_by_full_identity"] is True and rank["factorization_verified"] is True
            and rank["certified_rank"] == q and rank["checked_entries"] == width * width
            and rank["all_entries_checked"] is True and rank["nonzero_residual_count"] == 0
            and rank["nonzero_u_diagonal_count"] == q and rank["permutation_bijective"] is True
            and rank["normalized_residue_valid"] is True and rank["source_selectors_present"] is False
            and rank["all_expected_input_sha256_verified"] is True
            and rank["input_sha256"] == inputs["H2"]["sha256"]
            and rank["factor_sha256"] == candidate["factor"]["sha256"]
            and rank["row_order_sha256"] == candidate["row_order"]["sha256"]
            and rank["column_order_sha256"] == candidate["column_order"]["sha256"]
            and rank["fflas_used"] is False and rank["ffpack_used"] is False and rank["randomized"] is False
            and rank["peak_resident_bytes"] < 8 << 30, "complete integer factor identity failed")
    require(d["incoming_dimension"] == 0
            and ranked["raw_nullity_upper_bound"] == ranked["cohomology_upper_bound"] == width - q
            and ranked["weighted_cohomology_upper_bound"] == d["weight"] * (width - q)
            and ranked["target_rank"] == width and ranked["target_attained"] == (q == width),
            "terminal generic bound inconsistent")
    result = {
        "status": "star_inverse_complete_verified", "case": case, "star": d["star"], "prime": 251,
        "orbit": d["orbit"], "weight": d["weight"], "preparation_manifest": manifest_record,
        "closure_source": record(Path(__file__)), "root_gate": gates, "stage": reports,
        "launch": launches, "saved_form_comparison": verified["saved_form_comparison"],
        "candidate_certificate": ranked["candidate_certificate"], "campaign_disk_guard": guards,
        "campaign_disk_guard_formula": "manifest minimum - 1 GiB + 16 GiB + 8*free*width + 64 MiB",
        "execution_summary": execution_summary, "K": inputs["K"], "U": inputs["U"], "Y": solved["Y"],
        "H2": inputs["H2"], "computed_H2": verified["computed_H2"],
        "positive_form": "Astar*Y=U; H2=U^T*Y; exact equality to saved H2 without sign change",
        "projection_entries_checked": wall * width, "physical_solve_entries_checked": wall * width,
        "saved_form_entries_checked": width * width, "terminal_identity_entries_checked": width * width,
        "second_order_rank": q, "ordered_pivot_minor_determinant_mod_prime": rank["ordered_pivot_minor_determinant_mod_prime"],
        "spectator_dimension": d["a_rows"], "spectator_old_rank": d["old_spectator_wall_rank"],
        "spectator_nullity": width, "star_dimension": wall, "star_rank": wall,
        "merged_dimension": d["a_rows"] + wall, "old_merged_rank": d["old_spectator_wall_rank"] + wall,
        "generic_merged_rank_lower_bound": d["old_spectator_wall_rank"] + wall + q,
        "incoming_dimension": 0, "raw_nullity_upper_bound": width - q,
        "cohomology_upper_bound": width - q, "weighted_cohomology_upper_bound": d["weight"] * (width - q),
        "target_rank": width, "target_attained": q == width,
        "generic_scope": "existing finite-field minor lifting and second-order family argument; no fixed scalar specialization claim",
        "large_data_read_or_hashed_during_closure": False, "numerical_run_launched_during_closure": False,
        "frozen_source_or_manifest_changed": False, "ledger_changed": False,
    }
    with destination.open("x") as stream:
        stream.write(json.dumps(result, indent=2) + "\n")
    print(json.dumps(record(destination), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(MANIFEST_SHA), required=True)
    main(parser.parse_args().case)
