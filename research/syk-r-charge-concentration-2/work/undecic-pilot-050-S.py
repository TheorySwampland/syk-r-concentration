"""Adopt the saved 050 Schur candidate through two separate complete checks.

--build-only compiles/verifies checker provenance without reading pilot arrays.
--stage schur checks physical S=N^T D N using the accepted actual X layout.
--stage factor requires that accepted gate, then checks every entry of S[P,Q]=LU.
Neither stage constructs, solves, factors, retries, or overwrites an artifact.
"""

import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
import time

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
A = UNIT / "tmp/undecic-pilot-050"
J = WORK / "undecic-pilot-050"
M, N, H, PRIME = 14220, 27365, 13145, 251
ENTRIES = 172791025
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PIN = {
    "undecic-pilot-050-X.py":
        "a8445541410261ba9eaf8a937166730a1cd0cd2b7cf83407b6d7922bc37ea840",
    "undecic-schur-capture-backend.py":
        "2d2af8321397515fdfa5c2b499ca00a7799115b55ee3486290efabea67864481",
    "undecic-wall-safe-capture-schur-engine.py":
        "66a913a678ecfde1b1ff7b6c547990be13bf84b261a2f85c7454eb526528d28f",
    "undecic-pluq-schur-capture-adapter.h":
        "47893a608e4d96ee460ff085d06235908524d0cb107fffed3a6ab89fcde69716",
    "undecic-wall-safe-capture-schur-engine.cpp":
        "e472915f33def7ef84e50c6ba7e58714532f9f557da2aadc9f231414f215244e",
    "nonic-pluq-safe-dense-residual-engine.cpp":
        "b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e",
}
DENSE_SHA = "dc84f226e136061a789e5e3494b9dc306ae2f3e2431a89948208e09c3fae5b38"


def path(prefix, suffix):
    return prefix.with_name(prefix.name + suffix)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def load(name, filename):
    import hashlib
    source = WORK / filename
    require(hashlib.sha256(source.read_bytes()).hexdigest() == PIN[filename],
            f"frozen source changed: {filename}")
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


xgate = load("undecic_S_closed_X_gate", "undecic-pilot-050-X.py")
capture = load("undecic_S_closed_capture", "undecic-schur-capture-backend.py")
b = capture.backend
oracle = xgate.load("undecic_S_closed_oracle", "nonic-star-provenance.py")
pilot = xgate.load("undecic_S_closed_B_gate", "undecic-pilot-050.py")
D = path(A, "-D.bin")
D_REPORT = path(J, "-D-construction.json")
S = path(A, "-S.f32")
CAPTURE = path(A, "-S-capture")
CANDIDATE = path(J, "-schur.json")


def output(stage):
    stem = f"-S-{stage}"
    return {
        "launch": path(J, stem + "-launch.json"),
        "stage": path(J, stem + "-stage.json"),
        "result": path(J, stem + "-identity.json"),
        "certificate": path(J, stem + "-certificate.json"),
        "residual": path(A, stem + "-residual.bin"),
        "stdout": path(A, stem + ".stdout"),
        "stderr": path(A, stem + ".stderr"),
    }


def build():
    for name, expected in PIN.items():
        require(b.digest(WORK / name) == expected, f"frozen source changed: {name}")
    schur = xgate.build_oracle(oracle)
    manifest_path = WORK / "nonic-retained-schur-minor-27-manifest.json"
    manifest, _ = b.read_json(manifest_path)
    source = manifest["source"][str(WORK / "nonic-pluq-safe-dense-residual-engine.cpp")]
    binary = manifest["binary"]["residual"]
    require(source["sha256"] == PIN["nonic-pluq-safe-dense-residual-engine.cpp"]
            and binary["sha256"] == DENSE_SHA, "retained dense checker identity differs")
    pilot.verify(source, WORK / "nonic-pluq-safe-dense-residual-engine.cpp")
    pilot.verify(binary)
    pilot.verify(binary["receipt"])
    receipt, _ = b.read_json(binary["receipt"]["path"])
    require(receipt["build_key_sha256"] == binary["build_key_sha256"]
            and receipt["binary"] == {key: binary[key] for key in ("path", "sha256", "bytes")},
            "retained dense checker receipt differs from its binary")
    capture_manifest = capture.build_manifest()
    _, capture_binary = b.verify_cached_engine(capture_manifest)
    sources = {**schur["source"], **capture_manifest["code"],
               **{name: b.record(WORK / name) for name in PIN},
               Path(__file__).name: b.record(__file__)}
    return {
        "source": sources, "schur": schur,
        "factor": {"manifest": b.record(manifest_path), "source": source, "binary": binary,
                   "build_command": receipt["command"], "build_material": receipt["material"],
                   "dynamic_link": receipt["dynamic_link"]},
        "capture_manifest": capture_manifest, "capture_binary": capture_binary,
    }


