"""Recover and check only the kernel of the accepted unchanged old101 B.

    uv run --no-project python <this.py> --stage prepare|run

Preparation freezes provenance and builds the existing native programs. The run
stage shares one 300-second budget between recovery and deterministic residual
checking. The canonical kernel is published only after every check passes.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import signal
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
PREFIX = "nonic-mixed-101-certified"
MANIFEST = WORK / f"{PREFIX}-manifest.json"
RANK = WORK / f"{PREFIX}-rank.json"
RECOVERY = WORK / f"{PREFIX}-kernel.json"
RESIDUAL = WORK / f"{PREFIX}-residual.json"
CANONICAL = WORK / "nonic-mixed-compatible-27-row-kernel.json"
ACCEPTED = WORK / "nonic-pluq-safe-full-certificate.json"
HISTORICAL = WORK / "nonic-finite-case-101-rank.json"
CONTEXT = WORK / "nonic-mixed-compatible-27-manifest.json"
SOURCE = {
    "recovery": WORK / "nonic-spectator-factor-kernel-engine.cpp",
    "residual": WORK / "nonic-spectator-kernel-residual.cpp",
}
FROZEN = {
    "nonic-spectator-factor-kernel-engine.cpp":
        "2b0332452522db6a0614405c3df1f77f7ec2cce643b3b832664fe952f838c7b0",
    "nonic-spectator-kernel-residual.cpp":
        "bad74c09817399718dab823facb25149f3e465d343389cc7ef17a1dacde9eee7",
    "nonic-wall-rank-engine.cpp":
        "a636de0de438e201b12bc4be7905e4affa1d5ebdad2d58d409ddc7a1e86f1d07",
}
RAW_B_SHA = "8b1523a2526853f02175fbca041f19c97f7436fa680913424841554b43ea2ab0"
FULL_FACTOR_SHA = "66cfaa2f0f75cfde54fa5b62c573b724d8bf50512bd1dc6eb372ebf3ec368eae"
ARTIFACT = {
    "factorization": TMP / f"{PREFIX}-minor.f32",
    "kernel": TMP / f"{PREFIX}-kernel.f32",
    "right_compact": TMP / f"{PREFIX}-right-compact.f32",
    "left_compact": TMP / f"{PREFIX}-left-compact.f32",
    "coordinate_rows": TMP / f"{PREFIX}-coordinate-row.u32",
    "right_kernel_residual": TMP / f"{PREFIX}-right-residual.u16",
    "left_kernel_residual": TMP / f"{PREFIX}-left-residual.u16",
}
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
ENVIRONMENT = {"OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"}
SCOPE = (
    "Only the unchanged old101 B at prime 251 and its physical wall kernel; "
    "other shared dependencies remain provisional. This certificate does not "
    "certify chi27 B/X/S or its minor, chi24 K, or any mixed coupling."
)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def resolve(path):
    path = Path(path)
    return path if path.is_absolute() else UNIT / path


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(8 << 20):
            digest.update(block)
    return digest.hexdigest()


def record(path):
    path = resolve(path).resolve()
    return {"path": str(path), "sha256": sha(path), "bytes": path.stat().st_size}


def read(path):
    return json.loads(resolve(path).read_text())


def fresh(*paths):
    for path in paths:
        path = Path(path)
        require(not path.exists() and not path.is_symlink(), f"refusing to overwrite: {path}")
        require(not list(path.parent.glob(path.name + ".partial.*")),
                f"partial output already exists: {path}")


def publish(path, value):
    fresh(path)
    temporary = path.with_name(path.name + f".partial.{os.getpid()}")
    with temporary.open("x") as stream:
        stream.write(json.dumps(value, indent=2) + "\n")
    # Hard-link publication is atomic and cannot replace a competing output.
    os.link(temporary, path)
    temporary.unlink()


def inspect(node, seen=None):
    if seen is None:
        seen = set()
    if isinstance(node, dict):
        if {"path", "sha256"} <= node.keys():
            path = resolve(node["path"]).resolve()
            key = (str(path), node["sha256"])
            if key not in seen:
                length = node.get("bytes", node.get("byte_count"))
                require(length is None or path.stat().st_size == length,
                        f"artifact size changed: {path}")
                require(sha(path) == node["sha256"], f"artifact hash changed: {path}")
                seen.add(key)
        for value in node.values():
            inspect(value, seen)
    elif isinstance(node, list):
        for value in node:
            inspect(value, seen)


def index(record_value, size):
    raw = resolve(record_value["path"]).read_bytes()
    require(len(raw) == 4 * size, "wrong permutation length")
    return list(struct.unpack(f"<{size}I", raw))


def command_output(command):
    return subprocess.check_output(list(map(str, command)), text=True).strip()


def local_source(path, found=None):
    """Include every recursively included repository source in the build key."""
    if found is None:
        found = {}
    path = path.resolve()
    if str(path) in found:
        return found
    found[str(path)] = record(path)
    for name in re.findall(r'^\s*#\s*include\s+"([^"]+)"', path.read_text(), re.M):
        included = (path.parent / name).resolve()
        require(included.is_file(), f"unresolved local include: {included}")
        local_source(included, found)
    return found


def toolchain():
    launcher = shutil.which("clang++")
    require(launcher is not None, "clang++ launcher is unavailable on PATH")
    compiler_invocation = Path(launcher)
    compiler = Path(command_output(["xcrun", "--find", "clang++"])).resolve()
    config = Path("/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config").resolve()
    flags = ["-std=c++17", "-O3", "-DNDEBUG", "-Wno-deprecated-declarations"]
    config_output = {}
    for option in ("--cflags", "--libs", "--blas-libs"):
        config_output[option] = command_output([config, option])
        flags += shlex.split(config_output[option])
    flags += ["-framework", "Accelerate"]
    libraries = {}
    for name in ("fflas-ffpack", "givaro", "gmp", "libomp"):
        root = (Path("/opt/homebrew/opt") / name).resolve()
        require(root.is_dir(), f"missing installed dependency: {name}")
        libraries[name] = {
            "installation": str(root),
            "header": [record(path) for path in sorted((root / "include").rglob("*"))
                       if path.is_file()],
            "library": [record(path) for path in sorted((root / "lib").glob("*.dylib"))
                        if path.is_file()],
        }
    sdk = Path(command_output(["xcrun", "--show-sdk-path"])).resolve()
    accelerate = sdk / "System/Library/Frameworks/Accelerate.framework"
    framework = [record(path) for path in sorted(accelerate.rglob("*.tbd"))
                 if path.is_file()]
    require(framework, "Accelerate link-library provenance is unavailable")
    return {
        "compiler": record(compiler),
        "compiler_launcher": record(compiler_invocation),
        "compiler_invocation": str(compiler_invocation),
        "compiler_version": command_output([compiler_invocation, "--version"]),
        "configuration_program": record(config),
        "configuration_output": config_output,
        "flags": flags,
        "library": libraries,
        "sdk_path": str(sdk),
        "accelerate_link_library": framework,
        "system_version": command_output(["sw_vers"]),
    }


def bounded_run(command, stage, deadline):
    """Monitor the native process, enforce its process-group deadline and RSS."""
    logs = {name: TMP / f"{PREFIX}-{stage}.{name}" for name in ("stdout", "stderr")}
    fresh(*logs.values())
    environment = {**os.environ, **ENVIRONMENT}
    started = time.monotonic()
    require(started < deadline, "combined numerical budget already exhausted")
    peak = 0
    with logs["stdout"].open("x") as out, logs["stderr"].open("x") as err:
        process = subprocess.Popen(
            list(map(str, command)), cwd=UNIT, env=environment,
            stdout=out, stderr=err, start_new_session=True,
        )
        try:
            while process.poll() is None:
                require(time.monotonic() < deadline, "combined 300-second budget exhausted")
                sample = subprocess.run(
                    ["ps", "-o", "rss=", "-p", str(process.pid)],
                    capture_output=True, text=True, check=False,
                ).stdout.strip()
                if sample:
                    peak = max(peak, int(sample) * 1024)
                    require(peak < RSS_CAP, "native resident memory exceeded 8 GiB")
                time.sleep(0.1)
            require(process.returncode == 0,
                    f"{stage} failed with exit {process.returncode}: "
                    + logs["stderr"].read_text()[-4000:])
        except BaseException:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            raise
    return {
        "command": list(map(str, command)),
        "wall_seconds": time.monotonic() - started,
        "sampled_peak_resident_bytes": peak,
        "stdout": record(logs["stdout"]), "stderr": record(logs["stderr"]),
    }


def accepted_rank():
    certificate = read(ACCEPTED)
    inspect(certificate)
    n, r = certificate["rows"], certificate["rank"]
    require(certificate["status"] == "exact_repaired_full_B_factorization"
            and certificate["prime"] == 251 and n == certificate["cols"] == 17802
            and 0 < r < n and certificate["left_nullity"] == certificate["right_nullity"] == n - r
            and certificate["rank_argument_established"] is True
            and certificate["checked_entries"] == n * n
            and certificate["nonzero_residual_count"] == 0
            and certificate["nonzero_u_diagonal_count"] == r
            and certificate["permutation_bijective"] is True
            and certificate["normalized_residue_valid"] is True
            and certificate["input_sha256"] == certificate["original_input"]["sha256"] == RAW_B_SHA
            and certificate["factor"]["sha256"] == FULL_FACTOR_SHA,
            "accepted whole-B rank certificate does not satisfy the fixed scope")
    factor = read(certificate["candidate_factor"]["path"])
    residual = read(certificate["exact_residual_certificate"]["path"])
    inspect(factor)
    inspect(residual)
    require(factor["rows"] == factor["cols"] == n and factor["rank"] == r
            and factor["prime"] == 251 and factor["input_sha256"] == RAW_B_SHA
            and factor["factor"] == certificate["factor"]
            and factor["factor"]["format"] == "float32-le-row-major"
            and factor["factor"]["bytes"] == 4 * n * n,
            "candidate-factor artifacts disagree with the accepted certificate")
    require(residual["status"] == "exact_factor_identity_verified"
            and residual["rank_certified_by_full_identity"] is True
            and residual["all_entries_checked"] is True
            and residual["checked_entries"] == n * n
            and residual["nonzero_residual_count"] == 0
            and residual["certified_rank"] == residual["nonzero_u_diagonal_count"] == r
            and residual["factor_sha256"] == FULL_FACTOR_SHA
            and residual["input_sha256"] == RAW_B_SHA
            and residual["all_four_expected_sha256_verified"] is True,
            "independent all-entry identity does not certify this factor")
    determinant = residual["ordered_pivot_minor_determinant_mod_prime"]
    require(0 < determinant < 251
            and determinant == factor["candidate_minor_determinant_mod_prime"],
            "ordered pivot determinant disagreement")
    orders = {}
    for key in ("row_order", "column_order"):
        require(factor[key] == certificate[key]
                and factor[key]["sha256"] == residual[f"{key}_sha256"],
                f"certified {key} disagreement")
        orders[key] = index(factor[key], n)
        require(sorted(orders[key]) == list(range(n)), f"{key} is not bijective")
    historic, context = read(HISTORICAL), read(CONTEXT)
    require(historic["input_sha256"] == RAW_B_SHA
            and historic["prime"] == 251 and historic["rows"] == historic["cols"] == n,
            "historical metadata refers to another B")
    provenance = {
        "row_basis": context["row_basis"]["original_W"],
        "column_basis": context["row_basis"]["original_U"],
        "combined_basis": context["row_basis"]["combined_basis"],
        "coefficient_json": context["old_coefficient_json"],
        "coefficient_binary": context["old_coefficient_binary"],
        "perturbation_json": context["perturbation_json"],
        "perturbation_binary": context["perturbation_binary"],
    }
    inspect(provenance)
    for key, artifact in (("row_basis_sha256", "row_basis"),
                          ("column_basis_sha256", "column_basis"),
                          ("coefficient_sha256", "coefficient_json")):
        require(historic["metadata"][key] == provenance[artifact]["sha256"],
                f"physical input metadata disagreement: {key}")
    require(resolve(provenance["combined_basis"]["path"]).read_bytes()
            == resolve(provenance["row_basis"]["path"]).read_bytes()
            + resolve(provenance["column_basis"]["path"]).read_bytes(),
            "physical wall basis is not original W followed by U")
    normalized = {
        "status": "exact_rank_and_ordered_minor",
        "prime": 251, "rows": n, "cols": n, "rank": r,
        "left_nullity": n - r, "right_nullity": n - r,
        "input_path": certificate["original_input"]["path"], "input_sha256": RAW_B_SHA,
        "factorization": {
            **certificate["factor"], "rank": r, **orders,
            "row_lapack": index(factor["row_lapack"], n),
            "column_lapack": index(factor["column_lapack"], n),
            "diagonal_convention": "unit L; stored U diagonal",
        },
        "minor": {
            "size": r, "determinant_mod_prime": determinant,
            "row_index": orders["row_order"][:r],
            "column_index": orders["column_order"][:r],
            "ordering": "supplied gather orders, unsorted; no permutation sign",
        },
        "metadata": {key: historic["metadata"][key] for key in (
            "coefficient_seed", "coefficient_sha256", "constructor_sha256",
            "row_basis_sha256", "column_basis_sha256",
        )},
        "accepted_rank_certificate": record(ACCEPTED),
        "exact_full_factor_residual_certificate": certificate["exact_residual_certificate"],
        "candidate_factor_certificate": certificate["candidate_factor"],
        "historical_metadata_source": record(HISTORICAL),
        "historical_rank_and_factor_used": False,
        "physical_input_provenance": provenance,
        "rank_argument_established": True,
        "checked_entries": n * n, "nonzero_residual_count": 0,
        "rank_recomputed": False, "scope": SCOPE,
        "other_shared_dependencies_certified": False,
        "mixed_coupling_authorized_by_this_certificate": False,
    }
    return normalized, certificate, factor


def prepare():
    fresh(MANIFEST, RANK, RECOVERY, RESIDUAL, CANONICAL, *ARTIFACT.values())
    require(not list(TMP.glob(f"{PREFIX}-*")), "existing certified-kernel run artifact")
    normalized, accepted, factor = accepted_rank()
    for name, digest in FROZEN.items():
        require(sha(WORK / name) == digest, f"frozen native source changed: {name}")
    sources = {}
    for path in SOURCE.values():
        local_source(path, sources)
    sources[str(Path(__file__).resolve())] = record(Path(__file__))
    chain = toolchain()
    binaries = {}
    for kind, source in SOURCE.items():
        material = {"kind": kind, "source": sources, "toolchain": chain}
        key = hashlib.sha256(json.dumps(material, sort_keys=True).encode()).hexdigest()
        binary = Path(tempfile.gettempdir()) / f"{PREFIX}-{kind}-{key[:24]}"
        receipt = binary.with_name(binary.name + ".build.json")
        command = [chain["compiler_invocation"], str(source), "-o", str(binary), *chain["flags"]]
        if binary.exists() or receipt.exists():
            require(binary.is_file() and receipt.is_file(), "incomplete build cache")
            previous = read(receipt)
            require(previous["build_key_sha256"] == key, "build-cache key mismatch")
            inspect(previous["binary"])
        else:
            try:
                subprocess.run(command, cwd=UNIT, env={**os.environ, **ENVIRONMENT},
                               check=True, timeout=180, capture_output=True, text=True)
            except subprocess.CalledProcessError as error:
                raise RuntimeError(
                    f"{kind} compilation failed with exit {error.returncode}\n"
                    f"command: {shlex.join(command)}\n"
                    f"stdout:\n{error.stdout or ''}\nstderr:\n{error.stderr or ''}"
                ) from error
            publish(receipt, {"build_key_sha256": key, "binary": record(binary),
                              "command": command})
        binaries[kind] = {**record(binary), "build_key_sha256": key,
                          "build_receipt": record(receipt), "command": command}
    inspect(sources)
    inspect(chain)
    n, r = normalized["rows"], normalized["rank"]
    h, k = n - r, 2 * (n - r)
    arrays = {
        "full_factor_streamed_input_bytes": 4 * n * n,
        "retained_minor_bytes": 4 * r * r,
        "each_compact_bytes": 4 * r * h,
        "kernel_bytes": 4 * (2 * n) * k,
        "each_integer_residual_accumulator_bytes": 8 * n * h,
        "each_canonical_half_kernel_bytes": 2 * n * h,
    }
    require(max(arrays.values()) <= ARRAY_CAP, "a planned array exceeds 3 GiB")
    publish(RANK, normalized)
    manifest = {
        "status": "certified_old101_kernel_recovery_and_exact_check_prepared",
        "prime": 251, "size": n, "rank": r, "half_kernel_dimension": h,
        "kernel_dimension": k, "ordered_minor_determinant_mod_prime": normalized["minor"]["determinant_mod_prime"],
        "accepted_rank_certificate": record(ACCEPTED),
        "normalized_rank_certificate": record(RANK),
        "original_B": accepted["original_input"], "full_factor": accepted["factor"],
        "row_order": factor["row_order"], "column_order": factor["column_order"],
        "candidate_factor_certificate": accepted["candidate_factor"],
        "exact_full_factor_residual_certificate": accepted["exact_residual_certificate"],
        "physical_input_provenance": normalized["physical_input_provenance"],
        "source": sources, "toolchain": chain, "binary": binaries,
        "planned_array": arrays,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "combined_recovery_and_check_limit_seconds": TIME_CAP,
        "environment": ENVIRONMENT, "scope": SCOPE,
        "other_shared_dependencies_certified": False,
        "mixed_coupling_authorized_by_this_certificate": False,
    }
    publish(MANIFEST, manifest)
    print(json.dumps({"status": manifest["status"], "manifest": record(MANIFEST),
                      "rank": r, "kernel_rows": 2 * n, "kernel_columns": k}, indent=2))


def run():
    fresh(RECOVERY, RESIDUAL, CANONICAL, *ARTIFACT.values())
    manifest = read(MANIFEST)
    require(manifest["status"] == "certified_old101_kernel_recovery_and_exact_check_prepared",
            "unexpected certified-kernel preparation manifest")
    inspect(manifest)
    require(manifest["toolchain"] == toolchain(), "compiler or library provenance changed")
    rank = read(RANK)
    inspect(rank)
    n, r, k = manifest["size"], manifest["rank"], manifest["kernel_dimension"]
    h = n - r
    require(rank["rows"] == rank["cols"] == n and rank["rank"] == r
            and k == 2 * h and manifest["original_B"]["sha256"] == RAW_B_SHA
            and manifest["full_factor"]["sha256"] == FULL_FACTOR_SHA,
            "prepared dimension or immutable input disagreement")
    rank_record, manifest_record = record(RANK), record(MANIFEST)
    start = time.monotonic()
    deadline = start + TIME_CAP
    recovery_command = [
        manifest["binary"]["recovery"]["path"], "--size", n, "--rank", r, "--prime", 251,
        "--factor-input", manifest["full_factor"]["path"],
        "--factor-sha256", FULL_FACTOR_SHA,
        "--row-order", manifest["row_order"]["path"],
        "--column-order", manifest["column_order"]["path"],
        "--minor-determinant", manifest["ordered_minor_determinant_mod_prime"],
        "--factor-output", ARTIFACT["factorization"], "--kernel-output", ARTIFACT["kernel"],
        "--right-compact-output", ARTIFACT["right_compact"],
        "--left-compact-output", ARTIFACT["left_compact"], "--output", RECOVERY,
        "--source-sha256", FROZEN[SOURCE["recovery"].name],
        "--backend-sha256", FROZEN["nonic-wall-rank-engine.cpp"],
        "--rank-certificate-sha256", rank_record["sha256"],
    ]
    recovery_execution = bounded_run(recovery_command, "recovery", deadline)
    kernel = read(RECOVERY)
    require(kernel["status"] == "exact_spectator_kernel_from_retained_factor"
            and kernel["prime"] == 251 and kernel["size"] == n
            and kernel["rank"] == kernel["retained_minor_rank"] == r
            and kernel["known_wall_rank"] == 2 * r
            and kernel["kernel_dimension"] == k
            and kernel["rank_recomputed"] is False
            and kernel["input_sha256"] == kernel["full_input_factor"]["sha256"] == FULL_FACTOR_SHA
            and kernel["rank_certificate_sha256"] == rank_record["sha256"]
            and kernel["retained_minor_determinant_mod_prime"]
            == manifest["ordered_minor_determinant_mod_prime"],
            "retained-factor kernel disagrees with the certified rank")
    require(kernel["peak_resident_bytes"] < RSS_CAP, "recovery peak exceeds 8 GiB")
    for key in ("factorization", "kernel", "right_compact", "left_compact"):
        inspect(kernel[key])
        require(resolve(kernel[key]["path"]) == ARTIFACT[key]
                and kernel[key]["format"] == "float32-le-row-major"
                and kernel[key]["byte_count"] <= ARRAY_CAP, "unexpected kernel artifact")
    require(kernel["kernel"]["rows"] == 2 * n and kernel["kernel"]["cols"] == k,
            "wrong physical kernel shape")
    expected_rows = rank["minor"]["row_index"]
    expected_columns = rank["minor"]["column_index"]
    require(kernel["pivot_rows"]["index"] == expected_rows
            and kernel["pivot_columns"]["index"] == expected_columns
            and kernel["full_input_factor"]["row_order_sha256"] == manifest["row_order"]["sha256"]
            and kernel["full_input_factor"]["column_order_sha256"] == manifest["column_order"]["sha256"],
            "recovery changed the certified pivot order")
    free_rows = sorted(set(range(n)) - set(expected_rows))
    free_columns = sorted(set(range(n)) - set(expected_columns))
    coordinates = free_rows + [n + value for value in free_columns]
    require(kernel["coordinate_rows"] == coordinates and len(coordinates) == k,
            "free-coordinate order disagreement")
    with ARTIFACT["coordinate_rows"].open("xb") as stream:
        stream.write(struct.pack(f"<{k}I", *coordinates))
    recovery_record = record(RECOVERY)
    residual_command = [
        manifest["binary"]["residual"]["path"], "--size", n, "--kernel-dimension", k,
        "--input", manifest["original_B"]["path"], "--input-sha256", RAW_B_SHA,
        "--kernel-input", ARTIFACT["kernel"], "--kernel-sha256", kernel["kernel"]["sha256"],
        "--coordinate-rows", ARTIFACT["coordinate_rows"],
        "--right-residual-output", ARTIFACT["right_kernel_residual"],
        "--left-residual-output", ARTIFACT["left_kernel_residual"], "--output", RESIDUAL,
        "--source-sha256", FROZEN[SOURCE["residual"].name],
        "--backend-sha256", FROZEN["nonic-wall-rank-engine.cpp"],
        "--kernel-certificate-sha256", recovery_record["sha256"],
        "--rank-certificate-sha256", rank_record["sha256"],
    ]
    residual_execution = bounded_run(residual_command, "residual", deadline)
    residual = read(RESIDUAL)
    inspect(residual)
    require(residual["peak_resident_bytes"] < RSS_CAP, "checker peak exceeds 8 GiB")
    require(residual["status"] == "exact_spectator_kernel_residual_verified"
            and residual["prime"] == 251 and residual["size"] == n
            and residual["kernel_dimension"] == k and residual["half_kernel_dimension"] == h
            and residual["input"]["sha256"] == RAW_B_SHA
            and residual["kernel"]["sha256"] == kernel["kernel"]["sha256"]
            and residual["coordinate_rows"]["index"] == coordinates
            and residual["kernel_certificate_sha256"] == recovery_record["sha256"]
            and residual["rank_certificate_sha256"] == rank_record["sha256"]
            and residual["off_diagonal_nonzero_count"] == 0
            and residual["coordinate_identity_mismatch_count"] == 0
            and all(residual[key] is True for key in (
                "block_structure_verified", "coordinate_identity_verified",
                "full_column_rank_verified", "right_kernel_residual_verified",
                "left_kernel_residual_verified",
            )), "exact physical kernel check failed; canonical output remains unpublished")
    for key in ("right_kernel_residual", "left_kernel_residual"):
        value = residual[key]
        require(value["rows"] == n and value["cols"] == h
                and value["format"] == "uint16-le-row-major"
                and value["nonzero_count"] == 0
                and value["byte_count"] == 2 * n * h,
                "incomplete or nonzero exact kernel residual")
    inspect(manifest)
    inspect(recovery_record)
    require(time.monotonic() < deadline, "combined recovery/check budget exhausted")
    certified = {
        **kernel,
        "kernel_residual_checked": True,
        "kernel_is_complete_for_certified_rank": True,
        "old_rank_certificate": rank_record,
        "accepted_whole_B_rank_certificate": manifest["accepted_rank_certificate"],
        "exact_kernel_residual_certificate": record(RESIDUAL),
        "unchecked_recovery_certificate": recovery_record,
        "preparation_manifest": manifest_record,
        "recovery_execution": recovery_execution,
        "residual_execution": residual_execution,
        "combined_wall_seconds": time.monotonic() - start,
        "combined_process_limit_seconds": TIME_CAP,
        "single_array_byte_cap": ARRAY_CAP, "measured_resident_byte_cap": RSS_CAP,
        "peak_resident_bytes": max(kernel["peak_resident_bytes"], residual["peak_resident_bytes"],
                                   recovery_execution["sampled_peak_resident_bytes"],
                                   residual_execution["sampled_peak_resident_bytes"]),
        "scope": SCOPE, "other_shared_dependencies_certified": False,
        "mixed_coupling_authorized_by_this_certificate": False,
    }
    publish(CANONICAL, certified)
    print(json.dumps({"status": "old101_kernel_certified", "canonical": record(CANONICAL),
                      "rank": r, "kernel_rows": 2 * n, "kernel_columns": k,
                      "combined_wall_seconds": certified["combined_wall_seconds"],
                      "peak_resident_bytes": certified["peak_resident_bytes"],
                      "scope": SCOPE}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("prepare", "run"), required=True)
    args = parser.parse_args()
    {"prepare": prepare, "run": run}[args.stage]()
