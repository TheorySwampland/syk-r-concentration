"""Stage one isolated selected-minor diagnostic; never refactor the full B."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import signal
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
P = 251
TIMEOUT = 300
RESIDENT_CAP = 6 << 30
ARRAY_CAP = 2 << 30
INSPECTOR_SHA256 = "01dac717c28a6571026db3f5e2eb0f351a0904f881f50c9b0a9eb083a954a5c7"
FROZEN = {
    "nonic-wall-rank-engine.cpp":
        "a636de0de438e201b12bc4be7905e4affa1d5ebdad2d58d409ddc7a1e86f1d07",
    "nonic-wall-rank-engine.py":
        "9ed40a6d6b3649a806afc2a49f171f5c5de9f5cb4d506a8761c6bcddf832e1cb",
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for block in iter(lambda: source.read(8 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text())


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path), "bytes": path.stat().st_size}


def verify_record(value):
    path = Path(value["path"])
    require(path.stat().st_size == value["bytes"], f"byte count changed: {path}")
    require(sha(path) == value["sha256"], f"SHA256 changed: {path}")
    return path


def publish_fresh(path, value):
    with Path(path).open("x") as output:
        output.write(json.dumps(value, indent=2) + "\n")


def fresh(*paths):
    for path in paths:
        require(not Path(path).exists(), f"refusing to overwrite or repeat: {path}")


def index_file(path, values):
    with Path(path).open("xb") as output:
        output.write(struct.pack(f"<{len(values)}I", *values))
    return record(path)


def frozen_preflight():
    for name, expected in FROZEN.items():
        require(sha(WORK / name) == expected, f"frozen source changed: {name}")
    require(sha(WORK / "nonic-minor-null-inspect.cpp") == INSPECTOR_SHA256,
            "prepared null inspector source changed")


def paths(prefix):
    return {
        "manifest": WORK / f"{prefix}-manifest.json",
        "minor": TMP / f"{prefix}-minor.bin",
        "pivot_rows": TMP / f"{prefix}-original-row.u32",
        "pivot_columns": TMP / f"{prefix}-original-column.u32",
        "factor": TMP / f"{prefix}-factor.f32",
        "factor_certificate": WORK / f"{prefix}-factor.json",
        "factor_stage": WORK / f"{prefix}-factor-stage.json",
        "column_order": TMP / f"{prefix}-local-column.u32",
        "vector": TMP / f"{prefix}-vector.u16",
        "residual": TMP / f"{prefix}-residual.u16",
        "native_inspection": WORK / f"{prefix}-null-inspect.json",
        "inspection": WORK / f"{prefix}-inspect.json",
    }


def run(command, timeout=TIMEOUT):
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    started = time.monotonic()
    process = subprocess.Popen(
        list(map(str, command)), cwd=UNIT, env=environment,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        start_new_session=True,
    )
    try:
        stdout, stderr = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.communicate()
        raise RuntimeError(f"process group {process.pid} exceeded {timeout} seconds")
    require(process.returncode == 0,
            f"exit {process.returncode}; diagnostic artifacts retained\n{stdout}\n{stderr}")
    return stdout, stderr, time.monotonic() - started


def validate_old(old):
    require(old["status"] == "exact_rank_and_ordered_minor", "unexpected old certificate")
    require(old["prime"] == P, "diagnostic requires prime 251")
    n, d = old["rows"], old["rank"]
    require(old["cols"] == n and 0 < d <= n, "invalid old square block dimensions")
    require(old["input_format"] == "triplet-u32-u32-u16", "unsupported original input format")
    require(old["metadata"]["engine_source_sha256"] == FROZEN["nonic-wall-rank-engine.cpp"],
            "old certificate used a different rank engine source")
    minor = old["minor"]
    require(minor["size"] == d and minor["index_base"] == 0, "invalid old minor size or base")
    require(minor["order"] == "factorization_order_not_sorted", "old minor order is ambiguous")
    require(0 < minor["determinant_mod_prime"] < P, "old minor determinant is not nonzero")
    for name in ("row_index", "column_index"):
        index = minor[name]
        require(len(index) == d and len(set(index)) == d
                and all(isinstance(i, int) and 0 <= i < n for i in index),
                f"invalid old minor {name}")
    require(4 * d * d <= ARRAY_CAP, "selected minor exceeds the two-GiB array cap")
    return n, d


def prepare(args, destination):
    fresh(*destination.values())
    rank_path = Path(args.rank_certificate).resolve()
    rank_record = record(rank_path)
    old = read_json(rank_path)
    n, d = validate_old(old)
    original = Path(old["input_path"])
    if not original.is_absolute():
        original = Path(old.get("working_directory", UNIT)) / original
    original = original.resolve()
    row_index, column_index = old["minor"]["row_index"], old["minor"]["column_index"]
    row_position = {value: i for i, value in enumerate(row_index)}
    column_position = {value: i for i, value in enumerate(column_index)}
    source_digest, minor_digest = hashlib.sha256(), hashlib.sha256()
    original_records = selected_records = original_bytes = 0
    started = time.monotonic()
    with original.open("rb") as source, destination["minor"].open("xb") as output:
        while block := source.read(10 * 65536):
            require(len(block) % 10 == 0, "original input has a partial triplet")
            source_digest.update(block)
            original_bytes += len(block)
            selected = bytearray()
            for row, column, value in struct.iter_unpack("<IIH", block):
                require(row < n and column < n and value < P, "invalid original triplet")
                original_records += 1
                i, j = row_position.get(row), column_position.get(column)
                if i is not None and j is not None:
                    selected.extend(struct.pack("<IIH", i, j, value))
                    selected_records += 1
            output.write(selected)
            minor_digest.update(selected)
    require(source_digest.hexdigest() == old["input_sha256"],
            "original input SHA256 differs from old certificate; extraction retained for diagnosis")
    require(original_records == old["input_record_count"], "original record count differs")
    row_record = index_file(destination["pivot_rows"], row_index)
    column_record = index_file(destination["pivot_columns"], column_index)
    manifest = {
        "status": "selected_minor_diagnostic_prepared",
        "prime": P, "size": n, "minor_size": d,
        "known_minor_determinant_mod_prime": old["minor"]["determinant_mod_prime"],
        "rank_certificate": rank_record,
        "original_input": {
            "path": str(original), "sha256": source_digest.hexdigest(),
            "bytes": original_bytes, "record_count": original_records,
        },
        "minor_input": {
            "path": str(destination["minor"].resolve()),
            "sha256": minor_digest.hexdigest(),
            "bytes": destination["minor"].stat().st_size,
            "record_count": selected_records,
        },
        "pivot_rows": row_record, "pivot_columns": column_record,
        "extraction_identity": "M[i,j]=B[original_R[i],original_C[j]]",
        "record_order_and_duplicate_records_preserved": True,
        "duplicate_triplet_rule": "addition_mod_prime",
        "frozen_source_sha256": FROZEN,
        "wrapper_sha256": sha(Path(__file__)),
        "factor_array_bytes": 4 * d * d,
        "single_array_byte_cap": ARRAY_CAP,
        "measured_resident_byte_cap": RESIDENT_CAP,
        "process_limit_seconds": TIMEOUT,
        "full_B_rank_recomputed": False,
        "wall_seconds": time.monotonic() - started,
    }
    frozen_preflight()
    require(sha(rank_path) == manifest["rank_certificate"]["sha256"],
            "old rank certificate changed during preparation")
    publish_fresh(destination["manifest"], manifest)
    return manifest


def load_manifest(destination):
    manifest = read_json(destination["manifest"])
    require(manifest["status"] == "selected_minor_diagnostic_prepared", "invalid manifest")
    require(manifest["frozen_source_sha256"] == FROZEN, "manifest frozen sources differ")
    old = read_json(verify_record(manifest["rank_certificate"]))
    n, d = validate_old(old)
    require((manifest["size"], manifest["minor_size"], manifest["prime"]) == (n, d, P),
            "manifest and old dimensions differ")
    verify_record(manifest["pivot_rows"])
    verify_record(manifest["pivot_columns"])
    return manifest


def validate_factor(destination, manifest):
    certificate = read_json(destination["factor_certificate"])
    d = manifest["minor_size"]
    require(certificate["status"] == "exact_rank_and_ordered_minor",
            "unexpected factor certificate status")
    require((certificate["rows"], certificate["cols"], certificate["prime"]) == (d, d, P),
            "factor certificate dimensions differ")
    require(0 <= certificate["rank"] <= d, "invalid diagnostic rank")
    require(certificate["input_sha256"] == manifest["minor_input"]["sha256"],
            "factor certificate used different minor input")
    factor = certificate["factorization"]
    require((factor["rows"], factor["cols"], factor["byte_count"]) == (d, d, 4 * d * d),
            "factor metadata dimensions differ")
    require(factor["format"] == "float32-le-row-major", "unexpected factor format")
    require(Path(factor["path"]).resolve() == destination["factor"].resolve(),
            "factor certificate points at a different output")
    require(destination["factor"].stat().st_size == factor["byte_count"],
            "factor file byte count differs")
    require(sha(destination["factor"]) == factor["sha256"], "factor SHA256 mismatch")
    for key in ("row_order", "column_order"):
        require(sorted(factor[key]) == list(range(d)), f"invalid factor {key}")
    require(certificate["peak_resident_bytes"] <= RESIDENT_CAP,
            "factor exceeded measured six-GiB resident bound; artifacts retained")
    return certificate


def factor_stage(destination):
    fresh(destination["factor"], destination["factor_certificate"], destination["factor_stage"])
    manifest = load_manifest(destination)
    minor = verify_record(manifest["minor_input"])
    d = manifest["minor_size"]
    command = [
        "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
        "--rows", d, "--cols", d, "--prime", P, "--input", minor,
        "--factor-output", destination["factor"],
        "--output", destination["factor_certificate"],
        "--timeout-seconds", TIMEOUT,
    ]
    stdout, stderr, elapsed = run(command)
    certificate = validate_factor(destination, manifest)
    frozen_preflight()
    verify_record(manifest["rank_certificate"])
    result = {
        "status": "selected_minor_factor_preserved",
        "stage": "factor", "prime": P, "minor_size": d,
        "rank": certificate["rank"], "nullity": d - certificate["rank"],
        "selected_minor_rank_recomputed": True, "full_B_rank_recomputed": False,
        "deficient_rank_is_preserved": True,
        "preparation_manifest": record(destination["manifest"]),
        "factor_certificate": record(destination["factor_certificate"]),
        "factor": {
            "path": str(destination["factor"].resolve()),
            "sha256": certificate["factorization"]["sha256"],
            "bytes": certificate["factorization"]["byte_count"],
        },
        "command": list(map(str, command)), "process_limit_seconds": TIMEOUT,
        "wall_seconds": elapsed, "peak_resident_bytes": certificate["peak_resident_bytes"],
        "measured_resident_byte_cap": RESIDENT_CAP,
        "frozen_source_sha256": FROZEN, "wrapper_sha256": sha(Path(__file__)),
        "stdout": stdout.strip(), "stderr": stderr.strip(),
    }
    publish_fresh(destination["factor_stage"], result)
    return result


def permutation_parity(order):
    seen, parity = set(), 0
    for i in range(len(order)):
        if i in seen:
            continue
        length, j = 0, i
        while j not in seen:
            seen.add(j)
            length += 1
            j = order[j]
        parity ^= (length - 1) % 2
    return parity


def build_inspector():
    source = WORK / "nonic-minor-null-inspect.cpp"
    backend = WORK / "nonic-wall-rank-engine.cpp"
    digest = hashlib.sha256(source.read_bytes() + backend.read_bytes()).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"{source.stem}-{digest[:20]}"
    if not binary.exists():
        flags = []
        config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
        for option in ("--cflags", "--libs", "--blas-libs"):
            flags += shlex.split(subprocess.check_output([config, option], text=True))
        run(["clang++", "-std=c++17", "-O3", "-DNDEBUG",
             "-Wno-deprecated-declarations", source, "-o", binary,
             *flags, "-framework", "Accelerate"], 180)
    return binary


def inspect_stage(destination):
    fresh(destination["inspection"], destination["native_inspection"],
          destination["column_order"], destination["vector"], destination["residual"])
    manifest = load_manifest(destination)
    stage = read_json(destination["factor_stage"])
    require(stage["preparation_manifest"]["sha256"] == sha(destination["manifest"]),
            "factor-stage preparation manifest changed")
    verify_record(stage["factor_certificate"])
    certificate = validate_factor(destination, manifest)
    d, s = manifest["minor_size"], certificate["rank"]
    factor = certificate["factorization"]
    result = {
        "stage": "inspect", "prime": P, "minor_size": d, "rank": s,
        "nullity": d - s, "full_B_rank_recomputed": False,
        "preparation_manifest": record(destination["manifest"]),
        "factor_certificate": record(destination["factor_certificate"]),
        "known_minor_determinant_mod_prime": manifest["known_minor_determinant_mod_prime"],
        "frozen_source_sha256": FROZEN, "wrapper_sha256": sha(Path(__file__)),
    }
    if s == d:
        # The frozen engine reports det(M[p,q]); undo both permutations.
        determinant = certificate["minor"]["determinant_mod_prime"]
        if permutation_parity(factor["row_order"]) ^ permutation_parity(factor["column_order"]):
            determinant = -determinant % P
        matches = determinant == manifest["known_minor_determinant_mod_prime"]
        result.update({
            "status": "selected_minor_full_rank_determinant_matches" if matches
                      else "selected_minor_full_rank_determinant_mismatch",
            "determinant_mod_prime": determinant,
            "known_determinant_matches": matches,
            "null_inspector_invoked": False,
        })
    else:
        local_columns = index_file(destination["column_order"], factor["column_order"])
        source = WORK / "nonic-minor-null-inspect.cpp"
        source_hash = sha(source)
        binary = build_inspector()
        command = [
            binary, "--size", manifest["size"], "--minor-size", d, "--rank", s,
            "--factor-input", destination["factor"], "--factor-sha256", factor["sha256"],
            "--input", manifest["original_input"]["path"],
            "--input-sha256", manifest["original_input"]["sha256"],
            "--pivot-rows", manifest["pivot_rows"]["path"],
            "--pivot-columns", manifest["pivot_columns"]["path"],
            "--column-order", local_columns["path"],
            "--vector-output", destination["vector"],
            "--residual-output", destination["residual"],
            "--output", destination["native_inspection"],
            "--source-sha256", source_hash,
            "--backend-sha256", FROZEN["nonic-wall-rank-engine.cpp"],
            "--factor-certificate-sha256", sha(destination["factor_certificate"]),
            "--rank-certificate-sha256", manifest["rank_certificate"]["sha256"],
        ]
        stdout, stderr, elapsed = run(command)
        native = read_json(destination["native_inspection"])
        require((native["prime"], native["size"], native["minor_size"],
                 native["retained_factor_rank"]) == (P, manifest["size"], d, s),
                "native inspection dimensions or rank differ")
        require(native["candidate_normalized"] is True
                and native["candidate_nonzero_count"] > 0, "null candidate is not normalized")
        proved = native["exact_residual_nonzero_count"] == 0
        require(native["selected_minor_singularity_proved"] is proved,
                "native singularity claim disagrees with exact residual")
        expected_status = ("exact_selected_minor_null_vector_verified" if proved else
                           "selected_minor_null_candidate_has_nonzero_exact_residual")
        require(native["status"] == expected_status, "unexpected native inspection status")
        require(native["peak_resident_bytes"] <= RESIDENT_CAP,
                "inspection exceeded measured six-GiB resident bound; artifacts retained")
        require(sha(source) == source_hash, "inspector source changed during execution")
        for key, path in (("candidate", destination["vector"]),
                          ("residual", destination["residual"])):
            require(Path(native[key]["path"]).resolve() == path.resolve()
                    and native[key]["length"] == d and path.stat().st_size == 2 * d
                    and sha(path) == native[key]["sha256"],
                    f"native {key} output metadata differs")
        result.update({
            "status": native["status"],
            "selected_minor_singularity_proved": proved,
            "exact_residual_nonzero_count": native["exact_residual_nonzero_count"],
            "retained_U_candidate_residual_nonzero_count":
                native["retained_U_candidate_residual_nonzero_count"],
            "null_inspector_invoked": True, "native_result": native,
            "native_certificate": record(destination["native_inspection"]),
            "local_column_order": local_columns, "binary": record(binary),
            "inspector_source_sha256": source_hash,
            "command": list(map(str, command)), "process_limit_seconds": TIMEOUT,
            "wall_seconds": elapsed, "peak_resident_bytes": native["peak_resident_bytes"],
            "measured_resident_byte_cap": RESIDENT_CAP,
            "stdout": stdout.strip(), "stderr": stderr.strip(),
        })
    frozen_preflight()
    verify_record(manifest["rank_certificate"])
    verify_record(stage["factor_certificate"])
    publish_fresh(destination["inspection"], result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "factor", "inspect"), required=True)
    parser.add_argument("--rank-certificate", default=str(WORK / "nonic-finite-case-101-rank.json"))
    parser.add_argument("--prefix", default="nonic-mixed-101-minor-diagnostic")
    args = parser.parse_args()
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", args.prefix) is not None,
            "prefix must be a single filename stem")
    frozen_preflight()
    destination = paths(args.prefix)
    if args.stage == "prepare":
        result = prepare(args, destination)
    elif args.stage == "factor":
        result = factor_stage(destination)
    else:
        result = inspect_stage(destination)
    print(json.dumps({key: result[key] for key in (
        "status", "stage", "size", "minor_size", "rank", "nullity",
        "determinant_mod_prime", "known_determinant_matches",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
