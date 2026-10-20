"""Check an ordered minor of a saved Schur snapshot, without physical claims.

    uv run --no-project python <this.py> --case 27|24 --stage prepare|run

Case 27 factors its specified minor with the frozen safe implementation, then
checks every entry independently. Case 24 only checks its existing retained
factor. A failed case 24 check never triggers a replacement factorization.
"""

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT, TMP = WORK.parent, WORK.parent / "tmp"


def load_helper(name, filename):
    spec = importlib.util.spec_from_file_location(name, WORK / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h = load_helper("snapshot_provenance", "nonic-mixed-101-certified-kernel.py")
libraries = load_helper("snapshot_runtime_library", "nonic-retained-star-factor-check.py")
require, record, read, inspect = h.require, h.record, h.read, h.inspect
fresh, publish = h.fresh, h.publish
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PANEL, TILE = 256, 1024
SOURCE = {
    "factor": WORK / "nonic-pluq-safe-dense-factor-engine.cpp",
    "residual": WORK / "nonic-pluq-safe-dense-residual-engine.cpp",
}
FROZEN = {
    "nonic-pluq-safe-dense-factor-engine.cpp":
        "e2da5d4d33115de33a47a15ac03cf61b4574737d75ada3a00450696e3838d60b",
    "nonic-pluq-safe-dense-residual-engine.cpp":
        "b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e",
    "nonic-pluq-safe-st.inl":
        "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31",
    "nonic-mixed-101-certified-kernel.py":
        "a884b64eac5a97a7660c24049f5ce90aa36e112d4f3475b13fcd982a02b41f7d",
    "nonic-retained-star-factor-check.py":
        "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
}
CASE = {
    "27": {
        "source_size": 11395, "minor_size": 11394,
        "schur_metadata_sha256": "5337b88ab2f263b8c04392d11c5c85515939ab3a2f71b2490831ce802060999f",
        "snapshot_sha256": "1f79cd62a84223bce5645f85b5c2e60f8328b8eba84ad87019213f1ef0d9e44d",
        "selected_rows_sha256": "4a909a9ea89f5c0764a19c63344f54dca608c94e0cc1f7ee9602e6790976ae45",
        "selected_columns_sha256": "b8f7ddd458f1a67a0ba99e801b9503d6ad8c7d461752c4f17983866125ecf7fa",
    },
    "24": {
        "source_size": 10941, "minor_size": 10062,
        "schur_metadata_sha256": "6815ddd730400905629b91e96d2b5c94cff87dcd2c21bcf8dd904b4b81e089fc",
        "snapshot_sha256": "a67a41541137116f8665e2a748c861bac4836d924b594e5368493598d2c3df27",
        "selected_rows_sha256": "0a198d0a0202ea40cfa4a66d751d0287bfb062e69039f30601acf90a6608703f",
        "selected_columns_sha256": "32ec55851e65f74c8560bb5384ebaa43b1040adf769cf58dc8ecb19d53781563",
        "kernel_metadata_sha256": "b5883f25c48afd05615fe0b7441d961a9ddc1e225af3a8dd49b03f7bbd7b7dc0",
        "factor_sha256": "c6750bcba72244ad675626186850ecd99a905bbdce5fa33c3bee2f303a898266",
    },
}
SCOPE = (
    "Only M=S[R,C] of the fixed saved S bytes in the supplied selector order. "
    "The source selectors R/C and local factor permutations P/Q are distinct. "
    "No physical Schur or orbit certificate follows until B_p*X=B_free and "
    "S=N^T*D*N provenance passes independently. No K24 or coupling acceptance."
)


def paths(case):
    prefix = f"nonic-retained-schur-minor-{case}"
    return {
        "prefix": prefix,
        "manifest": WORK / f"{prefix}-manifest.json",
        "factor_json": WORK / f"{prefix}-factor.json",
        "residual_json": WORK / f"{prefix}-residual.json",
        "report": WORK / f"{prefix}-report.json",
        "selected_rows": TMP / f"{prefix}-source-row.u32",
        "selected_columns": TMP / f"{prefix}-source-column.u32",
        "local_rows": TMP / f"{prefix}-local-row-order.u32",
        "local_columns": TMP / f"{prefix}-local-column-order.u32",
        "factor_prefix": TMP / f"{prefix}-candidate",
        "residual_stream": TMP / f"{prefix}-residual.bin",
    }


def bytes_index(values, size, bound, permutation=False):
    require(len(values) == size and all(type(value) is int and 0 <= value < bound for value in values)
            and len(set(values)) == size, "invalid source selector or local order")
    require(not permutation or sorted(values) == list(range(size)),
            "local factor order is not a full mathematical permutation")
    return struct.pack(f"<{size}I", *values)


def write_index(path, raw):
    fresh(path)
    with path.open("xb") as stream:
        stream.write(raw)
    return {**record(path), "format": "uint32-le", "length": len(raw) // 4}


def snapshot(case):
    fixed = CASE[case]
    n, m = fixed["source_size"], fixed["minor_size"]
    schur_path = WORK / f"nonic-mixed-chi{case}-schur.json"
    require(h.sha(schur_path) == fixed["schur_metadata_sha256"], "frozen Schur metadata changed")
    schur = read(schur_path)
    require(schur["prime"] == 251 and schur["residual_dimension"] == n
            and schur["minor"]["size"] == m, "unexpected saved snapshot dimensions")
    source = schur["matrix"]
    require(source["sha256"] == fixed["snapshot_sha256"]
            and source["format"] == "float32-le-row-major"
            and source["byte_count"] == 4 * n * n, "saved snapshot descriptor changed")
    inspect(source)
    source = {**source, "rows": n, "cols": n}
    raw = {}
    for key, old_key in (("selected_rows", "row_index"), ("selected_columns", "column_index")):
        raw[key] = bytes_index(schur["minor"][old_key], m, n)
        require(hashlib.sha256(raw[key]).hexdigest() == fixed[f"{key}_sha256"],
                "ordered source-selector hash changed")
    info = {
        "case": case, "prime": 251, "source_size": n, "minor_size": m,
        "source_snapshot": source, "schur_metadata": record(schur_path),
        "legacy_minor_determinant_mod_prime": schur["minor"]["determinant_mod_prime"],
        "legacy_determinant_assumed": False,
    }
    if case == "24":
        kernel_path = WORK / "nonic-mixed-second-order-24-kernel.json"
        require(h.sha(kernel_path) == fixed["kernel_metadata_sha256"], "frozen retained metadata changed")
        kernel = read(kernel_path)
        factor = kernel["schur_minor_factorization"]
        require(kernel["input_sha256"]["schur"] == source["sha256"]
                and factor["sha256"] == fixed["factor_sha256"]
                and factor["rows"] == factor["cols"] == factor["rank"] == m
                and factor["format"] == "float32-le-row-major"
                and factor["byte_count"] == 4 * m * m
                and factor["schur_row_index"] == schur["minor"]["row_index"]
                and factor["schur_column_index"] == schur["minor"]["column_index"],
                "existing factor and specified source minor disagree")
        for key, old_key in (("local_rows", "row_order"), ("local_columns", "column_order")):
            raw[key] = bytes_index(factor[old_key], m, m, permutation=True)
        info["retained_factor"] = {key: factor[key] for key in (
            "path", "sha256", "rows", "cols", "rank", "byte_count", "format",
        )}
        info["retained_kernel_metadata"] = record(kernel_path)
        inspect(info["retained_factor"])
    return info, raw


def source_record():
    for name, digest in FROZEN.items():
        require(h.sha(WORK / name) == digest, f"frozen implementation changed: {name}")
    result = {}
    for source in SOURCE.values():
        h.local_source(source, result)
    for source in (Path(__file__), Path(h.__file__), Path(libraries.__file__)):
        result[str(source.resolve())] = record(source)
    return result


def toolchain(kinds):
    common = h.toolchain()
    require(common["compiler_invocation"] == "/usr/bin/clang++",
            "the established /usr/bin/clang++ launcher is required")
    common["runtime_library"] = libraries.runtime_libraries()
    common["native"] = {}
    sdk = common["sdk_path"]
    for kind in kinds:
        flags = (common["flags"] + ["-isysroot", sdk] if kind == "factor" else [
            "-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
            "-isysroot", sdk, "-framework", "Accelerate",
        ])
        dependency = h.command_output([
            common["compiler_invocation"], *flags, "-M", "-MT", "snapshot_source", SOURCE[kind],
        ])
        require(dependency.startswith("snapshot_source:"), "unexpected compiler dependency output")
        names = shlex.split(dependency.split(":", 1)[1].replace("\\\n", " "))
        closure = sorted({Path(name).resolve() for name in names})
        require(closure and all(path.is_file() for path in closure), "unresolved native header closure")
        common["native"][kind] = {
            "flags": flags, "compiler_resolved_source_and_header": [record(path) for path in closure],
            "fflas_ffpack_linked": kind == "factor",
        }
    return common


def build(kind, sources, chain):
    material = {"kind": kind, "source": sources, "toolchain": chain}
    key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"nonic-retained-schur-{kind}-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    command = [chain["compiler_invocation"], str(SOURCE[kind]), "-o", str(binary),
               *chain["native"][kind]["flags"]]
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete build cache")
        prior = read(receipt)
        require(prior["material"] == material and prior["build_key_sha256"] == key,
                "build provenance mismatch")
        inspect(prior["binary"])
    else:
        temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, temporary)
        compile_command = [chain["compiler_invocation"], str(SOURCE[kind]), "-o", str(temporary),
                           *chain["native"][kind]["flags"]]
        try:
            subprocess.run(compile_command, cwd=UNIT, env={**os.environ, **h.ENVIRONMENT},
                           check=True, timeout=180, capture_output=True, text=True)
        except subprocess.CalledProcessError as error:
            raise RuntimeError(
                f"{kind} compile failed: {shlex.join(compile_command)}\n"
                f"stdout:\n{error.stdout or ''}\nstderr:\n{error.stderr or ''}"
            ) from error
        inspect(sources)
        os.link(temporary, binary)
        temporary.unlink()
        publish(receipt, {"build_key_sha256": key, "material": material,
                          "binary": record(binary), "command": command,
                          "dynamic_link": h.command_output(["otool", "-L", binary])})
    return {**record(binary), "build_key_sha256": key, "receipt": record(receipt)}