def accepted_x(build_record):
    data, raw_order = xgate.chain(pilot, oracle)
    certificate, _ = b.read_json(xgate.CERTIFICATE)
    result, _ = b.read_json(xgate.RESULT)
    require(certificate["status"] == "accepted" and certificate["accepted"] is True
            and certificate["x_identity_verified"] is True
            and (certificate["type"], certificate["prime"], certificate["rows"],
                 certificate["cols"], certificate["free_size"]) == ("050", PRIME, M, N, H)
            and certificate["input"] == data and certificate["layout"] == data["layout"]
            and certificate["build"] == build_record["schur"]
            and certificate["failure"] is None
            and certificate["checked_entries"] == M * H
            and certificate["nonzero_residual_count"] == 0,
            "the actual X-only certificate is not accepted for this saved solve")
    require(xgate.validate_native(result, data, xgate.resource(data), pilot),
            "the retained native X identity is not accepted")
    for item in certificate["retained_artifact"].values():
        pilot.verify(item)
    pilot.verify(certificate["retained_artifact"]["native_result"], xgate.RESULT)
    pilot.verify(certificate["retained_artifact"]["column_order"], xgate.ORDER)
    pilot.verify(certificate["launch"], xgate.LAUNCH)
    pilot.verify(certificate["stage"], xgate.STAGE)
    stage, _ = b.read_json(xgate.STAGE)
    launch, _ = b.read_json(xgate.LAUNCH)
    require(stage["status"] == "completed" and stage["failure"] is None
            and stage["time_limit_seconds"] == TIME_CAP
            and stage["resident_byte_cap"] == RSS_CAP
            and stage["single_array_byte_cap"] == ARRAY_CAP
            and stage["execution"] == certificate["execution"]
            and launch["input"] == data and launch["build"] == build_record["schur"]
            and stage["command"] == launch["command"] == certificate["command"],
            "the accepted X gate lacks its actual bounded launch and completion")
    require(xgate.ORDER.read_bytes() == raw_order,
            "retained actual X column order differs from the saved solve")
    return data, {
        "accepted_X": b.record(xgate.CERTIFICATE), "X_identity": b.record(xgate.RESULT),
        "X_stage": b.record(xgate.STAGE), "X_launch": b.record(xgate.LAUNCH),
        "actual_X_column_order": b.record(xgate.ORDER),
    }


