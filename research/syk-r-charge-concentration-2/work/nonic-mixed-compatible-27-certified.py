"""Rebuild the compatible old101/chi27 coupling from closed physical evidence.

    uv run --no-project python <this.py> --stage prepare|cross|project|solve|verify|rank

Each numerical stage has a 300-second budget. The terminal factorization and
complete independent factor-identity check share one such budget. Historical
artifacts are immutable; every new artifact uses this wrapper's exclusive prefix.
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
PREFIX = "nonic-mixed-compatible-27-certified"
PRIME, A_ROWS, PIVOT, FREE, WIDTH = 251, 35604, 15580, 11395, 744
WALL, SCHUR_RANK = 2 * PIVOT + FREE, FREE - 1
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PANEL, TILE = 256, 1024


def helper(name, filename):
    spec = importlib.util.spec_from_file_location(name, WORK / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


h = helper("compatible_provenance", "nonic-mixed-101-certified-kernel.py")
libraries = helper("compatible_library", "nonic-retained-star-factor-check.py")
require, record, read, inspect = h.require, h.record, h.read, h.inspect
fresh, publish = h.fresh, h.publish
SOURCE = {
    "cross": WORK / "nonic-mixed-cross-stream.cpp",
    "integer": WORK / "nonic-mixed-compatible-integer-engine.cpp",
    "solve": WORK / "nonic-star-compatible-retained-solve-engine.cpp",
    "factor": WORK / "nonic-pluq-safe-dense-factor-engine.cpp",
    "residual": WORK / "nonic-pluq-safe-dense-residual-engine.cpp",
}
FROZEN = {
    "nonic-mixed-cross-stream.cpp": "6f1e14dea6cb219aa962d84799d5e910e2cdb6216e17e7bcaac28f66be8d36a2",
    "nonic-wall-star-stream.cpp": "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e",
    "nonic-pluq-safe-dense-factor-engine.cpp": "e2da5d4d33115de33a47a15ac03cf61b4574737d75ada3a00450696e3838d60b",
    "nonic-pluq-safe-dense-residual-engine.cpp": "b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e",
    "nonic-pluq-safe-st.inl": "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31",
    "nonic-mixed-101-certified-kernel.py": "a884b64eac5a97a7660c24049f5ce90aa36e112d4f3475b13fcd982a02b41f7d",
    "nonic-retained-star-factor-check.py": "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
    "nonic-mixed-compatible-integer-engine.cpp": "cecf3f649be863beaa157b93297ad66177a920cb128fb1325e7c5630212ef996",
    "nonic-star-compatible-retained-solve-engine.cpp": "21bc2303e0917c520c239539a07ded2c010afe142e81048367cbbb04a73a72f0",
}
GATE = {
    "context": ("nonic-mixed-compatible-27-manifest.json", "2d0a79d1e12d1e43f3f78c4c40fa827bc52c8d1043e3ffef07cc9d22cedd7036"),
    "k101": ("nonic-mixed-compatible-27-row-kernel.json", "293a9de11121a39f11da55d2f94ccbc998dd6327ca21bfd3f8530ab47632fa26"),
    "rank101": ("nonic-mixed-101-certified-rank.json", "f2da6225ceb1af5488c866603845ea1fa2ca4ff513716c4ad19118c4d918277f"),
    "wall": ("nonic-chi27-wall-restoration.json", "799dbfe9597430c55eaaeb95a3fa35cca337baccdd5938e9ffec2263d3f7ee6c"),
    "k27": ("nonic-mixed-chi27-kernel.json", "a012785e59ee7bb822ebf2f3eb9160df6bd1fabfac6d63e8cb4e9641fb17cbb2"),
    "k27_report": ("nonic-retained-star-kernel-27-report.json", "da18a21c6ea96a9bf3eb58a7a0c5fed71089b2c0e9740ff04929c0882970bb04"),
    "rank27": ("nonic-mixed-chi27-rank.json", "575328a1dbdbb95278ac727c3a4d284942e7201259d4ba008e5f1e9404a5fe10"),
    "minor": ("nonic-retained-schur-minor-27-report.json", "53a604f9a1c473827d903e03b4943c5f2c8802dd2b0a6a279f35fef8b1fec679"),
    "incoming101": ("nonic-mixed-incoming-101.json", "dbd66751de2c34f617be1afca1fb5afe84f7fe7c4d6d38c9ee998691cd339892"),
    "incoming27": ("nonic-mixed-incoming-27.json", "98efaeb256b866818606ec29f23d3fc6a50ab3c95e1a5ad45e5ab2a8c6a2b634"),
}


def path(name, suffix="json", directory=WORK):
    return directory / f"{PREFIX}-{name}.{suffix}"


def compact_record(value):
    result = {**value, "path": str(h.resolve(value["path"]).resolve())}
    inspect(result)
    result["bytes"] = h.resolve(result["path"]).stat().st_size
    return result


def checked_document(value):
    inspect(value)
    return read(value["path"])


def index_bytes(values, size, bound):
    require(len(values) == size and len(set(values)) == size
            and all(type(v) is int and 0 <= v < bound for v in values),
            "invalid mathematical permutation or source selector")
    return struct.pack(f"<{size}I", *values)


def shape(value, rows, cols):
    require(value["rows"] == rows and value["cols"] == cols
            and value.get("byte_count", value.get("bytes")) == 4 * rows * cols
            and value["format"] in ("float32-le-row-major", "float32-le-row-major-balanced"),
            "dense artifact shape or balanced storage mismatch")
    return compact_record({**{key: value[key] for key in
                             ("path", "sha256", "rows", "cols", "format")},
                           "byte_count": 4 * rows * cols})


def evidence():
    """Bind the closed reports and only the physical inputs consumed here."""
    documents, provenance = {}, {}
    for key, (name, digest) in GATE.items():
        item = record(WORK / name)
        require(item["sha256"] == digest, f"accepted gate changed: {name}")
        provenance[key], documents[key] = item, read(item["path"])
    d = documents
    c, k101, k27, wall, minor = (d[key] for key in ("context", "k101", "k27", "wall", "minor"))
    require(k101["status"] == "exact_spectator_kernel_from_retained_factor"
            and k101["kernel_residual_checked"] is True
            and k101["known_wall_rank"] == 34860 and k101["kernel_dimension"] == WIDTH
            and d["rank101"]["rank_argument_established"] is True
            and k101["old_rank_certificate"]["sha256"] == provenance["rank101"]["sha256"],
            "repaired old101 rank/kernel gate has not passed")
    oracle101 = checked_document(k101["exact_kernel_residual_certificate"])
    require(oracle101["status"] == "exact_spectator_kernel_residual_verified"
            and oracle101["kernel"]["sha256"] == k101["kernel"]["sha256"]
            and oracle101["kernel_dimension"] == WIDTH
            and all(oracle101[key] is True for key in (
                "block_structure_verified", "coordinate_identity_verified",
                "full_column_rank_verified", "right_kernel_residual_verified",
                "left_kernel_residual_verified")), "old101 physical kernel gate failed")
    provenance["kernel101_residual"] = compact_record(k101["exact_kernel_residual_certificate"])
    require(wall["status"] == "old_chi27_physical_wall_and_cohomology_restored"
            and wall["wall"]["certified_exact_rank"] == WALL - 1
            and wall["wall"]["physical_wall_rank_restored"] is True
            and wall["S_evidence"]["certified_exact_rank"] == SCHUR_RANK
            and wall["B_evidence"]["certified_rank"] == PIVOT,
            "physical chi27 wall restoration gate failed")
    inspect(wall["source"])
    provenance["wall_closed_certificate"] = wall["source"]
    require(d["k27_report"]["status"] == "physical_star_kernel_verified"
            and d["k27_report"]["independent_kernel_columns_certified"] == 1
            and d["k27_report"]["checked_entries"] == WALL
            and d["k27_report"]["nonzero_residual_count"] == 0,
            "saved K27 physical residual gate failed")
    oracle27 = checked_document(d["k27_report"]["native_result"])
    require(oracle27["status"] == "exact_star_kernel_verified"
            and oracle27["all_entries_checked"] is True
            and oracle27["identity_submatrix_verified"] is True
            and oracle27["annihilation_verified"] is True
            and oracle27["kernel_sha256"] == k27["kernel"]["sha256"]
            and oracle27["checked_entries"] == WALL
            and oracle27["nonzero_residual_count"] == 0,
            "K27 physical oracle binding failed")
    provenance["kernel27_residual"] = compact_record(d["k27_report"]["native_result"])
    require(minor["status"] == "saved_S_ordered_minor_identity_verified"
            and minor["selected_minor_nonsingular_verified"] is True
            and minor["rank"] == SCHUR_RANK
            and minor["checked_entries"] == SCHUR_RANK ** 2
            and minor["nonzero_residual_count"] == 0, "retained Schur minor gate failed")
    physical = wall["physical_input_binding"]
    require(oracle27["input_sha256"] == physical["B"]["sha256"]
            and oracle27["d_sha256"] == physical["D"]["sha256"]
            and minor["source_snapshot"]["sha256"] == physical["S"]["sha256"],
            "physical wall, saved kernel and retained minor use different inputs")
    basis = {side: c[f"{side}_basis"] for side in ("row", "column")}
    for side, rank, n in (("row", d["rank101"], A_ROWS), ("column", d["rank27"], WALL)):
        b = basis[side]
        inspect(b)
        require(h.resolve(b["combined_basis"]["path"]).read_bytes()
                == h.resolve(b["original_W"]["path"]).read_bytes()
                + h.resolve(b["original_U"]["path"]).read_bytes()
                and b["combined_basis"]["bytes"] == 4 * n
                and rank["metadata"]["row_basis_sha256"] == b["original_W"]["sha256"]
                and rank["metadata"]["column_basis_sha256"] == b["original_U"]["sha256"]
                and rank["metadata"]["coefficient_sha256"] == c["old_coefficient_json"]["sha256"],
                "physical W+U basis or unchanged C0 binding failed")
    for key, side, rank, n in (("incoming101", "row", 2, A_ROWS), ("incoming27", "column", 1, WALL)):
        inc = d[key]
        require(inc["status"] == "exact_actual_incoming_rank_certified"
                and inc["rank"] == inc["incoming_dimension"] == rank
                and inc["source_dimension"] == n
                and inc["basis"]["sha256"] == basis[side]["combined_basis"]["sha256"]
                and inc["coefficient"]["sha256"] == c["old_coefficient_binary"]["sha256"],
                "accepted incoming proof has incompatible basis or C0")
    inputs = {
        "k101": shape(k101["kernel"], A_ROWS, WIDTH),
        "k27": shape(k27["kernel"], WALL, 1),
        "b_factor": shape(d["rank27"]["factorization"], PIVOT, PIVOT + FREE),
        "x": {**physical["X"], "byte_count": 4 * PIVOT * FREE, "format": "float32-le-row-major"},
        "b": physical["B"], "d": physical["D"],
        "schur": minor["source_snapshot"], "minor_factor": minor["factor"],
        "minor_rows": minor["source_selector"]["selected_rows"],
        "minor_columns": minor["source_selector"]["selected_columns"],
        "minor_row_order": minor["local_factor_order"]["row"],
        "minor_column_order": minor["local_factor_order"]["column"],
        "row_basis": basis["row"]["combined_basis"],
        "column_basis": basis["column"]["combined_basis"],
        "c0_json": c["old_coefficient_json"], "c0_binary": c["old_coefficient_binary"],
        "gamma_json": c["perturbation_json"], "gamma_binary": c["perturbation_binary"],
    }
    inputs = {key: compact_record(value) for key, value in inputs.items()}
    require(inputs["b"]["bytes"] % 10 == inputs["d"]["bytes"] % 10 == 0
            and 12 * ((inputs["b"]["bytes"] + inputs["d"]["bytes"]) // 10) < 128 << 20,
            "physical sparse wall input exceeds the frozen resource allowance")
    factor = d["rank27"]["factorization"]
    raw_indices = {
        "b_row_order": index_bytes(factor["row_order"], PIVOT, PIVOT),
        "b_column_order": index_bytes(factor["column_order"], PIVOT + FREE, PIVOT + FREE),
    }
    require(hashlib.sha256(raw_indices["b_column_order"]).hexdigest()
            == physical["column_order_sha256"], "B factor order differs from the certified X/S layout")
    bcheck = read(wall["source"]["B_full_identity"]["path"])
    require(bcheck["factor_sha256"] == inputs["b_factor"]["sha256"]
            and bcheck["row_order_sha256"] == hashlib.sha256(raw_indices["b_row_order"]).hexdigest()
            and bcheck["column_order_sha256"] == hashlib.sha256(raw_indices["b_column_order"]).hexdigest(),
            "retained B factor/permutation is not the fully checked factor")
    return {"provenance": provenance, "input": inputs,
            "dimensions": {"a_rows": A_ROWS, "wall_rows": WALL, "pivot": PIVOT, "free": FREE,
                           "k101": k101["kernel_dimension"], "k27": 1, "schur_rank": SCHUR_RANK},
            "old_wall_rank": 34860 + WALL - 1, "incoming_rank": 3,
            "second_order_target_rank": k101["kernel_dimension"] - 2,
            "weight": 12, "prime": PRIME}, raw_indices


def source_record():
    for name, digest in FROZEN.items():
        require(len(digest) == 64 and h.sha(WORK / name) == digest,
                f"source freeze not satisfied: {name}")
    sources = {}
    for source in SOURCE.values():
        h.local_source(source, sources)
    for source in (Path(__file__), Path(h.__file__), Path(libraries.__file__)):
        sources[str(source.resolve())] = record(source)
    return sources


def toolchain():
    chain = h.toolchain()
    require(chain["compiler_invocation"] == "/usr/bin/clang++", "unexpected compiler launcher")
    chain["runtime_library"] = libraries.runtime_libraries()
    chain["native"] = {}
    basic = ["-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations",
             "-isysroot", chain["sdk_path"]]
    for kind, source in SOURCE.items():
        flags = chain["flags"] + ["-isysroot", chain["sdk_path"]] if kind in ("solve", "factor") else basic.copy()
        if kind in ("integer", "residual"):
            flags += ["-framework", "Accelerate"]
        dependencies = h.command_output([chain["compiler_invocation"], *flags, "-M", "-MT",
                                         "compatible_source", source])
        require(dependencies.startswith("compatible_source:"), "unexpected header dependency output")
        closure = sorted({Path(name).resolve() for name in
                          shlex.split(dependencies.split(":", 1)[1].replace("\\\n", " "))})
        require(closure and all(p.is_file() for p in closure), "unresolved compiler header closure")
        chain["native"][kind] = {
            "flags": flags, "compiler_resolved_source_and_header": [record(p) for p in closure],
            "fflas_ffpack_linked": kind in ("solve", "factor"),
        }
    return chain


def build(kind, sources, chain):
    material = {"kind": kind, "source": sources, "toolchain": chain}
    key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"{PREFIX}-{kind}-{key[:24]}"
    receipt = binary.with_name(binary.name + ".build.json")
    command = [chain["compiler_invocation"], str(SOURCE[kind]), "-o", str(binary),
               *chain["native"][kind]["flags"]]
    if binary.exists() or receipt.exists():
        require(binary.is_file() and receipt.is_file(), "incomplete build cache")
        old = read(receipt)
        require(old["material"] == material and old["build_key_sha256"] == key
                and h.resolve(old["binary"]["path"]).resolve() == binary.resolve(),
                "build cache mismatch")
        inspect(old["binary"])
    else:
        temporary = binary.with_name(binary.name + f".partial.{os.getpid()}")
        fresh(binary, receipt, temporary)
        actual = [chain["compiler_invocation"], str(SOURCE[kind]), "-o", str(temporary),
                  *chain["native"][kind]["flags"]]
        try:
            subprocess.run(actual, cwd=UNIT, env={**os.environ, **h.ENVIRONMENT},
                           check=True, timeout=180, capture_output=True, text=True)
        except subprocess.CalledProcessError as error:
            raise RuntimeError(f"{kind} compile failed:\n{error.stdout}\n{error.stderr}") from error
        inspect(sources)
        inspect(chain)
        os.link(temporary, binary)
        temporary.unlink()
        publish(receipt, {"build_key_sha256": key, "material": material, "binary": record(binary),
                          "command": command, "dynamic_link": h.command_output(["otool", "-L", binary])})
    return {**record(binary), "build_key_sha256": key, "receipt": record(receipt)}


def resource_plan():
    plans = {
        "cross": {"basis_and_hash_index_allowance": 64 << 20, "stream_buffer": 8 << 20},
        "project": {"k101_mapping": 4 * A_ROWS * WIDTH, "k101_canonical": 2 * A_ROWS * WIDTH,
                    "U_int64": 8 * WALL * WIDTH, "U_float": 4 * WALL * WIDTH,
                    "U_double": 8 * WALL * WIDTH, "K27_double": 8 * WALL,
                    "T_double": 8 * WIDTH, "T_float": 4 * WIDTH,
                    "K27_mapping": 4 * WALL, "row_degree_allowance": 1 << 20,
                    "sparse_G_capacity_maximum": ARRAY_CAP - 1},
        "solve": {"B_pivot_factor": 4 * PIVOT * PIVOT, "X": 4 * PIVOT * FREE,
                  "S": 4 * FREE * FREE, "S_minor": 4 * SCHUR_RANK ** 2,
                  "U": 4 * WALL * WIDTH, "V": 4 * WALL * WIDTH,
                  "six_work_panels": 6 * 4 * (PIVOT + FREE) * WIDTH,
                  "sparse_D_and_index_allowance": 128 << 20},
        "verify": {"U_mapping": 4 * WALL * WIDTH, "V_mapping": 4 * WALL * WIDTH,
                   "V_canonical": 2 * WALL * WIDTH, "residual_int64": 8 * WALL * WIDTH,
                   "U_double": 8 * WALL * WIDTH, "V_double": 8 * WALL * WIDTH,
                   "H_double": 8 * WIDTH ** 2, "sparse_B_D_allowance": 128 << 20},
        "rank": {"H_mapping": 4 * WIDTH ** 2, "factor": 4 * WIDTH ** 2,
                 "safe_factor_temporary": 4 * WIDTH ** 2, "L_panel": 8 * PANEL * WIDTH,
                 "U_tile": 8 * WIDTH * TILE, "product_tile": 8 * PANEL * TILE},
    }
    result = {}
    for stage, arrays in plans.items():
        peak = sum(arrays.values()) + (2 << 30)
        require(max(arrays.values()) < ARRAY_CAP and peak < RSS_CAP, "resource plan exceeds cap")
        result[stage] = {"array_bytes": arrays, "workspace_reserve_bytes": 2 << 30,
                         "peak_with_workspace_reserve_bytes": peak,
                         "numerical_limit_seconds": TIME_CAP}
    result["rank"]["factor_and_full_residual_share_deadline"] = True
    return result


def prepare():
    fresh(path("manifest"))
    require(not list(TMP.glob(PREFIX + "*")), "exclusive output prefix already exists")
    info, indices = evidence()
    sources, chain = source_record(), toolchain()
    binaries = {kind: build(kind, sources, chain) for kind in SOURCE}
    index_records = {}
    for name, raw in indices.items():
        output = path(name.replace("_", "-"), "u32", TMP)
        fresh(output)
        with output.open("xb") as stream:
            stream.write(raw)
        index_records[name] = {**record(output), "length": len(raw) // 4, "format": "uint32-le"}
    manifest = {
        "status": "compatible27_certified_pipeline_prepared", **info,
        "source": sources, "toolchain": chain, "binary": binaries, "index": index_records,
        "resource": resource_plan(), "environment": h.ENVIRONMENT,
        "single_array_byte_cap": ARRAY_CAP, "resident_byte_cap": RSS_CAP,
        "stage_time_limit_seconds": TIME_CAP, "retained_wall_factorization_performed": False,
        "projection": "U=G^T*K101; T=U^T*K27 in original physical W+U order",
        "solve": "candidate V satisfies A27*V=U only after the full independent integer check",
        "second_order": "H2=U^T*V; exact rank from safe factor plus complete integer LU identity",
        "historical_result_reused_as_coupling_evidence": False,
        "ledger_changed": False,
    }
    publish(path("manifest"), manifest)
    print(json.dumps({"status": manifest["status"], "manifest": record(path("manifest")),
                      "numerical_stage_started": False}, indent=2))


def preflight():
    m = read(path("manifest"))
    require(m["status"] == "compatible27_certified_pipeline_prepared", "wrong manifest")
    info, indices = evidence()
    require(all(m[key] == value for key, value in info.items()), "physical evidence changed")
    require(m["source"] == source_record() and m["toolchain"] == toolchain()
            and m["resource"] == resource_plan(), "source, toolchain or resource plan changed")
    inspect(m)
    for kind, binary in m["binary"].items():
        receipt = read(binary["receipt"]["path"])
        material = {"kind": kind, "source": m["source"], "toolchain": m["toolchain"]}
        key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
        require(receipt["material"] == material
                and receipt["build_key_sha256"] == binary["build_key_sha256"] == key
                and h.resolve(receipt["binary"]["path"]).resolve() == h.resolve(binary["path"]).resolve()
                and receipt["binary"]["sha256"] == binary["sha256"]
                and receipt["binary"]["bytes"] == binary["bytes"],
                f"prepared executable is not bound to its build receipt: {kind}")
    for key, raw in indices.items():
        require(h.resolve(m["index"][key]["path"]).read_bytes() == raw, "B factor order changed")
    return m


def predecessor(stage, status):
    item = read(path(stage + "-report"))
    require(item["status"] == status
            and item["manifest"]["sha256"] == h.sha(path("manifest")),
            f"predecessor {stage} is unaccepted or belongs to another manifest")
    inspect(item)
    return item


def launch(m, stage, command, deadline=None):
    h.PREFIX = PREFIX
    deadline = deadline or time.monotonic() + TIME_CAP
    execution = h.bounded_run(command, stage, deadline)
    inspect(m["input"])
    require(time.monotonic() < deadline, "stage exceeded its complete 300-second budget")
    return execution


def report(stage, status, execution, **values):
    result = {"status": status, "stage": stage, "manifest": record(path("manifest")),
              "execution": execution, "single_array_byte_cap": ARRAY_CAP,
              "resident_byte_cap": RSS_CAP, "numerical_limit_seconds": TIME_CAP,
              "ledger_changed": False, **values}
    publish(path(stage + "-report"), result)
    print(json.dumps({"status": status, "report": record(path(stage + "-report"))}, indent=2))


def hashed(flag, value):
    return [f"--{flag}", value["path"], f"--{flag}-sha256", value["sha256"]]


def cross(m):
    output = path("G", "bin", TMP)
    fresh(output, path("cross-report"))
    i = m["input"]
    command = [m["binary"]["cross"]["path"], "--row-basis", i["row_basis"]["path"],
               "--column-basis", i["column_basis"]["path"], "--coeff", i["gamma_binary"]["path"],
               "--prime", PRIME, "--output", output]
    execution = launch(m, "cross", command)
    native = read(execution["stdout"]["path"])
    require(native["status"] == "exact physical mixed cross-block generated"
            and native["prime"] == PRIME and native["rows"] == A_ROWS
            and native["columns"] == WALL and native["coordinate_filter"] is False
            and native["matrix_bytes"] == output.stat().st_size == 10 * native["nonzero_records"],
            "cross generator did not produce the bound physical G")
    report("cross", "physical_cross_generated", execution, native=native,
           g={**record(output), "rows": A_ROWS, "cols": WALL, "records": native["nonzero_records"],
              "format": "triplet-u32-u32-u16-le"})


def integer_dimensions():
    return ["--prime", PRIME, "--a-rows", A_ROWS, "--wall-pivot", PIVOT,
            "--wall-free", FREE, "--width", WIDTH]


def integer_result(native, stage, expected_inputs):
    require(native["schema"] == "nonic-mixed-compatible-integer-v1"
            and native["stage"] == stage and native["completed"] is True
            and native["status"] in ("complete_pass", "complete_fail")
            and native["prime"] == PRIME and native["a_rows"] == A_ROWS
            and native["wall_pivot"] == PIVOT and native["wall_free"] == FREE
            and native["wall_rows"] == WALL and native["width"] == WIDTH
            and native["rank_computed"] is False and native["factorization_used"] is False
            and native["fflas_ffpack_used"] is False, "integer oracle identity/dimension mismatch")
    plan = native["memory_plan"]
    require(plan["array_limit_bytes"] == ARRAY_CAP and plan["resident_limit_bytes"] == RSS_CAP
            and plan["planned_peak_bytes"] < RSS_CAP
            and max(plan["array_bytes"].values()) < ARRAY_CAP
            and native["peak_rss_bytes"] < RSS_CAP and native["elapsed_seconds"] < TIME_CAP,
            "integer oracle exceeded a resource cap")
    require(native["binary64_dot_bound"] == WALL * 250 * 250
            and native["maximum_dot_integer"] <= native["binary64_dot_bound"]
            and native["binary64_dot_bound"] < 1 << 53,
            "dense product is outside the exact binary64 integer range")
    require(set(native["inputs"]) == set(expected_inputs), "integer oracle input set differs")
    for key, expected in expected_inputs.items():
        actual = native["inputs"][key]
        require(h.resolve(actual["path"]).resolve() == h.resolve(expected["path"]).resolve()
                and actual["sha256"] == expected["sha256"]
                and actual["bytes"] == expected.get("byte_count", expected.get("bytes"))
                and actual["rows"] == expected["rows"] and actual["cols"] == expected["cols"]
                and actual["hash_verified_before"] is True and actual["hash_verified_after"] is True
                and actual["encoding_validated"] is True, f"oracle input binding failed: {key}")
        inspect(actual)


def integer_output(value, expected_path, rows, cols):
    require(value["output_hash_verified"] is True
            and h.resolve(value["path"]).resolve() == expected_path.resolve(),
            "integer output path/hash verification mismatch")
    return shape(value, rows, cols)


def project(m):
    prior = predecessor("cross", "physical_cross_generated")
    g_bytes = prior["g"]["bytes"]
    g_capacity = 12 * (g_bytes // 10)
    project_plan = m["resource"]["project"]
    actual_peak = (project_plan["peak_with_workspace_reserve_bytes"]
                   - project_plan["array_bytes"]["sparse_G_capacity_maximum"] + g_capacity)
    require(g_bytes % 10 == 0 and g_capacity < ARRAY_CAP and actual_peak < RSS_CAP,
            "actual generated G exceeds the projection memory envelope")
    u, t, native_path = path("U", "f32", TMP), path("T", "f32", TMP), path("project-native")
    fresh(u, t, native_path, path("project-report"))
    i = m["input"]
    command = [m["binary"]["integer"]["path"], "--stage", "project", *integer_dimensions(),
               "--k27-cols", 1, "--g-kernel-axis", "row", "--output-representation", "balanced",
               "--g-input", prior["g"]["path"],
               "--g-sha256", prior["g"]["sha256"], "--k101-input", i["k101"]["path"],
               "--k101-sha256", i["k101"]["sha256"], "--k27-input", i["k27"]["path"],
               "--k27-sha256", i["k27"]["sha256"],
               "--u-output", u, "--t-output", t, "--output", native_path]
    execution = launch(m, "project", command)
    native = read(native_path)
    integer_result(native, "project", {"g": prior["g"], "k101": i["k101"], "right_kernel": i["k27"]})
    require(native["status"] == "complete_pass" and native["passed"] is True
            and native["compatibility_zero"] is True and native["g_kernel_axis"] == "row"
            and native["right_kernel_cols"] == 1 and native["output_representation"] == "balanced"
            and native["u_entries_computed"] == WALL * WIDTH and native["t_entries_checked"] == WIDTH
            and native["t_nonzero_entries"] == 0 and native["t_zero_entries"] == WIDTH,
            "first-order compatibility failed")
    report("project", "exact_compatible_projection_verified", execution,
           predecessor=record(path("cross-report")), native_result=record(native_path),
           u=integer_output(native["u"], u, WALL, WIDTH), t=integer_output(native["t"], t, WIDTH, 1),
           actual_g_capacity_bytes=g_capacity, actual_planned_peak_bytes=actual_peak,
           first_order_rank=0, all_first_order_entries_checked=WIDTH)


def solve(m):
    prior = predecessor("project", "exact_compatible_projection_verified")
    i, j = m["input"], m["index"]
    v, z, projected = (path(name, "f32", TMP) for name in ("V", "z", "projected-rhs"))
    native_path = path("solve-native")
    fresh(v, z, projected, native_path, path("solve-report"))
    command = [m["binary"]["solve"]["path"], "--pivot-size", PIVOT, "--free-size", FREE,
               "--schur-rank", SCHUR_RANK, "--rhs-width", WIDTH, "--prime", PRIME,
               *hashed("b-factor", i["b_factor"]), *hashed("b-row-order", j["b_row_order"]),
               *hashed("b-column-order", j["b_column_order"]), *hashed("x", i["x"]),
               *hashed("f", i["d"]), *hashed("schur", i["schur"]),
               *hashed("schur-pivot-rows", i["minor_rows"]),
               *hashed("schur-pivot-columns", i["minor_columns"]),
               *hashed("schur-minor-factor", i["minor_factor"]),
               *hashed("schur-minor-row-order", i["minor_row_order"]),
               *hashed("schur-minor-column-order", i["minor_column_order"]),
               *hashed("rhs", prior["u"]), "--solution-output", v, "--z-output", z,
               "--projected-rhs-output", projected, "--output", native_path]
    execution = launch(m, "solve", command)
    native = read(native_path)
    require(native["status"] == "retained_compatible_solve_candidate_saved"
            and native["rank_certified"] is False and native["full_wall_residual_pending"] is True
            and native["factorization_call_count"] == 0
            and native["all_expected_input_sha256_verified"] is True
            and native["prime"] == PRIME and native["pivot_size"] == PIVOT
            and native["free_size"] == FREE and native["schur_rank"] == SCHUR_RANK
            and native["rhs_width"] == WIDTH and native["wall_size"] == WALL
            and native["all_order_inputs_injective"] is True
            and native["full_local_orders_bijective"] is True
            and native["internal_schur_compatibility_passed"] is True
            and native["internal_schur_checked_entries"] == FREE * WIDTH
            and native["internal_schur_nonzero_residual_count"] == 0
            and native["single_array_byte_cap"] == ARRAY_CAP
            and native["resident_byte_cap"] == RSS_CAP
            and native["planned_peak_bytes"] < RSS_CAP
            and native["peak_resident_bytes"] < RSS_CAP
            and native["seconds"]["total"] < TIME_CAP,
            "unexpected candidate solve result")
    bound_inputs = {
        "b_factor": i["b_factor"], "b_row_order": j["b_row_order"],
        "b_column_order": j["b_column_order"], "x": i["x"], "f": i["d"],
        "schur": i["schur"], "schur_pivot_rows": i["minor_rows"],
        "schur_pivot_columns": i["minor_columns"], "schur_minor_factor": i["minor_factor"],
        "schur_minor_row_order": i["minor_row_order"],
        "schur_minor_column_order": i["minor_column_order"], "rhs": prior["u"],
    }
    for key, expected in bound_inputs.items():
        require(native[key]["sha256"] == expected["sha256"]
                and h.resolve(native[key]["path"]).resolve() == h.resolve(expected["path"]).resolve(),
                f"retained solve used another input: {key}")
    for key, expected in (("solution", v), ("z", z), ("projected_rhs", projected)):
        require(h.resolve(native[key]["path"]).resolve() == expected.resolve(),
                f"retained solve wrote an unexpected output: {key}")
    report("solve", "retained_physical_solve_candidate_saved", execution,
           predecessor=record(path("project-report")), native_result=record(native_path),
           v=shape(native["solution"], WALL, WIDTH), z=shape(native["z"], FREE, WIDTH),
           projected_rhs=shape(native["projected_rhs"], FREE, WIDTH),
           candidate_only=True, physical_residual_pending=True)


def verify(m):
    projected = predecessor("project", "exact_compatible_projection_verified")
    solved = predecessor("solve", "retained_physical_solve_candidate_saved")
    residual, form, native_path = path("wall-residual", "bin", TMP), path("H2", "f32", TMP), path("verify-native")
    fresh(residual, form, native_path, path("verify-report"))
    i = m["input"]
    command = [m["binary"]["integer"]["path"], "--stage", "verify", *integer_dimensions(),
               "--b-input", i["b"]["path"], "--b-sha256", i["b"]["sha256"],
               "--d-input", i["d"]["path"], "--d-sha256", i["d"]["sha256"],
               "--u-input", projected["u"]["path"], "--u-sha256", projected["u"]["sha256"],
               "--v-input", solved["v"]["path"], "--v-sha256", solved["v"]["sha256"],
               "--residual-output", residual, "--h2-output", form, "--output", native_path]
    execution = launch(m, "verify", command)
    native = read(native_path)
    integer_result(native, "verify", {"b": i["b"], "d": i["d"],
                                     "u": projected["u"], "v": solved["v"]})
    require(native["status"] == "complete_pass" and native["completed"] is True
            and native["passed"] is True and native["full_physical_solve_passed"] is True
            and native["residual_entries_checked"] == WALL * WIDTH
            and native["residual_nonzero_entries"] == 0 and native["residual_complete"] is True
            and native["residual_zero_entries"] == WALL * WIDTH
            and native["h2_entries_computed"] == WIDTH ** 2 and native["h2_alternating"] is True
            and native["h2_diagonal_entries_checked"] == WIDTH
            and native["h2_offdiagonal_pairs_checked"] == WIDTH * (WIDTH - 1) // 2
            and native["h2_nonzero_diagonal_entries"] == native["h2_alternating_pair_failures"] == 0
            and native["h2_claim_valid"] is True,
            "full physical solve or alternating-form check failed")
    require(h.resolve(native["residual"]["path"]).resolve() == residual.resolve()
            and native["residual"]["output_hash_verified"] is True
            and native["residual"]["rows"] == WALL and native["residual"]["cols"] == WIDTH
            and native["residual"]["bytes"] == 0, "physical residual artifact mismatch")
    inspect(native["residual"])
    report("verify", "physical_solve_and_second_order_form_verified", execution,
           project_predecessor=record(path("project-report")), solve_predecessor=record(path("solve-report")),
           native_result=record(native_path), h2=integer_output(native["h2"], form, WIDTH, WIDTH),
           physical_residual=native["residual"],
           full_physical_residual_checked_entries=WALL * WIDTH,
           complete_form_checked_entries=WIDTH ** 2, form_rank_pending=True)


def rank(m):
    prior = predecessor("verify", "physical_solve_and_second_order_form_verified")
    form, factor_path, residual_path = prior["h2"], path("rank-factor-native"), path("rank-residual-native")
    output_prefix, residual_stream = TMP / (PREFIX + "-H2-factor"), path("H2-factor-residual", "bin", TMP)
    fresh(factor_path, residual_path, residual_stream, path("rank-report"))
    require(not list(TMP.glob(output_prefix.name + "*")), "terminal factor outputs already exist")
    common = ["--rows", WIDTH, "--cols", WIDTH, "--input-rows", WIDTH, "--input-cols", WIDTH,
              "--prime", PRIME, "--input", form["path"], "--input-sha256", form["sha256"]]
    deadline, start = time.monotonic() + TIME_CAP, time.monotonic()
    execution = {}
    execution["factor"] = launch(m, "rank-factor", [
        m["binary"]["factor"]["path"], *common, "--artifact-prefix", output_prefix, "--output", factor_path,
    ], deadline)
    factor = read(factor_path)
    inspect(factor)
    require(factor["status"] == "candidate_factor_saved" and factor["rows"] == factor["cols"] == WIDTH
            and factor["input_rows"] == factor["input_cols"] == WIDTH
            and factor["input_sha256"] == form["sha256"] and 0 <= factor["rank"] <= WIDTH
            and factor["single_array_byte_cap"] == ARRAY_CAP,
            "terminal candidate factor has wrong source or dimensions")
    command = [m["binary"]["residual"]["path"], *common, "--rank", factor["rank"],
               "--factor-input", factor["factor"]["path"], "--factor-format", "float32-le-row-major",
               "--factor-sha256", factor["factor"]["sha256"], *hashed("row-order", factor["row_order"]),
               *hashed("column-order", factor["column_order"]), "--row-panel", PANEL, "--column-tile", TILE,
               "--residual-output", residual_stream, "--output", residual_path]
    execution["residual"] = launch(m, "rank-residual", command, deadline)
    result = read(residual_path)
    inspect(result["residual"])
    q = factor["rank"]
    require(result["status"] == "exact_factor_identity_verified"
            and result["rows"] == result["cols"] == WIDTH
            and result["input_rows"] == result["input_cols"] == WIDTH
            and result["input_sha256"] == form["sha256"]
            and result["factor_sha256"] == factor["factor"]["sha256"]
            and result["row_order_sha256"] == factor["row_order"]["sha256"]
            and result["column_order_sha256"] == factor["column_order"]["sha256"]
            and result["rank_certified_by_full_identity"] is True
            and result["factorization_verified"] is True and result["certified_rank"] == q
            and result["checked_entries"] == WIDTH ** 2 and result["all_entries_checked"] is True
            and result["nonzero_residual_count"] == 0 and result["nonzero_u_diagonal_count"] == q
            and result["permutation_bijective"] is True
            and result["normalized_residue_valid"] is True
            and result["all_expected_input_sha256_verified"] is True
            and result["single_array_byte_cap"] == ARRAY_CAP
            and result["full_L_allocated"] is False and result["full_U_allocated"] is False
            and result["peak_resident_bytes"] < RSS_CAP and factor["peak_resident_bytes"] < RSS_CAP,
            "terminal complete factor identity failed")
    require(result["residual"]["rows"] == result["residual"]["cols"] == WIDTH
            and result["residual"]["records"] == result["residual"]["byte_count"] == 0
            and result["residual"]["coordinate_order"] == "original source A rows and columns",
            "terminal factor residual is not the complete original H2 comparison")
    require(q % 2 == 0 and 0 <= q <= m["second_order_target_rank"],
            "certified form rank violates alternation or incoming dimension bound")
    require(time.monotonic() < deadline, "terminal factor and residual exceeded their shared budget")
    report("rank", "exact_compatible27_second_order_rank_certified", execution,
           predecessor=record(path("verify-report")), factor_certificate=record(factor_path),
           exact_factor_residual_certificate=record(residual_path), second_order_rank=q,
           raw_nullity_upper_bound=A_ROWS + WALL - m["old_wall_rank"] - q,
           cohomology_upper_bound=m["second_order_target_rank"] - q,
           target_rank=m["second_order_target_rank"], target_attained=q == m["second_order_target_rank"],
           weight=m["weight"], full_factor_identity_checked_entries=WIDTH ** 2,
           first_order_zero_certified=True, combined_wall_seconds=time.monotonic() - start,
           global_orbit_ledger_release_authorized=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "cross", "project", "solve", "verify", "rank"),
                        required=True)
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare()
    else:
        manifest = preflight()
        lock = TMP / f"{PREFIX}.lock"
        fresh(lock)
        with lock.open("x") as stream:
            stream.write(json.dumps({"pid": os.getpid(), "stage": args.stage}) + "\n")
        try:
            globals()[args.stage](manifest)
        finally:
            lock.unlink()
