"""Direct saved ordinary U/Z/H2 gates for cases 344, 88, 020, and 010.

    uv run --no-project python work/nonic-mixed-saved-product-check.py --case 344 --stage prepare
    uv run --no-project python work/nonic-mixed-saved-product-check.py --case 344 --stage u
    uv run --no-project python work/nonic-mixed-saved-product-check.py --case 344 --stage z
    uv run --no-project python work/nonic-mixed-saved-product-check.py --case 344 --stage h2
    uv run --no-project python work/nonic-mixed-saved-product-check.py --case 344 --stage collect

Prepare binds original small metadata and compiles the frozen generic native.
It only stats mathematical binary inputs, and does not assert pending roots.
Every numerical stage requires the actual completed physical K root and
nonsingular square-partner proof. Existing case24 files remain immutable.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
UTILITY = WORK / "nonic-mixed-saved-product-24-check.py"
UTILITY_SHA = "28fda7c5324ae5db61277d8510bebb02cc6db6fa87640fdddf84acbe09084d20"
SOURCE = WORK / "nonic-mixed-saved-product-engine.cpp"
SOURCE_SHA = "cccbdf661331bf7f1fadbdad322f719f219e48b574fe758cfc517e8472dac413"
BUILD_PATH = WORK / "nonic-mixed-saved-product-build.json"
CASE = None
PREFIX = None
CONFIG = {
    "344": {"old_prefix": "nonic-mixed-second-order-344", "character": 344,
            "partner": "221", "partner_character": 1353, "gamma": 1041,
            "m": 42608, "n": 20192, "h": 1824, "minor": 1824, "orbit": "0O,b2", "weight": 108},
    "88": {"old_prefix": "nonic-mixed-second-order-88", "character": 88,
           "partner": "211", "partner_character": 1097, "gamma": 1041,
           "m": 41524, "n": 19562, "h": 1400, "minor": 1398, "orbit": "0O,b1", "weight": 72},
    "020": {"old_prefix": "nonic-mixed-second-order-020", "character": 320,
            "partner": "221", "partner_character": 1353, "gamma": 1033,
            "m": 40440, "n": 20192, "h": 1068, "minor": 1064, "orbit": "00,b2", "weight": 9},
    "010": {"old_prefix": "nonic-mixed-second-order", "character": 64,
            "partner": "211", "partner_character": 1097, "gamma": 1033,
            "m": 39206, "n": 19562, "h": 452, "minor": 442, "orbit": "00,b1", "weight": 6},
}


def load_utility():
    if hashlib.sha256(UTILITY.read_bytes()).hexdigest() != UTILITY_SHA:
        raise RuntimeError("frozen case24 utility changed")
    spec = importlib.util.spec_from_file_location("ordinary_saved_product_utility", UTILITY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


p = load_utility()
require, read, record, small_record = p.require, p.read, p.record, p.small_record
fresh, publish, verify, same_file = p.fresh, p.publish, p.verify, p.same_file
unit_path, certificate = p.unit_path, p.certificate
memory, disk, check_result = p.memory, p.disk, p.check_result
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = p.PRIME, p.ARRAY_CAP, p.RSS_CAP, p.TIME_CAP
ENV, IDENTITY, STAGE_INPUT = p.ENV, p.IDENTITY, p.STAGE_INPUT


def select_case(case):
    global CASE, PREFIX
    require(case in CONFIG, "unsupported ordinary case; case24 remains a separate frozen adapter")
    CASE, PREFIX = case, f"nonic-mixed-saved-product-{case}"


def paths(stage=None):
    require(CASE is not None, "select a case before requesting paths")
    if stage is None:
        return {"manifest": WORK / f"{PREFIX}-manifest.json", "report": WORK / f"{PREFIX}-report.json"}
    require(stage in IDENTITY, "unknown product stage")
    return {"native": WORK / f"{PREFIX}-{stage}-native.json",
            "report": WORK / f"{PREFIX}-{stage}-report.json",
            "launch": WORK / f"{PREFIX}-{stage}-launch.json",
            "residual": TMP / f"{PREFIX}-{stage}-residual.bin",
            "stdout": TMP / f"{PREFIX}-{stage}.stdout", "stderr": TMP / f"{PREFIX}-{stage}.stderr"}


def argv_options(argv):
    require(len(argv) % 2 == 1 and len(set(argv[1::2])) == (len(argv) - 1) // 2,
            "original command has duplicate or incomplete options")
    return dict(zip(argv[1::2], argv[2::2]))


def binding():
    """Bind original source contracts without reading mathematical binary inputs."""
    require(CASE is not None, "select a case first")
    fixed = CONFIG[CASE]
    old_prefix = fixed["old_prefix"]
    manifest_path, coupling_path = (WORK / f"{old_prefix}-{name}.json" for name in ("manifest", "coupling"))
    m, c = read(manifest_path), read(coupling_path)
    mrec, crec = small_record(manifest_path), small_record(coupling_path)
    dim, n, h = fixed["m"], fixed["n"], fixed["h"]
    require((m["prime"], m["rows"], m["columns"], m["row_old_character"], m["column_old_character"],
             m["column_case"], m["perturbation_old_character"], m["perturbation_degree"])
            == (PRIME, dim, 2 * n, fixed["character"], fixed["partner_character"],
                fixed["partner"], fixed["gamma"], 9)
            and fixed["character"] ^ fixed["partner_character"] == fixed["gamma"],
            "original manifest does not identify the intended literal ordinary pair")
    require((c["prime"], c["b_size"], c["kernel_rows"], c["kernel_cols"])
            == (PRIME, n, dim, h) and same_file(c["preparation_manifest"], mrec)
            and c["identity"] == "U=G^T K; Z=B^-1 U_W; H2=U_U^T Z-Z^T U_U=U^T A^-1 U"
            and c["a_block_convention"] == "A=[[0,B],[-B^T,0]], row and column order W+U"
            and c["minor"]["size"] == fixed["minor"], "saved product shape or sign contract changed")
    original_sources = {}
    for name in ("nonic-mixed-second-order-engine.cpp", "nonic-mixed-cross-stream.cpp", "nonic-wall-star-stream.cpp"):
        info = small_record(WORK / name)
        require(info["sha256"] == c["source_sha256"][name], "original physical producer source changed")
        original_sources[name] = info
    for key in ("old_coefficient_json", "old_coefficient_binary", "perturbation_json", "perturbation_binary",
                "preparation_source", "basis_helper_source", "transport_helper_source",
                "basis_preparation_helper", "transport_plan", "pilot_preparation_manifest",
                "cross_generator_source", "included_generator_source"):
        if key in m:
            verify(m[key])
    require(m["old_coefficient_preserved"] is True, "original C0 was not preserved")
    if CASE in ("344", "88"):
        transport = m["coefficient_transport"]
        require(transport["signed_round_trip_to_original_gamma_exact"] is True
                and transport["top_orientation_sign_both_directions"] == 1
                and transport["C0_transformed_for_this_literal_probe"] is False,
                "literal transported coefficient contract changed")
        for key in ("source_perturbation_json", "source_perturbation_binary"):
            verify(transport[key])
        coefficient_scope = {"kind": "recorded_whole_family_transport", "transport": transport}
    elif CASE == "020":
        pilot = certificate(m["pilot_preparation_manifest"])
        require(same_file(m["perturbation_json"], pilot["perturbation_json"])
                and same_file(m["perturbation_binary"], pilot["perturbation_binary"]),
                "020 did not retain the original 010 pilot perturbation")
        coefficient_scope = {"kind": "unchanged_010_pilot", "pilot_manifest": m["pilot_preparation_manifest"]}
    else:
        coefficient_scope = {"kind": "original_character1033_pilot", "coefficient": m["perturbation_json"]}
    left_rank, right_rank = (certificate(m[key]) for key in ("old_row_rank_certificate", "old_column_rank_certificate"))
    p.basis(m["row_basis"], dim, left_rank)
    p.basis(m["column_basis"], 2 * n, right_rank)
    require(left_rank["rows"] + left_rank["cols"] == dim and right_rank["rows"] == right_rank["cols"] == n,
            "original block and physical basis dimensions disagree")
    for rank in (left_rank, right_rank):
        require(rank["metadata"]["coefficient_sha256"] == m["old_coefficient_json"]["sha256"],
                "original wall block uses another C0")

    cross = certificate(c["cross_certificate"])
    require(same_file(cross["preparation_manifest"], mrec)
            and cross["construction"]["prime"] == PRIME
            and cross["construction"]["rows"] == dim and cross["construction"]["columns"] == 2 * n
            and cross["construction"]["pairing"] == "top(row wedge coefficient wedge column)"
            and cross["construction"]["basis_order"] == "supplied input order for each basis"
            and cross["construction"]["matrix_bytes"] == cross["matrix"]["bytes"]
            and cross["construction"]["nonzero_records"] * 10 == cross["matrix"]["bytes"],
            "saved physical G construction descriptor changed")
    for name in ("nonic-mixed-cross-stream.cpp", "nonic-wall-star-stream.cpp"):
        require(cross["source_sha256"][name] == original_sources[name]["sha256"],
                "G certificate uses a different physical stream producer")
    g = {**cross["matrix"], "path": str(verify(cross["matrix"], content=False))}
    require(unit_path(c["g_input"]) == unit_path(g["path"]) and c["g_sha256"] == g["sha256"],
            "saved U used another G")
    actual = argv_options(cross["command"])
    require(set(actual) == {"--row-basis", "--column-basis", "--coeff", "--prime", "--output"}
            and unit_path(actual["--row-basis"]) == unit_path(m["row_basis"]["combined_basis"]["path"])
            and unit_path(actual["--column-basis"]) == unit_path(m["column_basis"]["combined_basis"]["path"])
            and unit_path(actual["--coeff"]) == unit_path(m["perturbation_binary"]["path"])
            and unit_path(actual["--output"]) == unit_path(g["path"]) and actual["--prime"] == "251",
            "actual original G command differs from the physical basis/coefficient recipe")
    if "planned_cross_argv" in m:
        planned = argv_options(m["planned_cross_argv"])
        require(set(planned) == set(actual)
                and all(planned[key] == actual[key] if key == "--prime"
                        else unit_path(planned[key]) == unit_path(actual[key]) for key in actual),
                "planned and actual G recipe disagree")
    else:
        require(unit_path(m["planned_sparse_stream"]) == unit_path(g["path"]),
                "original pilot G destination changed")

    kmeta = certificate(c["kernel_certificate"])
    k = p.dense_descriptor(kmeta["kernel"], dim, h)
    require(kmeta["prime"] == PRIME and kmeta["kernel_dimension"] == h
            and unit_path(c["kernel_input"]) == unit_path(k["path"]) and c["kernel_sha256"] == k["sha256"],
            "saved product uses another original physical K")
    kord = kmeta["kernel_coordinate_rows"]
    require(len(kord) == h and len(set(kord)) == h
            and all(type(v) is int and 0 <= v < dim for v in kord), "invalid original K identity-row selector")
    identity_sha = hashlib.sha256(struct.pack(f"<{h}I", *kord)).hexdigest()
    kopts = argv_options(kmeta["command"])
    require(kopts["--d-sha256"] == kmeta["input_sha256"]["d"], "original kernel D recipe changed")
    left_b = {"path": str(unit_path(left_rank["input_path"])), "sha256": left_rank["input_sha256"],
              "rows": left_rank["rows"], "cols": left_rank["cols"], "bytes": 10 * left_rank["input_record_count"]}
    left_d_path = unit_path(kopts["--d"])
    left_d = {"path": str(left_d_path), "sha256": kmeta["input_sha256"]["d"],
              "rows": left_rank["cols"], "cols": left_rank["cols"], "bytes": left_d_path.stat().st_size}
    verify(left_b, content=False)
    require(left_d["bytes"] % 10 == 0, "physical D stream is not packed <IIH>")
    basis_hash = {"W": m["row_basis"]["original_W"]["sha256"], "U": m["row_basis"]["original_U"]["sha256"]}
    root_path = WORK / f"nonic-retained-singular-star-{CASE}-kernel-report.json"
    root_contract = {
        "path": str(root_path), "required_status": "retained_singular_star_kernel_verified",
        "verified_required": True, "physical_kernel_complete_required": True,
        "case": CASE, "literal_old_character": fixed["character"], "wall_dimension": dim,
        "physical_wall_rank": dim - h, "complete_kernel_dimension": h,
        "source_kernel_metadata": c["kernel_certificate"],
        "physical_input_binding": {"K": k, "B": left_b, "D": left_d, "basis_sha256": basis_hash},
        "identity_rows_sha256": identity_sha, "status_not_read_or_assumed_during_prepare": True,
    }
    partner_path = WORK / f"nonic-retained-square-{fixed['partner']}-manifest.json"
    partner = read(partner_path)
    require(partner["status"] == "retained_square_factor_prepared_not_certified"
            and (partner["prime"], partner["case"], partner["literal_old_character"],
                 partner["rows"], partner["cols"], partner["candidate_rank"])
            == (PRIME, fixed["partner"], fixed["partner_character"], n, n, n)
            and same_file(partner["source_metadata"]["original_B"], m["old_column_rank_certificate"])
            and partner["original_B"]["sha256"] == right_rank["input_sha256"]
            and partner["physical_metadata"] == right_rank["metadata"],
            "partner retained-factor proof uses another original physical B")
    b = {"path": str(verify(partner["original_B"], content=False)), "bytes": partner["original_B"]["bytes"],
         "sha256": partner["original_B"]["sha256"], "rows": n, "cols": n}
    require(b["bytes"] % 10 == 0, "physical partner B stream is not packed <IIH>")
    return {
        "case": CASE, "prime": PRIME, "literal_old_character": fixed["character"],
        "partner_case": fixed["partner"], "partner_old_character": fixed["partner_character"],
        "orbit": fixed["orbit"], "orbit_weight": fixed["weight"], "m": dim, "n": n, "h": h,
        "artifact": {"g": g, "k": k, "b": b, "u": p.dense_descriptor(c["u"], 2 * n, h),
                     "z": p.dense_descriptor(c["z"], n, h), "h2": p.dense_descriptor(c["matrix"], h, h)},
        "original_manifest": mrec, "original_coupling": crec, "original_cross": c["cross_certificate"],
        "source_kernel_metadata": c["kernel_certificate"], "pending_root_gate": root_contract,
        "partner_preparation_manifest": small_record(partner_path),
        "original_row_rank_metadata": m["old_row_rank_certificate"],
        "original_partner_rank_metadata": m["old_column_rank_certificate"],
        "row_basis": m["row_basis"], "column_basis": m["column_basis"],
        "old_coefficient_json": m["old_coefficient_json"], "old_coefficient_binary": m["old_coefficient_binary"],
        "perturbation_json": m["perturbation_json"], "perturbation_binary": m["perturbation_binary"],
        "coefficient_scope": coefficient_scope, "original_producer_source": original_sources,
        "original_cross_command": cross["command"], "identity": IDENTITY,
        "coordinate_sign_contract": "U saved before overwrite; Z scattered to physical partner U; H2=P-P^T, P=U_U^T*Z",
        "H2_minor_size_for_separate_terminal_gate": fixed["minor"],
        "rank_computed": False, "large_input_hashes_checked_by_prepare": False,
    }


def accepted_roots(d):
    contract = d["pending_root_gate"]
    root_path = unit_path(contract["path"])
    root = read(root_path)
    require(root["status"] == contract["required_status"] and root["verified"] is True
            and root["physical_kernel_complete"] is True
            and all(root[key] == contract[key] for key in (
                "case", "literal_old_character", "wall_dimension", "physical_wall_rank", "complete_kernel_dimension"))
            and root["prime"] == PRIME and same_file(root["source_kernel_metadata"], d["source_kernel_metadata"]),
            "complete physical star kernel root is pending, failed, or bound to another literal")
    verify(root["source_kernel_metadata"])
    physical = root["physical_input_binding"]
    for key in ("K", "B", "D"):
        expected = contract["physical_input_binding"][key]
        require(same_file(physical[key], expected) and physical[key]["rows"] == expected["rows"]
                and physical[key]["cols"] == expected["cols"], f"accepted physical root {key} binding changed")
    require(physical["basis_sha256"] == contract["physical_input_binding"]["basis_sha256"],
            "accepted physical K root uses another W/U basis")
    native = certificate(root["native_result"])
    verify(root["preparation_manifest"])
    require(native["status"] == "exact_star_kernel_verified" and native["prime"] == PRIME
            and native["wall_rows"] == d["m"] and native["kernel_cols"] == d["h"]
            and native["kernel_sha256"] == d["artifact"]["k"]["sha256"]
            and unit_path(native["kernel_input"]) == unit_path(d["artifact"]["k"]["path"])
            and native["input_sha256"] == physical["B"]["sha256"] and native["d_sha256"] == physical["D"]["sha256"]
            and native["identity_rows_sha256"] == contract["identity_rows_sha256"]
            and native["checked_entries"] == d["m"] * d["h"] and native["nonzero_residual_count"] == 0
            and all(native[key] is True for key in (
                "annihilation_verified", "kernel_columns_independent", "identity_submatrix_verified",
                "all_entries_checked", "all_expected_sha256_verified_before_and_after",
                "identity_rows_prescribed_order_preserved")), "accepted physical kernel identity does not bind saved K")

    partner_path = WORK / f"nonic-retained-square-{d['partner_case']}-report.json"
    partner = read(partner_path)
    result = certificate(partner["native_result"])
    prep = certificate(partner["preparation_manifest"])
    n = d["n"]
    require(partner["status"] == "retained_B_factor_identity_verified"
            and (partner["case"], partner["literal_old_character"], partner["rank"])
            == (d["partner_case"], d["partner_old_character"], n)
            and partner["nonzero_residual_count"] == 0
            and same_file(partner["preparation_manifest"], d["partner_preparation_manifest"])
            and result["prime"] == PRIME and result["rows"] == result["cols"] == n
            and result["all_entries_checked"] is True and result["checked_entries"] == n * n
            and result["factorization_verified"] is True and result["rank_certified_by_full_identity"] is True
            and result["certified_rank"] == n and result["nonzero_residual_count"] == 0
            and result["input_sha256"] == d["artifact"]["b"]["sha256"]
            and unit_path(result["input_path"]) == unit_path(d["artifact"]["b"]["path"])
            and result["factor_sha256"] == prep["retained_factor"]["sha256"]
            and result["all_four_expected_sha256_verified"] is True, "partner nonsingularity gate has not closed")
    return {
        "complete_physical_kernel": {"report": small_record(root_path), "native": root["native_result"],
                                     "manifest": root["preparation_manifest"], "dimension": d["h"],
                                     "physical_wall_rank": d["m"] - d["h"]},
        "square_partner": {"report": small_record(partner_path), "native": partner["native_result"],
                           "manifest": partner["preparation_manifest"], "rank": n},
    }


def material(chain):
    require(small_record(SOURCE)["sha256"] == SOURCE_SHA, "frozen generic product native changed")
    return {"source": small_record(SOURCE), "adapter": small_record(__file__),
            "utility": small_record(UTILITY), "helper": small_record(p.HELPER), "toolchain": chain}


def build_guard(b, toolchain=False):
    for key in ("source", "adapter", "utility", "helper"):
        require(small_record(b["material"][key]["path"]) == b["material"][key], "generic product implementation changed")
    require(b["material"]["source"]["sha256"] == SOURCE_SHA
            and b["material"]["utility"]["sha256"] == UTILITY_SHA, "frozen native/utility binding changed")
    require(record(b["binary"]["path"]) == b["binary"] and record(b["receipt"]["path"]) == b["receipt"],
            "generic native executable or build receipt changed")
    receipt = json.loads(Path(b["receipt"]["path"]).read_text())
    require(receipt["material"] == b["material"] and receipt["binary"] == b["binary"]
            and receipt["build_key_sha256"] == b["build_key_sha256"], "generic build provenance changed")
    if toolchain:
        require(p.helper().toolchain() == b["material"]["toolchain"], "generic compiler/header/runtime binding changed")


def build():
    if BUILD_PATH.exists():
        result = read(BUILD_PATH)
        require(result["status"] == "source_only_generic_saved_product_build_complete", "unexpected shared build receipt")
        build_guard(result["build"], toolchain=True)
        return result["build"]
    fresh(BUILD_PATH)
    helper = p.helper()
    chain = helper.toolchain()
    source = material(chain)
    key = hashlib.sha256(json.dumps(source, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-mixed-saved-product-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete generic build cache")
        old = json.loads(receipt.read_text())
        require(old["material"] == source and old["binary"] == record(binary), "generic build cache changed")
    else:
        partial = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, partial)
        command = [chain["compiler"]["path"], str(SOURCE), "-o", str(partial), *chain["flags"]]
        subprocess.run(command, cwd=UNIT, env={**os.environ, **ENV}, check=True, timeout=180,
                       capture_output=True, text=True)
        require(material(chain) == source, "generic implementation changed during build")
        os.link(partial, binary)
        partial.unlink()
        publish(receipt, {"material": source, "binary": record(binary), "build_key_sha256": key,
                          "command": command, "dynamic_link": helper.output(["otool", "-L", binary])})
    result = {"material": source, "binary": record(binary), "receipt": record(receipt), "build_key_sha256": key}
    publish(BUILD_PATH, {"status": "source_only_generic_saved_product_build_complete",
                         "build": result, "native_run_started": False})
    return result


def prepare():
    f = paths()
    fresh(*f.values(), *(value for stage in IDENTITY for value in paths(stage).values()))
    d = binding()
    b = build()
    publish(f["manifest"], {
        "status": "saved_ordinary_product_prepared_not_checked", "case": CASE, "binding": d,
        "build": b, "shared_build_record": small_record(BUILD_PATH),
        "memory": {stage: memory(d, stage) for stage in IDENTITY},
        "disk": {stage: disk(d, stage) for stage in IDENTITY}, "environment": ENV,
        "time_limit_seconds_per_stage": TIME_CAP,
        "output": {stage: {key: str(value) for key, value in paths(stage).items()} for stage in IDENTITY},
        "numerical_launch_owner": "/root/rank_engine_plan", "native_run_started": False,
        "kernel_and_partner_root_required_at_numerical_launch": True,
        "pending_kernel_gate_status_claimed": False, "rank_or_orbit_claim": False,
    })
    print(json.dumps({"status": "prepared_not_checked", "case": CASE, "manifest": str(f["manifest"]),
                      "pending_root_gate": d["pending_root_gate"]["path"], "native_run_started": False}))


def prepared():
    manifest = read(paths()["manifest"])
    d = binding()
    require(manifest["status"] == "saved_ordinary_product_prepared_not_checked"
            and manifest["case"] == CASE and manifest["binding"] == d and manifest["environment"] == ENV
            and manifest["time_limit_seconds_per_stage"] == TIME_CAP, "generic prepared dependency changed")
    verify(manifest["shared_build_record"])
    for stage in IDENTITY:
        require(manifest["memory"][stage] == memory(d, stage)
                and manifest["disk"][stage] == disk(d, stage), "generic resource plan changed")
    build_guard(manifest["build"], toolchain=True)
    return d, manifest


def run(stage):
    d, manifest = prepared()
    roots = accepted_roots(d)
    f = paths(stage)
    fresh(*f.values())
    require(shutil.disk_usage(UNIT).free >= disk(d, stage)["minimum_free_before_stage_bytes"],
            "insufficient disk for the complete failure residual and reserve")
    command = [manifest["build"]["binary"]["path"], "--stage", stage, "--prime", "251",
               "--kernel-rows", str(d["m"]), "--b-size", str(d["n"]), "--kernel-cols", str(d["h"])]
    for key in STAGE_INPUT[stage]:
        source = d["artifact"][key]
        command.extend([f"--{key}-input", source["path"], f"--{key}-sha256", source["sha256"]])
    command.extend(["--residual-output", str(f["residual"]), "--output", str(f["native"])])
    lock = TMP / "nonic-retained-star-factor-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": CASE, "stage": stage}) + "\n")
    try:
        execution = p.execute(stage, command, f)
        require(execution["exit_code"] in (0, 2) and f["native"].is_file(),
                "native stage stopped before complete residual; artifacts retained without repeat")
        result = read(f["native"])
        okay = check_result(result, d, stage, f)
        require(execution["exit_code"] == (0 if okay else 2), "native completion status and exit code disagree")
        require(binding() == d and accepted_roots(d) == roots, "physical provenance changed during product stage")
        build_guard(manifest["build"])
        publish(f["report"], {
            "status": "saved_product_identity_verified" if okay else "saved_product_identity_failed",
            "case": CASE, "stage": stage, "identity": IDENTITY[stage],
            "preparation_manifest": small_record(paths()["manifest"]), "accepted_roots": roots,
            "native_result": small_record(f["native"]), "execution": execution, "command": command,
            "checked_entries": result["checked_entries"], "nonzero_residual_count": result["nonzero_residual_count"],
            "residual": result["residual"], "rank_computed": False, "rank_or_orbit_claim": False,
        })
        print(json.dumps({"status": "verified" if okay else "failed", "case": CASE, "stage": stage,
                          "nonzero_residual_count": result["nonzero_residual_count"], "report": str(f["report"])}))
    finally:
        lock.unlink()


def collect():
    f = paths()
    fresh(f["report"])
    d, manifest = prepared()
    roots = accepted_roots(d)
    evidence = {}
    for stage in IDENTITY:
        stage_path = paths(stage)
        report = read(stage_path["report"])
        native = certificate(report["native_result"])
        require(report["status"] == "saved_product_identity_verified" and report["case"] == CASE
                and report["stage"] == stage and report["preparation_manifest"] == small_record(f["manifest"])
                and report["accepted_roots"] == roots and report["nonzero_residual_count"] == 0
                and check_result(native, d, stage, stage_path), f"{stage} source identity has not closed")
        for key in ("launch", "stdout", "stderr"):
            verify(report["execution"][key])
        evidence[stage] = {"report": small_record(stage_path["report"]), "native": report["native_result"],
                           "identity": IDENTITY[stage], "checked_entries": native["checked_entries"],
                           "residual": native["residual"]}
    publish(f["report"], {
        "status": "saved_ordinary_second_order_provenance_verified", "case": CASE, "prime": PRIME,
        "literal_old_character": d["literal_old_character"], "partner_case": d["partner_case"],
        "orbit": d["orbit"], "preparation_manifest": small_record(f["manifest"]), "accepted_roots": roots,
        "source_kernel_metadata": d["source_kernel_metadata"], "artifact": d["artifact"],
        "identity_evidence": evidence, "saved_H2_physical_provenance_established": True,
        "rank_computed": False, "H2_rank_certified": False,
        "separate_terminal_gate": {"source_metadata": d["original_coupling"],
                                   "specified_minor_size": d["H2_minor_size_for_separate_terminal_gate"]},
        "orbit_restored": False, "ledger_changed": False,
        "scope": "Only saved U/Z/H2 physical provenance with complete physical K and nonsingular square partner.",
    })
    print(json.dumps({"status": "saved_provenance_verified", "case": CASE, "report": str(f["report"]),
                      "H2_rank_certified": False}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CONFIG), required=True)
    parser.add_argument("--stage", choices=("build", "prepare", "u", "z", "h2", "collect"), required=True)
    args = parser.parse_args()
    select_case(args.case)
    if args.stage == "build":
        build()
        print(json.dumps({"status": "source_only_build_ready", "build": str(BUILD_PATH)}))
    elif args.stage == "prepare":
        prepare()
    elif args.stage == "collect":
        collect()
    else:
        run(args.stage)
