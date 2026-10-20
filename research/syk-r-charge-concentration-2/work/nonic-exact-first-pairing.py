"""Bind and form the literal chi24/old101 first pairing, without rank search.

    uv run --no-project python work/nonic-exact-first-pairing.py --stage build
    uv run --no-project python work/nonic-exact-first-pairing.py --stage plan
    uv run --no-project python work/nonic-exact-first-pairing.py --stage cross
    uv run --no-project python work/nonic-exact-first-pairing.py --stage pairing

Build and plan read source, toolchain, bounded metadata and basis/index files.
They only stat the large mathematical inputs. Cross and pairing are separate
numerical launches; the designated numerical launcher schedules them. Outputs
and launch markers are never replaced, including after an interrupted stage.

The physical cross block has rows chi24 and columns old101. The shared project
engine writes U=G*K101 and T_transpose=U^T*K24. Thus the mathematical first
pairing T=K24^T*G*K101 is the transpose of the saved small matrix. No incoming
rank, cohomology bound, terminal rank or higher-order claim is made here.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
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
PREFIX = "nonic-exact-first-pairing-24"
ENGINE = WORK / "nonic-mixed-compatible-integer-engine.cpp"
ENGINE_SHA = "cecf3f649be863beaa157b93297ad66177a920cb128fb1325e7c5630212ef996"
CROSS = WORK / "nonic-mixed-cross-stream.cpp"
HELPER = WORK / "nonic-retained-star-factor-check.py"
HELPER_SHA = "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f"
PRIME, ARRAY_CAP, RSS_CAP, TIME_CAP = 251, 3 << 30, 8 << 30, 300
SMALL_CAP = 16 << 20
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}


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
            f"source-only inspection exceeds bounded-file limit: {path}")
    return record(path)


def read(path):
    path = unit_path(path)
    small_record(path)
    return json.loads(path.read_text())


def verify_record(value, content=True):
    path = unit_path(value["path"])
    size = value.get("bytes", value.get("byte_count"))
    require(path.is_file() and (size is None or path.stat().st_size == size),
            f"artifact missing or size changed: {path}")
    if content:
        require(small_record(path)["sha256"] == value["sha256"],
                f"bounded artifact SHA256 changed: {path}")
    return path


def certificate(value):
    return read(verify_record(value))


def same_file(left, right):
    return (unit_path(left["path"]) == unit_path(right["path"])
            and left["sha256"] == right["sha256"])


def index_bytes(values, bound, count=None, permutation=False):
    count = len(values) if count is None else count
    require(len(values) == count and len(set(values)) == count
            and all(type(v) is int and 0 <= v < bound for v in values),
            "invalid or duplicate prescribed coordinate index")
    require(not permutation or sorted(values) == list(range(bound)),
            "prescribed mathematical gather order is not bijective")
    return struct.pack(f"<{count}I", *values)


def index_sha(values, bound, count=None, permutation=False):
    return hashlib.sha256(index_bytes(values, bound, count, permutation)).hexdigest()


def paths():
    return {
        "build": WORK / f"{PREFIX}-build.json",
        "plan": WORK / f"{PREFIX}-plan.json",
        "cross": WORK / f"{PREFIX}-cross.json",
        "pairing": WORK / f"{PREFIX}-report.json",
        "native": WORK / f"{PREFIX}-native.json",
        "g": TMP / f"{PREFIX}-cross-block.bin",
        "u": TMP / f"{PREFIX}-U.f32",
        "t": TMP / f"{PREFIX}-T-transpose.f32",
    }


def fresh(*values):
    for path in values:
        require(not path.exists() and not path.is_symlink(),
                f"refusing to replace completed or partial artifact: {path}")
        require(not list(path.parent.glob(path.name + ".partial.*")),
                f"partial artifact already exists: {path}")


def publish(path, value):
    fresh(path)
    temporary = path.with_name(path.name + f".partial.{os.getpid()}")
    with temporary.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.link(temporary, path)
    temporary.unlink()


def helper():
    require(small_record(HELPER)["sha256"] == HELPER_SHA,
            "frozen toolchain/runtime helper changed")
    spec = importlib.util.spec_from_file_location("first_pairing_build_helper", HELPER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def basis(piece, dimension, rank):
    data = {}
    for key in ("original_W", "original_U", "original_sorted_source", "combined_basis"):
        data[key] = verify_record(piece[key]).read_bytes()
    w, u, combined = (data[key] for key in ("original_W", "original_U", "combined_basis"))
    require(combined == w + u and len(combined) == 4 * dimension
            and len(w) == 4 * rank["rows"] and len(u) == 4 * rank["cols"],
            "physical basis is not the original W-then-U order")
    values = [x[0] for x in struct.iter_unpack("<I", combined)]
    sorted_values = [x[0] for x in struct.iter_unpack("<I", data["original_sorted_source"])]
    require(len(set(values)) == dimension and sorted(values) == sorted_values,
            "physical and sorted-source basis do not describe the same space")
    require(rank["metadata"]["row_basis_sha256"] == piece["original_W"]["sha256"]
            and rank["metadata"]["column_basis_sha256"] == piece["original_U"]["sha256"],
            "physical basis does not match its authoritative source certificate")
    return piece


def kernel_descriptor(metadata, rows):
    k = metadata["kernel_dimension"]
    raw = metadata["kernel"]
    require(type(k) is int and 0 < k <= rows
            and raw["rows"] == rows and raw["cols"] == k
            and raw["format"] == "float32-le-row-major"
            and raw["byte_count"] == 4 * rows * k,
            "physical kernel dimensions or encoding disagree")
    verify_record(raw, content=False)
    if "kernel_file" in metadata:
        require(same_file(raw, metadata["kernel_file"]),
                "kernel and kernel_file descriptors disagree")
    return raw


def binding():
    """Read only bounded proof metadata/basis; never hash a large input."""
    manifest_path = WORK / "nonic-mixed-two-kernel-24-manifest.json"
    m = read(manifest_path)
    rows, cols = m["rows"], m["columns"]
    require((rows, cols, m["prime"], m["row_old_character"], m["column_old_character"],
             m["perturbation_old_character"]) == (40365, 35604, PRIME, 24, 1025, 1049),
            "unexpected literal first-pairing physical space")
    for key in ("old_coefficient_json", "old_coefficient_binary",
                "perturbation_json", "perturbation_binary",
                "cross_generator_source", "included_generator_source"):
        verify_record(m[key])
    require(unit_path(m["cross_generator_source"]["path"]) == CROSS
            and unit_path(m["included_generator_source"]["path"])
            == WORK / "nonic-wall-star-stream.cpp",
            "unexpected physical cross producer or its included source")
    transport = m["coefficient_transport"]
    require(transport["signed_round_trip_to_original_gamma_exact"] is True
            and transport["top_orientation_sign_both_directions"] == 1
            and transport["C0_transformed_for_this_literal_probe"] is False,
            "literal transported gamma/orientation binding changed")
    for key in ("source_perturbation_json", "source_perturbation_binary"):
        verify_record(transport[key])
    gamma = certificate(m["perturbation_json"])
    require(gamma["prime"] == PRIME and gamma["degree"] == 9
            and gamma["old_character"] == m["perturbation_old_character"]
            and gamma["coefficient_resampled"] is False
            and gamma["term_count_including_zero"] == len(gamma["term"])
            and gamma["nonzero_term_count"] == m["nonzero_perturbation_term_count"],
            "transported coefficient metadata does not match literal gamma1049")

    k24_path = WORK / "nonic-mixed-second-order-24-kernel.json"
    k101_path = WORK / "nonic-mixed-compatible-27-row-kernel.json"
    k24, k101 = read(k24_path), read(k101_path)
    left, right = kernel_descriptor(k24, rows), kernel_descriptor(k101, cols)
    require(k24["prime"] == k101["prime"] == PRIME,
            "physical kernels use different primes")
    old_left_rank = certificate(m["old_row_rank_certificate"])
    right_rank = certificate(k101["old_rank_certificate"])
    require(k101["rank_certificate_sha256"] == k101["old_rank_certificate"]["sha256"]
            and right_rank["prime"] == PRIME
            and right_rank["rank_argument_established"] is True
            and right_rank["rank"] == k101["rank"]
            and cols == 2 * k101["size"]
            and right_rank["rows"] == right_rank["cols"] == k101["size"]
            and cols - right["cols"] == 2 * right_rank["rank"],
            "old101 replacement rank/kernel dimension binding failed")
    for r in (old_left_rank, right_rank):
        require(r["metadata"]["coefficient_sha256"] == m["old_coefficient_json"]["sha256"],
                "kernel source uses another old coefficient C0")
    row_basis = basis(m["row_basis"], rows, old_left_rank)
    column_basis = basis(m["column_basis"], cols, right_rank)

    left_report_path = WORK / "nonic-retained-star-kernel-24-report.json"
    lr = read(left_report_path)
    lp, lc = certificate(lr["preparation_manifest"]), certificate(lr["native_result"])
    require(lr["status"] == "physical_star_kernel_verified"
            and lc["status"] == "exact_star_kernel_verified"
            and lc["prime"] == PRIME and lc["wall_rows"] == rows
            and lc["kernel_cols"] == left["cols"]
            and lr["independent_kernel_columns_certified"] == left["cols"]
            and lc["kernel_sha256"] == left["sha256"]
            and unit_path(lc["kernel_input"]) == unit_path(left["path"])
            and lc["checked_entries"] == rows * left["cols"]
            and lc["nonzero_residual_count"] == 0
            and all(lc[key] is True for key in (
                "annihilation_verified", "kernel_columns_independent",
                "identity_submatrix_verified", "all_entries_checked",
                "all_expected_sha256_verified_before_and_after",
                "identity_rows_prescribed_order_preserved")),
            "chi24 physical kernel residual/independence proof failed")
    require(lp["source_metadata"]["kernel_certificate"]["sha256"] == small_record(k24_path)["sha256"]
            and lp["basis_sha256"]["W"] == row_basis["original_W"]["sha256"]
            and lp["basis_sha256"]["U"] == row_basis["original_U"]["sha256"]
            and same_file(lp["K"], left)
            and lc["input_sha256"] == lp["B"]["sha256"] == old_left_rank["input_sha256"]
            and lc["d_sha256"] == lp["D"]["sha256"] == k24["input_sha256"]["d"],
            "chi24 proof does not bind the retained kernel and physical star")
    identity24 = index_sha(k24["kernel_coordinate_rows"], rows, left["cols"])
    require(identity24 == lc["identity_rows_sha256"] == lp["identity_row"]["sha256"],
            "chi24 identity coordinate order changed")
    verify_record({"path": lc["identity_rows_path"], "sha256": identity24,
                   "bytes": 4 * left["cols"]})
    for key in ("source", "adapter", "helper"):
        verify_record(lp["build_material"][key])
    require(lc["kernel_encoding"]["finite_integral_verified"] is True
            and lc["kernel_encoding"]["absolute_integer_lift_limit"] == 1 << 53,
            "chi24 integer-lift normalization was not checked")
    restoration_path = WORK / "nonic-chi24-wall-restoration.json"
    restoration = read(restoration_path)
    require(restoration["status"] == "old_chi24_physical_wall_and_complete_kernel_restored"
            and restoration["prime"] == PRIME and restoration["character"] == 24
            and restoration["wall"]["dimension"] == rows
            and restoration["wall"]["raw_nullity"] == left["cols"]
            and restoration["wall"]["complete_physical_kernel_dimension"] == left["cols"]
            and restoration["wall"]["certified_exact_rank"] == rows - left["cols"]
            and restoration["K_evidence"]["complete_kernel_certified_by_combined_wall_bounds"] is True
            and same_file(restoration["physical_input_binding"]["K"], left)
            and restoration["physical_input_binding"]["basis_sha256"] == lp["basis_sha256"]
            and restoration["physical_input_binding"]["identity_rows"]["sha256"] == identity24
            and same_file(restoration["source"]["K_manifest"], lr["preparation_manifest"])
            and same_file(restoration["source"]["K_report"], small_record(left_report_path))
            and same_file(restoration["source"]["K_physical_identity"], lr["native_result"]),
            "chi24 restored complete-kernel aggregate has another physical proof chain")
    for key in ("K_manifest", "K_report", "K_physical_identity"):
        verify_record(restoration["source"][key])

    rr = certificate(k101["exact_kernel_residual_certificate"])
    accepted = certificate(k101["accepted_whole_B_rank_certificate"])
    require(rr["status"] == "exact_spectator_kernel_residual_verified"
            and rr["prime"] == PRIME and rr["kernel_dimension"] == right["cols"]
            and rr["size"] * 2 == cols and same_file(rr["kernel"], right)
            and rr["rank_certificate_sha256"] == k101["old_rank_certificate"]["sha256"]
            and rr["input"]["sha256"] == right_rank["input_sha256"] == accepted["input_sha256"]
            and accepted["rank_argument_established"] is True
            and accepted["rank"] == right_rank["rank"]
            and accepted["factor"]["sha256"] == k101["input_sha256"]
            == right_rank["factorization"]["sha256"]
            and all(rr[key] is True for key in (
                "block_structure_verified", "coordinate_identity_verified",
                "full_column_rank_verified", "right_kernel_residual_verified",
                "left_kernel_residual_verified")),
            "old101 physical kernel proof/rank source failed")
    for key in ("left_kernel_residual", "right_kernel_residual"):
        require(rr[key]["nonzero_count"] == 0
                and rr[key]["rows"] == cols // 2 and rr[key]["cols"] == right["cols"] // 2,
                "old101 physical kernel has a nonzero residual")
        verify_record(rr[key], content=False)
    identity101 = index_sha(k101["coordinate_rows"], cols, right["cols"])
    require(rr["coordinate_rows"]["index"] == k101["coordinate_rows"]
            and rr["coordinate_rows"]["sha256"] == identity101
            and k101["coordinate_rows"] == k101["free_row_index"]
            + [cols // 2 + j for j in k101["free_column_index"]],
            "old101 prescribed identity coordinate order changed")
    verify_record(rr["coordinate_rows"])
    rank = right_rank["rank"]
    for axis, plural in (("row", "rows"), ("column", "columns")):
        values = right_rank["factorization"][f"{axis}_order"]
        require(index_sha(values, cols // 2, permutation=True)
                == accepted[f"{axis}_order"]["sha256"],
                "old101 authoritative factor permutation changed")
        verify_record(accepted[f"{axis}_order"])
        pivots = k101[f"pivot_{plural}"]
        require(pivots["index"] == values[:rank]
                and pivots["sha256"] == index_sha(values[:rank], cols // 2, rank),
                "old101 kernel pivot gather differs from authoritative factor")
        require(k101[f"free_{axis}_index"] == sorted(set(range(cols // 2)) - set(values[:rank])),
                "old101 free coordinate order differs from its physical kernel convention")

    argv = m["planned_cross_argv"]
    require(len(argv) == 11 and len(set(argv[1::2])) == 5,
            "unexpected frozen cross command")
    option = dict(zip(argv[1::2], argv[2::2]))
    require(set(option) == {"--row-basis", "--column-basis", "--coeff", "--prime", "--output"}
            and unit_path(option["--row-basis"]) == unit_path(row_basis["combined_basis"]["path"])
            and unit_path(option["--column-basis"]) == unit_path(column_basis["combined_basis"]["path"])
            and unit_path(option["--coeff"]) == unit_path(m["perturbation_binary"]["path"])
            and option["--prime"] == str(PRIME),
            "frozen cross command does not use the physical bases and transported gamma")
    return {
        "prime": PRIME, "g_rows": rows, "g_cols": cols,
        "left_cols": left["cols"], "right_cols": right["cols"],
        "wall_pivot": old_left_rank["rows"],
        "wall_free": old_left_rank["cols"] - old_left_rank["rows"],
        "original_preparation_manifest": small_record(manifest_path),
        "left_kernel": left, "right_kernel": right,
        "left_kernel_metadata": small_record(k24_path),
        "left_physical_report": small_record(left_report_path),
        "left_physical_manifest": lr["preparation_manifest"],
        "left_physical_residual": lr["native_result"],
        "left_complete_kernel_aggregate": small_record(restoration_path),
        "right_kernel_metadata": small_record(k101_path),
        "right_rank_certificate": k101["old_rank_certificate"],
        "right_accepted_rank_certificate": k101["accepted_whole_B_rank_certificate"],
        "right_physical_residual": k101["exact_kernel_residual_certificate"],
        "row_basis": row_basis, "column_basis": column_basis,
        "left_coordinate_identity_sha256": identity24,
        "right_coordinate_identity_sha256": identity101,
        "old_coefficient_json": m["old_coefficient_json"],
        "old_coefficient_binary": m["old_coefficient_binary"],
        "perturbation_json": m["perturbation_json"],
        "perturbation_binary": m["perturbation_binary"],
        "coefficient_transport": transport,
        "nonzero_perturbation_term_count": gamma["nonzero_term_count"],
        "cross_source": m["cross_generator_source"],
        "cross_included_source": m["included_generator_source"],
        "original_planned_cross_argv": argv,
        "original_planned_cross_output": str(unit_path(option["--output"])),
        "physical_pairing": "G[i,j]=top(row_i wedge gamma1049 wedge column_j)",
        "normalization": "finite integral float32 with abs<=2^53, exact int64 cast, modulo251 to [0,250]",
        "u_identity": "U=G*K101",
        "mathematical_t_identity": "T=K24^T*U",
        "saved_t_identity": "T_transpose=U^T*K24",
        "saved_t_shape": [right["cols"], left["cols"]],
        "mathematical_t_shape": [left["cols"], right["cols"]],
        "kernel_completeness_claimed_by_this_stage": False,
        "input_kernels_complete_by_linked_certificates": True,
        "rank_computed": False, "incoming_certificate_required": False,
        "large_input_hashes_checked_by_plan": False,
        "output_representation": "canonical",
    }


def build():
    p = paths()
    fresh(p["build"])
    h = helper()
    binaries = {}
    for name, source in (("cross", CROSS), ("pairing", ENGINE)):
        require(source.is_file(), f"native source not ready: {source}")
        if name == "pairing":
            require(small_record(source)["sha256"] == ENGINE_SHA, "frozen project source changed")
        h.SOURCE = source
        chain = h.toolchain()
        material = {"source": small_record(source), "wrapper": small_record(__file__),
                    "helper": small_record(HELPER), "toolchain": chain}
        key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
        binary = Path(tempfile.gettempdir()) / f"{PREFIX}-{name}-{key[:24]}"
        receipt = binary.with_name(binary.name + ".build.json")
        if binary.exists() or receipt.exists():
            require(binary.is_file() and receipt.is_file(), "incomplete native build cache")
            old = json.loads(receipt.read_text())
            require(old["material"] == material and old["binary"] == record(binary),
                    "native build cache changed")
        else:
            temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
            fresh(binary, receipt, temporary)
            command = [chain["compiler"]["path"], str(source), "-o", str(temporary), *chain["flags"]]
            subprocess.run(command, cwd=UNIT, env={**os.environ, **ENV}, check=True,
                           timeout=180, capture_output=True, text=True)
            require(material["source"] == small_record(source)
                    and material["wrapper"] == small_record(__file__),
                    "source changed during compilation")
            os.link(temporary, binary)
            temporary.unlink()
            publish(receipt, {"material": material, "binary": record(binary), "command": command,
                              "build_key_sha256": key,
                              "dynamic_link": h.output(["otool", "-L", binary])})
        binaries[name] = {**record(binary), "receipt": record(receipt), "material": material}
    publish(p["build"], {"status": "source_only_build_complete", "binary": binaries,
                         "native_run_started": False})
    print(json.dumps({"status": "source_only_build_complete", "build": str(p["build"])}))


def build_guard():
    result = read(paths()["build"])
    require(result["status"] == "source_only_build_complete", "unrecognized build receipt")
    for info in result["binary"].values():
        for key in ("source", "wrapper", "helper"):
            require(small_record(info["material"][key]["path"]) == info["material"][key],
                    "source changed after frozen build")
        require(record(info["path"]) == {k: info[k] for k in ("path", "bytes", "sha256")}
                and record(info["receipt"]["path"]) == info["receipt"],
                "native executable or receipt changed")
        receipt = json.loads(Path(info["receipt"]["path"]).read_text())
        require(receipt["material"] == info["material"],
                "build receipt does not bind the selected implementation")
    return result


def resource(d):
    r, c, kl, kr = d["g_rows"], d["g_cols"], d["left_cols"], d["right_cols"]
    # The sparse producer has a looser disk bound than the native single-array
    # bound. Reserve the entire admissible Entry capacity here; after cross,
    # the actual record count must pass project_memory before numerical launch.
    maximum_g_bytes = ((ARRAY_CAP - 1) // 12) * 10
    memory = project_memory(d, maximum_g_bytes)
    return {"conservative_array_byte_bound": memory["array_bytes"],
            "workspace_reserve_bytes": 1 << 30,
            "io_and_metadata_allowance_bytes": 16 << 20,
            "planned_peak_byte_bound": memory["planned_peak_bytes"],
            "single_array_byte_cap": ARRAY_CAP,
            "measured_resident_byte_cap": RSS_CAP, "time_limit_seconds_per_stage": TIME_CAP,
            "dense_dot_integer_bound": r * 250 * 250, "exact_binary64_limit": 1 << 53,
            "new_dense_output_bytes": 4 * r * kr + 4 * kr * kl,
            "cross_stream_byte_upper_bound": 10 * c * d["nonzero_perturbation_term_count"],
            "cross_stream_bound": "at most one record per supplied physical column and nonzero gamma term",
            "maximum_g_bytes_allowed_by_sparse_entry_cap": maximum_g_bytes,
            "actual_g_size_must_pass_before_project_launch": True,
            "new_output_disk_byte_upper_bound":
                10 * c * d["nonzero_perturbation_term_count"] + 4 * r * kr + 4 * kr * kl}


def project_memory(d, g_bytes):
    r, c, kl, kr = d["g_rows"], d["g_cols"], d["left_cols"], d["right_cols"]
    require(g_bytes >= 0 and g_bytes % 10 == 0, "physical G has an invalid packed byte count")
    arrays = {
        "K101_mapping": 4 * c * kr, "right_kernel_mapping": 4 * r * kl,
        "G_entry_capacity": 12 * (g_bytes // 10),
        "G_row_degree": 8 * r, "G_col_degree": 8 * c,
        "K101_canonical": 2 * c * kr,
        "U_integer_accumulator": 8 * r * kr, "U_output_float32": 4 * r * kr,
        "U_canonical_double": 8 * r * kr, "right_kernel_canonical_double": 8 * r * kl,
        "T_integer_double": 8 * kr * kl, "T_output_float32": 4 * kr * kl,
    }
    require(max(arrays.values()) < ARRAY_CAP, "actual native array reaches 3 GiB")
    peak = sum(arrays.values()) + (1 << 30) + (16 << 20)
    require(peak < RSS_CAP, "native plan including workspace reaches 8 GiB")
    return {"array_limit_bytes": ARRAY_CAP, "resident_limit_bytes": RSS_CAP,
            "workspace_reserve_bytes": 1 << 30, "io_and_metadata_allowance_bytes": 16 << 20,
            "planned_peak_bytes": peak, "array_bytes": arrays}


def plan():
    p = paths()
    fresh(p["plan"])
    d = binding()
    if p["build"].exists():
        b = build_guard()
        require(same_file(b["binary"]["cross"]["material"]["source"], d["cross_source"]),
                "compiled cross producer differs from original planned producer")
    publish(p["plan"], {"status": "exact_first_pairing_prepared_not_computed",
                        "binding": d,
                        "build": small_record(p["build"]) if p["build"].exists() else None,
                        "native_build_required_before_numerical_stage": True,
                        "resource": resource(d), "environment": ENV,
                        "output": {k: str(v) for k, v in p.items()},
                        "native_run_started": False,
                        "numerical_launch_owner": "/root/rank_engine_plan",
                        "scope": "Only U=G*K101 and saved T_transpose=U^T*K24; no rank or orbit claim."})
    print(json.dumps({"status": "prepared_not_computed", "plan": str(p["plan"]),
                      "mathematical_t_shape": d["mathematical_t_shape"],
                      "saved_t_shape": d["saved_t_shape"]}))


def prepared():
    p = paths()
    plan_value = read(p["plan"])
    if plan_value["build"] is not None:
        verify_record(plan_value["build"])
    b = build_guard()
    d = binding()
    require(plan_value["status"] == "exact_first_pairing_prepared_not_computed"
            and d == plan_value["binding"] and resource(d) == plan_value["resource"],
            "prepared first-pairing dependency changed")
    require(same_file(b["binary"]["cross"]["material"]["source"], d["cross_source"]),
            "compiled cross producer differs from original planned producer")
    return d, b


def launch(stage, command, output_paths):
    """Keep the launch marker permanently, even if native execution fails."""
    marker = WORK / f"{PREFIX}-{stage}-launch.json"
    stdout, stderr = (TMP / f"{PREFIX}-{stage}.{suffix}" for suffix in ("stdout", "stderr"))
    fresh(marker, stdout, stderr, *output_paths)
    publish(marker, {"status": "launch_requested", "stage": stage, "pid": os.getpid(),
                     "command": list(map(str, command)), "plan": small_record(paths()["plan"]),
                     "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP,
                     "partial_output_preserved": True})
    peak, start = 0, time.monotonic()
    with stdout.open("x") as out, stderr.open("x") as err:
        child = subprocess.Popen(list(map(str, command)), cwd=UNIT, stdout=out, stderr=err,
                                 env={**os.environ, **ENV}, start_new_session=True)
        try:
            while child.poll() is None:
                require(time.monotonic() - start < TIME_CAP, "native 300-second limit exceeded")
                sample = subprocess.run(["ps", "-o", "rss=", "-p", str(child.pid)],
                                        capture_output=True, text=True, timeout=5).stdout.strip()
                if sample:
                    peak = max(peak, int(sample) * 1024)
                    require(peak < RSS_CAP, "native measured RSS reaches 8 GiB")
                time.sleep(0.1)
            require(child.returncode == 0, f"native exit {child.returncode}; inspect {stderr}")
        except BaseException:
            if child.poll() is None:
                os.killpg(child.pid, signal.SIGKILL)
            child.wait()
            raise
    return {"command": list(map(str, command)), "launch": small_record(marker),
            "wall_seconds": time.monotonic() - start, "sampled_peak_resident_bytes": peak,
            "stdout": small_record(stdout), "stderr": small_record(stderr)}


def cross():
    p = paths()
    fresh(p["cross"])
    d, b = prepared()
    require(shutil.disk_usage(UNIT).free > resource(d)["new_output_disk_byte_upper_bound"] + (1 << 30),
            "insufficient free disk for conservative G/U/T bound and 1 GiB reserve")
    command = list(d["original_planned_cross_argv"])
    command[0] = b["binary"]["cross"]["path"]
    command[command.index("--output") + 1] = str(p["g"])
    execution = launch("cross", command, [p["g"]])
    native = read(execution["stdout"]["path"])
    require(native["status"] == "exact physical mixed cross-block generated"
            and native["rows"] == d["g_rows"] and native["columns"] == d["g_cols"]
            and native["prime"] == PRIME and native["coordinate_filter"] is False
            and native["matrix_bytes"] == 10 * native["nonzero_records"]
            == p["g"].stat().st_size
            and native["pairing"] == "top(row wedge coefficient wedge column)",
            "physical cross producer output disagrees with planned input")
    require(binding() == d, "bounded physical input binding changed during cross generation")
    publish(p["cross"], {"status": "exact_original_physical_cross_generated",
                         "plan": small_record(p["plan"]), "execution": execution,
                         "native": native, "g": {**record(p["g"]), "rows": d["g_rows"],
                                                "cols": d["g_cols"],
                                                "format": "triplet-u32-u32-u16-le"},
                         "original_planned_argv": d["original_planned_cross_argv"],
                         "command_changes": ["provenance-bound executable path", "fresh output path"],
                         "basis_and_coefficient_unchanged": True})
    print(json.dumps({"status": "cross_complete", "report": str(p["cross"])}))


def pairing():
    p = paths()
    fresh(p["pairing"])
    d, b = prepared()
    require(shutil.disk_usage(UNIT).free > resource(d)["new_dense_output_bytes"] + (1 << 30),
            "insufficient free disk for U/T and 1 GiB reserve")
    cross_value = read(p["cross"])
    require(cross_value["status"] == "exact_original_physical_cross_generated"
            and cross_value["plan"] == small_record(p["plan"])
            and cross_value["basis_and_coefficient_unchanged"] is True,
            "physical G generation is not bound to this plan")
    g = cross_value["g"]
    verify_record(g, content=False)
    require(g["rows"] == d["g_rows"] and g["cols"] == d["g_cols"],
            "physical G shape changed")
    expected_memory = project_memory(d, g["bytes"])
    command = [
        b["binary"]["pairing"]["path"], "--stage", "project", "--prime", PRIME,
        "--a-rows", d["g_cols"], "--wall-pivot", d["wall_pivot"],
        "--wall-free", d["wall_free"], "--width", d["right_cols"],
        "--k27-cols", d["left_cols"], "--g-kernel-axis", "column",
        "--output-representation", d["output_representation"],
        "--g-input", g["path"], "--g-sha256", g["sha256"],
        "--k101-input", d["right_kernel"]["path"], "--k101-sha256", d["right_kernel"]["sha256"],
        "--k27-input", d["left_kernel"]["path"], "--k27-sha256", d["left_kernel"]["sha256"],
        "--u-output", p["u"], "--t-output", p["t"], "--output", p["native"],
    ]
    execution = launch("pairing", command, [p["u"], p["t"], p["native"]])
    native = read(p["native"])
    # The shared engine calls a nonzero compatibility pairing complete_fail.
    # It is still a complete exact first pairing and must be retained.
    require(native["completed"] is True
            and native["schema"] == "nonic-mixed-compatible-integer-v1"
            and native["status"] in ("complete_pass", "complete_fail")
            and native["stage"] == "project"
            and native["prime"] == PRIME
            and native["output_representation"] == "canonical"
            and native["compatibility_zero"] == (native["t_nonzero_entries"] == 0),
            "project stage did not finish its exact first pairing")
    require(native["a_rows"] == d["g_cols"]
            and native["wall_pivot"] == d["wall_pivot"] and native["wall_free"] == d["wall_free"]
            and native["wall_rows"] == d["g_rows"] and native["width"] == d["right_cols"]
            and native["right_kernel_cols"] == d["left_cols"]
            and native["g_kernel_axis"] == "column"
            and native["u_entries_computed"] == d["g_rows"] * d["right_cols"]
            and native["t_entries_checked"] == d["right_cols"] * d["left_cols"]
            and native["rank_computed"] is False
            and native["factorization_used"] is False and native["fflas_ffpack_used"] is False,
            "project native shape, physical orientation or scope changed")
    for key, expected in (("g", g), ("k101", d["right_kernel"]),
                          ("right_kernel", d["left_kernel"])):
        actual = native["inputs"][key]
        require(same_file(actual, expected) and actual["rows"] == expected["rows"]
                and actual["cols"] == expected["cols"]
                and actual["bytes"] == expected.get("bytes", expected.get("byte_count"))
                and all(actual[field] is True for field in (
                    "hash_verified_before", "hash_verified_after", "encoding_validated")),
                f"native input hash, shape or integer encoding binding failed: {key}")
    memory = native["memory_plan"]
    require(memory == expected_memory and memory["array_limit_bytes"] == ARRAY_CAP
            and memory["resident_limit_bytes"] == RSS_CAP
            and memory["planned_peak_bytes"] < RSS_CAP
            and max(memory["array_bytes"].values()) < ARRAY_CAP
            and native["peak_rss_bytes"] < RSS_CAP
            and native["elapsed_seconds"] <= TIME_CAP
            and native["binary64_dot_bound"] < 1 << 53,
            "native numerical resource or exact-integer bound failed")
    require(binding() == d, "bounded kernel/certificate binding changed during projection")
    require(build_guard() == b, "native source or executable changed during projection")
    require(p["u"].stat().st_size == 4 * d["g_rows"] * d["right_cols"]
            and p["t"].stat().st_size == 4 * d["right_cols"] * d["left_cols"],
            "saved U or T_transpose has the wrong byte count")
    outputs = {}
    for key, rows, cols in (("u", d["g_rows"], d["right_cols"]),
                           ("t", d["right_cols"], d["left_cols"])):
        descriptor = native[key]
        outputs[key] = record(p[key])
        require(same_file(descriptor, outputs[key])
                and descriptor["bytes"] == outputs[key]["bytes"]
                and descriptor["rows"] == rows and descriptor["cols"] == cols
                and descriptor["format"] == "float32-le-row-major-canonical"
                and descriptor["output_hash_verified"] is True,
                f"native canonical output binding failed: {key}")
    # Native checks all large input hashes and all float32 integer encodings.
    # Bind its complete JSON and the actual new output bytes in this receipt.
    publish(p["pairing"], {
        "status": "exact_first_pairing_computed", "prime": PRIME,
        "plan": small_record(p["plan"]), "cross_certificate": small_record(p["cross"]),
        "native_result": small_record(p["native"]), "execution": execution,
        "source": b["binary"]["pairing"]["material"]["source"],
        "actual_input_memory_plan": expected_memory,
        "u": {**outputs["u"], "rows": d["g_rows"], "cols": d["right_cols"],
              "format": native["u"]["format"], "identity": d["u_identity"]},
        "t_transpose": {**outputs["t"], "rows": d["right_cols"], "cols": d["left_cols"],
                        "format": native["t"]["format"], "identity": d["saved_t_identity"]},
        "mathematical_t_shape": d["mathematical_t_shape"],
        "mathematical_t_identity": d["mathematical_t_identity"],
        "mathematical_t_is_transpose_of_saved_matrix": True,
        "compatibility_zero": native["compatibility_zero"],
        "t_nonzero_entries": native["t_nonzero_entries"],
        "rank_computed": False, "rank": None, "ledger_changed": False,
        "scope": "Exact first pairing only; terminal rank and cohomology bound are separate.",
    })
    print(json.dumps({"status": "exact_first_pairing_computed",
                      "report": str(p["pairing"]),
                      "t_nonzero_entries": native["t_nonzero_entries"]}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("build", "plan", "cross", "pairing"), required=True)
    argument = parser.parse_args()
    {"build": build, "plan": plan, "cross": cross, "pairing": pairing}[argument.stage]()
