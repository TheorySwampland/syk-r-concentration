"""Check the saved 050 X identity once, using the actual solve order.

    uv run --no-project python <this.py> --stage check

The build stage compiles only. The check stage requires the real accepted B
certificate and saved safe solve. It never constructs D or S, solves, factors,
computes a rank, or retries a numerical stage.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import sys
import tempfile
import time

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
A = UNIT / "tmp/undecic-pilot-050"
J = WORK / "undecic-pilot-050"
M, N, H, PRIME = 14220, 27365, 13145, 251
ENTRIES = 186921900
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PIN = {
    "nonic-star-provenance.py":
        "3eca2c5b87ad11ea110654257bac69f03d913cabe18958bbefc7e6ac9fec8ac2",
    "nonic-star-provenance-engine.cpp":
        "d813edd849084be43ddd36d30296355a6a6eff6f44bed6a3d15109c91da79105",
    "nonic-retained-star-factor-check.py":
        "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
    "undecic-pilot-050.py":
        "c97c8299b6bdf57afd17b045be43fc7a5509a2463031215b99ab51828afbf232",
    "undecic-safe-backend.py":
        "b512adfacac5dcf7634a460c52bcf5ad5fc51e3dfec32810a83d65045accb1e2",
    "undecic-pilot-050-B-certificate.json":
        "6b1229a1e99f6fdfb036ca99f084ee8f65cee0e53e939fe8e5b6ab71775d4374",
    "undecic-pilot-050-B-factor-identity.json":
        "4d0c2d7693cc4a83eda71346da9bd991add83d702a721a8049c1667bb921eedc",
    "undecic-pilot-050-B-rank.json":
        "1a2839da7dadb64f489f7152ba429caf5704e85a66c653c98e012e61d7e57a2f",
}


def path(prefix, suffix):
    return prefix.with_name(prefix.name + suffix)


SOLVE = path(J, "-solve.json")
LAUNCH = path(J, "-X-check-launch.json")
STAGE = path(J, "-X-check-stage.json")
RESULT = path(J, "-X-identity.json")
CERTIFICATE = path(J, "-X-certificate.json")
X = path(A, "-X.f32")
ORDER = path(A, "-X-column-order.u32")
RESIDUAL = path(A, "-X-residual.bin")
STDOUT = path(A, "-X-check.stdout")
STDERR = path(A, "-X-check.stderr")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(destination):
    with Path(destination).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def load(name, filename):
    require(sha(WORK / filename) == PIN[filename], f"frozen source changed: {filename}")
    spec = importlib.util.spec_from_file_location(name, WORK / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def publish_once(destination, document):
    with destination.open("x") as stream:
        json.dump(document, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    # Retain the launch directory entry across a machine interruption too.
    fd = os.open(destination.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def build_oracle(oracle):
    os.environ["TMPDIR"] = "/tmp"
    tempfile.tempdir = "/tmp"
    chain = oracle.toolchain()
    binary = oracle.build(chain)
    source = {
        name: oracle.record(WORK / name)
        for name in PIN if not name.endswith(".json")
    }
    source["undecic-pilot-050-X.py"] = oracle.record(Path(__file__).resolve())
    return {
        "source": source, "material": oracle.material(chain),
        "binary": binary, "environment": {**oracle.ENV, "TMPDIR": "/tmp"},
    }


def chain(pilot, oracle):
    b = pilot.b
    for name, expected in PIN.items():
        require(sha(WORK / name) == expected, f"pinned parent/source changed: {name}")
    accepted, accepted_hash = b.read_json(pilot.CERTIFICATE)
    identity, identity_hash = b.read_json(pilot.CHECK)
    construction, physical = pilot.parent_input()
    rank, adopted = pilot.candidate(construction)
    require(accepted["status"] == "accepted" and accepted["accepted"] is True
            and accepted["exact_rank_certified"] is True
            and accepted["full_row_rank"] is True
            and accepted["certified_rank"] == M
            and accepted["physical_input"] == physical
            and accepted["adopted_candidate"] == adopted,
            "accepted B envelope does not match the current exact physical chain")
    pilot.verify(accepted["retained_artifact"]["checker_report"], pilot.CHECK)
    require(identity["status"] == "exact_factor_identity_verified"
            and identity["factorization_verified"] is True
            and identity["rank_certified_by_full_identity"] is True
            and identity["certified_rank"] == M
            and identity["all_entries_checked"] is True
            and identity["checked_entries"] == M * N
            and identity["nonzero_residual_count"] == 0
            and identity["all_four_expected_sha256_verified"] is True
            and identity["input_sha256"] == rank["input_sha256"]
            and identity["factor_sha256"] == rank["factorization"]["sha256"],
            "independent complete B identity is absent or unrelated")
    pilot.verify(identity["residual"], pilot.RESIDUAL)
    solve, solve_hash = b.read_json(SOLVE)
    manifest = b.build_manifest("rank")
    _, executable = b.verify_cached_engine(manifest)
    parent_path, parent_hash, parent, x_path = b.validate_solve(solve, manifest, executable)
    require(parent_path == pilot.RANK.resolve() and parent == rank
            and parent_hash == adopted["rank_certificate"]["sha256"]
            and x_path == X.resolve()
            and (solve["rows"], solve["cols"], solve["rank"], solve["prime"])
            == (M, N, M, PRIME)
            and solve["kernel_dimension"] == H,
            "saved solve is not the fixed safe 050 solve of the accepted B factor")
    require(solve["runtime"]["returncode"] == 0
            and solve["runtime"]["process_limit_seconds"] <= TIME_CAP
            and solve["runtime"]["process_peak_byte_cap"] <= RSS_CAP
            and solve["peak_resident_bytes"] < RSS_CAP,
            "saved solve did not complete within its bounded stage")
    # This is the actual solve layout. No later factor's order is substituted.
    order = solve["kernel_column_order"]
    require(len(order) == N and all(type(v) is int for v in order)
            and sorted(order) == list(range(N)), "actual solve order is not a bijection")
    raw = struct.pack(f"<{N}I", *order)
    pivot, free = raw[:4 * M], raw[4 * M:]
    layout = {
        "source": "solve_certificate.kernel_column_order",
        "source_certificate_sha256": solve_hash,
        "column_order_sha256": hashlib.sha256(raw).hexdigest(),
        "pivot_order_sha256": hashlib.sha256(pivot).hexdigest(),
        "free_order_sha256": hashlib.sha256(free).hexdigest(),
        "column_order_bytes": len(raw), "pivot_order_bytes": len(pivot),
        "free_order_bytes": len(free), "pivot_size": M, "free_size": H,
        "rank_factor_order_used_for_layout": False,
        "free_order_sorted": order[M:] == sorted(order[M:]),
        "pivot_meaning": "physical B columns corresponding to X rows",
        "free_meaning": "physical B columns corresponding to X columns",
    }
    data = {
        "B": oracle.descriptor(pilot.INPUT, 10 * rank["input_record_count"], rank["input_sha256"]),
        "X": oracle.descriptor(X, 4 * M * H, solve["kernel_coefficient"]["sha256"], dense=True),
        "rows": M, "cols": N, "free_size": H, "prime": PRIME,
        "layout": layout, "accepted_B": b.record(pilot.CERTIFICATE),
        "independent_B_identity": b.record(pilot.CHECK),
        "rank_certificate": b.record(pilot.RANK), "solve_certificate": b.record(SOLVE),
        "factor": {key: rank["factorization"][key] for key in (
            "path", "sha256", "byte_count", "format", "rows", "cols")},
        "coefficient_provenance": solve["coefficient_provenance"],
        "physical_preparation": physical["preparation_manifest"],
        "physical_construction": physical["construction_report"],
        "safe_solve_executable": executable,
        "safe_solve_build_cache_key": manifest["cache_key_sha256"],
        "safe_solve_source": manifest["code"],
        "large_X_or_factor_hash_checked_by_wrapper": False,
        "X_hash_check": "native oracle checks complete X bytes before and after use",
    }
    return data, raw


def resource(data):
    arrays = {
        "X_mapping": 4 * M * H, "S_mapping": 0,
        "negative_X_uint16_tile": 2 * M * 1024,
        "sparse_product_int64_tile": 8 * M * 1024,
        "pivot_product_double_tile": 0, "X_transpose_double_panel": 0,
        "gemm_product_double_panel": 0,
        "sparse_entry_capacity": 12 * (data["B"]["bytes"] // 10),
        "row_offset": 8 * (M + 1),
    }
    allowance = 64 * (M + N) + (8 << 20)
    base = sum(arrays.values()) + allowance
    require(max(arrays.values()) < ARRAY_CAP and base + (1 << 30) < RSS_CAP,
            "X identity allocation exceeds the accepted resource bound")
    return {"array_bytes": arrays, "index_allowance_bytes": allowance, "base_bytes": base,
            "planned_peak_bytes": base + (1 << 30), "workspace_reserve_bytes": 1 << 30,
            "checked_entries": ENTRIES, "maximum_residual_bytes": 10 * ENTRIES}


def validate_native(result, data, plan, pilot):
    fields = {
        "stage": "x", "prime": PRIME, "rows": M, "cols": N, "free_size": H,
        "all_entries_checked": True, "checked_entries": ENTRIES, "entries_checked": ENTRIES,
        "permutation_bijective": True, "all_input_hashes_verified": True,
        "all_expected_sha256_verified_before_and_after": True,
        "sparse_input_canonical_verified": True, "fflas_used": False, "ffpack_used": False,
        "rank_recomputed": False, "rank_certified": False, "randomized": False,
        "dgemm_calls": 0, "row_panel": 256, "column_tile": 1024,
        "single_array_byte_cap": ARRAY_CAP, "resident_byte_cap": RSS_CAP,
        "input_sha256": data["B"]["sha256"], "x_sha256": data["X"]["sha256"],
        "input_record_count": data["B"]["bytes"] // 10,
        "column_order_sha256": data["layout"]["column_order_sha256"],
        "planned_base_array_bytes": plan["base_bytes"],
        "planned_peak_with_workspace_reserve_bytes": plan["planned_peak_bytes"],
        "exact_integer_dot_bound": M * 250 * 250, "exact_integer_limit": 1 << 53,
        "arithmetic": "signed-int64 sparse B_P*X-B_R, then integer modulo 251",
        "schur_provenance_verified": None,
    }
    require(all(result.get(key) == value for key, value in fields.items()),
            "native X result does not match the complete fixed comparison")
    require(result["peak_resident_bytes"] < RSS_CAP and result["actual_peak_below_cap"] is True
            and result["maximum_observed_sparse_absolute_sum"]
            <= result["sparse_signed_int64_absolute_bound"] < (1 << 63)
            and result["sparse_signed_int64_absolute_bound"]
            == result["maximum_sparse_row_degree"] * 250 * 250
            and result["x_encoding"]["finite_integral_verified"] is True
            and result["x_encoding"]["entries_checked"] == ENTRIES,
            "native arithmetic, encoding, or RSS verification failed")
    for label, expected in (
        ("b_artifact", data["B"]), ("x_artifact", data["X"]),
        ("column_order_artifact", {"path": str(ORDER.resolve()),
                                  "sha256": data["layout"]["column_order_sha256"],
                                  "bytes": 4 * N}),
    ):
        got = result[label]
        require(Path(got["path"]).resolve() == Path(expected["path"]).resolve()
                and got["sha256"] == expected["sha256"]
                and got["byte_count"] == expected["bytes"], f"native {label} differs")
    residual = result["residual"]
    require(residual["records"] == result["nonzero_residual_count"]
            and residual["byte_count"] == 10 * result["nonzero_residual_count"]
            and residual["rows"] == M and residual["cols"] == H
            and residual["format"] == "triplet-u32-u32-u16-le",
            "complete residual stream has invalid count or encoding")
    pilot.verify(residual, RESIDUAL)
    return (result["status"] == "exact_star_x_identity_verified"
            and result["identity_verified"] is True and result["x_identity_verified"] is True
            and result["nonzero_residual_count"] == 0)


def check_once(pilot, oracle):
    oracle.fresh(LAUNCH, STAGE, RESULT, CERTIFICATE, ORDER, RESIDUAL, STDOUT, STDERR)
    data, order = chain(pilot, oracle)
    plan = resource(data)
    require(shutil.disk_usage(UNIT).free >= 10 * ENTRIES + (16 << 30) + (64 << 20),
            "insufficient disk for complete residual stream plus 16-GiB reserve")
    build = build_oracle(oracle)
    command = [
        build["binary"]["path"], "--stage", "x", "--rows", M, "--cols", N, "--prime", PRIME,
        "--input", data["B"]["path"], "--input-sha256", data["B"]["sha256"],
        "--column-order", ORDER, "--column-order-sha256", data["layout"]["column_order_sha256"],
        "--x-input", data["X"]["path"], "--x-sha256", data["X"]["sha256"],
        "--row-panel", 256, "--column-tile", 1024,
        "--residual-output", RESIDUAL, "--output", RESULT,
    ]
    command = list(map(str, command))
    marker = {
        "status": "X_identity_launch_reserved_no_retry", "created_utc": now(),
        "pid": os.getpid(), "command": command, "input": data, "build": build,
        "resource": plan, "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP,
        "single_array_byte_cap": ARRAY_CAP, "no_retry": True,
        "scope": "only B_P X = B_F; no D, S, Schur or wall-rank claim",
    }
    publish_once(LAUNCH, marker)
    started = time.monotonic()
    result = execution = None
    failure = None
    verified = False
    try:
        oracle.publish_bytes(ORDER, order)
        execution = oracle.helper.bounded_run(command, {"stdout": STDOUT, "stderr": STDERR})
        result = oracle.read_json(RESULT)
        verified = validate_native(result, data, plan, pilot)
        for name, item in build["source"].items():
            pilot.verify(item)
        pilot.verify(build["binary"])
        pilot.verify(build["binary"]["receipt"])
        for key in ("accepted_B", "independent_B_identity", "rank_certificate",
                    "solve_certificate", "physical_preparation", "physical_construction"):
            pilot.verify(data[key])
        require(sha(ORDER) == data["layout"]["column_order_sha256"],
                "actual solve order bytes changed during X verification")
    except Exception as error:
        failure, verified = str(error), False
    retained = {}
    for name, destination in (("native_result", RESULT), ("complete_residual_stream", RESIDUAL),
                              ("column_order", ORDER), ("stdout", STDOUT), ("stderr", STDERR)):
        if destination.exists():
            retained[name] = oracle.record(destination)
    stage = {
        "status": "completed" if failure is None else "incomplete_or_invalid",
        "completed_utc": now(), "launch": oracle.record(LAUNCH), "command": command,
        "execution": execution, "failure": failure, "wall_seconds": time.monotonic() - started,
        "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP,
        "single_array_byte_cap": ARRAY_CAP, "retained_artifact": retained,
        "native_peak_resident_bytes": result.get("peak_resident_bytes") if result else None,
        "no_retry": True,
    }
    publish_once(STAGE, stage)
    envelope = {
        "status": "accepted" if verified else "X_identity_not_accepted", "accepted": verified,
        "x_identity_verified": verified, "type": "050", "prime": PRIME,
        "rows": M, "cols": N, "free_size": H,
        "checked_entries": result.get("checked_entries") if result else None,
        "nonzero_residual_count": result.get("nonzero_residual_count") if result else None,
        "identity": "B[:,P] X = B[:,F] modulo 251",
        "layout": data["layout"], "input": data, "build": build,
        "launch": oracle.record(LAUNCH), "stage": oracle.record(STAGE),
        "retained_artifact": retained, "command": command, "execution": execution,
        "failure": failure, "no_retry": True, "rank_recomputed": False,
        "schur_provenance_verified": False,
        "scope": "only the retained X identity and its exact accepted-B/solve provenance; no Schur or wall-rank claim",
    }
    publish_once(CERTIFICATE, envelope)
    print(json.dumps({"status": envelope["status"], "certificate": str(CERTIFICATE),
                      "checked_entries": envelope["checked_entries"],
                      "nonzero_residual_count": envelope["nonzero_residual_count"]}, indent=2))
    if not verified:
        raise RuntimeError(failure or "complete X identity has a nonzero residual")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("build", "check"), required=True)
    args = parser.parse_args()
    oracle = load("undecic_X_frozen_oracle", "nonic-star-provenance.py")
    if args.stage == "build":
        print(json.dumps(build_oracle(oracle), indent=2))
        return
    pilot = load("undecic_X_frozen_pilot", "undecic-pilot-050.py")
    check_once(pilot, oracle)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-pilot-050-X: {error}") from error