def chain(build_record):
    data, parents = accepted_x(build_record)
    prep, prep_hash = b.read_json(pilot.PREP)
    construction, construction_hash = b.read_json(D_REPORT)
    expected = {
        "status": "exact physical pairing generated", "mode": "D",
        "ambient": 35, "source_degree": 12, "coefficient_degree": 11,
        "coordinate": 1, "prime": PRIME, "rows": N, "columns": N,
        "row_count": N, "column_count": N, "coefficient_records": 23320,
        "outside_row_basis": 0, "symmetry": "symmetric (source degree even)",
        "both_symmetric_entries_emitted": True,
    }
    require(all(construction.get(key) == value for key, value in expected.items()),
            "D is not the complete fixed symmetric physical constructor output")
    require(construction["preparation"]["sha256"] == prep_hash
            and Path(construction["preparation"]["path"]).resolve() == pilot.PREP.resolve()
            and construction["preparation"]["manifest"] == prep
            and construction["process"]["returncode"] == 0
            and construction["process"]["stop_reason"] is None
            and 0 < construction["process"]["process_limit_seconds"] <= TIME_CAP
            and 0 < construction["process"]["process_peak_budget_bytes"] <= RSS_CAP
            and construction["process"]["observed_peak_rss_bytes"] < RSS_CAP,
            "D preparation or bounded construction provenance is invalid")
    for name, digest in pilot.FROZEN_SOURCE.items():
        require(construction["source_sha256"][name] == digest
                and b.digest(WORK / name) == digest, f"D source differs: {name}")
    for name, digest in construction["original_nonic_source_sha256"].items():
        require(b.digest(WORK / name) == digest, f"D original source changed: {name}")
    for key, parent_key, field in (
        ("coefficient", "coefficient_binary", "coefficient_sha256"),
        ("row_basis", "column_mask", "row_basis_sha256"),
        ("column_basis", "column_mask", "column_basis_sha256"),
    ):
        item = construction["input"][key]
        pilot.verify(item, prep["file"][parent_key]["path"])
        require(item["sha256"] == prep["file"][parent_key]["sha256"] == construction[field],
                f"D {field} differs from the literal accepted B preparation")
    pilot.verify(construction["build"]["executable"], construction["command"][0])
    pilot.verify(construction["output"], D)
    require(construction["output_sha256"] == construction["output"]["sha256"]
            and construction["matrix_bytes"] == construction["output"]["bytes"]
            == 10 * construction["nonzero_records"],
            "D byte count, record count or hash is inconsistent")
    candidate, _ = b.read_json(CANDIDATE)
    b.validate_provenance(candidate, "schur", build_record["capture_manifest"],
                          build_record["capture_binary"])
    require(candidate["status"] == "candidate_physical_schur_with_saved_factor"
            and candidate["native_status"] == "exact_physical_schur_rank"
            and candidate["capture_contract"] == capture.CONTRACT
            and candidate["single_factorization_capture"] is True
            and candidate["pluq_executed"] is True
            and candidate["rank_certified"] is False
            and candidate["schur_identity_certified"] is False
            and (candidate["prime"], candidate["pivot_size"], candidate["residual_dimension"])
            == (PRIME, M, H)
            and type(candidate["residual_rank"]) is int
            and 0 <= candidate["residual_rank"] <= H
            and candidate["runtime"]["returncode"] == 0
            and 0 < candidate["runtime"]["process_limit_seconds"] <= TIME_CAP
            and 0 < candidate["runtime"]["process_peak_byte_cap"] <= RSS_CAP
            and candidate["peak_resident_bytes"] < RSS_CAP,
            "saved Schur capture is not a completed bounded candidate")
    for key, expected_path, digest in (
        ("solve_certificate", xgate.SOLVE, data["solve_certificate"]["sha256"]),
        ("rank_certificate", pilot.RANK, data["rank_certificate"]["sha256"]),
        ("d_construction_certificate", D_REPORT, construction_hash),
    ):
        require(Path(candidate[key]).resolve() == expected_path.resolve()
                and candidate[key + "_sha256"] == digest,
                f"captured Schur parent differs: {key}")
    require(candidate["physical_B_input_sha256"] == data["B"]["sha256"]
            and candidate["coefficient_provenance"] == data["coefficient_provenance"]
            and Path(candidate["d_input_path"]).resolve() == D.resolve()
            and candidate["d_sha256"] == construction["output_sha256"]
            and candidate["x_sha256"] == data["X"]["sha256"]
            and Path(candidate["capture_prefix"]).resolve() == CAPTURE.resolve(),
            "captured Schur coefficient, X, D or capture prefix differs")
    pilot.verify(candidate["pluq_trace"], b.trace_path(CANDIDATE))
    factor, artifacts = capture.validate_capture(CAPTURE, candidate, candidate["pluq_trace"])
    unfactored = capture.validate_unfactored_matrix(candidate, S)
    require(candidate["factorization"] == factor and candidate["factor_capture"] == artifacts
            and candidate["unfactored_matrix"] == unfactored,
            "captured factor, full orders or retained S differs from its report")
    rank_parent, _ = b.read_json(pilot.RANK)
    require(rank_parent["minor"]["determinant_mod_prime"] == 2,
            "accepted B ordered pivot determinant differs from the fixed pilot")
    parents.update({
        "D_construction": b.record(D_REPORT), "Schur_candidate": b.record(CANDIDATE),
        "capture_certificate": artifacts["certificate"], "capture_trace": candidate["pluq_trace"],
        **{key: data[key] for key in ("accepted_B", "independent_B_identity",
                                    "rank_certificate", "solve_certificate",
                                    "physical_preparation", "physical_construction")},
    })
    return {
        **data, "D": oracle.descriptor(D, construction["matrix_bytes"], construction["output_sha256"]),
        "S": oracle.descriptor(S, 4 * ENTRIES, unfactored["sha256"], dense=True),
        "symmetry": "symmetric", "candidate_rank": candidate["residual_rank"],
        "candidate_minor": candidate["minor"], "factorization": factor,
        "candidate_determinant_mod_prime": candidate["residual_determinant_mod_prime"],
        "candidate_wall_determinant_mod_prime": candidate["physical_wall_determinant_mod_prime"],
        "factor_capture": artifacts, "parent_artifact": parents,
    }


