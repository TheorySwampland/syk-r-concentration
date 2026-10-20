#!/usr/bin/env python3
"""Pinned closed-case admission, archive copy/restore, and explicit raw-set retirement.

admit, plan, schema, and retirement-plan read bounded metadata and stat only.
copy, restore, and retire are separate explicitly invoked operations. Retirement
permanently unlinks only the exact approved original paths; it never removes an
archive, pending alias, metadata record, or evidence file. No automatic retry,
restoration, path substitution, or retirement is provided.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys


SOURCE = Path(__file__).resolve()
UNIT = SOURCE.parent.parent
WORK = UNIT / "work"
V1_PATH = WORK / "undecic-retained-archive.py"
V1_SHA256 = "07bc8d450baa649fba317aac8dc7f650daf90b39a6774e6d9ba0b16af7708716"
METADATA_LIMIT = 8 * 1024**2
CASE = {
    "050": (14220, 27365, 0), "221": (16227, 31803, 0),
    "140": (17314, 33221, 1), "230": (16085, 31463, 0),
    "122": (16434, 32582, 0), "131": (16292, 32242, 0),
    "032": (16652, 33031, 0), "113": (16872, 33130, 0),
    "023": (16794, 33371, 0), "041": (17685, 33999, 1),
    "014": (17232, 33919, 0), "005": (17856, 34444, 0),
}
KINDS = ("B-factor", "X", "S", "S-factor")
GATE = {
    "B-factor": ("B", "B-certificate", "B-factor-identity", "factor"),
    "X": ("X", "X-certificate", "X-identity", "X"),
    "S": ("physical_S", "S-schur-certificate", "S-schur-identity", "S"),
    "S-factor": ("S_factor", "S-factor-certificate", "S-factor-identity", "factor"),
}
BUILD_PIN = {
    "140": ("undecic-pilot-140-build-v2.json", 667260,
            "603dd26f4254807bb3f4b92efec15854c2dfeea0510f409258c4d20df1056097"),
    "campaign": ("undecic-campaign-build-v2.json", 747088,
                 "c371bf703b0c6ca4ef7fe1002fc81aabc5163c7995cb694e1df93503926e9271"),
}
PROFILE_PIN = {
    "140": ("undecic-pilot-140-plan.md", 12838,
            "e17f91d6162152f2544f5c1d800dd5897fab65f992ed18a1c26b88c42a9125d0"),
    "campaign": ("undecic-campaign-profile.json", 46466,
                 "d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648"),
}
RETIRE_ACK = "PERMANENT_UNLINK_EXACT_VERIFIED_RAW_SET"


def load_v1():
    size = V1_PATH.lstat().st_size
    if size != 33855 or V1_PATH.is_symlink():
        raise RuntimeError("Frozen v1 source path/length changed")
    data = V1_PATH.read_bytes()
    if hashlib.sha256(data).hexdigest() != V1_SHA256:
        raise RuntimeError("Frozen v1 source SHA256 changed")
    spec = importlib.util.spec_from_file_location("undecic_retained_archive_frozen_v1", V1_PATH)
    module = importlib.util.module_from_spec(spec)
    # Execute the verified source bytes, avoiding a stale bytecode cache.
    exec(compile(data, str(V1_PATH), "exec"), module.__dict__)
    return module


v1 = load_v1()
require = v1.require


def normalized(value: dict) -> dict:
    length = value.get("bytes", value.get("byte_count"))
    require(isinstance(length, int) and not isinstance(length, bool) and length >= 0,
            "Descriptor must have a nonnegative integer byte count")
    require("bytes" not in value or "byte_count" not in value or value["bytes"] == value["byte_count"],
            "Descriptor byte-count aliases disagree")
    require(isinstance(value.get("path"), str) and isinstance(value.get("sha256"), str),
            "Descriptor path and SHA256 are required")
    require(re.fullmatch("[0-9a-f]{64}", value["sha256"]) is not None, "Invalid SHA256")
    return {"path": value["path"], "bytes": length, "sha256": value["sha256"]}


def metadata_path(path: Path) -> None:
    require(path.is_absolute() and path.is_relative_to(UNIT) and ".." not in path.parts,
            "Metadata path is outside the exact unit")
    require(path.suffix in (".json", ".md", ".py", ".cpp", ".h", ".hpp"),
            "Metadata reader refuses binary/array/object paths")
    current = UNIT
    for part in path.relative_to(UNIT).parts[:-1]:
        current /= part
        v1.existing_directory(current)


def read_metadata(ref: dict, json_document: bool = True):
    ref = normalized(ref)
    path = Path(ref["path"])
    metadata_path(path)
    require(ref["bytes"] <= METADATA_LIMIT, "Metadata exceeds the 8-MiB bound")
    actual, data = v1.small_descriptor(path, METADATA_LIMIT)
    require(actual == ref, f"Immutable metadata pin mismatch: {path}")
    return json.loads(data) if json_document else data


def descriptor(path: Path) -> dict:
    metadata_path(path)
    return v1.small_descriptor(path, METADATA_LIMIT)[0]


def pinned_argument(path: str, sha256: str) -> dict:
    result = descriptor(Path(path).absolute())
    require(result["sha256"] == sha256, f"Explicit descriptor SHA256 mismatch: {path}")
    return result


def fixed_ref(pin: tuple) -> dict:
    name, length, sha256 = pin
    return {"path": str(WORK / name), "bytes": length, "sha256": sha256}


def gate_reference(value: dict, name: str, case: str) -> dict:
    ref = normalized(value)
    require(ref["path"] == str(WORK / f"undecic-pilot-{case}-{name}.json"),
            f"Unexpected accepted metadata path: {name}")
    return ref


def validate_native(kind: str, native: dict, case: str, raw: dict) -> None:
    m, n, incoming = CASE[case]
    f = n - m
    fields = v1.FIELD[kind]
    require(native.get("status") == fields[5] and native.get("prime") == 251,
            "Native identity status/prime is not accepted")
    require(native.get("all_entries_checked") is True and native.get("nonzero_residual_count") == 0,
            "Native identity is incomplete or nonzero")
    count = m * n if kind == "B-factor" else m * f if kind == "X" else f * f
    require(native.get("checked_entries") == count, "Native complete-identity entry count differs")
    require(native[fields[1]] == raw["path"] and native[fields[2]] == raw["sha256"]
            and native[fields[3]] == raw["bytes"], "Native immutable original descriptor differs")
    if kind in ("B-factor", "S-factor"):
        rank = m if kind == "B-factor" else f - incoming
        require(native.get("factorization_verified") is True
                and native.get("rank_certified_by_full_identity") is True
                and native.get("factor_sha256_verified_before_and_after") is True
                and native.get("certified_rank") == rank,
                "Saved factor does not have its complete accepted rank identity")
    else:
        flag = "x_identity_verified" if kind == "X" else "schur_provenance_verified"
        require(native.get(flag) is True
                and native.get("all_expected_sha256_verified_before_and_after") is True,
                "X/physical-S native identity is not accepted")


def validate_future_closure(case: str, terminal: dict) -> dict:
    group = "140" if case == "140" else "campaign"
    build_ref, profile_ref = fixed_ref(BUILD_PIN[group]), fixed_ref(PROFILE_PIN[group])
    require(normalized(terminal["build_receipt"]) == build_ref
            and normalized(terminal["source_closure"]) == build_ref
            and normalized(terminal["profile"]) == profile_ref,
            "Terminal source/build/profile closure differs from the approved source family")
    build = read_metadata(build_ref)
    require(build["status"] == "source_and_build_receipt_no_case_computation",
            "Unknown build receipt schema")
    profile = read_metadata(profile_ref, json_document=case != "140")
    for ref in build["source"].values():
        read_metadata(ref, json_document=False)
    current_case = terminal["case"]
    m, n, incoming = CASE[case]
    require(current_case["label"] == case and current_case["type"] == [int(x) for x in case]
            and current_case["rows"] == m and current_case["cols"] == n
            and current_case["free_size"] == n - m and current_case["prime"] == 251
            and current_case["source_dimension"] == m + n
            and current_case["incoming_dimension"] == incoming
            and current_case["coefficient_binary_sha256"] ==
            "fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9",
            "Actual closed case constants differ from its approved profile")
    if case == "140":
        require(build["case"] == current_case
                and normalized(build["source"]["undecic-pilot-140-plan.md"]) == profile_ref,
                "140 Markdown profile/build case differs")
    else:
        row = profile["case"][case]
        require(row["output_prefix"] == f"tmp/undecic-pilot-{case}"
                and row["row_count"] == m and row["column_count"] == n
                and row["incoming_dimension"] == incoming
                and current_case["star_coordinate"] == row["star_coordinate"]
                and current_case["source_old_character"] == row["source_old_character"]
                and normalized(build["profile"]["file"]) == profile_ref
                and build["profile"]["document"] == profile,
                "Campaign profile/build closure differs")
    return {"build_receipt": build_ref, "source_closure": build_ref, "profile": profile_ref}


def closed_admission(case: str, terminal_ref: dict) -> dict:
    require(case in CASE, "Case is outside the twelve approved profiles")
    terminal_ref = gate_reference(terminal_ref, "certificate", case)
    terminal = read_metadata(terminal_ref)
    require(terminal.get("status") == "accepted_complete_physical_undecic_pilot"
            and terminal.get("accepted") is True and terminal.get("type") == case,
            "Terminal case certificate is not actually accepted")
    m, n, incoming = CASE[case]
    f = n - m
    require(terminal["shape"]["B"] == [m, n] and terminal["shape"]["X"] == [m, f]
            and terminal["shape"]["S"] == [f, f]
            and terminal["certified_rank"]["B"] == m
            and terminal["certified_rank"]["S"] == f - incoming
            and terminal["certified_rank"]["wall"] == m + n - incoming
            and terminal["certified_nullity"]["wall"] == incoming,
            "Terminal measured dimensions/rank/nullity differ from the closed profile")
    legacy = case in v1.CLOSED
    if legacy:
        length, sha256 = v1.CLOSED[case]
        require(terminal_ref["bytes"] == length and terminal_ref["sha256"] == sha256,
                "Legacy terminal certificate differs from frozen v1 authority")
        authority = {"frozen_v1": descriptor(V1_PATH),
                     "source_build_profile_binding": "embedded in the frozen accepted gate certificate bytes"}
    else:
        require(terminal["case_id"] == case, "Terminal case_id mismatch")
        authority = validate_future_closure(case, terminal)
    artifact, accepted_gate = {}, {}
    for kind in KINDS:
        gate_label, gate_name, native_name, data_key = GATE[kind]
        gate_ref = gate_reference(terminal["certificate"][gate_name], gate_name, case)
        native_ref = gate_reference(terminal["certificate"][native_name], native_name, case)
        gate, native = read_metadata(gate_ref), read_metadata(native_ref)
        require(gate.get("accepted") is True and gate.get("status") == "accepted"
                and gate.get("failure") is None, f"Gate is not actually PASS: {gate_name}")
        identity_key, path_key, hash_key, bytes_key, suffix, _ = v1.FIELD[kind]
        expected_bytes = 4 * m * n if kind == "B-factor" else 4 * m * f if kind == "X" else 4 * f * f
        raw = {"path": str(UNIT / f"tmp/undecic-pilot-{case}-{suffix}"),
               "bytes": expected_bytes, "sha256": native[hash_key]}
        normalized(raw)
        validate_native(kind, native, case, raw)
        item = {"artifact": f"{case}-{kind}", "closed_case": case, "original": raw,
                "logical_alias": [raw["path"]], "accepted_certificate": terminal_ref,
                "accepted_identity": native_ref,
                "identity_field": {"path": path_key, "sha256": hash_key, "bytes": bytes_key}}
        if legacy:
            require(item == v1.accepted_artifact(f"{case}-{kind}"),
                    "Legacy artifact differs from the immutable v1 allowlist")
        else:
            require(gate["case"] == terminal["case"]
                    and normalized(gate["build_receipt"]) == authority["build_receipt"]
                    and normalized(gate["native_result"]) == native_ref
                    and normalized(gate["data"][data_key]) == raw,
                    "Actual gate data/native/build closure disagrees with terminal admission")
        stage_ref = normalized(gate["stage_record"] if "stage_record" in gate else gate["stage"])
        launch_ref = normalized(gate["launch"])
        stage, launch = read_metadata(stage_ref), read_metadata(launch_ref)
        require(stage.get("status") == "completed" and stage.get("failure") is None,
                "Gate stage did not complete successfully")
        require(normalized(stage["launch"]) == launch_ref, "Stage/launch reference differs")
        if not legacy:
            require(stage.get("accepted") is True
                    and normalized(stage["build_receipt"]) == authority["build_receipt"]
                    and normalized(launch["build_receipt"]) == authority["build_receipt"]
                    and stage["case"] == terminal["case"] and launch["case"] == terminal["case"],
                    "Actual stage/launch PASS and source closure differ")
        artifact[kind] = item
        accepted_gate[gate_label] = {"certificate": gate_ref, "identity": native_ref,
                                    "stage_record": stage_ref, "launch": launch_ref}
    return {"schema_version": 2, "status": "closed_case_archive_admission",
            "case_id": case, "family": "frozen_v1" if legacy else "closed_profile",
            "terminal_certificate": terminal_ref, "authority": authority,
            "accepted_gate": accepted_gate, "artifact": artifact,
            "adapter_source": descriptor(SOURCE),
            "scope": "copy eligibility only; no numerical replay, automatic restoration, or retirement authorization"}


def load_admission(ref: dict) -> tuple[dict, dict]:
    ref = normalized(ref)
    document = read_metadata(ref)
    require(document.get("schema_version") == 2
            and document.get("status") == "closed_case_archive_admission", "Unknown admission schema")
    expected = closed_admission(document["case_id"], document["terminal_certificate"])
    require(document == expected, "Admission differs from the pinned complete accepted closure")
    return document, ref


def selected(admission: dict, artifact_id: str) -> dict:
    case, kind = artifact_id.split("-", 1)
    require(case == admission["case_id"] and kind in KINDS, "Artifact is outside this admission")
    return admission["artifact"][kind]


def validate_copy(ref: dict, artifact: dict, admission_ref: dict) -> tuple[dict, dict]:
    ref = normalized(ref)
    path = Path(ref["path"])
    require(path.parent == v1.CATALOG_ROOT and path.name.endswith(".verified.json"),
            "Copy receipt must be an immutable verified catalog record")
    receipt = read_metadata(ref)
    require(receipt.get("action") == "copy" and receipt.get("status") == "verified_copy_original_retained"
            and receipt["artifact"] == artifact, "Copy receipt is not verified for this exact artifact")
    operation_id = receipt["operation_id"]
    require(re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}", operation_id) is not None
            and path.name == f"{operation_id}.verified.json", "Copy operation/path mismatch")
    require(not os.path.lexists(v1.CATALOG_ROOT / f"{operation_id}.failed.json"),
            "A copy failure receipt exists")
    producer = normalized(receipt["supervisor"])
    if producer == descriptor(V1_PATH):
        require(receipt["schema_version"] == 1 and artifact["closed_case"] in v1.CLOSED,
                "Unexpected v1 receipt scope")
    else:
        require(producer == descriptor(SOURCE) and receipt["schema_version"] == 2
                and normalized(receipt["admission"]) == admission_ref
                and normalized(receipt["frozen_v1"]) == descriptor(V1_PATH),
                "V2 copy source/admission pin differs")
    codec = receipt["codec"]
    require(all(codec.get(k) == v1.CODEC[k] for k in ("path", "bytes", "sha256", "version"))
            and codec["compress_flag"] == v1.COMPRESS_FLAG
            and codec["decompress_flag"] == v1.DECOMPRESS_FLAG,
            "Copy codec or flags differ from the accepted lossless contract")
    raw = artifact["original"]
    v1.compare_raw(receipt["compression"]["input"], raw, "Accepted compression input")
    v1.compare_raw(receipt["independent_decompression"]["output"], raw, "Accepted independent round trip")
    compressed = normalized(receipt["compressed_object"])
    require(compressed["path"] == str(v1.OBJECT_ROOT / f"{raw['sha256']}.zst")
            and 0 < compressed["bytes"] <= raw["bytes"] + v1.OUTPUT_ALLOWANCE,
            "Compressed mapping/quota differs")
    expected = {k: compressed[k] for k in ("bytes", "sha256")}
    require(receipt["compression"]["output"] == expected
            and receipt["independent_decompression"]["input"] == expected
            and receipt["compression"]["exit_code"] == 0
            and receipt["independent_decompression"]["exit_code"] == 0,
            "Completed compressed-object or codec-success comparison differs")
    require(receipt["original_stat_before"] == receipt["original_stat_after"],
            "Copy did not retain the unchanged original")
    return receipt, ref


def root_go(ref: dict, operation_id: str | None = None) -> tuple[dict, list]:
    document = read_metadata(ref)
    require(document.get("schema_version") == 2
            and document.get("action") == "retire_verified_original_set"
            and document.get("authorization") == RETIRE_ACK
            and document.get("authorizer") == "root"
            and document.get("verify_compressed_sha256_before_unlink") is True
            and normalized(document["adapter_source"]) == descriptor(SOURCE),
            "Exact root-GO retirement contract is missing")
    require(re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}", document["operation_id"]) is not None,
            "Invalid root-GO operation ID")
    if operation_id is not None:
        require(document["operation_id"] == operation_id, "Root-GO names a different operation")
    require(isinstance(document["member"], list) and 1 <= len(document["member"]) <= 48,
            "Retirement must name an explicit bounded nonempty raw set")
    members, seen = [], set()
    for member in document["member"]:
        admission, admission_ref = load_admission(member["admission"])
        artifact = selected(admission, member["artifact"])
        require(normalized(member["original"]) == artifact["original"],
                "Root-GO original descriptor differs from accepted closure")
        require(artifact["original"]["path"] not in seen, "Duplicate original in root-GO set")
        seen.add(artifact["original"]["path"])
        receipt, copy_ref = validate_copy(member["copy_receipt"], artifact, admission_ref)
        raw_path, compressed_path = Path(artifact["original"]["path"]), Path(receipt["compressed_object"]["path"])
        raw_stat, object_stat = v1.regular_stat(raw_path), v1.regular_stat(compressed_path)
        require(raw_stat == receipt["original_stat_after"], "Original fingerprint changed since verified copy")
        require(object_stat["bytes"] == receipt["compressed_object"]["bytes"], "Compressed object length changed")
        members.append({"artifact": artifact, "admission": admission_ref, "copy_receipt": copy_ref,
                        "original_stat": raw_stat, "compressed_object": normalized(receipt["compressed_object"]),
                        "object_stat": object_stat})
    return document, members


def no_other_holder(path: Path) -> dict:
    import shutil
    executable = shutil.which("lsof")
    require(executable is not None, "lsof is required")
    result = subprocess.run([executable, "-F", "p", "--", str(path)],
                            capture_output=True, timeout=10, text=True)
    require(result.returncode in (0, 1), "lsof failed")
    holders = {int(line[1:]) for line in result.stdout.splitlines() if line.startswith("p")}
    require(not (holders - {os.getpid()}), f"Another process holds {path}: {sorted(holders)}")
    return {"path": str(path), "own_pid_ignored": os.getpid(), "other_holder_count": 0}


def hash_compressed(fd: int, expected: dict, guard) -> dict:
    count, digest = 0, hashlib.sha256()
    while True:
        guard.check()
        chunk = os.read(fd, v1.CHUNK)
        if not chunk:
            break
        count += len(chunk)
        require(count <= expected["bytes"], "Compressed object grew beyond pinned length")
        digest.update(chunk)
    result = {"bytes": count, "sha256": digest.hexdigest()}
    require(result == {k: expected[k] for k in ("bytes", "sha256")},
            "Current compressed object fails its immutable verified-copy SHA256/count")
    return result


def close_handle(handle: dict, key: str) -> None:
    """Keep the descriptor ledger consistent if a handled signal arrives."""
    blocked = {signal.SIGALRM, signal.SIGINT, signal.SIGTERM}
    old_mask = signal.pthread_sigmask(signal.SIG_BLOCK, blocked)
    try:
        fd = handle[key]
        if fd is not None:
            os.close(fd)
            handle[key] = None
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, old_mask)


def retire(args, guard, record: dict) -> None:
    go_ref = pinned_argument(args.root_go, args.root_go_sha256)
    go, members = root_go(go_ref, args.operation_id)
    record.update(root_go=go_ref, exact_member=members, unlinked_member=[],
                  metadata_and_compressed_objects_preserved=True, unlink_is_permanent=True)
    require(args.confirm_permanent_raw_unlink == RETIRE_ACK, "Explicit permanent-unlink acknowledgement missing")
    directory_fd, handles = None, []
    try:
        directory_fd = os.open(UNIT / "tmp", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        for index, member in enumerate(members):
            guard.check(force=True)
            raw = Path(member["artifact"]["original"]["path"])
            obj = Path(member["compressed_object"]["path"])
            require(raw.parent == UNIT / "tmp" and obj.parent == v1.OBJECT_ROOT,
                    "Retirement path escaped its fixed parent")
            member["raw_holder_check"] = no_other_holder(raw)
            member["object_holder_check"] = no_other_holder(obj)
            raw_fd, object_fd = v1.open_read(raw), None
            handles.append({"raw": raw_fd, "object": None})
            fcntl.flock(raw_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            v1.same_file(raw, raw_fd, member["original_stat"])
            require(v1.fingerprint(os.stat(raw.name, dir_fd=directory_fd, follow_symlinks=False))
                    == member["original_stat"], "Raw directory entry differs")
            object_fd = v1.open_read(obj)
            handles[-1]["object"] = object_fd
            fcntl.flock(object_fd, fcntl.LOCK_SH | fcntl.LOCK_NB)
            v1.same_file(obj, object_fd, member["object_stat"])
            member["current_object_hash"] = hash_compressed(object_fd, member["compressed_object"], guard)
            v1.same_file(obj, object_fd, member["object_stat"])
            member["raw_link_count_before"] = os.fstat(raw_fd).st_nlink
            for suffix in ("intent", "retired"):
                require(not os.path.lexists(v1.CATALOG_ROOT / f"{args.operation_id}.{index:02d}.{suffix}.json"),
                        "Per-member transition receipt already exists")
        # Recheck the entire set after all object hashes, before the first unlink.
        for member, handle in zip(members, handles):
            no_other_holder(Path(member["artifact"]["original"]["path"]))
            v1.same_file(Path(member["artifact"]["original"]["path"]), handle["raw"], member["original_stat"])
            v1.same_file(Path(member["compressed_object"]["path"]), handle["object"], member["object_stat"])
        guard.check(force=True)
        record["physical_free_before_unlink_bytes"] = v1.free_bytes(UNIT)
        preflight = v1.CATALOG_ROOT / f"{args.operation_id}.preflight.json"
        record["preflight_receipt"] = v1.exclusive_json(
            preflight, {"schema_version": 2, "status": "complete_set_verified_before_any_unlink",
                        "operation_id": args.operation_id, "root_go": go_ref, "member": members,
                        "physical_free_bytes": record["physical_free_before_unlink_bytes"]})
        for index, (member, handle) in enumerate(zip(members, handles)):
            raw = Path(member["artifact"]["original"]["path"])
            obj = Path(member["compressed_object"]["path"])
            guard.check(force=True)
            no_other_holder(raw)
            v1.same_file(raw, handle["raw"], member["original_stat"])
            v1.same_file(obj, handle["object"], member["object_stat"])
            intent_ref = v1.exclusive_json(
                v1.CATALOG_ROOT / f"{args.operation_id}.{index:02d}.intent.json",
                {"schema_version": 2, "status": "intent_to_unlink_exact_verified_raw_path",
                 "operation_id": args.operation_id, "root_go": go_ref, "member": member,
                 "preflight_receipt": record["preflight_receipt"]})
            guard.check(force=True)
            require(v1.fingerprint(os.stat(raw.name, dir_fd=directory_fd, follow_symlinks=False))
                    == member["original_stat"], "Raw entry changed immediately before unlink")
            # A handled signal cannot fall between unlink and the in-memory ledger.
            old_mask = signal.pthread_sigmask(
                signal.SIG_BLOCK, {signal.SIGALRM, signal.SIGINT, signal.SIGTERM})
            try:
                os.unlink(raw.name, dir_fd=directory_fd)
                record["unlinked_member"].append({"artifact": member["artifact"]["artifact"],
                                                 "original": member["artifact"]["original"],
                                                 "intent_receipt": intent_ref})
            finally:
                signal.pthread_sigmask(signal.SIG_SETMASK, old_mask)
            os.fsync(directory_fd)
            close_handle(handle, "raw")
            after = v1.free_bytes(UNIT)
            transition = {"schema_version": 2, "status": "exact_raw_path_unlinked",
                          "operation_id": args.operation_id, "original": member["artifact"]["original"],
                          "compressed_object": member["compressed_object"], "root_go": go_ref,
                          "intent_receipt": intent_ref, "raw_fd_closed_before_free_sample": True,
                          "physical_free_after_member_bytes": after, "completed_utc": v1.utc()}
            v1.exclusive_json(v1.CATALOG_ROOT / f"{args.operation_id}.{index:02d}.retired.json", transition)
        require(all(handle["raw"] is None for handle in handles), "A retired raw descriptor remains open")
        record["physical_free_after_all_raw_fds_closed_bytes"] = v1.free_bytes(UNIT)
        record["observed_physical_free_delta_bytes"] = (
            record["physical_free_after_all_raw_fds_closed_bytes"] - record["physical_free_before_unlink_bytes"])
        record["nominal_raw_bytes_unlinked"] = sum(item["original"]["bytes"] for item in record["unlinked_member"])
        record["status"] = "exact_verified_raw_set_retired"
        record["free_delta_is_observation_not_nominal_reclamation_guarantee"] = True
    finally:
        # On partial failure, close every unlinked descriptor before recording free space.
        for handle in handles:
            for key in ("raw", "object"):
                close_handle(handle, key)
        if directory_fd is not None:
            os.close(directory_fd)
        record["physical_free_after_all_stage_fds_closed_bytes"] = v1.free_bytes(UNIT)
        record["unlinked_member_count"] = len(record["unlinked_member"])
        record["other_raw_members_preserved"] = len(record["unlinked_member"]) != len(members)
        record["no_automatic_rollback_or_retry"] = True


def execute_stage(args) -> dict:
    require(args.assert_unit_idle, "Root must attest that the unit has no active numerical job/writer/consumer")
    require(re.fullmatch("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}", args.operation_id) is not None,
            "Invalid operation ID")
    guard, old_handlers = v1.StageGuard(), {}

    def interrupted(signum, frame):
        raise v1.Refusal(f"Whole stage interrupted by signal {signum}")

    for signum in (signal.SIGALRM, signal.SIGINT, signal.SIGTERM):
        old_handlers[signum] = signal.signal(signum, interrupted)
    signal.setitimer(signal.ITIMER_REAL, v1.SECONDS)
    record = {"schema_version": 2, "action": args.command, "operation_id": args.operation_id,
              "started_utc": v1.utc(), "caller_attested_unit_idle": True,
              "no_automatic_retry": True, "frozen_v1": descriptor(V1_PATH),
              "unlinked_member": [], "all_archive_and_evidence_files_preserved": True}
    started, lock_fd = False, None
    try:
        own_ref = descriptor(SOURCE)
        require(own_ref["sha256"] == args.expect_source_sha256, "Explicit v2 source pin mismatch")
        record["supervisor"] = own_ref
        v1.ensure_directory(v1.CATALOG_ROOT)
        v1.ensure_directory(v1.OBJECT_ROOT)
        lock = v1.CATALOG_ROOT / "supervisor.lock"
        try:
            lock_fd = os.open(lock, os.O_RDWR | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
            os.fsync(lock_fd)
            v1.fsync_directory(v1.CATALOG_ROOT)
        except FileExistsError:
            lock_fd = os.open(lock, os.O_RDWR | os.O_NOFOLLOW)
        require(stat.S_ISREG(os.fstat(lock_fd).st_mode), "Supervisor lock is not regular")
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        guard.check(force=True)
        require(not any(v1.CATALOG_ROOT.glob(f"{args.operation_id}.*.json")),
                "Operation ID already has immutable evidence; retry is forbidden")
        v1.exclusive_json(v1.CATALOG_ROOT / f"{args.operation_id}.started.json",
                          {**record, "status": "started", "resource": guard.record()})
        started = True
        if args.command == "retire":
            retire(args, guard, record)
        else:
            admission_ref = pinned_argument(args.admission, args.admission_sha256)
            admission, admission_ref = load_admission(admission_ref)
            artifact = selected(admission, args.artifact)
            record.update(admission=admission_ref, artifact=artifact, codec=v1.codec_descriptor())
            if args.command == "copy":
                v1.operation_copy(artifact, args.operation_id, guard, record)
            else:
                receipt_ref = pinned_argument(args.receipt, args.receipt_sha256)
                validate_copy(receipt_ref, artifact, admission_ref)
                v1.operation_restore(artifact, args, guard, record)
        guard.check(force=True)
        record.update(completed_utc=v1.utc(), resource=guard.record())
        receipt = v1.exclusive_json(v1.CATALOG_ROOT / f"{args.operation_id}.verified.json", record)
        signal.setitimer(signal.ITIMER_REAL, 0)
        return {"status": record["status"], "receipt": receipt, "resource": guard.record()}
    except BaseException as error:
        signal.setitimer(signal.ITIMER_REAL, 0)
        guard.terminate()
        record.update(status="failed_no_retry", failure=str(error), failed_utc=v1.utc(), resource=guard.record())
        if started:
            try:
                v1.exclusive_json(v1.CATALOG_ROOT / f"{args.operation_id}.failed.json", record)
            except Exception as receipt_error:
                print(f"Failure receipt could not be written: {receipt_error}", file=sys.stderr)
        raise
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
        if lock_fd is not None:
            os.close(lock_fd)


def write_small_output(args, value: dict) -> dict:
    if args.output:
        path = Path(args.output).absolute()
        require(path.parent == WORK and path.name.startswith("undecic-retained-archive-v2-")
                and path.suffix == ".json", "Output must be a new work/undecic-retained-archive-v2-*.json")
        return {"document": value, "output": v1.exclusive_json(path, value)}
    return value


def metadata_command(args) -> dict:
    if args.command == "schema":
        return {
            "admission": "Use admit with the explicit actual terminal certificate SHA256; output is deterministic.",
            "root_go": {
                "schema_version": 2, "action": "retire_verified_original_set",
                "authorization": RETIRE_ACK, "authorizer": "root", "operation_id": "<unused-operation-id>",
                "adapter_source": {"path": str(SOURCE), "bytes": "<source-bytes>", "sha256": "<source-sha256>"},
                "verify_compressed_sha256_before_unlink": True,
                "member": [{"admission": {"path": "<admission-path>", "bytes": "<bytes>", "sha256": "<sha256>"},
                            "artifact": "<case>-<kind>",
                            "original": {"path": "<exact-raw-path>", "bytes": "<bytes>", "sha256": "<sha256>"},
                            "copy_receipt": {"path": "<verified-copy-path>", "bytes": "<bytes>", "sha256": "<sha256>"}}],
            },
            "retirement": "Permanent exact raw-path unlink only after whole-set verification; never Trash or blanket deletion.",
            "metadata_bound_bytes": METADATA_LIMIT, "frozen_v1_sha256": V1_SHA256,
        }
    if args.command == "admit":
        terminal = pinned_argument(str(WORK / f"undecic-pilot-{args.case}-certificate.json"),
                                   args.terminal_sha256)
        return write_small_output(args, closed_admission(args.case, terminal))
    if args.command == "retirement-plan":
        go_ref = pinned_argument(args.root_go, args.root_go_sha256)
        go, members = root_go(go_ref)
        return write_small_output(args, {
            "status": "metadata_only_retirement_plan_no_unlink_authorization",
            "root_go": go_ref, "operation_id": go["operation_id"], "member": members,
            "compressed_object_rehash_required_during_explicit_stage": True,
            "original_array_read": False, "compressed_object_read": False,
            "free_bytes_snapshot": v1.free_bytes(UNIT), "no_savings_assumed": True})
    admission_ref = pinned_argument(args.admission, args.admission_sha256)
    admission, admission_ref = load_admission(admission_ref)
    items = []
    for kind, item in admission["artifact"].items():
        raw = item["original"]
        path = Path(raw["path"])
        observed = v1.regular_stat(path) if os.path.lexists(path) else None
        items.append({"artifact": item, "original_stat": observed,
                      "raw_present": observed is not None and observed["bytes"] == raw["bytes"],
                      "copy_output_quota_bytes": raw["bytes"] + v1.OUTPUT_ALLOWANCE,
                      "copy_required_free_bytes": raw["bytes"] + v1.OUTPUT_ALLOWANCE +
                      v1.FREE_RESERVE + v1.RECEIPT_ALLOWANCE,
                      "restore_required_free_bytes": raw["bytes"] + v1.FREE_RESERVE + v1.RECEIPT_ALLOWANCE})
    return write_small_output(args, {"status": "metadata_only_plan", "admission": admission_ref,
                                    "artifact": items, "original_array_read": False,
                                    "compressed_object_read": False, "free_bytes_snapshot": v1.free_bytes(UNIT)})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("schema", help="print admission/root-GO contract; no data operation")
    admit = sub.add_parser("admit", help="derive admission from actual closed-case metadata only")
    admit.add_argument("--case", choices=list(CASE), required=True)
    admit.add_argument("--terminal-sha256", required=True)
    admit.add_argument("--output")
    for command in ("plan", "copy", "restore"):
        child = sub.add_parser(command, help="metadata only" if command == "plan" else "one explicit heavy stage")
        child.add_argument("--admission", required=True)
        child.add_argument("--admission-sha256", required=True)
        if command == "plan":
            child.add_argument("--output")
        else:
            child.add_argument("--artifact", required=True)
        if command == "restore":
            child.add_argument("--receipt", required=True)
            child.add_argument("--receipt-sha256", required=True)
    for command in ("retirement-plan", "retire"):
        child = sub.add_parser(command, help="stat/metadata only" if command == "retirement-plan"
                               else "explicit permanent unlink of exactly the root-GO raw set")
        child.add_argument("--root-go", required=True)
        child.add_argument("--root-go-sha256", required=True)
        if command == "retirement-plan":
            child.add_argument("--output")
        else:
            child.add_argument("--confirm-permanent-raw-unlink", choices=[RETIRE_ACK], required=True)
    for command in ("copy", "restore", "retire"):
        child = sub.choices[command]
        child.add_argument("--operation-id", required=True)
        child.add_argument("--expect-source-sha256", required=True)
        child.add_argument("--assert-unit-idle", action="store_true", required=True)
    args = parser.parse_args()
    try:
        result = execute_stage(args) if args.command in ("copy", "restore", "retire") else metadata_command(args)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (Exception, KeyboardInterrupt) as error:
        print(json.dumps({"status": "refused_or_failed", "error": str(error)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
