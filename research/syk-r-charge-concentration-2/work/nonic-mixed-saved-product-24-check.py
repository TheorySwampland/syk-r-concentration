"""Bind saved chi24 ordinary second-order products and check their three identities.

    uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage prepare
    uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage u
    uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage z
    uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage h2
    uv run --no-project python work/nonic-mixed-saved-product-24-check.py --stage collect

Prepare compiles and binds bounded metadata, but only stats mathematical binary
inputs. Each identity is a separate, never-repeated numerical launch. Complete
nonzero residual triplets and launch markers survive failure. The generic native
checker also supports the other four ordinary square-partner chains.

This adapter certifies saved-product provenance only. The specified H2 minor,
its rank lower bound, and the orbit/cohomology conclusion are separate gates.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"
PREFIX = "nonic-mixed-saved-product-24"
SOURCE = WORK / "nonic-mixed-saved-product-engine.cpp"
HELPER = WORK / "nonic-retained-star-factor-check.py"
HELPER_SHA = "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
SMALL_CAP, RESERVE, DISK_RESERVE = 16 << 20, (1 << 30) + (16 << 20), 16 << 30
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
IDENTITY = {"u": "G^T*K=U", "z": "B*Z=U_W", "h2": "U_U^T*Z-Z^T*U_U=H2"}
STAGE_INPUT = {"u": ("g", "k", "u"), "z": ("b", "z", "u"), "h2": ("z", "h2", "u")}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves research unit: {path}")
    return path


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(1 << 20):
            digest.update(block)
    return digest.hexdigest()


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": sha(path)}


def small_record(path):
    path = unit_path(path)
    require(path.is_file() and path.stat().st_size < SMALL_CAP,
            f"bounded metadata/source limit exceeded: {path}")
    return record(path)


def read(path):
    path = unit_path(path)
    small_record(path)
    return json.loads(path.read_text())


def verify(value, content=True):
    path = unit_path(value["path"])
    size = value.get("bytes", value.get("byte_count"))
    require(path.is_file() and (size is None or path.stat().st_size == size),
            f"artifact missing or byte length changed: {path}")
    if content:
        require(small_record(path)["sha256"] == value["sha256"], f"bounded artifact changed: {path}")
    return path


def certificate(value):
    return read(verify(value))


def same_file(a, b):
    return unit_path(a["path"]) == unit_path(b["path"]) and a["sha256"] == b["sha256"]


def fresh(*paths):
    for path in paths:
        require(not path.exists() and not path.is_symlink(), f"refusing to replace artifact: {path}")
        require(not list(path.parent.glob(path.name + ".partial.*")), f"partial artifact exists: {path}")


def publish(path, value):
    fresh(path)
    partial = path.with_name(path.name + f".partial.{os.getpid()}")
    with partial.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.link(partial, path)
    partial.unlink()


def paths(stage=None):
    if stage is None:
        return {"manifest": WORK / f"{PREFIX}-manifest.json",
                "report": WORK / f"{PREFIX}-report.json"}
    return {"native": WORK / f"{PREFIX}-{stage}-native.json",
            "report": WORK / f"{PREFIX}-{stage}-report.json",
            "launch": WORK / f"{PREFIX}-{stage}-launch.json",
            "residual": TMP / f"{PREFIX}-{stage}-residual.bin",
            "stdout": TMP / f"{PREFIX}-{stage}.stdout",
            "stderr": TMP / f"{PREFIX}-{stage}.stderr"}


def helper():
    require(small_record(HELPER)["sha256"] == HELPER_SHA, "frozen toolchain helper changed")
    spec = importlib.util.spec_from_file_location("saved_product_build_helper", HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.SOURCE = SOURCE
    return module


def basis(piece, dimension, rank):
    data = {key: verify(piece[key]).read_bytes()
            for key in ("original_W", "original_U", "original_sorted_source", "combined_basis")}
    w, u, combined = (data[key] for key in ("original_W", "original_U", "combined_basis"))
    require(combined == w + u and len(w) == 4 * rank["rows"]
            and len(u) == 4 * rank["cols"] and len(combined) == 4 * dimension,
            "cross basis is not physical W then physical U")
    values = [v[0] for v in struct.iter_unpack("<I", combined)]
    sorted_values = [v[0] for v in struct.iter_unpack("<I", data["original_sorted_source"])]
    require(len(set(values)) == dimension and sorted(values) == sorted_values,
            "combined physical basis differs from sorted source basis")
    require(rank["metadata"]["row_basis_sha256"] == piece["original_W"]["sha256"]
            and rank["metadata"]["column_basis_sha256"] == piece["original_U"]["sha256"],
            "physical basis differs from authoritative original B metadata")


def dense_descriptor(value, rows, cols):
    require(value["rows"] == rows and value["cols"] == cols
            and value["byte_count"] == 4 * rows * cols
            and value["format"] == "float32-le-row-major", "saved dense shape or format changed")
    path = verify(value, content=False)
    return {"path": str(path), "sha256": value["sha256"], "bytes": value["byte_count"],
            "rows": rows, "cols": cols, "format": value["format"]}


def binding():
    """Only bounded source/metadata and basis hashes; mathematical inputs are statted."""
    manifest_path = WORK / "nonic-mixed-second-order-24-manifest.json"
    coupling_path = WORK / "nonic-mixed-second-order-24-coupling.json"
    restoration_path = WORK / "nonic-chi24-wall-restoration.json"
    partner_path = WORK / "nonic-retained-square-201-manifest.json"
    m, c, root, partner = (read(p) for p in (manifest_path, coupling_path, restoration_path, partner_path))
    mrec, crec = small_record(manifest_path), small_record(coupling_path)
    require((m["prime"], m["rows"], m["columns"], m["row_old_character"],
             m["column_old_character"], m["column_case"]) == (PRIME, 40365, 37806, 24, 1033, "201"),
            "unexpected literal ordinary case24 pair")
    dim, n, h = m["rows"], m["columns"] // 2, c["kernel_cols"]
    require((c["prime"], c["b_size"], c["kernel_rows"], h) == (PRIME, n, dim, 879)
            and c["identity"] == "U=G^T K; Z=B^-1 U_W; H2=U_U^T Z-Z^T U_U=U^T A^-1 U"
            and c["a_block_convention"] == "A=[[0,B],[-B^T,0]], row and column order W+U"
            and c["preparation_manifest"] == mrec, "saved ordinary product coordinate/sign contract changed")
    for key in ("old_coefficient_json", "old_coefficient_binary", "perturbation_json",
                "perturbation_binary", "preparation_source", "basis_helper_source",
                "cross_generator_source", "included_generator_source"):
        verify(m[key])
    transport = m["coefficient_transport"]
    require(transport["signed_round_trip_to_original_gamma_exact"] is True
            and transport["top_orientation_sign_both_directions"] == 1
            and transport["C0_transformed_for_this_literal_probe"] is False,
            "whole-family gamma transport binding changed")
    for key in ("source_perturbation_json", "source_perturbation_binary"):
        verify(transport[key])
    original_source = WORK / "nonic-mixed-second-order-engine.cpp"
    require(small_record(original_source)["sha256"]
            == c["source_sha256"][original_source.name], "original product producer source changed")
    left_rank, right_rank = (certificate(m[key]) for key in ("old_row_rank_certificate", "old_column_rank_certificate"))
    basis(m["row_basis"], dim, left_rank)
    basis(m["column_basis"], 2 * n, right_rank)
    for r in (left_rank, right_rank):
        require(r["metadata"]["coefficient_sha256"] == m["old_coefficient_json"]["sha256"],
                "wall block does not use the unchanged original C0")
    require(right_rank["rows"] == right_rank["cols"] == n
            and m["column_basis"]["W_dimension"] == m["column_basis"]["U_dimension"] == n,
            "partner is not square in the supplied physical W/U order")

    cross = certificate(c["cross_certificate"])
    require(cross["preparation_manifest"] == mrec
            and cross["construction"]["prime"] == PRIME
            and cross["construction"]["rows"] == dim and cross["construction"]["columns"] == 2 * n
            and cross["construction"]["pairing"] == "top(row wedge coefficient wedge column)"
            and cross["construction"]["basis_order"] == "supplied input order for each basis"
            and cross["construction"]["matrix_bytes"] == cross["matrix"]["bytes"]
            and cross["construction"]["nonzero_records"] * 10 == cross["matrix"]["bytes"],
            "physical G construction descriptor changed")
    g = {**cross["matrix"], "path": str(verify(cross["matrix"], content=False))}
    require(unit_path(c["g_input"]) == unit_path(g["path"]) and c["g_sha256"] == g["sha256"],
            "saved U producer used a different G stream")
    for key in ("cross_generator_source", "included_generator_source"):
        source = unit_path(m[key]["path"])
        require(m[key]["sha256"] == cross["source_sha256"][source.name]
                == c["source_sha256"][source.name], "G source does not match the original construction")
    argv = m["planned_cross_argv"]
    require(len(argv) == 11 and len(set(argv[1::2])) == 5, "unexpected original cross command")
    option = dict(zip(argv[1::2], argv[2::2]))
    require(set(option) == {"--row-basis", "--column-basis", "--coeff", "--prime", "--output"}
            and unit_path(option["--row-basis"]) == unit_path(m["row_basis"]["combined_basis"]["path"])
            and unit_path(option["--column-basis"]) == unit_path(m["column_basis"]["combined_basis"]["path"])
            and unit_path(option["--coeff"]) == unit_path(m["perturbation_binary"]["path"])
            and unit_path(option["--output"]) == unit_path(g["path"]) and option["--prime"] == "251",
            "physical cross recipe uses different bases, coefficient, output, or prime")

    kmeta = certificate(c["kernel_certificate"])
    k = dense_descriptor(kmeta["kernel"], dim, h)
    require(unit_path(c["kernel_input"]) == unit_path(k["path"]) and c["kernel_sha256"] == k["sha256"],
            "saved U producer used a different K")
    require(root["status"] == "old_chi24_physical_wall_and_complete_kernel_restored"
            and root["prime"] == PRIME and root["character"] == 24
            and root["wall"]["dimension"] == dim and root["wall"]["complete_physical_kernel_dimension"] == h
            and root["wall"]["certified_exact_rank"] == dim - h
            and root["K_evidence"]["complete_kernel_certified_by_combined_wall_bounds"] is True
            and same_file(root["physical_input_binding"]["K"], k)
            and root["physical_input_binding"]["basis_sha256"]
            == {"W": m["row_basis"]["original_W"]["sha256"], "U": m["row_basis"]["original_U"]["sha256"]},
            "saved K is not the accepted complete physical chi24 kernel")
    # Reuse accepted evidence by exact small-file binding; do not rerun its identities.
    for key in ("K_manifest", "K_report", "K_physical_identity"):
        verify(root["source"][key])
    kmanifest = certificate(root["source"]["K_manifest"])
    require(kmanifest["source_metadata"]["kernel_certificate"] == c["kernel_certificate"],
            "accepted K proof refers to another original kernel metadata record")

    require(partner["status"] == "retained_square_factor_prepared_not_certified"
            and (partner["prime"], partner["case"], partner["literal_old_character"],
                 partner["rows"], partner["cols"], partner["candidate_rank"])
            == (PRIME, "201", 1033, n, n, n)
            and same_file(partner["source_metadata"]["original_B"], m["old_column_rank_certificate"])
            and partner["original_B"]["sha256"] == right_rank["input_sha256"]
            and partner["physical_metadata"] == right_rank["metadata"]
            and partner["physical_metadata"]["row_basis_sha256"] == m["column_basis"]["original_W"]["sha256"]
            and partner["physical_metadata"]["column_basis_sha256"] == m["column_basis"]["original_U"]["sha256"],
            "B201 proof adapter uses a different original physical square B")
    bpath = verify(partner["original_B"], content=False)
    b = {"path": str(bpath), "bytes": partner["original_B"]["bytes"],
         "sha256": partner["original_B"]["sha256"], "rows": n, "cols": n}
    require(b["bytes"] % 10 == 0, "B stream byte length is not packed <IIH>")
    artifact = {"g": g, "k": k, "b": b,
                "u": dense_descriptor(c["u"], 2 * n, h),
                "z": dense_descriptor(c["z"], n, h),
                "h2": dense_descriptor(c["matrix"], h, h)}
    return {
        "prime": PRIME, "m": dim, "n": n, "h": h, "artifact": artifact,
        "original_manifest": mrec, "original_coupling": crec, "original_cross": c["cross_certificate"],
        "original_kernel": c["kernel_certificate"], "complete_kernel_aggregate": small_record(restoration_path),
        "complete_kernel_evidence": {key: root["source"][key]
                                     for key in ("K_manifest", "K_report", "K_physical_identity")},
        "partner_preparation_manifest": small_record(partner_path),
        "original_row_rank_metadata": m["old_row_rank_certificate"],
        "original_partner_rank_metadata": m["old_column_rank_certificate"],
        "row_basis": m["row_basis"], "column_basis": m["column_basis"],
        "old_coefficient_json": m["old_coefficient_json"], "old_coefficient_binary": m["old_coefficient_binary"],
        "perturbation_json": m["perturbation_json"], "perturbation_binary": m["perturbation_binary"],
        "coefficient_transport": transport, "cross_source": m["cross_generator_source"],
        "cross_included_source": m["included_generator_source"], "original_product_source": small_record(original_source),
        "original_cross_argv": argv,
        "coordinate_sign_derivation": {
            "G": "top(row wedge transported gamma1041 wedge column), in original row-W+U and partner-W+U order",
            "U": "original producer writes full U=G^T*K before overwriting its first half",
            "Z": "original producer scatters its solution through column_order into physical partner U order",
            "H2": "original producer forms P=U_U^T*Z then saves P-P^T, including zero diagonal",
            "partner_A": "A=[[0,B],[-B^T,0]]",
            "minimal_inverse_action": "If B is nonsingular, B*Z=U_W gives the required half inverse; no full Y needed",
        },
        "identity": IDENTITY, "rank_computed": False, "large_input_hashes_checked_by_prepare": False,
        "H2_minor_size_for_separate_terminal_gate": c["minor"]["size"],
    }


def accepted_partner(d):
    report_path = WORK / "nonic-retained-square-201-report.json"
    report = read(report_path)
    native = certificate(report["native_result"])
    manifest = certificate(report["preparation_manifest"])
    n = d["n"]
    require(report["status"] == "retained_B_factor_identity_verified"
            and (report["case"], report["literal_old_character"], report["rank"]) == ("201", 1033, n)
            and report["nonzero_residual_count"] == 0
            and report["preparation_manifest"] == d["partner_preparation_manifest"]
            and native["prime"] == PRIME and native["rows"] == native["cols"] == n
            and native["all_entries_checked"] is True and native["checked_entries"] == n * n
            and native["factorization_verified"] is True and native["rank_certified_by_full_identity"] is True
            and native["certified_rank"] == n and native["nonzero_residual_count"] == 0
            and native["input_sha256"] == d["artifact"]["b"]["sha256"]
            and unit_path(native["input_path"]) == unit_path(d["artifact"]["b"]["path"])
            and native["factor_sha256"] == manifest["retained_factor"]["sha256"]
            and native["all_four_expected_sha256_verified"] is True,
            "B201 nonsingularity is not established by its full accepted identity")
    return {"report": small_record(report_path), "native": report["native_result"],
            "manifest": report["preparation_manifest"], "rank": n}


def memory(d, stage):
    m, n, h = d["m"], d["n"], d["h"]
    arrays = {"u_mapping": 8 * n * h}
    if stage in ("u", "z"):
        rows, name = (m, "k") if stage == "u" else (n, "z")
        target = 2 * n if stage == "u" else n
        arrays.update({f"{name}_mapping": 4 * rows * h, "source_canonical_u16": 2 * rows * h,
                       "target_int64": 8 * target * h, "target_degree_u64": 8 * target})
        records = d["artifact"]["g" if stage == "u" else "b"]["bytes"] // 10
        require(records * 62500 < 1 << 63, "sparse accumulation exceeds signed int64")
    else:
        arrays.update({"z_mapping": 4 * n * h, "h2_mapping": 4 * h * h,
                       "u_U_canonical_double": 8 * n * h, "z_canonical_double": 8 * n * h,
                       "pairing_product_double": 8 * h * h})
        require(n * 62500 < 1 << 53, "dense dot bound reaches 2^53")
    peak = sum(arrays.values()) + RESERVE
    require(max(arrays.values()) < ARRAY_CAP and peak < RSS_CAP, "native resource plan exceeds cap")
    return {"array": arrays, "reserve_bytes": RESERVE, "planned_peak_bytes": peak,
            "single_array_cap_bytes": ARRAY_CAP, "resident_cap_bytes": RSS_CAP}


def disk(d, stage):
    rows = 2 * d["n"] if stage == "u" else d["n"] if stage == "z" else d["h"]
    worst = 10 * rows * d["h"]
    return {"complete_nonzero_residual_byte_bound": worst, "text_log_allowance_bytes": 64 << 20,
            "free_space_reserve_bytes": DISK_RESERVE,
            "minimum_free_before_stage_bytes": worst + (64 << 20) + DISK_RESERVE,
            "new_dense_matrix_bytes": 0}


def build():
    h = helper()
    chain = h.toolchain()
    material = {"source": small_record(SOURCE), "adapter": small_record(__file__),
                "helper": small_record(HELPER), "toolchain": chain}
    key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"{PREFIX}-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete build cache")
        old = json.loads(receipt.read_text())
        require(old["material"] == material and old["binary"] == record(binary), "stale native build cache")
    else:
        partial = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, partial)
        command = [chain["compiler"]["path"], str(SOURCE), "-o", str(partial), *chain["flags"]]
        subprocess.run(command, cwd=UNIT, env={**os.environ, **ENV}, check=True, timeout=180,
                       capture_output=True, text=True)
        require(material["source"] == small_record(SOURCE) and material["adapter"] == small_record(__file__),
                "implementation changed during compilation")
        os.link(partial, binary)
        partial.unlink()
        publish(receipt, {"material": material, "binary": record(binary), "build_key_sha256": key,
                          "command": command, "dynamic_link": h.output(["otool", "-L", binary])})
    return {"material": material, "binary": record(binary), "receipt": record(receipt),
            "build_key_sha256": key}


def build_guard(b, toolchain=False):
    for key in ("source", "adapter", "helper"):
        require(small_record(b["material"][key]["path"]) == b["material"][key], "frozen build source changed")
    require(record(b["binary"]["path"]) == b["binary"] and record(b["receipt"]["path"]) == b["receipt"],
            "native executable or build receipt changed")
    receipt = json.loads(Path(b["receipt"]["path"]).read_text())
    require(receipt["material"] == b["material"] and receipt["binary"] == b["binary"]
            and receipt["build_key_sha256"] == b["build_key_sha256"], "native build provenance changed")
    if toolchain:
        require(helper().toolchain() == b["material"]["toolchain"], "compiler/header/runtime binding changed")


def prepare():
    p = paths()
    fresh(p["manifest"], p["report"], *(value for stage in IDENTITY for value in paths(stage).values()))
    d = binding()
    b = build()
    publish(p["manifest"], {
        "status": "saved_ordinary_product_prepared_not_checked", "binding": d, "build": b,
        "memory": {stage: memory(d, stage) for stage in IDENTITY},
        "disk": {stage: disk(d, stage) for stage in IDENTITY},
        "environment": ENV, "time_limit_seconds_per_stage": TIME_CAP,
        "output": {stage: {key: str(value) for key, value in paths(stage).items()} for stage in IDENTITY},
        "numerical_launch_owner": "/root/rank_engine_plan", "native_run_started": False,
        "partner_full_rank_required_at_numerical_launch": True, "rank_or_orbit_claim": False,
    })
    print(json.dumps({"status": "prepared_not_checked", "manifest": str(p["manifest"]),
                      "native_run_started": False}))


def prepared():
    p = paths()
    manifest = read(p["manifest"])
    d = binding()
    require(manifest["status"] == "saved_ordinary_product_prepared_not_checked"
            and manifest["binding"] == d and manifest["environment"] == ENV
            and manifest["time_limit_seconds_per_stage"] == TIME_CAP,
            "prepared product dependencies changed")
    for stage in IDENTITY:
        require(manifest["memory"][stage] == memory(d, stage)
                and manifest["disk"][stage] == disk(d, stage), "prepared resource plan changed")
    build_guard(manifest["build"], toolchain=True)
    return d, manifest


def execute(stage, command, p):
    fresh(*p.values())
    publish(p["launch"], {"status": "launched_no_repeat", "stage": stage, "command": command,
                          "time_limit_seconds": TIME_CAP, "environment": ENV, "pid": os.getpid()})
    start = time.monotonic()
    with p["stdout"].open("xb") as out, p["stderr"].open("xb") as err:
        process = subprocess.Popen(command, cwd=UNIT, env={**os.environ, **ENV},
                                   stdout=out, stderr=err, start_new_session=True)
        try:
            code = process.wait(timeout=TIME_CAP)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            raise RuntimeError(f"{stage} exceeded 300 seconds; marker, logs and partial residual retained")
    return {"exit_code": code, "wall_seconds": time.monotonic() - start,
            "stdout": record(p["stdout"]), "stderr": record(p["stderr"]),
            "launch": small_record(p["launch"])}


def check_result(result, d, stage, p):
    rows = 2 * d["n"] if stage == "u" else d["n"] if stage == "z" else d["h"]
    require(result["status"] in ("saved_product_identity_verified", "saved_product_identity_mismatch")
            and result["stage"] == stage and result["prime"] == PRIME
            and (result["kernel_rows"], result["b_size"], result["kernel_cols"]) == (d["m"], d["n"], d["h"])
            and result["identity"] == IDENTITY[stage] and result["rank_computed"] is False
            and result["all_entries_checked"] is True and result["checked_entries"] == rows * d["h"]
            and result["all_expected_sha256_verified_before_and_after"] is True
            and result["memory_plan"] == memory(d, stage) and result["peak_resident_bytes"] < RSS_CAP,
            "native result differs from the complete prepared identity")
    require(set(result["input"]) == set(STAGE_INPUT[stage]), "native input set changed")
    for key in STAGE_INPUT[stage]:
        expected = d["artifact"][key]
        require(same_file(result["input"][key], expected)
                and result["input"][key]["bytes"] == expected["bytes"], f"native {key} binding changed")
        if key not in ("g", "b"):
            encoding = result["encoding"][key]
            require(encoding["finite_integral_verified"] is True
                    and encoding["absolute_integer_lift_limit"] == 1 << 53
                    and encoding["checked_entries"] == expected["bytes"] // 4,
                    f"native {key} integer encoding was not fully checked")
    residual = result["residual"]
    require(unit_path(residual["path"]) == p["residual"]
            and residual["rows"] == rows and residual["cols"] == d["h"]
            and residual["nonzero_count"] == result["nonzero_residual_count"]
            and residual["bytes"] == 10 * result["nonzero_residual_count"]
            and p["residual"].stat().st_size == residual["bytes"], "complete residual stream binding changed")
    if result["nonzero_residual_count"] == 0:
        require(residual["sha256"] == hashlib.sha256(b"").hexdigest(), "zero residual has wrong byte hash")
    return result["status"] == "saved_product_identity_verified" and result["nonzero_residual_count"] == 0


def run(stage):
    d, manifest = prepared()
    partner = accepted_partner(d)
    p = paths(stage)
    fresh(*p.values())
    require(shutil.disk_usage(UNIT).free >= disk(d, stage)["minimum_free_before_stage_bytes"],
            "insufficient disk for complete failure residual and reserve")
    command = [manifest["build"]["binary"]["path"], "--stage", stage, "--prime", "251",
               "--kernel-rows", str(d["m"]), "--b-size", str(d["n"]), "--kernel-cols", str(d["h"])]
    for key in STAGE_INPUT[stage]:
        source = d["artifact"][key]
        command.extend([f"--{key}-input", source["path"], f"--{key}-sha256", source["sha256"]])
    command.extend(["--residual-output", str(p["residual"]), "--output", str(p["native"])])
    # The operator owns scheduling. This additional lock prevents this adapter
    # from overlapping its stages or the shared retained-factor checker.
    lock = TMP / "nonic-retained-star-factor-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "stage": f"saved-product24-{stage}"}) + "\n")
    try:
        execution = execute(stage, command, p)
        require(execution["exit_code"] in (0, 2) and p["native"].is_file(),
                "native stage failed before publishing a complete residual; artifacts retained")
        result = read(p["native"])
        okay = check_result(result, d, stage, p)
        require(execution["exit_code"] == (0 if okay else 2), "native status and exit code disagree")
        require(binding() == d and accepted_partner(d) == partner, "physical provenance changed during native stage")
        build_guard(manifest["build"])
        publish(p["report"], {
            "status": "saved_product_identity_verified" if okay else "saved_product_identity_failed",
            "stage": stage, "identity": IDENTITY[stage], "preparation_manifest": small_record(paths()["manifest"]),
            "partner_nonsingularity": partner, "native_result": small_record(p["native"]),
            "execution": execution, "command": command, "checked_entries": result["checked_entries"],
            "nonzero_residual_count": result["nonzero_residual_count"], "residual": result["residual"],
            "rank_computed": False, "rank_or_orbit_claim": False,
        })
        print(json.dumps({"status": "verified" if okay else "failed", "stage": stage,
                          "nonzero_residual_count": result["nonzero_residual_count"], "report": str(p["report"])}))
    finally:
        lock.unlink()


def collect():
    p = paths()
    fresh(p["report"])
    d, manifest = prepared()
    partner = accepted_partner(d)
    evidence = {}
    for stage in IDENTITY:
        stage_paths = paths(stage)
        report = read(stage_paths["report"])
        native = certificate(report["native_result"])
        require(report["status"] == "saved_product_identity_verified" and report["stage"] == stage
                and report["preparation_manifest"] == small_record(p["manifest"])
                and report["partner_nonsingularity"] == partner
                and report["nonzero_residual_count"] == 0
                and check_result(native, d, stage, stage_paths), f"{stage} identity is not closed")
        verify(report["execution"]["launch"])
        verify(report["execution"]["stdout"])
        verify(report["execution"]["stderr"])
        evidence[stage] = {"report": small_record(stage_paths["report"]), "native": report["native_result"],
                           "identity": IDENTITY[stage], "checked_entries": native["checked_entries"],
                           "residual": native["residual"]}
    publish(p["report"], {
        "status": "saved_ordinary_second_order_provenance_verified", "prime": PRIME,
        "literal_old_character": 24, "partner_case": "201", "orbit": "0O,b0",
        "preparation_manifest": small_record(p["manifest"]), "accepted_partner": partner,
        "complete_kernel_aggregate": d["complete_kernel_aggregate"], "artifact": d["artifact"],
        "identity_evidence": evidence, "saved_H2_physical_provenance_established": True,
        "rank_computed": False, "H2_rank_certified": False,
        "separate_terminal_gate": {"source_metadata": d["original_coupling"],
                                   "specified_minor_size": d["H2_minor_size_for_separate_terminal_gate"]},
        "orbit_restored": False, "ledger_changed": False,
        "scope": "Only saved ordinary U/Z/H2 identities with accepted complete K24 and nonsingular B201.",
    })
    print(json.dumps({"status": "saved_provenance_verified", "report": str(p["report"]),
                      "H2_rank_certified": False}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", required=True, choices=("prepare", "u", "z", "h2", "collect"))
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare()
    elif args.stage == "collect":
        collect()
    else:
        run(args.stage)
