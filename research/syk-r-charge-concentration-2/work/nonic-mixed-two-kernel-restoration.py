"""Restore saved two-kernel products for actual 344/1345 and 88/1089.

    uv run --no-project python <this.py> --case <344|88> --stage prepare
    uv run --no-project python <this.py> --case <344|88> --stage <u|t|la|ures|z|h2|t_factor> --root-go --operator rank_engine_plan
    uv run --no-project python <this.py> --case <344|88> --stage collect

Prepare reads bounded metadata and source, writes prescribed small indices and
builds pinned natives. Mathematical binaries are statted only. Numerical stages
require both complete physical kernel roots, a fresh marker and explicit root
GO. The retained T factor is checked in full, never replaced. The separate H2
terminal adapter alone may factor the historical specified H2 minor once.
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
UTILITY = WORK / "nonic-mixed-saved-product-24-check.py"
UTILITY_SHA = "28fda7c5324ae5db61277d8510bebb02cc6db6fa87640fdddf84acbe09084d20"
ORDINARY = WORK / "nonic-mixed-saved-product-engine.cpp"
ORDINARY_SHA = "cccbdf661331bf7f1fadbdad322f719f219e48b574fe758cfc517e8472dac413"
SOURCE = WORK / "nonic-mixed-two-kernel-restoration-engine.cpp"
DENSE_HELPER = WORK / "nonic-retained-schur-minor-check.py"
DENSE_HELPER_SHA = "e644f6be1b719d548d747e9fd801d56f8eef95c9c28ecf5bd10b08a25a8f5a4a"
CASE, PREFIX = None, None
CONFIG = {
    "344": {"m": 42608, "n": 18932, "a": 1824, "d": 1128, "h": 696,
            "partner_case": "121", "partner_old_character": 1345, "square_root": "1345",
            "b_rank": 18368, "minor": 696, "orbit": "01,b2", "weight": 18, "incoming": 0},
    "88": {"m": 41524, "n": 18244, "a": 1400, "d": 312, "h": 1088,
           "partner_case": "111", "partner_old_character": 1089, "square_root": "111",
           "b_rank": 18088, "minor": 1086, "orbit": "01,b1", "weight": 12, "incoming": 2},
}


def load(name, path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise RuntimeError(f"frozen source changed: {path}")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


p = load("two_kernel_frozen_utility", UTILITY, UTILITY_SHA)
require, read, record, small_record = p.require, p.read, p.record, p.small_record
fresh, publish, verify, same_file = p.fresh, p.publish, p.verify, p.same_file
unit_path, certificate = p.unit_path, p.certificate
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = p.PRIME, p.ARRAY_CAP, p.RSS_CAP, p.TIME_CAP
ENV, RESERVE, DISK_RESERVE = p.ENV, p.RESERVE, p.DISK_RESERVE
IDENTITY = {
    "u": "G^T*K=U", "t": "U^T*K_D=T", "la": "T^T*L_A=0; L_A[F,:]=I",
    "ures": "U*L_A=U_res", "z": "B*Z=U_W", "h2": "U_U^T*Z-Z^T*U_U=H2",
    "t_factor": "T[P,Q]=L*Upper",
}
THIN_INPUT = {"t": ("u", "kd", "t"), "la": ("t", "la", "free"), "ures": ("u", "la", "ures")}


def select_case(case):
    global CASE, PREFIX
    require(case in CONFIG, "unsupported two-kernel branch")
    CASE, PREFIX = case, f"nonic-mixed-two-kernel-restoration-{case}"


def paths(stage=None):
    require(CASE is not None, "select a case first")
    if stage is None:
        return {"manifest": WORK / f"{PREFIX}-manifest.json", "report": WORK / f"{PREFIX}-report.json",
                "free": TMP / f"{PREFIX}-free.u32", "row_order": TMP / f"{PREFIX}-T-row-order.u32",
                "column_order": TMP / f"{PREFIX}-T-column-order.u32"}
    require(stage in IDENTITY, "unknown identity stage")
    return {"native": WORK / f"{PREFIX}-{stage}-native.json", "report": WORK / f"{PREFIX}-{stage}-report.json",
            "launch": WORK / f"{PREFIX}-{stage}-launch.json", "residual": TMP / f"{PREFIX}-{stage}-residual.bin",
            "stdout": TMP / f"{PREFIX}-{stage}.stdout", "stderr": TMP / f"{PREFIX}-{stage}.stderr"}


def options(command):
    require(len(command) % 2 == 1 and len(set(command[1::2])) == (len(command) - 1) // 2,
            "repeated or incomplete original command option")
    return dict(zip(command[1::2], command[2::2]))


def index_raw(values, count, bound, permutation=False):
    require(len(values) == count and len(set(values)) == count
            and all(type(v) is int and 0 <= v < bound for v in values), "invalid prescribed coordinate order")
    require(not permutation or sorted(values) == list(range(count)), "not a full mathematical gather order")
    return struct.pack(f"<{count}I", *values)


def index_descriptor(key, values, count, bound, permutation=False):
    raw = index_raw(values, count, bound, permutation)
    return {"path": str(paths()[key]), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
            "count": count, "bound": bound, "order": "recorded order, not sorted"}, raw


def binding():
    require(CASE in CONFIG, "select a case first")
    f = CONFIG[CASE]
    m, n, a, kd, h = (f[k] for k in ("m", "n", "a", "d", "h"))
    old = f"nonic-mixed-two-kernel-{CASE}"
    mp, rp, cp = (WORK / f"{old}-{kind}.json" for kind in ("manifest", "residual", "coupling"))
    manifest, residual, coupling = (read(path) for path in (mp, rp, cp))
    mrec, rrec, crec = (small_record(path) for path in (mp, rp, cp))
    require((manifest["prime"], manifest["rows"], manifest["columns"], manifest["row_old_character"],
             manifest["column_old_character"], manifest["column_case"])
            == (PRIME, m, 2 * n, int(CASE), f["partner_old_character"], f["partner_case"]),
            "actual two-kernel literal pair changed; 1345 cannot be replaced by 1346")
    require((residual["prime"], residual["a_rows"], residual["a_cols"], residual["d_rows"],
             residual["d_cols"], residual["residual_width"]) == (PRIME, m, a, 2 * n, kd, h)
            and residual["identity"] == "U=G^T KA; T=U^T KD; LA=ker(T^T); Ures=U LA"
            and same_file(residual["preparation_manifest"], mrec)
            and same_file(coupling["preparation_manifest"], mrec)
            and same_file(coupling["first_order_certificate"], rrec)
            and (coupling["prime"], coupling["size"], coupling["rhs_width"], coupling["minor"]["size"])
            == (PRIME, n, h, f["minor"])
            and coupling["identity"] == "Z_C=M^-1*UW_R; Z_Cfree=0; H=UU^T*Z-Z^T*UU"
            and coupling["rhs_row_order"] == "original W followed by original U"
            and coupling["z_row_order"] == "original U", "saved product coordinate/sign metadata changed")
    for key in ("a_kernel_certificate", "d_kernel_certificate"):
        require(same_file(coupling[key], residual[key]), "coupling kernel metadata changed")
    sources = {}
    for metadata in (residual, coupling):
        for filename, digest in metadata["source_sha256"].items():
            rec = small_record(WORK / filename)
            require(rec["sha256"] == digest, f"original producer source changed: {filename}")
            sources[filename] = rec
    for key in ("old_coefficient_json", "old_coefficient_binary", "perturbation_json", "perturbation_binary",
                "preparation_source", "basis_helper_source", "transport_helper_source",
                "cross_generator_source", "included_generator_source"):
        if key in manifest:
            verify(manifest[key])
    transport = manifest["coefficient_transport"]
    require(transport["signed_round_trip_to_original_gamma_exact"] is True
            and transport["top_orientation_sign_both_directions"] == 1
            and transport["C0_transformed_for_this_literal_probe"] is False,
            "whole-family coefficient transport changed")
    for key in ("source_perturbation_json", "source_perturbation_binary"):
        verify(transport[key])
    left_rank, right_rank = (certificate(manifest[key])
                            for key in ("old_row_rank_certificate", "old_column_rank_certificate"))
    p.basis(manifest["row_basis"], m, left_rank)
    p.basis(manifest["column_basis"], 2 * n, right_rank)
    for old_rank in (left_rank, right_rank):
        require(old_rank["metadata"]["coefficient_sha256"] == manifest["old_coefficient_json"]["sha256"],
                "old physical block coefficient differs from C0")

    cross = certificate(residual["cross_certificate"])
    require(same_file(cross["preparation_manifest"], mrec)
            and cross["construction"]["prime"] == PRIME and cross["construction"]["rows"] == m
            and cross["construction"]["columns"] == 2 * n
            and cross["construction"]["pairing"] == "top(row wedge coefficient wedge column)"
            and cross["construction"]["basis_order"] == "supplied input order for each basis"
            and cross["construction"]["matrix_bytes"] == cross["matrix"]["bytes"]
            and cross["construction"]["nonzero_records"] * 10 == cross["matrix"]["bytes"],
            "original physical G construction changed")
    for name in ("nonic-mixed-cross-stream.cpp", "nonic-wall-star-stream.cpp"):
        require(cross["source_sha256"][name] == sources[name]["sha256"], "G source binding changed")
    g = {**cross["matrix"], "path": str(verify(cross["matrix"], content=False)), "rows": m, "cols": 2 * n}
    require(unit_path(residual["g_input"]) == unit_path(g["path"]) and residual["g_sha256"] == g["sha256"],
            "saved U uses another G")
    command = options(cross["command"])
    require(set(command) == {"--row-basis", "--column-basis", "--coeff", "--prime", "--output"}
            and command["--prime"] == "251", "G command interface changed")
    for key, expected in (("--row-basis", manifest["row_basis"]["combined_basis"]["path"]),
                          ("--column-basis", manifest["column_basis"]["combined_basis"]["path"]),
                          ("--coeff", manifest["perturbation_binary"]["path"]), ("--output", g["path"])):
        require(unit_path(command[key]) == unit_path(expected), "G physical basis or coefficient command changed")
    planned = options(manifest["planned_cross_argv"])
    require(set(planned) == set(command) and all(
        planned[key] == command[key] if key == "--prime" else unit_path(planned[key]) == unit_path(command[key])
        for key in command), "actual and planned G recipe disagree")

    ka_meta, kd_meta = (certificate(residual[key]) for key in ("a_kernel_certificate", "d_kernel_certificate"))
    ka, k_d = p.dense_descriptor(ka_meta["kernel"], m, a), p.dense_descriptor(kd_meta["kernel"], 2 * n, kd)
    for key, k in (("a", ka), ("d", k_d)):
        require(unit_path(residual[f"{key}_kernel_input"]) == unit_path(k["path"])
                and residual[f"{key}_kernel_sha256"] == k["sha256"], "saved first product uses another K")
    b = {"path": str(unit_path(right_rank["input_path"])), "sha256": right_rank["input_sha256"],
         "bytes": right_rank["input_record_count"] * 10, "rows": n, "cols": n}
    verify(b, content=False)
    require(unit_path(kd_meta["input_path"]) == unit_path(b["path"]) and kd_meta["input_sha256"] == b["sha256"],
            "K_D is from a different actual B")
    kopen = options(ka_meta["command"])
    left_b = {"path": str(unit_path(left_rank["input_path"])), "sha256": left_rank["input_sha256"],
              "rows": left_rank["rows"], "cols": left_rank["cols"], "bytes": left_rank["input_record_count"] * 10}
    left_d_path = unit_path(kopen["--d"])
    left_d = {"path": str(left_d_path), "sha256": ka_meta["input_sha256"]["d"],
              "rows": left_rank["cols"], "cols": left_rank["cols"], "bytes": left_d_path.stat().st_size}
    verify(left_b, content=False)
    require(kopen["--d-sha256"] == left_d["sha256"] and left_d["bytes"] % 10 == 0, "star D binding changed")
    identity_bytes = index_raw(ka_meta["kernel_coordinate_rows"], a, m)
    star_contract = {
        "path": str(WORK / f"nonic-retained-singular-star-{CASE}-kernel-report.json"),
        "required_status": "retained_singular_star_kernel_verified", "case": CASE,
        "literal_old_character": int(CASE), "wall_dimension": m, "physical_wall_rank": m - a,
        "complete_kernel_dimension": a, "source_kernel_metadata": residual["a_kernel_certificate"],
        "physical_input_binding": {"K": ka, "B": left_b, "D": left_d,
                                  "basis_sha256": {"W": manifest["row_basis"]["original_W"]["sha256"],
                                                   "U": manifest["row_basis"]["original_U"]["sha256"]}},
        "identity_rows_sha256": hashlib.sha256(identity_bytes).hexdigest(),
    }
    square_manifest_path = WORK / f"nonic-retained-singular-square-{f['square_root']}-manifest.json"
    square_manifest = read(square_manifest_path)
    require((square_manifest["case"], square_manifest["literal_old_character"], square_manifest["prime"],
             square_manifest["physical_size"], square_manifest["kernel_cols"], square_manifest["candidate_rank"])
            == (f["square_root"], f["partner_old_character"], PRIME, n, kd, f["b_rank"])
            and same_file(square_manifest["K"], k_d) and same_file(square_manifest["original_B"], b),
            "singular square preparation uses another literal K or B")
    square_contract = {
        "path": str(WORK / f"nonic-retained-singular-square-{f['square_root']}-complete.json"),
        "required_status": "singular_square_complete_kernel_verified", "case": f["square_root"],
        "literal_old_character": f["partner_old_character"], "B_rank": f["b_rank"],
        "physical_wall_rank": 2 * f["b_rank"], "physical_wall_nullity": kd,
        "K": k_d, "physical_B": b, "physical_family": square_manifest["physical_family"],
        "preparation_manifest": small_record(square_manifest_path),
    }
    factor = residual["factorization"]
    require(factor["identity"] == "T[row_order,column_order]=L*Upper; unit L"
            and residual["free_coordinate_order"] == "ascending original KA column index"
            and residual["residual_row_order"] == "original KD physical row order",
            "T factor or residual coordinate contract changed")
    indices, raw = {}, {}
    for key, values, count, bound, perm in (
        ("free", residual["free_a_coordinate_index"], h, a, False),
        ("row_order", factor["row_order"], a, a, True),
        ("column_order", factor["column_order"], kd, kd, True),
    ):
        indices[key], raw[key] = index_descriptor(key, values, count, bound, perm)
    require(sorted(residual["free_a_coordinate_index"]) == residual["free_a_coordinate_index"],
            "recorded free coordinate order is not ascending")
    artifact = {
        "g": g, "k": ka, "kd": k_d, "b": b,
        "u": p.dense_descriptor(residual["u"], 2 * n, a),
        "t": p.dense_descriptor(residual["t"], a, kd),
        "la": p.dense_descriptor(residual["left_kernel"], a, h),
        "ures": p.dense_descriptor(residual["residual"], 2 * n, h),
        "z": p.dense_descriptor(coupling["z"], n, h), "h2": p.dense_descriptor(coupling["form"], h, h),
        "t_factor": p.dense_descriptor(factor["array"], a, kd), **indices,
    }
    require(same_file(coupling["rhs"], artifact["ures"]), "H2 RHS is not the saved residual U")
    return {
        "case": CASE, "prime": PRIME, "literal_old_character": int(CASE), **f,
        "orbit_weight": f["weight"], "artifact": artifact, "original_manifest": mrec,
        "original_residual": rrec, "original_coupling": crec, "original_cross": residual["cross_certificate"],
        "source_kernel_metadata": residual["a_kernel_certificate"], "d_kernel_metadata": residual["d_kernel_certificate"],
        "pending_root_gate": star_contract, "pending_square_root_gate": square_contract,
        "partner_preparation_manifest": small_record(square_manifest_path),
        "old_coefficient_json": manifest["old_coefficient_json"], "old_coefficient_binary": manifest["old_coefficient_binary"],
        "perturbation_json": manifest["perturbation_json"], "perturbation_binary": manifest["perturbation_binary"],
        "row_basis": manifest["row_basis"], "column_basis": manifest["column_basis"],
        "coefficient_transport": transport, "original_producer_source": sources,
        "identity": IDENTITY, "original_cross_command": cross["command"],
        "H2_minor_size_for_separate_terminal_gate": f["minor"],
        "rank_computed": False, "large_input_hashes_checked_by_prepare": False,
    }


def accepted_roots(d):
    contract = d["pending_root_gate"]
    star = read(contract["path"])
    require(star["status"] == contract["required_status"] and star["verified"] is True
            and star["physical_kernel_complete"] is True and star["prime"] == PRIME
            and all(star[key] == contract[key] for key in (
                "case", "literal_old_character", "wall_dimension", "physical_wall_rank", "complete_kernel_dimension"))
            and same_file(star["source_kernel_metadata"], d["source_kernel_metadata"]),
            "complete physical star kernel is pending or bound to another literal")
    physical = star["physical_input_binding"]
    for key in ("K", "B", "D"):
        expected = contract["physical_input_binding"][key]
        require(same_file(physical[key], expected) and physical[key]["rows"] == expected["rows"]
                and physical[key]["cols"] == expected["cols"], "accepted star physical input changed")
    require(physical["basis_sha256"] == contract["physical_input_binding"]["basis_sha256"], "star basis changed")
    native = certificate(star["native_result"])
    verify(star["preparation_manifest"])
    verify(star["source_kernel_metadata"])
    require(native["status"] == "exact_star_kernel_verified" and native["prime"] == PRIME
            and native["wall_rows"] == d["m"] and native["kernel_cols"] == d["a"]
            and native["kernel_sha256"] == d["artifact"]["k"]["sha256"]
            and unit_path(native["kernel_input"]) == unit_path(d["artifact"]["k"]["path"])
            and native["input_sha256"] == physical["B"]["sha256"] and native["d_sha256"] == physical["D"]["sha256"]
            and native["identity_rows_sha256"] == contract["identity_rows_sha256"]
            and native["checked_entries"] == d["m"] * d["a"] and native["nonzero_residual_count"] == 0
            and all(native[key] is True for key in (
                "annihilation_verified", "kernel_columns_independent", "identity_submatrix_verified",
                "all_entries_checked", "all_expected_sha256_verified_before_and_after",
                "identity_rows_prescribed_order_preserved")), "complete K_A native identity is not closed")
    sqc = d["pending_square_root_gate"]
    square = read(sqc["path"])
    require(square["status"] == sqc["required_status"] and square["prime"] == PRIME
            and all(square[key] == sqc[key] for key in (
                "case", "literal_old_character", "B_rank", "physical_wall_rank", "physical_wall_nullity"))
            and same_file(square["K"], sqc["K"]) and same_file(square["physical_B"], sqc["physical_B"])
            and square["physical_family"] == sqc["physical_family"]
            and square["preparation_manifest"] == sqc["preparation_manifest"], "complete K_D root is pending or changed")
    prep = certificate(square["preparation_manifest"])
    rank, kernel = certificate(square["rank_report"]), certificate(square["kernel_report"])
    require(rank["status"] == "singular_square_rank_lower_bound_verified"
            and kernel["status"] == "singular_square_physical_kernel_verified"
            and rank["case"] == kernel["case"] == sqc["case"]
            and rank["B_rank_lower_bound"] == sqc["B_rank"]
            and kernel["independent_kernel_columns"] == d["d"]
            and rank["preparation_manifest"] == kernel["preparation_manifest"] == square["preparation_manifest"]
            and kernel["K"] == prep["K"] and kernel["physical_B"] == prep["original_B"],
            "square completion evidence changed")
    for proof in (rank, kernel):
        certificate(proof["native_result"])
    return {"complete_physical_kernel": {"report": small_record(contract["path"]), "native": star["native_result"],
                                         "manifest": star["preparation_manifest"], "dimension": d["a"]},
            "complete_square_kernel": {"report": small_record(sqc["path"]), "rank_report": square["rank_report"],
                                      "kernel_report": square["kernel_report"], "dimension": d["d"]}}


def ordinary_binding(d, stage):
    return {**d, "h": d["a"] if stage == "u" else d["h"],
            "artifact": {**d["artifact"], "u": d["artifact"]["u" if stage == "u" else "ures"]}}


def memory(d, stage):
    if stage in p.IDENTITY:
        return p.memory(ordinary_binding(d, stage), stage)
    if stage == "t_factor":
        a, kd = d["a"], d["d"]
        panel, tile = min(256, a), min(1024, kd)
        arrays = {"source_mapping": 4 * a * kd, "factor_mapping": 4 * a * kd,
                  "L_panel": 8 * panel * kd, "U_tile": 8 * kd * tile, "product_panel": 8 * panel * tile,
                  "index_and_IO_allowance": 64 * (2 * a + 2 * kd) + (8 << 20)}
        reserve = 2 << 30
    else:
        arrays = {f"{key}_mapping": d["artifact"][key]["bytes"] for key in THIN_INPUT[stage] if key != "free"}
        if stage == "la":
            arrays["free_index_u32"] = 4 * d["h"]
        for key in (("u", "kd") if stage == "t" else ("t", "la") if stage == "la" else ("u", "la")):
            arrays[f"{key}_canonical_double"] = 2 * d["artifact"][key]["bytes"]
        rows, cols = result_shape(d, stage)
        if stage == "la":
            rows = d["d"]
        arrays["product_double"] = 8 * rows * cols
        reserve = RESERVE
    planned = sum(arrays.values()) + reserve
    require(max(arrays.values()) < ARRAY_CAP and planned < RSS_CAP, "planned memory exceeds cap")
    return {"array": arrays, "reserve_bytes": reserve, "planned_peak_bytes": planned,
            "single_array_cap_bytes": ARRAY_CAP, "resident_cap_bytes": RSS_CAP}


def result_shape(d, stage):
    return {"u": (2 * d["n"], d["a"]), "t": (d["a"], d["d"]), "la": (d["a"], d["h"]),
            "ures": (2 * d["n"], d["h"]), "z": (d["n"], d["h"]), "h2": (d["h"], d["h"]),
            "t_factor": (d["a"], d["d"])}[stage]


def disk(d, stage):
    rows, cols = result_shape(d, stage)
    return {"complete_nonzero_residual_byte_bound": 10 * rows * cols, "text_log_allowance_bytes": 64 << 20,
            "free_space_reserve_bytes": DISK_RESERVE,
            "minimum_free_before_stage_bytes": 10 * rows * cols + (64 << 20) + DISK_RESERVE,
            "new_dense_matrix_bytes": 0}


def dense_helper():
    return load("two_kernel_frozen_dense_helper", DENSE_HELPER, DENSE_HELPER_SHA)


def build():
    require(small_record(ORDINARY)["sha256"] == ORDINARY_SHA, "frozen product native changed")
    helper = p.helper()
    helper.SOURCE = SOURCE
    chain = helper.toolchain()
    material = {"source": small_record(SOURCE), "included_source": small_record(ORDINARY),
                "adapter": small_record(__file__), "utility": small_record(UTILITY),
                "helper": small_record(p.HELPER), "toolchain": chain}
    key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-two-kernel-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete native cache")
        old = json.loads(receipt.read_text())
        require(old["material"] == material and old["binary"] == record(binary), "native cache changed")
    else:
        partial = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, partial)
        command = [chain["compiler"]["path"], str(SOURCE), "-o", str(partial), *chain["flags"]]
        subprocess.run(command, cwd=UNIT, env={**os.environ, **ENV}, check=True, timeout=180,
                       capture_output=True, text=True)
        require(material["source"] == small_record(SOURCE) and material["adapter"] == small_record(__file__),
                "source changed while compiling")
        os.link(partial, binary)
        partial.unlink()
        publish(receipt, {"material": material, "binary": record(binary), "build_key_sha256": key,
                          "command": command, "dynamic_link": helper.output(["otool", "-L", binary])})
    dense = dense_helper()
    ds = dense.source_record()
    ds[str(Path(__file__).resolve())] = small_record(__file__)
    dc = dense.toolchain(("residual",))
    return {"product": {"material": material, "binary": record(binary), "receipt": record(receipt),
                        "build_key_sha256": key},
            "T_factor": {"source": ds, "toolchain": dc, "binary": dense.build("residual", ds, dc)}}


def build_guard(build, toolchain=False):
    prod = build["product"]
    for key in ("source", "included_source", "adapter", "utility", "helper"):
        require(small_record(prod["material"][key]["path"]) == prod["material"][key], "frozen implementation changed")
    require(record(prod["binary"]["path"]) == prod["binary"]
            and record(prod["receipt"]["path"]) == prod["receipt"], "native build changed")
    receipt = json.loads(Path(prod["receipt"]["path"]).read_text())
    require(receipt["material"] == prod["material"] and receipt["binary"] == prod["binary"], "native receipt changed")
    df = build["T_factor"]
    dense = dense_helper()
    source = dense.source_record()
    source[str(Path(__file__).resolve())] = small_record(__file__)
    require(source == df["source"], "dense factor checker source changed")
    require(record(df["binary"]["path"]) == {key: df["binary"][key] for key in ("path", "bytes", "sha256")}
            and record(df["binary"]["receipt"]["path"]) == df["binary"]["receipt"], "dense checker build changed")
    dr = json.loads(Path(df["binary"]["receipt"]["path"]).read_text())
    require(dr["material"] == {"kind": "residual", "source": df["source"], "toolchain": df["toolchain"]}
            and dr["build_key_sha256"] == df["binary"]["build_key_sha256"]
            and dr["binary"] == {key: df["binary"][key] for key in ("path", "bytes", "sha256")},
            "dense build receipt mismatch")
    if toolchain:
        helper = p.helper()
        helper.SOURCE = SOURCE
        require(helper.toolchain() == prod["material"]["toolchain"]
                and dense.toolchain(("residual",)) == df["toolchain"], "compiler/header/runtime closure changed")


def prepare():
    f = paths()
    fresh(*f.values(), *(path for stage in IDENTITY for path in paths(stage).values()))
    d = binding()
    build_info = build()
    build_guard(build_info)
    residual = certificate(d["original_residual"])
    for key, values in (("free", residual["free_a_coordinate_index"]),
                        ("row_order", residual["factorization"]["row_order"]),
                        ("column_order", residual["factorization"]["column_order"])):
        expected = d["artifact"][key]
        raw = index_raw(values, expected["count"], expected["bound"], key != "free")
        with f[key].open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        require(record(f[key]) == {k: expected[k] for k in ("path", "bytes", "sha256")}, "index write mismatch")
    publish(f["manifest"], {
        "status": "saved_two_kernel_product_prepared_not_checked", "binding": d, "build": build_info,
        "memory": {stage: memory(d, stage) for stage in IDENTITY},
        "disk": {stage: disk(d, stage) for stage in IDENTITY}, "environment": ENV,
        "time_limit_seconds_per_stage": TIME_CAP,
        "output": {stage: {key: str(value) for key, value in paths(stage).items()} for stage in IDENTITY},
        "numerical_launch_owner": "/root/rank_engine_plan", "native_launch_requires_root_go": True,
        "native_run_started": False, "rank_or_orbit_claim": False,
    })
    print(json.dumps({"status": "prepared_not_checked", "manifest": str(f["manifest"]), "native_run_started": False}))


def prepared():
    manifest = read(paths()["manifest"])
    d = binding()
    require(manifest["status"] == "saved_two_kernel_product_prepared_not_checked"
            and manifest["binding"] == d and manifest["environment"] == ENV
            and manifest["time_limit_seconds_per_stage"] == TIME_CAP, "prepared dependency changed")
    for key in ("free", "row_order", "column_order"):
        verify(d["artifact"][key])
    for stage in IDENTITY:
        require(manifest["memory"][stage] == memory(d, stage) and manifest["disk"][stage] == disk(d, stage),
                "resource plan changed")
    build_guard(manifest["build"], toolchain=True)
    return d, manifest


def check_result(result, d, stage, f):
    rows, cols = result_shape(d, stage)
    if stage in p.IDENTITY:
        return p.check_result(result, ordinary_binding(d, stage), stage, f)
    if stage == "t_factor":
        require(result["prime"] == PRIME and result["rows"] == result["input_rows"] == rows
                and result["cols"] == result["input_cols"] == cols and result["claimed_rank"] == cols
                and result["all_entries_checked"] is True and result["checked_entries"] == rows * cols
                and result["selection_mode"] == "identity"
                and result["all_four_expected_sha256_verified"] is True
                and result["all_expected_input_sha256_verified"] is True
                and result["peak_resident_bytes"] < RSS_CAP, "incomplete T factor identity")
        for name, field in (("t", "input"), ("t_factor", "factor"), ("row_order", "row_order"),
                            ("column_order", "column_order")):
            expected = d["artifact"][name]
            pathkey = "input_path" if field == "input" else "factor_input" if field == "factor" else field + "_path"
            require(unit_path(result[pathkey]) == unit_path(expected["path"])
                    and result[field + "_sha256"] == expected["sha256"], "T checker physical input changed")
        rs = result["residual"]
        require(unit_path(rs["path"]) == f["residual"] and rs["rows"] == rows and rs["cols"] == cols
                and rs["records"] == result["nonzero_residual_count"]
                and rs["byte_count"] == 10 * rs["records"]
                and f["residual"].stat().st_size == rs["byte_count"], "T residual stream incomplete")
        okay = (result["status"] == "exact_factor_identity_verified"
                and result["factorization_verified"] is True and result["rank_certified_by_full_identity"] is True
                and result["certified_rank"] == cols and result["nonzero_residual_count"] == 0
                and result["nonzero_u_diagonal_count"] == cols)
    else:
        require(result["status"] in ("two_kernel_identity_verified", "two_kernel_identity_mismatch")
                and result["stage"] == stage and result["prime"] == PRIME
                and (result["partner_rows"], result["a_cols"], result["d_cols"], result["residual_cols"])
                == (2 * d["n"], d["a"], d["d"], d["h"]) and result["identity"] == IDENTITY[stage]
                and result["rank_computed"] is False and result["all_entries_checked"] is True
                and result["checked_entries"] == rows * cols
                and result["all_expected_sha256_verified_before_and_after"] is True
                and result["memory_plan"] == memory(d, stage) and result["peak_resident_bytes"] < RSS_CAP,
                "thin native identity differs from prepared contract")
        require(set(result["input"]) == set(THIN_INPUT[stage]), "thin native input set changed")
        for key in THIN_INPUT[stage]:
            expected = d["artifact"][key]
            require(same_file(result["input"][key], expected)
                    and result["input"][key]["bytes"] == expected["bytes"], "thin native input binding changed")
            if key != "free":
                enc = result["encoding"][key]
                require(enc["finite_integral_verified"] is True and enc["absolute_integer_lift_limit"] == 1 << 53
                        and enc["checked_entries"] == expected["bytes"] // 4, "thin dense encoding not fully checked")
        if stage == "la":
            require(result["free_coordinate_order_preserved"] is True and result["free_coordinate_count"] == d["h"],
                    "LA coordinate order was not preserved")
        rs = result["residual"]
        require(unit_path(rs["path"]) == f["residual"] and rs["rows"] == rows and rs["cols"] == cols
                and rs["nonzero_count"] == result["nonzero_residual_count"]
                and rs["bytes"] == 10 * rs["nonzero_count"] and f["residual"].stat().st_size == rs["bytes"],
                "thin residual stream incomplete")
        okay = result["status"] == "two_kernel_identity_verified" and result["nonzero_residual_count"] == 0
    if result["nonzero_residual_count"] == 0:
        require(rs["sha256"] == hashlib.sha256(b"").hexdigest(), "empty residual hash mismatch")
    return okay


def command_for(d, manifest, stage, f):
    if stage == "t_factor":
        command = [manifest["build"]["T_factor"]["binary"]["path"], "--prime", "251",
                   "--rows", str(d["a"]), "--cols", str(d["d"]),
                   "--input-rows", str(d["a"]), "--input-cols", str(d["d"]), "--rank", str(d["d"]),
                   "--factor-format", "float32-le-row-major", "--row-panel", "256", "--column-tile", "1024"]
        for name, option, hash_option in (("t", "--input", "--input-sha256"),
                                         ("t_factor", "--factor-input", "--factor-sha256"),
                                         ("row_order", "--row-order", "--row-order-sha256"),
                                         ("column_order", "--column-order", "--column-order-sha256")):
            source = d["artifact"][name]
            command.extend([option, source["path"], hash_option, source["sha256"]])
    else:
        command = [manifest["build"]["product"]["binary"]["path"], "--stage", stage, "--prime", "251"]
        if stage in p.IDENTITY:
            od = ordinary_binding(d, stage)
            command.extend(["--kernel-rows", str(d["m"]), "--b-size", str(d["n"]), "--kernel-cols", str(od["h"])])
            inputs = p.STAGE_INPUT[stage]
            artifact = od["artifact"]
        else:
            command.extend(["--partner-rows", str(2 * d["n"]), "--a-cols", str(d["a"]),
                            "--d-cols", str(d["d"]), "--residual-cols", str(d["h"])])
            inputs, artifact = THIN_INPUT[stage], d["artifact"]
        for key in inputs:
            command.extend([f"--{key}-input", artifact[key]["path"], f"--{key}-sha256", artifact[key]["sha256"]])
    command.extend(["--residual-output", str(f["residual"]), "--output", str(f["native"])])
    return command


def execute(stage, command, f, operator):
    fresh(*f.values())
    publish(f["launch"], {"status": "launched_no_repeat", "stage": stage, "command": command,
                          "time_limit_seconds": TIME_CAP, "environment": ENV, "pid": os.getpid(),
                          "root_go": True, "operator": operator})
    start = time.monotonic()
    with f["stdout"].open("xb") as out, f["stderr"].open("xb") as err:
        process = subprocess.Popen(command, cwd=UNIT, env={**os.environ, **ENV},
                                   stdout=out, stderr=err, start_new_session=True)
        try:
            code = process.wait(timeout=TIME_CAP)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            raise RuntimeError(f"{stage} exceeded 300 seconds; marker, logs and partial residual retained")
    return {"exit_code": code, "wall_seconds": time.monotonic() - start,
            "stdout": record(f["stdout"]), "stderr": record(f["stderr"]), "launch": small_record(f["launch"])}


def run(stage, root_go, operator):
    require(root_go and operator == "rank_engine_plan", "numerical launch requires root GO and rank_engine_plan operator")
    d, manifest = prepared()
    roots = accepted_roots(d)
    f = paths(stage)
    fresh(*f.values())
    require(shutil.disk_usage(UNIT).free >= disk(d, stage)["minimum_free_before_stage_bytes"],
            "insufficient disk for complete failure residual and reserve")
    command = command_for(d, manifest, stage, f)
    lock = TMP / "nonic-retained-star-factor-check.lock"
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "stage": f"{PREFIX}-{stage}",
                                 "root_go": True, "operator": operator}) + "\n")
    try:
        execution = execute(stage, command, f, operator)
        require(execution["exit_code"] in ((0,) if stage == "t_factor" else (0, 2)) and f["native"].is_file(),
                "native failed before complete residual publication; marker and partial files retained")
        result = read(f["native"])
        okay = check_result(result, d, stage, f)
        if stage != "t_factor":
            require(execution["exit_code"] == (0 if okay else 2), "native exit and status disagree")
        require(binding() == d and accepted_roots(d) == roots, "physical provenance changed during native stage")
        build_guard(manifest["build"])
        publish(f["report"], {
            "status": "saved_two_kernel_product_identity_verified" if okay else "saved_two_kernel_product_identity_failed",
            "stage": stage, "identity": IDENTITY[stage], "preparation_manifest": small_record(paths()["manifest"]),
            "accepted_roots": roots, "native_result": small_record(f["native"]), "execution": execution,
            "command": command, "checked_entries": result["checked_entries"],
            "nonzero_residual_count": result["nonzero_residual_count"], "residual": result["residual"],
            "rank_computed": False, "rank_certified": d["d"] if stage == "t_factor" and okay else None,
            "rank_or_orbit_claim": False, "root_go": True, "operator": operator,
        })
        print(json.dumps({"status": "verified" if okay else "failed", "stage": stage, "report": str(f["report"])}))
    finally:
        lock.unlink()


def collect():
    f = paths()
    fresh(f["report"])
    d, manifest = prepared()
    roots = accepted_roots(d)
    evidence = {}
    for stage in IDENTITY:
        sp = paths(stage)
        report = read(sp["report"])
        native = certificate(report["native_result"])
        require(report["status"] == "saved_two_kernel_product_identity_verified" and report["stage"] == stage
                and report["preparation_manifest"] == small_record(f["manifest"]) and report["accepted_roots"] == roots
                and report["nonzero_residual_count"] == 0 and check_result(native, d, stage, sp),
                f"{stage} identity is not closed")
        for key in ("launch", "stdout", "stderr"):
            verify(report["execution"][key])
        evidence[stage] = {"report": small_record(sp["report"]), "native": report["native_result"],
                           "identity": IDENTITY[stage], "checked_entries": native["checked_entries"],
                           "residual": native["residual"]}
    publish(f["report"], {
        "status": "saved_two_kernel_second_order_provenance_verified", "case": CASE, "prime": PRIME,
        "literal_old_character": int(CASE), "partner_case": d["partner_case"],
        "partner_old_character": d["partner_old_character"], "orbit": d["orbit"],
        "preparation_manifest": small_record(f["manifest"]), "accepted_roots": roots,
        "artifact": d["artifact"], "identity_evidence": evidence,
        "saved_H2_physical_provenance_established": True, "T_full_column_rank": d["d"],
        "complete_LA_dimension": d["h"], "compatible_residual_follows": "K_D^T U_res=T^T L_A=0",
        "rank_computed": False, "H2_rank_certified": False,
        "separate_terminal_gate": {"source_metadata": d["original_coupling"], "specified_minor_size": d["minor"]},
        "orbit_restored": False, "ledger_changed": False,
        "scope": "Only saved two-kernel product provenance with both complete physical roots and retained full T identity.",
    })
    print(json.dumps({"status": "saved_provenance_verified", "report": str(f["report"]), "H2_rank_certified": False}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, choices=tuple(CONFIG))
    parser.add_argument("--stage", required=True, choices=("prepare", *IDENTITY, "collect"))
    parser.add_argument("--root-go", action="store_true")
    parser.add_argument("--operator", choices=("rank_engine_plan",))
    args = parser.parse_args()
    select_case(args.case)
    if args.stage == "prepare":
        prepare()
    elif args.stage == "collect":
        collect()
    else:
        run(args.stage, args.root_go, args.operator)