def resource_plan(case):
    n, m = CASE[case]["source_size"], CASE[case]["minor_size"]
    arrays = {
        "source_mapping": 4 * n * n, "minor_factor": 4 * m * m,
        "L_panel": 8 * PANEL * m, "U_tile": 8 * m * TILE,
        "product_tile": 8 * PANEL * TILE,
        "safe_factor_temporary": 4 * (m // 2) * m if case == "27" else 0,
    }
    require(max(arrays.values()) < ARRAY_CAP, "planned array reaches 3 GiB")
    peak = sum(arrays.values()) + (2 << 30)
    require(peak < RSS_CAP, "conservative peak plan reaches 8 GiB")
    return {"array_bytes": arrays, "peak_with_workspace_reserve_bytes": peak,
            "workspace_reserve_bytes": 2 << 30, "full_U_allocated": False,
            "checked_entries": m * m, "integer_dot_bound": m * 250 * 250,
            "exact_binary64_integer_limit": 1 << 53}


def prepare(case):
    p = paths(case)
    fresh(*(p[key] for key in ("manifest", "factor_json", "residual_json", "report")))
    require(not list(TMP.glob(p["prefix"] + "*")), "an output with this exclusive prefix exists")
    info, raw = snapshot(case)
    sources = source_record()
    kinds = ("factor", "residual") if case == "27" else ("residual",)
    chain = toolchain(kinds)
    binary = {kind: build(kind, sources, chain) for kind in kinds}
    indices = {key: write_index(p[key], value) for key, value in raw.items()}
    manifest = {
        "status": "saved_S_ordered_minor_check_prepared", **info,
        "source": sources, "toolchain": chain, "binary": binary, "index": indices,
        "resource": resource_plan(case), "row_panel": PANEL, "column_tile": TILE,
        "factorization_authorized": case == "27", "refactor_on_failure": False,
        "source_selector_definition": "M[i,j]=S[R[i],C[j]]; preserve the given R/C order",
        "local_factor_order_definition": "P/Q map factor index to local M index",
        "checked_identity": "S[R[P[i]],C[Q[j]]]=(L*U)[i,j] modulo 251",
        "residual_coordinate_system": "original saved S rows and columns",
        "environment": h.ENVIRONMENT, "combined_numerical_limit_seconds": TIME_CAP,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "scope": SCOPE, "physical_provenance_certified": False,
        "physical_orbit_certified": False, "K24_accepted": False, "coupling_accepted": False,
    }
    publish(p["manifest"], manifest)
    print(json.dumps({"status": manifest["status"], "case": case,
                      "manifest": record(p["manifest"]), "checked_entries": info["minor_size"] ** 2,
                      "native_run_started": False}, indent=2))


def permutation(record_value, size):
    raw = h.resolve(record_value["path"]).read_bytes()
    require(len(raw) == 4 * size, "local order byte count mismatch")
    values = list(struct.unpack(f"<{size}I", raw))
    bytes_index(values, size, size, permutation=True)
    return values


def permutation_sign(order):
    seen, cycles = set(), 0
    for start in range(len(order)):
        if start in seen:
            continue
        cycles += 1
        position = start
        while position not in seen:
            seen.add(position)
            position = order[position]
    return -1 if (len(order) - cycles) % 2 else 1


def run(case):
    p = paths(case)
    fresh(p["factor_json"], p["residual_json"], p["report"], p["residual_stream"])
    manifest = read(p["manifest"])
    require(manifest["status"] == "saved_S_ordered_minor_check_prepared"
            and manifest["case"] == case, "unexpected preparation manifest")
    info, raw = snapshot(case)
    require(all(manifest[key] == value for key, value in info.items()),
            "prepared snapshot or retained factor changed")
    inspect(manifest)
    require(manifest["source"] == source_record(), "prepared source changed")
    kinds = ("factor", "residual") if case == "27" else ("residual",)
    require(manifest["toolchain"] == toolchain(kinds), "prepared toolchain changed")
    require(manifest["resource"] == resource_plan(case), "prepared resource plan changed")
    for key, value in raw.items():
        require(h.resolve(manifest["index"][key]["path"]).read_bytes() == value,
                "source selector or retained local order changed")
    n, m = info["source_size"], info["minor_size"]
    common = [
        "--rows", m, "--cols", m, "--input-rows", n, "--input-cols", n, "--prime", 251,
        "--input", info["source_snapshot"]["path"],
        "--input-sha256", info["source_snapshot"]["sha256"],
        "--selected-rows", manifest["index"]["selected_rows"]["path"],
        "--selected-rows-sha256", manifest["index"]["selected_rows"]["sha256"],
        "--selected-columns", manifest["index"]["selected_columns"]["path"],
        "--selected-columns-sha256", manifest["index"]["selected_columns"]["sha256"],
    ]
    lock = TMP / "nonic-retained-schur-minor-check.lock"
    fresh(lock)
    with lock.open("x") as stream:
        stream.write(json.dumps({"pid": os.getpid(), "case": case}) + "\n")
    h.PREFIX = p["prefix"]
    start = time.monotonic()
    deadline = start + TIME_CAP
    execution = {}
    native_peak = 0
    try:
        if case == "27":
            command = [manifest["binary"]["factor"]["path"], *common,
                       "--artifact-prefix", p["factor_prefix"], "--output", p["factor_json"]]
            execution["factor"] = h.bounded_run(command, "factor", deadline)
            factor = read(p["factor_json"])
            inspect(factor)
            require(factor["status"] == "candidate_factor_saved"
                    and factor["rows"] == factor["cols"] == m
                    and factor["input_rows"] == factor["input_cols"] == n
                    and factor["input_sha256"] == info["source_snapshot"]["sha256"]
                    and factor["peak_resident_bytes"] < RSS_CAP
                    and factor["single_array_byte_cap"] == ARRAY_CAP
                    and factor["factor"]["byte_count"] == 4 * m * m
                    and 0 <= factor["rank"] <= m,
                    "new candidate factor disagrees with the prepared minor")
            for key in ("selected_rows", "selected_columns"):
                require(factor[key]["sha256"] == manifest["index"][key]["sha256"]
                        and factor[key]["length"] == m
                        and factor[key]["source_dimension"] == n,
                        "factor used another source-selector order")
            packed = factor["factor"]
            local_rows, local_columns = factor["row_order"], factor["column_order"]
            candidate_rank = factor["rank"]
            native_peak = factor["peak_resident_bytes"]
        else:
            packed = info["retained_factor"]
            local_rows, local_columns = manifest["index"]["local_rows"], manifest["index"]["local_columns"]
            candidate_rank = m
        rows, columns = permutation(local_rows, m), permutation(local_columns, m)
        command = [
            manifest["binary"]["residual"]["path"], *common,
            "--rank", candidate_rank, "--factor-input", packed["path"],
            "--factor-format", "float32-le-row-major", "--factor-sha256", packed["sha256"],
            "--row-order", local_rows["path"], "--row-order-sha256", local_rows["sha256"],
            "--column-order", local_columns["path"], "--column-order-sha256", local_columns["sha256"],
            "--row-panel", PANEL, "--column-tile", TILE,
            "--residual-output", p["residual_stream"], "--output", p["residual_json"],
        ]
        execution["residual"] = h.bounded_run(command, "residual", deadline)
        result = read(p["residual_json"])
        inspect(result["residual"])
        require(result["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed")
                and result["rows"] == result["cols"] == m
                and result["input_rows"] == result["input_cols"] == n
                and result["claimed_rank"] == candidate_rank
                and result["checked_entries"] == m * m
                and result["all_entries_checked"] is True
                and result["all_expected_input_sha256_verified"] is True
                and result["factor_sha256"] == packed["sha256"]
                and result["input_sha256"] == info["source_snapshot"]["sha256"]
                and result["row_order_sha256"] == local_rows["sha256"]
                and result["column_order_sha256"] == local_columns["sha256"]
                and result["source_selectors_injective"] is True
                and result["full_L_allocated"] is False and result["full_U_allocated"] is False
                and result["peak_resident_bytes"] < RSS_CAP
                and result["single_array_byte_cap"] == ARRAY_CAP,
                "native result does not describe the complete prepared comparison")
        for key in ("selected_rows", "selected_columns"):
            require(result[f"{key}_sha256"] == manifest["index"][key]["sha256"]
                    and result[f"{key}_count"] == m and result[f"{key}_bound"] == n,
                    "checker used another source-selector order")
        residual = result["residual"]
        require(residual["rows"] == residual["cols"] == n
                and residual["records"] == result["nonzero_residual_count"]
                and residual["byte_count"] == 10 * residual["records"]
                and residual["coordinate_order"] == "original source A rows and columns",
                "residual is not recorded in original saved S coordinates")
        exact = (
            result["factorization_verified"] is True
            and result["rank_certified_by_full_identity"] is True
            and result["certified_rank"] == candidate_rank
            and result["nonzero_residual_count"] == 0
            and result["nonzero_u_diagonal_count"] == candidate_rank
            and result["permutation_bijective"] is True
            and result["normalized_residue_valid"] is True
        )
        inspect(manifest)
        inspect(packed)
        require(time.monotonic() < deadline, "combined numerical budget exhausted")
        full_rank = exact and candidate_rank == m
        determinant = (
            result["ordered_pivot_minor_determinant_mod_prime"]
            * permutation_sign(rows) * permutation_sign(columns)
        ) % 251 if full_rank else (0 if exact else None)
        report = {
            "status": "saved_S_ordered_minor_identity_verified" if exact else "saved_S_ordered_minor_identity_failed",
            "case": case, "prime": 251, "source_size": n, "minor_size": m,
            "rank": candidate_rank if exact else None, "candidate_rank": candidate_rank,
            "saved_snapshot_rank_lower_bound": candidate_rank if exact else None,
            "selected_minor_nonsingular_verified": full_rank,
            "selected_order_determinant_mod_prime": determinant,
            "local_permutation_sign": {"row": permutation_sign(rows), "column": permutation_sign(columns)},
            "factor_order_pivot_determinant_mod_prime": result["ordered_pivot_minor_determinant_mod_prime"],
            "legacy_minor_determinant_mod_prime": info["legacy_minor_determinant_mod_prime"],
            "legacy_determinant_assumed": False,
            "preparation_manifest": record(p["manifest"]), "native_result": record(p["residual_json"]),
            "source_snapshot": info["source_snapshot"],
            "source_selector": {key: manifest["index"][key] for key in ("selected_rows", "selected_columns")},
            "local_factor_order": {"row": local_rows, "column": local_columns},
            "factor": packed, "new_candidate_factor_certificate": record(p["factor_json"]) if case == "27" else None,
            "execution": execution, "residual_command": list(map(str, command)),
            "checked_entries": result["checked_entries"],
            "nonzero_residual_count": result["nonzero_residual_count"],
            "complete_residual_stream": residual, "first_mismatch": result["first_mismatch"],
            "combined_wall_seconds": time.monotonic() - start,
            "combined_numerical_limit_seconds": TIME_CAP,
            "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
            "peak_resident_bytes": max(native_peak, result["peak_resident_bytes"],
                                       *(value["sampled_peak_resident_bytes"]
                                         for value in execution.values())),
            "factorization_performed": case == "27", "refactor_on_failure": False,
            "source_selectors_distinct_from_local_permutations": True,
            "scope": SCOPE, "physical_provenance_certified": False,
            "physical_orbit_certified": False, "K24_accepted": False, "coupling_accepted": False,
        }
        publish(p["report"], report)
        print(json.dumps({"status": report["status"], "case": case,
                          "rank": report["rank"], "checked_entries": result["checked_entries"],
                          "nonzero_residual_count": result["nonzero_residual_count"],
                          "report": str(p["report"]), "scope": SCOPE}, indent=2))
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    case_argument = parser.add_mutually_exclusive_group(required=True)
    case_argument.add_argument("--case", choices=("27", "24"))
    case_argument.add_argument("--case27", dest="case", action="store_const", const="27")
    case_argument.add_argument("--case24", dest="case", action="store_const", const="24")
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    args = parser.parse_args()
    {"prepare": prepare, "run": run}[args.stage](args.case)
