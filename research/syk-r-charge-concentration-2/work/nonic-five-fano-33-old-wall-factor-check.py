"""Certify one prepared 9365-square old-H2 wall using the frozen sparse oracle.

This adapter constructs no physical matrix, factor, kernel, or random value.
Its sole native operation is one complete factor-identity check. The parent
stage runner must explicitly invoke it after construction and safe factorization.
All output paths are fresh and a durable launch marker prevents an implicit retry.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import time


sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
DIMENSION = 9365
PRIME = 251
SEED = 202610200332912251
MAX_RECORDS = 35_720_665
ARRAY_CAP, RSS_CAP = 3 << 30, 8 << 30
TOTAL_TIME_CAP, NATIVE_TIME_CAP = 300, 285
PANEL, TILE = 256, 1024
DISK_RESERVE, TEXT_ALLOWANCE = 16 << 30, 64 << 20
SMALL_LIMIT = 16 << 20
ENV = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
PIN = {
    "undecic-case-identity.py": "9901cd6eb7a0f7eaa34141fc3d3c8157c2af4a36ae7238a6ae1a50607b509936",
    "undecic-safe-backend.py": "b512adfacac5dcf7634a460c52bcf5ad5fc51e3dfec32810a83d65045accb1e2",
    "undecic-wall-safe-rank-engine.py": "6acf850a6c95fe477a3703702f41d8a380cbe84317355c46a4fb5239fa3bd564",
    "undecic-wall-safe-rank-engine.cpp": "cf2e6bc64f2d9e558f5803a92867257c3a682835a33f4367c64179f05ce03bbe",
    "nonic-pluq-safe-st.inl": "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31",
    "undecic-wall-stream.cpp": "9cce88f493547af162e02633c8899bb21cc6bed5073b58a5047f8565652ce76f",
    "undecic-wall-stream.py": "23d25b36994aa491286489ef4816e36b5969127443e2437d2f861217147d09a9",
    "nonic-pluq-safe-full-residual-engine.cpp": "827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321",
}
FROZEN_MANIFEST = WORK / "nonic-pluq-safe-full-manifest.json"
FROZEN_MANIFEST_SHA = "20dbdb9a6ed872deda3f7fc16c22d5b8fd37cd858a6b7d442d64092b363391e8"
FROZEN_ACCEPTANCE = WORK / "nonic-pluq-safe-full-certificate.json"
FROZEN_ACCEPTANCE_SHA = "8f30b0f2d40a89c47e7d75324f1a76bf8114763d96defdb42b728a97a9f0e476"
CHECKER_SHA = "52e13029a7185d3edaa7fb95dda088cb4898a69428e86f4ec7e21199b8b3bfe2"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def fields(document, expected, label):
    for key, value in expected.items():
        require(key in document and type(document[key]) is type(value)
                and document[key] == value, f"{label} differs: {key}")


def unit_path(value, relative_to=UNIT):
    path = Path(value)
    path = (relative_to / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"artifact leaves the research unit: {path}")
    return path


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def descriptor(item, relative_to=UNIT):
    path = unit_path(item["path"], relative_to)
    size = item.get("bytes", item.get("byte_count"))
    require(type(size) is int and size >= 0, "invalid artifact size")
    if "bytes" in item and "byte_count" in item:
        require(item["bytes"] == item["byte_count"], "artifact sizes disagree")
    sha = item["sha256"]
    require(type(sha) is str and len(sha) == 64
            and all(letter in "0123456789abcdef" for letter in sha), "invalid artifact digest")
    require(path.is_file() and path.stat().st_size == size, f"artifact size changed: {path}")
    return {"path": str(path), "bytes": size, "sha256": sha}


def record(path, *, bounded=False):
    path = Path(path).resolve()
    size = path.stat().st_size
    require(not bounded or size < SMALL_LIMIT, f"expected bounded source or metadata: {path}")
    return {"path": str(path), "bytes": size, "sha256": digest(path)}


def verify(item, expected_path=None, *, hash_contents=True):
    path = Path(item["path"]).resolve()
    require(expected_path is None or path == Path(expected_path).resolve(), "artifact path changed")
    size = item.get("bytes", item.get("byte_count"))
    require(type(size) is int and size >= 0 and path.is_file()
            and path.stat().st_size == size, f"artifact size changed: {path}")
    if hash_contents:
        require(digest(path) == item["sha256"], f"artifact digest changed: {path}")
    return path


def read_json(path, expected_sha=None):
    path = Path(path).resolve()
    require(path.stat().st_size < SMALL_LIMIT, f"expected bounded JSON: {path}")
    raw = path.read_bytes()
    if expected_sha is not None:
        require(hashlib.sha256(raw).hexdigest() == expected_sha, f"frozen JSON changed: {path}")
    result = json.loads(raw)
    require(type(result) is dict, "expected a JSON object")
    return result


def fresh(*paths):
    normalized = [Path(path).resolve() for path in paths]
    require(len(set(normalized)) == len(normalized), "output paths alias")
    for path in normalized:
        require(not path.exists() and not path.is_symlink(), f"refusing overwrite or retry: {path}")
        require(not list(path.parent.glob(path.name + ".partial.*")), f"partial output exists: {path}")


def publish_bytes(path, raw):
    path = Path(path)
    fresh(path)
    temporary = path.with_name(path.name + f".partial.{os.getpid()}")
    with temporary.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    os.link(temporary, path)
    temporary.unlink()


def publish(path, document):
    publish_bytes(path, (json.dumps(document, indent=2) + "\n").encode())


def load_identity():
    path = WORK / "undecic-case-identity.py"
    require(digest(path) == PIN[path.name], "frozen complete-identity validator changed")
    spec = importlib.util.spec_from_file_location("nonic_old_wall_frozen_identity", path)
    require(spec is not None and spec.loader is not None, "cannot load frozen identity validator")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frozen_checker():
    """Authenticate small accepted receipts and runtime libraries, not old arrays."""
    manifest = read_json(FROZEN_MANIFEST, FROZEN_MANIFEST_SHA)
    acceptance = read_json(FROZEN_ACCEPTANCE, FROZEN_ACCEPTANCE_SHA)
    fields(acceptance, {
        "status": "exact_repaired_full_B_factorization",
        "rank_argument_established": True, "nonzero_residual_count": 0,
    }, "accepted frozen build")
    require(acceptance["preparation_manifest"] == record(FROZEN_MANIFEST, bounded=True),
            "frozen acceptance does not bind the build manifest")
    for item in manifest["code"].values():
        require(Path(item["path"]).stat().st_size < SMALL_LIMIT, "unexpected large source file")
        verify(item)
    require(manifest["code"]["residual"]["sha256"]
            == PIN["nonic-pluq-safe-full-residual-engine.cpp"], "frozen oracle source differs")
    material = {
        "code": {key: value["sha256"] for key, value in manifest["code"].items()},
        "compiler": manifest["compiler"], "flags": manifest["compiler_flags"],
        "library": manifest["library_provenance"], "kind": "residual",
    }
    binary = manifest["binary"]["residual"]
    require(binary["sha256"] == CHECKER_SHA
            and binary["build_key_sha256"] == hashlib.sha256(
                json.dumps(material, sort_keys=True).encode()
            ).hexdigest(), "frozen oracle build key differs")
    require(Path(binary["path"]).stat().st_size < SMALL_LIMIT, "unexpected large oracle executable")
    verify(binary)
    runtime = []
    seen = set()
    for library in manifest["library_provenance"].values():
        for item in library["library"]:
            path = Path(item["path"]).resolve()
            if path not in seen:
                require(path.stat().st_size < SMALL_LIMIT, "unexpected large runtime library")
                verify(item)
                runtime.append(item)
                seen.add(path)
    return {
        "build_manifest": record(FROZEN_MANIFEST, bounded=True),
        "accepted_build_certificate": record(FROZEN_ACCEPTANCE, bounded=True),
        "source": manifest["code"]["residual"], "binary": binary,
        "runtime_library": runtime,
        "compile_header_closure": "Bound by the immutable accepted build manifest; not rescanned.",
        "old_matrix_or_factor_read": False,
    }


def validate_preparation(path):
    prep = read_json(path)
    fields(prep, {
        "schema": "nonic-five-fano-33-old-wall-preparation-v1",
        "prime": PRIME, "seed": SEED, "coordinate_count": 29,
        "source_degree": 10, "coefficient_degree": 9,
        "row_count": DIMENSION, "column_count": DIMENSION,
        "star_row_count": 3190, "star_column_count": 6175,
    }, "old-wall preparation")
    entries = {}
    for key, item in prep["file"].items():
        entry = descriptor(item, Path(path).resolve().parent)
        require(entry["bytes"] < SMALL_LIMIT, "unexpected large preparation artifact")
        verify(entry)
        entries[key] = entry
    for key, size in {
        "source_mask": 8 * DIMENSION,
        "complete_source_mask": 8 * 9437,
        "common_source_mask": 8 * 72,
        "coefficient_binary": 10 * 4175,
        "full_coefficient_binary": 10 * 6664,
    }.items():
        require(entries[key]["bytes"] == size, f"preparation artifact count differs: {key}")
    for category in ("source_file", "input_file"):
        for item in prep.get(category, {}).values():
            entry = descriptor(item, Path(path).resolve().parent)
            require(entry["bytes"] < SMALL_LIMIT, "unexpected large preparation source")
            verify(entry)
    return prep, entries


def validate_construction(path, entries):
    construction = read_json(path)
    fields(construction, {
        "status": "exact physical pairing generated", "mode": "pair",
        "ambient_dimension": 29, "source_degree": 10, "coefficient_degree": 9,
        "prime": PRIME, "rows": DIMENSION, "columns": DIMENSION,
        "coefficient_records": 4175, "coefficient_coordinate_filtered": 0,
        "outside_row_basis": 0, "both_symmetric_entries_emitted": True,
        "pairing": "top(row wedge coefficient wedge column)",
        "symmetry": "symmetric (source degree even)",
        "basis_order": "literal input order",
        "constructor_cpp_sha256": PIN["undecic-wall-stream.cpp"],
        "constructor_wrapper_sha256": PIN["undecic-wall-stream.py"],
    }, "physical wall constructor")
    for name in ("undecic-wall-stream.cpp", "undecic-wall-stream.py"):
        require(digest(WORK / name) == PIN[name], f"frozen physical source changed: {name}")
    for key, expected in (
        ("row_basis", entries["source_mask"]),
        ("column_basis", entries["source_mask"]),
        ("coefficient", entries["coefficient_binary"]),
    ):
        require(descriptor(construction["input"][key]) == expected,
                f"constructor preparation input differs: {key}")
    require(construction["row_basis_sha256"] == entries["source_mask"]["sha256"]
            and construction["column_basis_sha256"] == entries["source_mask"]["sha256"]
            and construction["coefficient_sha256"] == entries["coefficient_binary"]["sha256"],
            "constructor input digest summary differs")
    native = construction["process"]
    require(native["returncode"] == 0 and native["stop_reason"] is None
            and 0 <= native["elapsed_seconds"] <= TOTAL_TIME_CAP
            and 0 <= native["observed_peak_rss_bytes"] < RSS_CAP,
            "physical construction did not finish within its bounds")
    binary = construction["build"]["executable"]
    require(Path(binary["path"]).stat().st_size < SMALL_LIMIT, "unexpected large constructor")
    verify(binary)
    matrix = descriptor(construction["output"])
    count = construction["nonzero_records"]
    require(type(count) is int and 0 <= count <= MAX_RECORDS
            and matrix["bytes"] == construction["matrix_bytes"] == 10 * count,
            "physical sparse record count differs or exceeds the authorized bound")
    return construction, matrix


def validate_rank(path, construction, matrix, entries):
    """Validate bounded candidate metadata; the oracle alone certifies its rank."""
    rank = read_json(path)
    fields(rank, {
        "status": "exact_rank_and_ordered_minor", "rows": DIMENSION, "cols": DIMENSION,
        "prime": PRIME, "field_storage": "float", "matrix_bytes": 4 * DIMENSION**2,
        "input_format": "triplet-u32-u32-u16", "duplicate_triplet_rule": "addition_mod_prime",
        "safe_backend_contract": "undecic-unique-pluq-safe-st-v1", "safe_backend_stage": "rank",
        "method": "FFPACK_unique_safe_st_PLUQ_in_place", "pluq_executed": True,
    }, "safe factor candidate")
    r = rank["rank"]
    require(type(r) is int and 0 <= r <= DIMENSION and rank["nullity"] == DIMENSION - r,
            "invalid candidate rank or nullity")
    require(unit_path(rank["input_path"]) == Path(matrix["path"])
            and rank["input_sha256"] == matrix["sha256"]
            and rank["input_record_count"] == construction["nonzero_records"],
            "factor candidate has another physical input")
    expected_metadata = {
        "coefficient_seed": str(SEED),
        "coefficient_sha256": entries["coefficient_binary"]["sha256"],
        "row_basis_sha256": entries["source_mask"]["sha256"],
        "column_basis_sha256": entries["source_mask"]["sha256"],
        "constructor_sha256": PIN["undecic-wall-stream.cpp"],
    }
    fields(rank["metadata"], expected_metadata, "factor physical provenance")
    build = rank["build_provenance"]
    fields(build, {
        "contract": "undecic-unique-pluq-safe-st-v1", "kind": "rank",
        "local_pluq_entry": "FFPACK::_PLUQ_nonic_safe_st", "basecase_threshold": 256,
    }, "safe rank build")
    material = {key: value for key, value in build.items() if key != "cache_key_sha256"}
    key = hashlib.sha256(json.dumps(material, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    require(build["cache_key_sha256"] == rank["compile_cache_key"] == key
            and rank["source_provenance"] == build["code"], "safe rank build digest differs")
    for name, item in build["code"].items():
        require(Path(item["path"]).resolve() == (WORK / name).resolve(),
                "safe rank source path differs")
        if name in PIN:
            require(item["sha256"] == PIN[name], f"safe rank pinned source differs: {name}")
        require(Path(item["path"]).stat().st_size < SMALL_LIMIT, "unexpected large rank source")
        verify(item)
    for metadata_key, name in (
        ("engine_source_sha256", "undecic-wall-safe-rank-engine.cpp"),
        ("wrapper_sha256", "undecic-wall-safe-rank-engine.py"),
        ("origin_engine_source_sha256", "undecic-wall-rank-engine.cpp"),
        ("origin_wrapper_sha256", "undecic-wall-rank-engine.py"),
    ):
        require(rank["metadata"][metadata_key] == build["code"][name]["sha256"],
                "safe rank native source metadata differs")
    executable = rank["executable"]
    require(Path(executable["path"]).stat().st_size < SMALL_LIMIT, "unexpected large rank executable")
    verify(executable)
    receipt_path = Path(executable["path"]).with_name(Path(executable["path"]).name + ".build.json")
    receipt = read_json(receipt_path)
    require(receipt["build_manifest"] == build and receipt["executable"] == executable,
            "safe rank cache receipt differs")
    for library in build["library_provenance"].values():
        for item in library["library"]:
            require(Path(item["path"]).stat().st_size < SMALL_LIMIT, "unexpected large runtime library")
            verify(item)
    require(rank["safe_pluq"]["trace"] == rank["pluq_trace"]
            and rank["safe_pluq"]["no_new_factorization"] is False,
            "safe recursion trace binding differs")
    verify(rank["pluq_trace"])
    trace = read_json(rank["pluq_trace"]["path"])
    fields(trace, {
        "status": "unique_safe_pluq_completed", "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
        "adapter_function": "FFPACK::PLUQ_undecic_safe_st",
        "local_pluq_sha256": PIN["nonic-pluq-safe-st.inl"],
        "basecase_threshold": 256, "prime": PRIME, "entry_bytes": 4,
        "rows": DIMENSION, "cols": DIMENSION, "leading_dimension": DIMENSION, "rank": r,
        "compiled_fflas": True, "compiled_ffpack": True,
    }, "safe recursion trace")
    counters = trace["counters"]
    require(counters["entered_calls"] > 0
            and counters["entered_calls"] == counters["completed_calls"]
            and counters["depth"] == 0, "safe recursion was incomplete")
    require(rank["runtime"]["returncode"] == 0
            and 0 <= rank["native_peak_resident_bytes"] < RSS_CAP
            and 0 <= rank["monitored_peak_resident_bytes"] < RSS_CAP
            and 0 < rank["process_limit_seconds"] <= TOTAL_TIME_CAP,
            "candidate factor did not finish within its bounds")
    factor = rank["factorization"]
    fields(factor, {
        "rows": DIMENSION, "cols": DIMENSION, "byte_count": 4 * DIMENSION**2,
        "format": "float32-le-row-major", "diagonal_convention": "unit L; stored U diagonal",
    }, "retained candidate factor")
    factor_item = descriptor(factor)
    raw_order = {}
    for name in ("row_order", "column_order"):
        order = factor[name]
        require(type(order) is list and all(type(index) is int for index in order)
                and sorted(order) == list(range(DIMENSION)), "incomplete mathematical gather order")
        raw_order[name] = struct.pack(f"<{DIMENSION}I", *order)
    minor = rank["minor"]
    fields(minor, {
        "size": r, "index_base": 0, "order": "factorization_order_not_sorted",
        "row_index": factor["row_order"][:r], "column_index": factor["column_order"][:r],
    }, "candidate ordered minor")
    diagonal = minor["upper_diagonal_mod_prime"]
    require(len(diagonal) == r and all(type(value) is int and 0 < value < PRIME for value in diagonal),
            "candidate upper diagonal is invalid")
    determinant = 1
    for value in diagonal:
        determinant = determinant * value % PRIME
    require(minor["determinant_mod_prime"] == determinant, "candidate pivot product differs")
    return rank, factor_item, raw_order


def resource_plan(records, rank=DIMENSION):
    require(type(records) is int and 0 <= records <= MAX_RECORDS
            and type(rank) is int and 0 <= rank <= DIMENSION, "invalid oracle resource dimensions")
    arrays = {
        "factor_mapped_bytes": 4 * DIMENSION**2,
        "l_panel_bytes": 8 * PANEL * rank, "u_tile_bytes": 8 * rank * TILE,
        "output_panel_bytes": 8 * PANEL * TILE,
        "csr_column_bytes": 4 * records, "csr_value_bytes": 2 * records,
    }
    index = 64 * (2 * DIMENSION) + (8 << 20)
    base = sum(arrays.values()) + index
    require(max(arrays.values()) < ARRAY_CAP and base + (1 << 30) < RSS_CAP,
            "oracle allocation plan exceeds a cap")
    return {
        "array_bytes": arrays, "index_allowance_bytes": index, "base_bytes": base,
        "workspace_reserve_bytes": 1 << 30, "planned_peak_bytes": base + (1 << 30),
        "checked_entries": DIMENSION**2, "exact_integer_dot_bound": rank * 250 * 250,
        "exact_integer_limit": 1 << 53,
        "complete_failure_residual_bytes": 10 * DIMENSION**2,
        "new_order_bytes": 8 * DIMENSION,
    }


def output_paths(prefix):
    prefix = unit_path(prefix)
    require(prefix.parent == UNIT / "tmp"
            and prefix.name.startswith("nonic-five-fano-33-old-wall"),
            "oracle output prefix must use the new old-wall namespace under unit/tmp")
    return {
        "identity": prefix.with_name(prefix.name + "-identity.json"),
        "certificate": prefix.with_name(prefix.name + "-certificate.json"),
        "launch": prefix.with_name(prefix.name + "-launch.json"),
        "runtime": prefix.with_name(prefix.name + "-runtime.json"),
        "row_order": prefix.with_name(prefix.name + "-row-order.u32"),
        "column_order": prefix.with_name(prefix.name + "-column-order.u32"),
        "residual": prefix.with_name(prefix.name + "-residual.bin"),
        "stdout": prefix.with_name(prefix.name + ".stdout"),
        "stderr": prefix.with_name(prefix.name + ".stderr"),
    }


def run_native(command, paths, deadline):
    """Stay in the caller's process group so its sole launcher can stop all work."""
    fresh(paths["stdout"], paths["stderr"])
    started, peak, failure, returncode = time.monotonic(), 0, None, None
    process = None
    with paths["stdout"].open("x") as stdout, paths["stderr"].open("x") as stderr:
        try:
            process = subprocess.Popen(command, cwd=UNIT, env={**os.environ, **ENV},
                                       stdout=stdout, stderr=stderr)
            while process.poll() is None:
                require(time.monotonic() < deadline, "complete checker time limit reached")
                sample = subprocess.run(
                    ["ps", "-o", "rss=", "-p", str(process.pid)],
                    text=True, capture_output=True, timeout=2,
                ).stdout.strip()
                if sample:
                    peak = max(peak, int(sample) * 1024)
                    require(peak < RSS_CAP, "complete checker RSS reached eight GiB")
                time.sleep(0.1)
            returncode = process.returncode
        except BaseException as error:
            failure = str(error)
            if process is not None and process.poll() is None:
                process.kill()
                process.wait()
            if process is not None:
                returncode = process.returncode
        finally:
            if process is not None and process.poll() is None:
                process.kill()
                process.wait()
    runtime = {
        "returncode": returncode, "failure": failure,
        "wall_seconds": time.monotonic() - started,
        "sampled_peak_resident_bytes": peak, "resident_byte_cap": RSS_CAP,
        "same_process_group_as_parent": True,
        "native_time_limit_seconds": max(0.0, deadline - started),
        "stdout": record(paths["stdout"]), "stderr": record(paths["stderr"]),
    }
    publish(paths["runtime"], runtime)
    require(failure is None and returncode == 0, failure or f"complete checker exited {returncode}")
    return runtime