def common_native(result, stage, residual):
    require(result["all_entries_checked"] is True
            and result["checked_entries"] == result["entries_checked"] == ENTRIES
            and result["prime"] == PRIME and result["rank_recomputed"] is False
            and result["randomized"] is False and result["fflas_used"] is False
            and result["ffpack_used"] is False and result["permutation_bijective"] is True
            and result["row_panel"] == 256 and result["column_tile"] == 1024
            and result["single_array_byte_cap"] == ARRAY_CAP
            and result["resident_byte_cap"] == RSS_CAP
            and result["peak_resident_bytes"] < RSS_CAP
            and result["actual_peak_below_cap"] is True,
            f"native {stage} did not complete the bounded full 172791025-entry comparison")
    item = result["residual"]
    require(item["rows"] == item["cols"] == H
            and item["records"] == result["nonzero_residual_count"]
            and item["byte_count"] == 10 * item["records"]
            and item["format"] == ("triplet-u32-u32-u16-le" if stage == "schur"
                                    else "triplet-u32-u32-u16"),
            "complete residual dimensions or encoding differ")
    pilot.verify(item, residual)


def validate_schur(result, data, residual):
    common_native(result, "schur", residual)
    plan = oracle.resource_plan(data)["schur"]
    fields = {
        "stage": "schur", "rows": M, "cols": N, "free_size": H,
        "rank_certified": False, "all_input_hashes_verified": True,
        "all_expected_sha256_verified_before_and_after": True,
        "sparse_input_canonical_verified": True, "symmetry": "symmetric",
        "d_symmetry_verified": True, "d_closure_verified": True,
        "x_identity_verified": None, "input_record_count": data["D"]["bytes"] // 10,
        "planned_base_array_bytes": plan["base_bytes"],
        "planned_peak_with_workspace_reserve_bytes": plan["planned_peak_bytes"],
        "exact_integer_dot_bound": M * 250 * 250, "exact_integer_limit": 1 << 53,
        "dgemm_calls": ((H + 255) // 256) * ((H + 1023) // 1024),
        "column_order_sha256": data["layout"]["column_order_sha256"],
        "x_sha256": data["X"]["sha256"], "d_sha256": data["D"]["sha256"],
        "schur_sha256": data["S"]["sha256"],
    }
    require(all(result.get(key) == value for key, value in fields.items()),
            "native physical Schur contract differs from the accepted inputs")
    for label, item in (("x_artifact", data["X"]), ("d_artifact", data["D"]),
                        ("schur_artifact", data["S"]),
                        ("column_order_artifact", data["parent_artifact"]["actual_X_column_order"])):
        actual = result[label]
        require(Path(actual["path"]).resolve() == Path(item["path"]).resolve()
                and actual["sha256"] == item["sha256"]
                and actual["byte_count"] == item.get("bytes", item.get("byte_count")),
                f"native physical Schur artifact differs: {label}")
    require(result["maximum_observed_sparse_absolute_sum"]
            <= result["sparse_signed_int64_absolute_bound"] < 1 << 63
            and result["sparse_signed_int64_absolute_bound"]
            == result["maximum_sparse_row_degree"] * 250 * 250
            and result["maximum_observed_integer_product"] <= M * 250 * 250
            and result["x_encoding"]["finite_integral_verified"] is True
            and result["x_encoding"]["entries_checked"] == M * H
            and result["schur_encoding"]["finite_integral_verified"] is True
            and result["schur_encoding"]["entries_checked"] == ENTRIES,
            "native physical Schur arithmetic or encoding contract failed")
    return (result["status"] == "exact_star_schur_identity_verified"
            and result["identity_verified"] is True and result["schur_provenance_verified"] is True
            and result["schur_symmetry_follows_from_full_identity"] is True
            and result["nonzero_residual_count"] == 0)


def permutation_sign(order):
    seen = [False] * len(order)
    cycles = 0
    for index in range(len(order)):
        if not seen[index]:
            cycles += 1
            while not seen[index]:
                seen[index] = True
                index = order[index]
    return -1 if (len(order) - cycles) % 2 else 1


def natural_determinant(data, pivot_determinant):
    if data["candidate_rank"] != H:
        return 0
    factor = data["factorization"]
    return (permutation_sign(factor["row_order"])
            * permutation_sign(factor["column_order"]) * pivot_determinant) % PRIME


def validate_factor(result, data, residual):
    common_native(result, "factor", residual)
    rank = data["candidate_rank"]
    fields = {
        "rows": H, "cols": H, "working_rows": H, "working_cols": H,
        "input_rows": H, "input_cols": H, "claimed_rank": rank,
        "selection_mode": "identity", "source_selectors_present": False,
        "selected_rows_path": None, "selected_columns_path": None,
        "selected_rows_sha256": None, "selected_columns_sha256": None,
        "selected_rows_count": H, "selected_rows_bound": H,
        "selected_columns_count": H, "selected_columns_bound": H,
        "input_entry_count": ENTRIES, "all_source_entries_range_checked": True,
        "factor_format": "float32-le-row-major", "input_format": "float32-le-row-major",
        "normalized_residue_valid": True, "factor_finite_integral_balanced_verified": True,
        "input_finite_integral_range_verified": True, "input_canonical_residue_verified": True,
        "factor_sha256_verified_before_and_after": True,
        "input_sha256_verified_before_and_after": True,
        "all_four_expected_sha256_verified": True, "all_expected_input_sha256_verified": True,
        "product_finite_integer_bound_verified": True,
        "L_unit_lower_trapezoidal_by_construction": True,
        "U_upper_trapezoidal_by_construction": True,
        "exact_integer_dot_bound": rank * 250 * 250, "exact_integer_limit": 1 << 53,
    }
    require(all(result.get(key) == value for key, value in fields.items()),
            "dense checker did not use the complete retained S and captured factor")
    for path_key, hash_key, item in (
        ("input_path", "input_sha256", data["S"]),
        ("factor_input", "factor_sha256", data["factorization"]),
        ("row_order_path", "row_order_sha256", data["factor_capture"]["row_order"]),
        ("column_order_path", "column_order_sha256", data["factor_capture"]["column_order"]),
    ):
        require(Path(result[path_key]).resolve() == Path(item["path"]).resolve()
                and result[hash_key] == item["sha256"],
                f"dense checker input differs: {path_key}")
    require(result["nonzero_u_diagonal_count"] == rank
            and result["u_diagonal_nonzero"] is True
            and result["ordered_pivot_minor_determinant_mod_prime"]
            == data["candidate_minor"]["determinant_mod_prime"]
            and result["maximum_observed_integer_product"] <= rank * 250 * 250,
            "dense checker pivot, determinant or exact arithmetic bound differs")
    determinant = natural_determinant(data, result["ordered_pivot_minor_determinant_mod_prime"])
    require(data["candidate_determinant_mod_prime"] == determinant
            and data["candidate_wall_determinant_mod_prime"] == 4 * determinant % PRIME,
            "natural Schur or physical wall determinant disagrees with independent pivots and order signs")
    return (result["status"] == "exact_factor_identity_verified"
            and result["factorization_verified"] is True
            and result["rank_certified_by_full_identity"] is True
            and result["certified_rank"] == rank and result["nonzero_residual_count"] == 0)


def factor_resource(rank):
    arrays = {"S_mapping": 4 * ENTRIES, "factor_mapping": 4 * ENTRIES,
              "L_panel": 8 * 256 * rank, "U_tile": 8 * rank * 1024,
              "output_panel": 8 * 256 * 1024}
    require(max(arrays.values()) < ARRAY_CAP and sum(arrays.values()) + (2 << 30) < RSS_CAP,
            "complete S factor check exceeds its planned memory allowance")
    return {"array_bytes": arrays, "planned_peak_bytes": sum(arrays.values()) + (2 << 30),
            "checked_entries": ENTRIES}


def run(stage):
    p = output(stage)
    oracle.fresh(*p.values())
    build_record = build()
    data = chain(build_record)
    predecessor = None
    if stage == "factor":
        prior = output("schur")
        gate, _ = b.read_json(prior["certificate"])
        native, _ = b.read_json(prior["result"])
        require(gate["status"] == "accepted" and gate["accepted"] is True
                and gate["schur_identity_verified"] is True and gate["input"] == data
                and gate["build"] == build_record and gate["failure"] is None
                and validate_schur(native, data, prior["residual"]),
                "factor stage requires the accepted complete physical S gate")
        for item in gate["retained_artifact"].values():
            pilot.verify(item)
        pilot.verify(gate["retained_artifact"]["native_result"], prior["result"])
        pilot.verify(gate["launch"], prior["launch"])
        pilot.verify(gate["stage_record"], prior["stage"])
        predecessor = b.record(prior["certificate"])
    plan = oracle.resource_plan(data)["schur"] if stage == "schur" else factor_resource(data["candidate_rank"])
    require(shutil.disk_usage(UNIT).free >= 10 * ENTRIES + (16 << 30) + (64 << 20),
            "insufficient disk for complete residual stream and 16-GiB reserve")
    if stage == "schur":
        command = [
            build_record["schur"]["binary"]["path"], "--stage", "schur",
            "--rows", M, "--cols", N, "--prime", PRIME,
            "--column-order", xgate.ORDER, "--column-order-sha256", data["layout"]["column_order_sha256"],
            "--x-input", data["X"]["path"], "--x-sha256", data["X"]["sha256"],
            "--d-input", data["D"]["path"], "--d-sha256", data["D"]["sha256"],
            "--schur-input", data["S"]["path"], "--schur-sha256", data["S"]["sha256"],
            "--symmetry", "symmetric",
        ]
    else:
        command = [
            build_record["factor"]["binary"]["path"], "--rows", H, "--cols", H,
            "--input-rows", H, "--input-cols", H, "--rank", data["candidate_rank"], "--prime", PRIME,
            "--input", data["S"]["path"], "--input-sha256", data["S"]["sha256"],
            "--factor-input", data["factorization"]["path"],
            "--factor-format", "float32-le-row-major",
            "--factor-sha256", data["factorization"]["sha256"],
            "--row-order", data["factor_capture"]["row_order"]["path"],
            "--row-order-sha256", data["factor_capture"]["row_order"]["sha256"],
            "--column-order", data["factor_capture"]["column_order"]["path"],
            "--column-order-sha256", data["factor_capture"]["column_order"]["sha256"],
        ]
    command += ["--row-panel", 256, "--column-tile", 1024,
                "--residual-output", p["residual"], "--output", p["result"]]
    command = list(map(str, command))
    xgate.publish_once(p["launch"], {
        "status": f"S_{stage}_launch_reserved_no_retry", "created_utc": xgate.now(),
        "pid": os.getpid(), "stage": stage, "command": command, "input": data,
        "build": build_record, "resource": plan, "predecessor": predecessor,
        "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP,
        "single_array_byte_cap": ARRAY_CAP, "no_retry": True, "no_refactor": True,
    })
    started = time.monotonic()
    result = execution = failure = None
    verified = False
    try:
        execution = oracle.helper.bounded_run(command, p)
        result, _ = b.read_json(p["result"])
        verified = (validate_schur if stage == "schur" else validate_factor)(result, data, p["residual"])
        for item in build_record["source"].values():
            pilot.verify(item)
        for item in data["parent_artifact"].values():
            pilot.verify(item)
        for item in (build_record["schur"]["binary"], build_record["schur"]["binary"]["receipt"],
                     build_record["factor"]["source"], build_record["factor"]["binary"],
                     build_record["factor"]["binary"]["receipt"],
                     build_record["factor"]["manifest"], build_record["capture_binary"]):
            pilot.verify(item)
        for item in data["factor_capture"].values():
            pilot.verify(item)
        if predecessor:
            pilot.verify(predecessor)
    except Exception as error:
        failure, verified = str(error), False
    retained = {key: b.record(p[key]) for key in ("result", "residual", "stdout", "stderr")
                if p[key].exists()}
    retained = {{"result": "native_result", "residual": "complete_residual_stream"}.get(k, k): v
                for k, v in retained.items()}
    xgate.publish_once(p["stage"], {
        "status": "completed" if failure is None else "incomplete_or_invalid",
        "completed_utc": xgate.now(), "launch": b.record(p["launch"]), "command": command,
        "execution": execution, "failure": failure, "wall_seconds": time.monotonic() - started,
        "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP,
        "single_array_byte_cap": ARRAY_CAP, "retained_artifact": retained, "no_retry": True,
    })
    exact_rank = stage == "factor" and verified
    envelope = {
        "status": "accepted" if verified else f"S_{stage}_not_accepted",
        "accepted": verified, "stage": stage, "type": "050", "prime": PRIME,
        "rows": H, "cols": H, "candidate_rank": data["candidate_rank"],
        "schur_identity_verified": verified if stage == "schur" else predecessor is not None,
        "exact_S_rank_certified": exact_rank,
        "certified_S_rank": data["candidate_rank"] if exact_rank else None,
        "physical_wall_rank": 2 * M + data["candidate_rank"] if exact_rank else None,
        "physical_wall_nullity": H - data["candidate_rank"] if exact_rank else None,
        "certified_S_determinant_mod_prime": data["candidate_determinant_mod_prime"] if exact_rank else None,
        "physical_wall_determinant_mod_prime": data["candidate_wall_determinant_mod_prime"] if exact_rank else None,
        "physical_wall_rank_identity": "rank([[0,B],[B^T,D]])=2*rank(B)+rank(S)",
        "checked_entries": result.get("checked_entries") if result else None,
        "nonzero_residual_count": result.get("nonzero_residual_count") if result else None,
        "input": data, "build": build_record, "predecessor": predecessor,
        "launch": b.record(p["launch"]), "stage_record": b.record(p["stage"]),
        "retained_artifact": retained, "command": command, "execution": execution,
        "failure": failure, "no_retry": True, "no_refactor": True, "rank_recomputed": False,
        "scope": ("physical Schur identity only; saved factor rank remains a candidate"
                  if stage == "schur" else "complete physical Schur and S/LU identity rank certificate"),
    }
    xgate.publish_once(p["certificate"], envelope)
    print(json.dumps({key: envelope[key] for key in (
        "status", "stage", "checked_entries", "nonzero_residual_count",
        "exact_S_rank_certified", "certified_S_rank", "physical_wall_rank")}, indent=2))
    if not verified:
        raise RuntimeError(failure or f"complete S {stage} identity failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build-only", action="store_true")
    parser.add_argument("--stage", choices=("schur", "factor"))
    args = parser.parse_args()
    require(args.build_only != (args.stage is not None),
            "choose exactly one of --build-only or --stage schur|factor")
    if args.build_only:
        built = build()
        print(json.dumps({
            "status": "source_and_checker_build_verified_no_numerical_run",
            "source": built["source"][Path(__file__).name],
            "schur_checker": built["schur"]["binary"],
            "factor_checker": built["factor"]["binary"],
            "capture_checker": built["capture_binary"],
            "capture_build_key": built["capture_manifest"]["cache_key_sha256"],
        }, indent=2))
    else:
        run(args.stage)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-pilot-050-S: {error}") from error
