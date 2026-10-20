"""Build/provenance support for the separately named undecic safe backend."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
CONTRACT = "undecic-unique-pluq-safe-st-v1"
ARRAY_CAP = 3 << 30
PEAK_CAP = 8 << 30
TIMEOUT_CAP = 300
LOCAL_PLUQ_SHA256 = "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31"
PINNED = {
    "undecic-wall-rank-engine.cpp":
        "f4aca808be1a2cee63e7c10a7bfd8b0336b6b29035ecb57e1eaf55d4e6c19129",
    "undecic-wall-rank-engine.py":
        "464049137cc9da1df90eecc93fc880829de06e192774796002e6d3706fce78a4",
    "undecic-wall-schur-engine.cpp":
        "351ea7606c4467287f1081b8e78bb06841fe1e6634cfdcae0cbba2d761b34a93",
    "undecic-wall-schur-engine.py":
        "40fc222bb482e61d18821618f5a5fc728edb3693c0dc4c142bc9e2ec3e6b3494",
    "nonic-pluq-safe-st.inl": LOCAL_PLUQ_SHA256,
    "nonic-wall-rank-engine.cpp":
        "a636de0de438e201b12bc4be7905e4affa1d5ebdad2d58d409ddc7a1e86f1d07",
    "nonic-wall-rank-engine.py":
        "9ed40a6d6b3649a806afc2a49f171f5c5de9f5cb4d506a8761c6bcddf832e1cb",
    "nonic-wall-schur-engine.cpp":
        "ad33cfa40912dc5f16914c1856561cda1bc365665f35251d1eb5cd73e390cea5",
    "nonic-wall-schur-engine.py":
        "df64d1702ddb388bd876ef2adf4d36df10cf994ea29e5b53942258d1cf368662",
}
COMMON_SOURCE = (
    "undecic-pluq-safe-adapter.h", "nonic-pluq-safe-st.inl", "undecic-safe-backend.py",
    "undecic-wall-rank-engine.cpp", "undecic-wall-rank-engine.py",
    "nonic-wall-rank-engine.cpp", "nonic-wall-rank-engine.py",
    "undecic-wall-safe-rank-engine.cpp", "undecic-wall-safe-rank-engine.py",
)
SCHUR_SOURCE = (
    "undecic-wall-schur-engine.cpp", "undecic-wall-schur-engine.py",
    "nonic-wall-schur-engine.cpp", "nonic-wall-schur-engine.py",
    "undecic-wall-safe-schur-engine.cpp", "undecic-wall-safe-schur-engine.py",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": digest(path), "byte_count": path.stat().st_size}


def read_json(path):
    data = Path(path).read_bytes()
    return json.loads(data), hashlib.sha256(data).hexdigest()


def canonical_hash(value):
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bounded_runtime():
    path = WORK / "undecic-wall-rank-engine.py"
    require(digest(path) == PINNED[path.name], "frozen RSS-monitor wrapper changed")
    return load_module("undecic_frozen_bounded_runtime", path)


def library_provenance():
    result = {}
    for name in ("fflas-ffpack", "givaro"):
        root = Path("/opt/homebrew/opt") / name
        headers = sorted(path for path in (root / "include").rglob("*") if path.is_file())
        libraries = sorted(path for path in (root / "lib").glob("*.dylib") if path.is_file())
        require(headers and libraries, f"missing installed {name} headers or dylib")
        result[name] = {
            "installation": str(root.resolve()),
            "header": [record(path) for path in headers],
            "library": [record(path) for path in libraries],
        }
    return result


def platform_provenance():
    sdk = Path(subprocess.check_output(
        ["/usr/bin/xcrun", "--show-sdk-path"], text=True,
    ).strip()).resolve()
    value = {
        "architecture": platform.machine(),
        "macos_version": subprocess.check_output(
            ["/usr/bin/sw_vers", "-productVersion"], text=True,
        ).strip(),
        "macos_build": subprocess.check_output(
            ["/usr/bin/sw_vers", "-buildVersion"], text=True,
        ).strip(),
        "sdk_path": str(sdk),
        "sdk_version": subprocess.check_output(
            ["/usr/bin/xcrun", "--show-sdk-version"], text=True,
        ).strip(),
    }
    stub = sdk / "System/Library/Frameworks/Accelerate.framework/Accelerate.tbd"
    require(stub.is_file(), "selected SDK has no Accelerate framework link stub")
    value["accelerate_link_stub"] = record(stub)
    return value


def build_manifest(kind):
    require(kind in ("rank", "schur"), "unknown safe backend kind")
    code = {}
    for name in (*COMMON_SOURCE, *(SCHUR_SOURCE if kind == "schur" else ())):
        item = record(WORK / name)
        if name in PINNED:
            require(item["sha256"] == PINNED[name], f"frozen source changed: {name}")
        code[name] = item
    config = Path("/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config")
    flags = ["-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations"]
    config_output = {}
    for option in ("--cflags", "--libs", "--blas-libs"):
        value = subprocess.check_output([str(config), option], text=True)
        config_output[option] = value
        flags.extend(shlex.split(value))
    flags.extend(["-framework", "Accelerate"])
    require("-DFFLAS_COMPILED" in flags and "-DFFPACK_COMPILED" in flags,
            "safe adapter requires the recorded compiled FFLAS/FFPACK configuration")
    compiler = shutil.which("clang++")
    require(compiler is not None, "clang++ is unavailable")
    material = {
        "contract": CONTRACT,
        "kind": kind,
        "code": code,
        "compiler": {
            **record(compiler),
            "version": subprocess.check_output([compiler, "--version"], text=True).strip(),
        },
        "compiler_flags": flags,
        "configuration": {"file": record(config), "output": config_output},
        "library_provenance": library_provenance(),
        "platform_provenance": platform_provenance(),
        "local_pluq_entry": "FFPACK::_PLUQ_nonic_safe_st",
        "basecase_threshold": 256,
        "matrix_byte_cap": ARRAY_CAP,
        "process_peak_byte_cap": PEAK_CAP,
        "process_limit_seconds": TIMEOUT_CAP,
    }
    return {**material, "cache_key_sha256": canonical_hash(material)}


def target_path(manifest):
    return Path("/tmp") / (
        f"undecic-wall-safe-{manifest['kind']}-engine-{manifest['cache_key_sha256'][:20]}"
    )


def publish_json(path, value, replace=False):
    path = Path(path)
    temporary = path.with_name(path.name + f".wrapper.{os.getpid()}")
    try:
        with temporary.open("x") as stream:
            stream.write(json.dumps(value, indent=2) + "\n")
        if replace:
            temporary.replace(path)
        else:
            os.link(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def verify_build_inputs(manifest):
    """Refuse a cache publication if source or installed dependencies changed."""
    items = [
        *manifest["code"].values(), manifest["configuration"]["file"],
        {key: manifest["compiler"][key] for key in ("path", "sha256", "byte_count")},
        manifest["platform_provenance"]["accelerate_link_stub"],
    ]
    for name, library in manifest["library_provenance"].items():
        require(str((Path("/opt/homebrew/opt") / name).resolve()) == library["installation"],
                f"{name} installation changed during compilation")
        items.extend(library["header"])
        items.extend(library["library"])
    for item in items:
        require(record(item["path"]) == item, f"build input changed during compilation: {item['path']}")


def build_engine(manifest):
    target = target_path(manifest)
    cache_record = target.with_name(target.name + ".build.json")
    if not target.exists():
        require(not cache_record.exists(), "orphaned build record; refusing implicit cache replacement")
        temporary = target.with_name(target.name + f".build.{os.getpid()}")
        source = WORK / f"undecic-wall-safe-{manifest['kind']}-engine.cpp"
        command = [
            manifest["compiler"]["path"], str(source), "-o", str(temporary),
            *manifest["compiler_flags"],
        ]
        environment = dict(os.environ)
        environment["TMPDIR"] = "/tmp"
        try:
            subprocess.run(command, check=True, timeout=180, env=environment)
            verify_build_inputs(manifest)
            built = record(temporary)
            os.link(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)
        executable = record(target)
        require(executable["sha256"] == built["sha256"]
                and executable["byte_count"] == built["byte_count"],
                "executable changed during cache publication")
        publish_json(cache_record, {
            "build_manifest": manifest,
            "executable": executable,
            "build_command": command,
        })
    return verify_cached_engine(manifest)


def verify_cached_engine(manifest):
    target = target_path(manifest)
    cache_record = target.with_name(target.name + ".build.json")
    cached, _ = read_json(cache_record)
    require(cached["build_manifest"] == manifest, "cached executable has a different build manifest")
    actual = record(target)
    require(cached["executable"] == actual, "cached executable SHA256 or size changed")
    return target, actual


def fresh(*paths):
    resolved = [Path(path).resolve() for path in paths if path is not None]
    require(len(resolved) == len(set(resolved)), "output artifact paths must be distinct")
    for path in resolved:
        require(not path.exists(), f"refusing to overwrite retained artifact: {path}")


def environment(trace=None):
    result = dict(os.environ)
    result["TMPDIR"] = "/tmp"
    result["OMP_NUM_THREADS"] = "1"
    result["VECLIB_MAXIMUM_THREADS"] = "4"
    result.pop("UNDECIC_SAFE_PLUQ_REPORT", None)
    if trace is not None:
        result["UNDECIC_SAFE_PLUQ_REPORT"] = str(Path(trace).resolve())
    return result


def trace_path(output):
    output = Path(output)
    return output.with_name(output.name + ".pluq.json")


def checked_integer(value, label, positive=False):
    require(type(value) is int and value >= int(positive), f"invalid {label}")
    return value


def artifact_path(item, working_directory=None):
    path = Path(item["path"])
    if not path.is_absolute():
        require(working_directory is not None, "relative artifact lacks a working directory")
        path = Path(working_directory) / path
    return path.resolve()


def verify_artifact(item, working_directory=None, hash_contents=True):
    path = artifact_path(item, working_directory)
    if "byte_count" in item:
        require(path.stat().st_size == item["byte_count"], f"artifact byte count changed: {path}")
    if hash_contents:
        require(digest(path) == item["sha256"], f"artifact SHA256 changed: {path}")
    return path


def validate_trace(item, rows, cols, rank):
    path = verify_artifact(item)
    trace, _ = read_json(path)
    expected = {
        "status": "unique_safe_pluq_completed",
        "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
        "adapter_function": "FFPACK::PLUQ_undecic_safe_st",
        "local_pluq_sha256": LOCAL_PLUQ_SHA256,
        "basecase_threshold": 256,
        "prime": 251, "entry_bytes": 4,
        "rows": rows, "cols": cols, "leading_dimension": cols, "rank": rank,
    }
    require(all(trace.get(key) == value for key, value in expected.items()),
            "safe PLUQ trace does not match the completed native factorization")
    require(trace.get("compiled_fflas") is True and trace.get("compiled_ffpack") is True,
            "safe PLUQ trace lacks the compiled arithmetic contract")
    counters = trace["counters"]
    for name in ("entered_calls", "completed_calls", "basecase_calls", "safe_s_calls",
                 "safe_t_calls", "depth", "maximum_depth"):
        checked_integer(counters[name], f"PLUQ counter {name}")
    require(counters["entered_calls"] > 0
            and counters["completed_calls"] == counters["entered_calls"]
            and counters["depth"] == 0 and counters["maximum_depth"] > 0,
            "safe PLUQ recursion did not complete")
    return trace


def attach_provenance(report, stage, manifest, executable, runtime):
    report.update({
        "safe_backend_contract": CONTRACT,
        "safe_backend_stage": stage,
        "build_provenance": manifest,
        "source_provenance": manifest["code"],
        "compile_cache_key": manifest["cache_key_sha256"],
        "executable": executable,
        "working_directory": str(Path.cwd()),
        "process_limit_seconds": runtime["process_limit_seconds"],
        "process_peak_byte_cap": runtime["process_peak_byte_cap"],
        "monitored_peak_resident_bytes": runtime["monitored_peak_resident_bytes"],
        "runtime": runtime,
        "native_backend": {
            "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
            "adapter_function": "FFPACK::PLUQ_undecic_safe_st",
            "local_pluq_sha256": LOCAL_PLUQ_SHA256,
            "compiled_arithmetic_retained": True,
            "scope": "unique PLUQ recursion with the frozen overlap-safe S/T implementation",
        },
    })
    if stage == "rank":
        report["method"] = "FFPACK_unique_safe_st_PLUQ_in_place"
    elif stage == "schur":
        report["method"] = "symmetric_Schur_with_unique_safe_st_PLUQ"
    if "peak_resident_bytes" in report:
        report["native_peak_resident_bytes"] = report["peak_resident_bytes"]
        report["native_peak_source"] = "getrusage(RUSAGE_SELF).ru_maxrss; macOS bytes"
    return report


def expected_metadata(manifest):
    code = manifest["code"]
    return {
        "engine_source_sha256": code["undecic-wall-safe-rank-engine.cpp"]["sha256"],
        "wrapper_sha256": code["undecic-wall-safe-rank-engine.py"]["sha256"],
        "origin_engine_source_sha256": code["undecic-wall-rank-engine.cpp"]["sha256"],
        "origin_wrapper_sha256": code["undecic-wall-rank-engine.py"]["sha256"],
    }


def validate_provenance(report, stage, manifest, executable):
    require(report.get("safe_backend_contract") == CONTRACT
            and report.get("safe_backend_stage") == stage,
            f"{stage} certificate is not from the safe backend")
    require(report.get("build_provenance") == manifest
            and report.get("source_provenance") == manifest["code"]
            and report.get("compile_cache_key") == manifest["cache_key_sha256"],
            f"{stage} certificate build/source provenance differs from the current backend")
    require(report.get("executable") == executable, f"{stage} executable provenance mismatch")


def validate_parent(parent, manifest, executable, verify_factor_hash=False):
    validate_provenance(parent, "rank", manifest, executable)
    require(parent["status"] == "exact_rank_and_ordered_minor", "parent rank stage is incomplete")
    rows = checked_integer(parent["rows"], "parent rows", True)
    cols = checked_integer(parent["cols"], "parent columns", True)
    rank = checked_integer(parent["rank"], "parent rank")
    require(max(rows, cols) <= (1 << 32) - 1 and rank <= min(rows, cols),
            "invalid parent dimensions or rank")
    require(parent["prime"] == 251 and parent["field_storage"] == "float",
            "safe parent requires prime 251 and float32")
    count = 4 * rows * cols
    require(count <= ARRAY_CAP and parent["matrix_bytes"] == count,
            "parent matrix byte count is invalid")
    factor = parent["factorization"]
    require((factor["rows"], factor["cols"], factor["byte_count"])
            == (rows, cols, count), "parent factor dimensions disagree")
    require(factor["format"] == "float32-le-row-major", "parent factor format is invalid")
    for name, size in (("row_order", rows), ("column_order", cols)):
        order = factor[name]
        require(all(type(index) is int for index in order)
                and sorted(order) == list(range(size)), f"invalid factor {name}")
    minor = parent["minor"]
    require(minor["size"] == rank and minor["index_base"] == 0
            and minor["order"] == "factorization_order_not_sorted"
            and minor["row_index"] == factor["row_order"][:rank]
            and minor["column_index"] == factor["column_order"][:rank],
            "parent ordered minor does not match the factor permutation")
    diagonal = minor["upper_diagonal_mod_prime"]
    require(len(diagonal) == rank
            and all(type(value) is int and 0 < value < 251 for value in diagonal),
            "parent pivot diagonal is invalid")
    determinant = 1
    for value in diagonal:
        determinant = determinant * value % 251
    require(minor["determinant_mod_prime"] == determinant,
            "parent ordered-minor determinant differs from its pivot product")
    require(all(parent["metadata"].get(key) == value
                for key, value in expected_metadata(manifest).items()),
            "parent native metadata does not identify the safe rank backend")
    require(parent.get("pluq_executed") is True, "parent has no safe PLUQ execution record")
    require(parent["safe_pluq"]["trace"] == parent["pluq_trace"]
            and parent["safe_pluq"]["no_new_factorization"] is False,
            "parent safe-PLUQ trace binding is inconsistent")
    validate_trace(parent["pluq_trace"], rows, cols, rank)
    factor_path = verify_artifact(factor, parent["working_directory"], verify_factor_hash)
    input_path = Path(parent["input_path"])
    if not input_path.is_absolute():
        input_path = Path(parent["working_directory"]) / input_path
    require(digest(input_path) == parent["input_sha256"],
            "literal B input changed after its safe rank certificate")
    return factor_path


def validate_solve(solve, manifest, executable):
    validate_provenance(solve, "solve", manifest, executable)
    require(solve["status"] == "exact_pivot_solve" and solve.get("pluq_executed") is False,
            "solve is incomplete or has an unexpected factorization record")
    parent_path = Path(solve["factor_certificate"]).resolve()
    parent, parent_hash = read_json(parent_path)
    require(parent_hash == solve["factor_certificate_sha256"]
            == solve["metadata"]["factor_certificate_sha256"],
            "parent rank certificate changed after the solve")
    validate_parent(parent, manifest, executable)
    require(all(solve[key] == parent[key] for key in ("rows", "cols", "rank", "prime")),
            "solve and rank dimensions or field differ")
    require(solve["factor_sha256"] == parent["factorization"]["sha256"]
            and solve["physical_input_sha256"] == parent["input_sha256"],
            "solve factor/input hashes do not match the parent rank certificate")
    require(solve["kernel_column_order"] == parent["factorization"]["column_order"]
            and solve["pivot_row_order"] == parent["factorization"]["row_order"],
            "solve permutations do not match the parent factor")
    require(solve["pluq_trace"] == parent["pluq_trace"]
            and solve["safe_pluq"]["trace"] == parent["pluq_trace"]
            and solve["safe_pluq"]["no_new_factorization"] is True
            and solve["coefficient_provenance"] == parent["metadata"],
            "solve does not retain its parent's trace or coefficient provenance")
    require(all(solve["metadata"].get(key) == value
                for key, value in expected_metadata(manifest).items()),
            "solve native source metadata differs from the safe backend")
    free = solve["cols"] - solve["rank"]
    kernel = solve["kernel_coefficient"]
    require(solve["kernel_dimension"] == free
            and (kernel["rows"], kernel["cols"], kernel["byte_count"])
            == (solve["rank"], free, 4 * solve["rank"] * free)
            and kernel["format"] == "float32-le-row-major",
            "solve kernel shape or storage is invalid")
    x_path = verify_artifact(kernel, solve["working_directory"], hash_contents=False)
    # The Schur native reader verifies the full X hash while loading its array.
    return parent_path, parent_hash, parent, x_path