def main():
    started = time.monotonic()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare-manifest", required=True, type=Path)
    parser.add_argument("--construction-certificate", required=True, type=Path)
    parser.add_argument("--rank-certificate", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    args = parser.parse_args()
    inputs = {
        "preparation": unit_path(args.prepare_manifest),
        "construction": unit_path(args.construction_certificate),
        "candidate_factor": unit_path(args.rank_certificate),
    }
    paths = output_paths(args.output_prefix)
    fresh(*paths.values())
    input_record = {key: record(path, bounded=True) for key, path in inputs.items()}
    prep, entries = validate_preparation(inputs["preparation"])
    construction, matrix = validate_construction(inputs["construction"], entries)
    candidate, factor, raw_order = validate_rank(
        inputs["candidate_factor"], construction, matrix, entries,
    )
    checker = frozen_checker()
    identity = load_identity()
    plan = resource_plan(construction["nonzero_records"], candidate["rank"])
    disk_required = plan["complete_failure_residual_bytes"] + plan["new_order_bytes"] + TEXT_ALLOWANCE + DISK_RESERVE
    require(shutil.disk_usage(UNIT).free >= disk_required,
            "insufficient disk for a complete failure residual and retained free reserve")
    orders = {
        key: {
            "path": str(paths[key]), "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(), "format": "uint32-le",
        }
        for key, raw in raw_order.items()
    }
    data = {
        "rows": DIMENSION, "cols": DIMENSION, "rank": candidate["rank"],
        "dense_source": False, "minor_determinant": candidate["minor"]["determinant_mod_prime"],
        "matrix": matrix, "factor": factor, **orders,
    }
    command = [
        checker["binary"]["path"], "--rows", str(DIMENSION), "--cols", str(DIMENSION),
        "--rank", str(candidate["rank"]), "--prime", str(PRIME),
        "--factor-input", factor["path"], "--factor-format", "float32-le-row-major",
        "--factor-sha256", factor["sha256"], "--input", matrix["path"],
        "--input-sha256", matrix["sha256"],
        "--row-order", str(paths["row_order"]), "--row-order-sha256", orders["row_order"]["sha256"],
        "--column-order", str(paths["column_order"]), "--column-order-sha256", orders["column_order"]["sha256"],
        "--row-panel", str(PANEL), "--column-tile", str(TILE),
        "--residual-output", str(paths["residual"]), "--output", str(paths["identity"]),
    ]
    deadline = min(time.monotonic() + NATIVE_TIME_CAP, started + TOTAL_TIME_CAP - 10)
    require(deadline > time.monotonic(), "metadata validation exhausted the bounded checker stage")
    launch = {
        "status": "complete_oracle_launch_reserved_no_retry",
        "created_utc": datetime.now(timezone.utc).isoformat(), "pid": os.getpid(),
        "adapter": record(__file__, bounded=True), "input": input_record,
        "preparation_file": entries, "checker": checker, "data": data, "command": command,
        "resource": plan, "environment": ENV,
        "total_stage_time_cap_seconds": TOTAL_TIME_CAP,
        "native_time_cap_seconds": NATIVE_TIME_CAP,
        "minimum_free_disk_bytes": disk_required,
        "single_array_byte_cap": ARRAY_CAP, "resident_byte_cap": RSS_CAP,
        "physical_matrix_constructed": False, "factorization_performed": False,
        "no_retry": True,
    }
    publish(paths["launch"], launch)
    failure, accepted, runtime, result = None, False, None, None
    try:
        for key, raw in raw_order.items():
            publish_bytes(paths[key], raw)
        runtime = run_native(command, paths, deadline)
        result = read_json(paths["identity"])
        accepted = identity.validate_factor(result, data, paths["residual"], verify)
        for item in input_record.values():
            verify(item)
        for item in entries.values():
            verify(item)
        verify(launch["adapter"])
        verify(checker["binary"])
        verify(checker["source"])
        for item in checker["runtime_library"]:
            verify(item)
        require(time.monotonic() - started <= TOTAL_TIME_CAP, "complete oracle stage exceeded300 seconds")
    except BaseException as error:
        failure = str(error)
        accepted = False
    rank = candidate["rank"]
    certificate = {
        "status": (
            "old_wall_complete_factor_identity_verified" if accepted
            else "old_wall_complete_factor_identity_incomplete" if failure is not None
            else "old_wall_complete_factor_identity_failed"
        ),
        "accepted": accepted,
        "failure": failure, "prime": PRIME, "rows": DIMENSION, "cols": DIMENSION,
        "candidate_rank": rank, "exact_reduced_rank_mod_prime": rank if accepted else None,
        "rank_argument_established": accepted,
        "identity": "Q_reduced[row_order,column_order]=L*U modulo251, all9365² entries",
        "rank_argument": "Complete bijective gather orders, the full factor identity, unit lower leading block, and every leading upper pivot nonzero.",
        "preparation_manifest": input_record["preparation"],
        "construction_certificate": input_record["construction"],
        "candidate_factor_certificate": input_record["candidate_factor"],
        "launch": record(paths["launch"]), "runtime": runtime,
        "native_identity": record(paths["identity"]) if paths["identity"].is_file() else None,
        "matrix": matrix, "factor": factor, "row_order": orders["row_order"],
        "column_order": orders["column_order"],
        "complete_residual": record(paths["residual"]) if paths["residual"].is_file() else None,
        "checked_entries": result.get("checked_entries") if result is not None else None,
        "nonzero_residual_count": result.get("nonzero_residual_count") if result is not None else None,
        "zero_common_rows_restored": 72,
        "tensor_multiplier": 4,
        "reduced_extra_nullity_mod_prime": DIMENSION - rank if accepted else None,
        "full_29_nullity_mod_prime": 9437 - rank if accepted else None,
        "full_33_rank_mod_prime": 4 * rank if accepted else None,
        "full_33_nullity_mod_prime": 4 * (9437 - rank) if accepted else None,
        "full_33_extra_nullity_beyond_common_mod_prime": 4 * (DIMENSION - rank) if accepted else None,
        "integer_lift_33_rank_lower_bound": 4 * rank if accepted else None,
        "integer_lift_33_nullity_upper_bound": 4 * (9437 - rank) if accepted else None,
        "integer_lift_common_kernel_exhausts_actual_kernel": accepted and rank == DIMENSION,
        "scope": "One frozen old-H2 coefficient and the selected common288 character. No enlarged-family, other-character, kernel-vector, perturbation, or RC conclusion.",
        "factorization_performed": False, "kernel_vectors_constructed": False,
        "old_accepted_artifacts_changed": False, "ledger_changed": False,
        "elapsed_seconds": time.monotonic() - started,
    }
    publish(paths["certificate"], certificate)
    print(json.dumps({
        "status": certificate["status"],
        "exact_reduced_rank_mod_prime": certificate["exact_reduced_rank_mod_prime"],
        "full_33_nullity_mod_prime": certificate["full_33_nullity_mod_prime"],
        "certificate": str(paths["certificate"]),
    }), flush=True)
    require(accepted, failure or "complete factor identity failed; retained artifacts prohibit retry")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"nonic-five-fano-33-old-wall-factor-check: {error}") from error
