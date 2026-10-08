"""Independent septic27 retained-H orchestration, using only the Python stdlib.

Run with uv run. --contract counts characters only; --build-only compiles and
checks the arithmetic contract only. Physical execution is a separate operation
requiring root authorization and a root-supplied minimal FULL_PASS H manifest.
This wrapper does not import author code or read author Gram/determinant values.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil
import stat
import subprocess
import sys
import tempfile
import time


HERE = Path(__file__).resolve().parent
STEM = "strong-septic27-sl2-degree-ten-independent"
PRIME = 65521
COEFFICIENT_NAME = "strong-septic27-sl2-candidate-artifact/coefficient.txt"
COEFFICIENT_TEXT_SHA256 = "95ad9bda2359660bfcdb360b271d26a6cdfcb12054ef847bcf222782b2111798"
COEFFICIENT_VECTOR_SHA256 = "774d71596a41d574670bbd49395d9a48eac0f40bfd602ac4e7fb164cc64dc327"
FIXED_INPUT = {
    COEFFICIENT_NAME: COEFFICIENT_TEXT_SHA256,
    "strong-septic27-sl2-candidate.md": "fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b",
    "strong-septic27-sl2-incoming-independent.md": "a694bb823da70aa6510bc7880e5adf162c8d52b325d48ce50006942fda5ebf6f",
    "strong-septic27-sl2-incoming-independent-review.md": "bca6d22905eb30ead4a73dd9965a4a94d252737cf82d6c8dd0d8d66c205803fd",
    "strong-septic27-sl2-degree-ten-plan.md": "6fb2429488b2ccd7b086b76d50b7504609af12b5f34a6b4096b0c5b884513585",
    "strong-septic27-sl2-degree-ten-feasibility.md": "404f6e247fa0644da32d2a4397c6517bc90708aac37808a32526d4a0dc348964",
}
PLAN_NAME = (STEM + "-plan.md",)
SOURCE_NAME = (STEM + ".cpp", STEM + "-arithmetic.hpp", STEM + ".py")
KEEP_SUFFIX = ("-source-mask.bin", "-raising-target-mask.bin", "-gram-upper.bin", "-result.json")
SCRATCH_SUFFIX = ("-coefficient.bin", "-raising.csr", "-kernel.csr", "-image.bin", "-gram-full.bin")
ORDERING = {
    "storage": "column-major uint32 little-endian",
    "rows": "lexicographic increasing ten-tuples with index sum 130-spin",
}
FLAGS = ["-std=c++20", "-O3", "-fno-fast-math", "-ffp-contract=off", "-pthread", "-Wall", "-Wextra", "-Wpedantic", "-Werror"]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def canonical_json(value: object) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def identity(info: os.stat_result) -> dict:
    return {"device": info.st_dev, "inode": info.st_ino, "bytes": info.st_size,
            "mtime_ns": info.st_mtime_ns, "ctime_ns": info.st_ctime_ns}


def file_binding(path: Path, *, snapshot: bool = False) -> tuple[dict, bytes | None]:
    """Hash an original regular file without copying it; detect concurrent writes."""
    path = path.resolve(strict=True)
    before = path.stat()
    require(stat.S_ISREG(before.st_mode), "not a regular file: " + str(path))
    require(not snapshot or before.st_size <= 64 * 1024 * 1024, "JSON input exceeds metadata bound")
    digest = hashlib.sha256()
    chunks = [] if snapshot else None
    with path.open("rb") as stream:
        require(identity(os.fstat(stream.fileno())) == identity(before), "file replaced before read")
        while chunk := stream.read(4 * 1024 * 1024):
            digest.update(chunk)
            if chunks is not None:
                chunks.append(chunk)
        require(identity(os.fstat(stream.fileno())) == identity(before), "file changed during read")
    require(identity(path.stat()) == identity(before), "file replaced during read")
    return {"path": str(path), "sha256": digest.hexdigest(), **identity(before)}, (b"".join(chunks) if chunks is not None else None)


def unchanged(binding: dict) -> None:
    actual, _ = file_binding(Path(binding["path"]))
    require(actual == binding, "bound file changed: " + binding["path"])


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    value = {}
    for key, item in pairs:
        require(key not in value, "duplicate JSON key: " + key)
        value[key] = item
    return value


def finite_float(value: str) -> float:
    number = float(value)
    require(math.isfinite(number), "nonfinite JSON float: " + value)
    return number


def read_json(path: Path) -> tuple[dict, dict]:
    binding, data = file_binding(path, snapshot=True)
    value = json.loads(data, object_pairs_hook=unique_object, parse_float=finite_float,
                       parse_constant=lambda x: require(False, "nonfinite JSON constant: " + x))
    require(type(value) is dict, "JSON root must be an object")
    return value, binding


def write_json(path: Path, value: object) -> None:
    payload = (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()
    temporary = path.with_name(path.name + ".tmp")
    created = None
    try:
        with temporary.open("xb") as stream:
            info = os.fstat(stream.fileno())
            created = (info.st_dev, info.st_ino)
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except BaseException:
        if created is not None:
            try:
                info = temporary.lstat()
                if stat.S_ISREG(info.st_mode) and (info.st_dev, info.st_ino) == created:
                    temporary.unlink()
            except FileNotFoundError:
                pass
        raise


def character_contract() -> dict:
    """Integer subset-sum DP; no exterior basis, coefficient, or physical map."""
    limit = 260
    dp = [[0] * (limit + 1) for _ in range(11)]
    dp[0][0] = 1
    for orbital in range(27):
        for degree in range(min(10, orbital + 1), 0, -1):
            for total in range(limit, orbital - 1, -1):
                dp[degree][total] += dp[degree - 1][total - orbital]

    def weight(degree: int, spin: int) -> int:
        total = 13 * degree - spin
        return dp[degree][total] if 0 <= total <= limit else 0

    rows = []
    for spin in range(86):
        w = weight(10, spin)
        m = w - weight(10, spin + 1)
        b = weight(3, spin) - weight(3, spin + 1)
        require(m >= b >= 0, "negative independent quotient multiplicity")
        rows.append({"spin": spin, "w_j": w, "m10_j": m, "b_j": b,
                     "n_j": m - b, "raising_width": weight(10, spin + 1)})
    active = [row for row in reversed(rows) if row["n_j"]]
    require([row["spin"] for row in active] == [85, *range(83, -1, -1)], "active-spin DP mismatch")
    total = {
        "active_blocks": len(active), "n_sum": sum(r["n_j"] for r in rows),
        "weighted_n_sum": sum((2 * r["spin"] + 1) * r["n_j"] for r in rows),
        "b_sum": sum(r["b_j"] for r in rows),
        "weighted_b_sum": sum((2 * r["spin"] + 1) * r["b_j"] for r in rows),
        "max_w": max(r["w_j"] for r in rows), "max_n": max(r["n_j"] for r in rows),
        "H_entries": sum(r["w_j"] * r["n_j"] for r in active),
        "Gram_entries": sum(r["n_j"] ** 2 for r in active),
        "Gram_triangle_entries": sum(r["n_j"] * (r["n_j"] + 1) // 2 for r in active),
    }
    expected = {"active_blocks": 85, "n_sum": 165736, "weighted_n_sum": 8433360,
                "b_sum": 85, "weighted_b_sum": 2925, "max_w": 165821, "max_n": 4976,
                "H_entries": 14041567823, "Gram_entries": 605626730,
                "Gram_triangle_entries": 302896233}
    require(total == expected, "independent character total mismatch")
    for degree in (3, 7, 10):
        require(sum(dp[degree]) == math.comb(27, degree), "DP binomial dimension mismatch")
        require(sum((2 * j + 1) * (weight(degree, j) - weight(degree, j + 1))
                    for j in range(86)) == math.comb(27, degree), "DP weighted decomposition mismatch")
    require(weight(7, 0) == 19138 and weight(7, 0) - weight(7, 1) == 35, "coefficient character mismatch")
    require(rows[84]["w_j"] == 1 and rows[84]["m10_j"] == 0, "inactive adjacent-weight mismatch")
    return {"schema": "septic27-degree-ten-independent-character-v1", "prime": PRIME,
            "dimension": 27, "degree": 10, "row": rows, "block": active, "total": total}


def input_binding() -> dict:
    result = {}
    for name in (*FIXED_INPUT, *PLAN_NAME):
        binding, _ = file_binding(HERE / name)
        if name in FIXED_INPUT:
            require(binding["sha256"] == FIXED_INPUT[name], "accepted input hash mismatch: " + name)
        result[name] = binding
    return result


def source_binding() -> dict:
    return {name: file_binding(HERE / name)[0] for name in SOURCE_NAME}


def check_bindings(bindings: dict) -> None:
    for binding in bindings.values():
        unchanged(binding)


def build(directory: Path) -> None:
    character = character_contract()
    inputs, sources = input_binding(), source_binding()
    directory = directory.resolve()
    directory.mkdir(mode=0o700, parents=True, exist_ok=False)
    compiler = shutil.which("clang++")
    require(compiler is not None, "clang++ is required")
    executable = directory / "independent-verifier"
    assembly = directory / "independent-verifier.s"
    command = [compiler, *FLAGS, str(HERE / (STEM + ".cpp")), "-o", str(executable)]
    assembly_command = [compiler, *FLAGS, "-S", str(HERE / (STEM + ".cpp")), "-o", str(assembly)]
    started = time.monotonic()
    record = {"schema": "septic27-degree-ten-independent-build-v1", "status": "BUILDING",
              "physical_execution": False, "source": sources, "input": inputs,
              "character": character, "character_sha256": hashlib.sha256(canonical_json(character)).hexdigest(),
              "compile_command": command, "assembly_command": assembly_command,
              "platform": platform.platform(), "machine": platform.machine()}
    result_file = directory / "build.json"
    write_json(result_file, record)
    try:
        compiler_binding, _ = file_binding(Path(compiler))
        record["compiler"] = compiler_binding
        record["compiler_version"] = subprocess.run([compiler, "--version"], text=True, capture_output=True, check=True).stdout
        with (directory / "compile.log").open("x") as log:
            subprocess.run(command, text=True, stdout=log, stderr=subprocess.STDOUT, check=True)
            subprocess.run(assembly_command, text=True, stdout=log, stderr=subprocess.STDOUT, check=True)
        contract = subprocess.run([str(executable), "--contract"], text=True, capture_output=True, check=True)
        (directory / "contract.log").write_text(contract.stdout + contract.stderr)
        arithmetic = json.loads(contract.stdout, object_pairs_hook=unique_object, parse_float=finite_float,
                                parse_constant=lambda x: require(False, "nonfinite contract constant: " + x))
        require(type(arithmetic) is dict, "arithmetic contract must be an object")
        require(arithmetic.get("binary64_bits") == 53 and arithmetic.get("little_endian") is True
                and arithmetic.get("round_to_nearest") is True, "arithmetic contract mismatch")
        assembly_text = assembly.read_text()
        if platform.machine() == "arm64":
            require("fmla.2d" in assembly_text or ("fmla" in assembly_text and ".2d" in assembly_text), "full-binary64 NEON FMA absent")
        record["arithmetic_contract"] = arithmetic
        record["executable"] = file_binding(executable)[0]
        record["assembly"] = file_binding(assembly)[0]
        record["compile_log"] = file_binding(directory / "compile.log")[0]
        record["contract_log"] = file_binding(directory / "contract.log")[0]
        check_bindings(inputs)
        check_bindings(sources)
        unchanged(compiler_binding)
        record["status"] = "BUILD_CONTRACT_PASS"
    except BaseException as error:
        record["status"] = "STOPPED: " + str(error)
        raise
    finally:
        record["elapsed_seconds"] = time.monotonic() - started
        write_json(result_file, record)
    print(json.dumps({"build_record": str(result_file), "sha256": file_binding(result_file)[0]["sha256"],
                      "status": record["status"], "physical_execution": False}), flush=True)


def exact_keys(value: dict, expected: tuple[str, ...], what: str) -> None:
    require(type(value) is dict and set(value) == set(expected), what + " field mismatch")


def valid_digest(value: object) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(c in "0123456789abcdef" for c in value)


def manifest_contract(manifest: dict, base: Path, blocks: list[dict], output: Path) -> tuple[list[dict], dict]:
    exact_keys(manifest, ("schema", "prime", "coefficient_text_sha256", "coefficient_vector_sha256", "author_execution", "ordering", "H"), "minimal H manifest")
    require(manifest["schema"] == "septic27-degree-ten-retained-H-v1" and type(manifest["prime"]) is int
            and manifest["prime"] == PRIME, "H manifest schema/prime mismatch")
    require(manifest["coefficient_text_sha256"] == COEFFICIENT_TEXT_SHA256
            and manifest["coefficient_vector_sha256"] == COEFFICIENT_VECTOR_SHA256, "H manifest fixed coefficient mismatch")
    require(manifest["ordering"] == ORDERING, "H manifest ordering mismatch")
    author = manifest["author_execution"]
    exact_keys(author, ("path", "sha256", "status"), "author execution binding")
    require(author["status"] == "FULL_PASS" and valid_digest(author["sha256"]), "root-supplied manifest lacks author FULL_PASS attestation")
    require(isinstance(author["path"], str) and author["path"], "invalid author result path")
    # Deliberately hash raw author-result bytes only: no author Gram/determinant
    # values become inputs to this independent reconstruction.
    author_binding, _ = file_binding(base / author["path"])
    require(author_binding["sha256"] == author["sha256"], "author FULL_PASS result hash mismatch")
    require(not Path(author_binding["path"]).is_relative_to(output), "author result overlaps independent output")
    require(type(manifest["H"]) is list and len(manifest["H"]) == len(blocks), "H manifest block count mismatch")
    banks, seen, seen_identity = [], set(), set()
    for retained, block in zip(manifest["H"], blocks, strict=True):
        exact_keys(retained, ("spin", "path", "shape", "bytes", "sha256"), "H bank")
        require(type(retained["spin"]) is int and retained["spin"] == block["spin"], "H manifest spin/order mismatch")
        w, n = block["w_j"], block["n_j"]
        require(retained["shape"] == [w, n] and all(type(x) is int for x in retained["shape"]), "H bank shape mismatch")
        require(type(retained["bytes"]) is int and retained["bytes"] == 4 * w * n, "H bank byte count mismatch")
        require(valid_digest(retained["sha256"]), "invalid H bank SHA-256")
        require(isinstance(retained["path"], str) and retained["path"], "invalid H bank path")
        path = (base / retained["path"]).resolve(strict=True)
        require(path not in seen and not path.is_relative_to(output), "duplicate or output-overlapping H path")
        info = path.stat()
        require(stat.S_ISREG(info.st_mode) and info.st_size == retained["bytes"], "H bank not regular or wrong size")
        require((info.st_dev, info.st_ino) not in seen_identity, "duplicate H bank inode")
        seen.add(path)
        seen_identity.add((info.st_dev, info.st_ino))
        banks.append({**retained, "path": str(path), "initial_identity": identity(info)})
    return banks, author_binding


def retained_bank_binding(bank: dict) -> dict:
    binding, _ = file_binding(Path(bank["path"]))
    require(binding["sha256"] == bank["sha256"]
            and all(binding[key] == value for key, value in bank["initial_identity"].items()),
            "retained H changed or hash mismatch")
    return binding


def run_child(command: list[str], log_path: Path) -> int:
    with log_path.open("x") as log:
        process = subprocess.Popen(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            require(process.stdout is not None, "child stdout unavailable")
            for line in process.stdout:
                log.write(line)
                log.flush()
                print(line, end="", flush=True)
            return process.wait()
        except BaseException:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
            raise
        finally:
            if process.stdout is not None:
                process.stdout.close()


def artifact_binding(path: Path, output: Path) -> dict:
    require(path.parent == output and not path.is_symlink(), "artifact escaped owned output directory")
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "artifact must be an owned regular file")
    return file_binding(path)[0]


def remove_scratch(binding: dict, output: Path) -> None:
    path = Path(binding["path"])
    require(path.parent == output and not path.is_symlink(), "unsafe scratch path")
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and identity(info) == {
        key: binding[key] for key in identity(info)}, "scratch identity changed before deletion")
    path.unlink()


def owned_directory(output: Path, expected: tuple[int, int]) -> None:
    info = output.lstat()
    require(stat.S_ISDIR(info.st_mode) and (info.st_dev, info.st_ino) == expected,
            "owned output directory replaced")


def validate_detail(detail: dict, block: dict, artifacts: dict) -> None:
    spin, w, n, raising = (block[k] for k in ("spin", "w_j", "n_j", "raising_width"))
    expected = {"spin": spin, "prime": PRIME, "width": w, "order": n, "raising_width": raising,
                "H_entries_checked": w * n, "raising_residual_entries_checked": raising * n,
                "image_entries_reconstructed": w * n, "Gram_entries_reconstructed": n * n,
                "Gram_triangle_entries": n * (n + 1) // 2,
                "full_Gram_multiply_accumulates": w * n * n}
    for key, value in expected.items():
        require(type(detail.get(key)) is int and detail[key] == value, "independent result coverage mismatch: " + key)
    for key, upper in (("raising_nnz", 10 * w), ("kernel_nnz", w * min(w, 1768))):
        require(type(detail.get(key)) is int and 0 <= detail[key] <= upper, "independent CSR count mismatch")
    sizes = {"-source-mask.bin": 4 * w, "-raising-target-mask.bin": 4 * raising,
             "-coefficient.bin": 4 * 19138, "-image.bin": 4 * w * n,
             "-gram-full.bin": 4 * n * n, "-gram-upper.bin": 2 * n * (n + 1),
             "-raising.csr": 16 + 4 * (raising + 1) + 8 * detail["raising_nnz"],
             "-kernel.csr": 16 + 4 * (w + 1) + 8 * detail["kernel_nnz"]}
    for suffix, size in sizes.items():
        require(artifacts[suffix]["bytes"] == size, "independent artifact size mismatch: " + suffix)
    require(artifacts["-coefficient.bin"]["sha256"] == COEFFICIENT_VECTOR_SHA256, "independent complete coefficient hash mismatch")
    require(type(detail.get("nonsingular")) is bool and type(detail.get("determinant")) is int
            and 0 <= detail["determinant"] < PRIME, "invalid determinant result")
    if detail["nonsingular"]:
        require(len(detail["pivots"]) == len(detail["pivot_rows"]) == n, "incomplete exact determinant pivots")
        determinant = 1
        for column, (pivot, row) in enumerate(zip(detail["pivots"], detail["pivot_rows"], strict=True)):
            require(type(pivot) is int and 0 < pivot < PRIME and type(row) is int and column <= row < n, "invalid exact pivot")
            determinant = determinant * pivot * (-1 if row != column else 1) % PRIME
        require(determinant == detail["determinant"] != 0, "pivot determinant mismatch")


def storage_contract(blocks: list[dict]) -> dict:
    retained = sum(4 * (b["w_j"] + b["raising_width"]) + 2 * b["n_j"] * (b["n_j"] + 1) for b in blocks)
    scratch = max(4 * b["w_j"] * b["n_j"] + 4 * b["n_j"] ** 2
                  + 16 + 4 * (b["w_j"] + 1) + 8 * b["w_j"] * min(b["w_j"], 1768)
                  + 16 + 4 * (b["raising_width"] + 1) + 80 * b["w_j"] + 4 * 19138 for b in blocks)
    return {"retained_numeric_bytes": retained, "max_scratch_numeric_bytes_bound": scratch,
            "metadata_and_free_space_margin_bytes": 1024 ** 3,
            "required_free_bytes": retained + scratch + 1024 ** 3,
            "H_copies": 0, "simultaneous_physical_blocks": 1}


def synthetic_check() -> None:
    """Exercise metadata and file-safety gates on deliberately nonphysical toys."""
    passed = []

    def rejects(label, operation):
        try:
            operation()
        except (RuntimeError, ValueError, OSError, TypeError):
            passed.append(label)
        else:
            raise RuntimeError("synthetic rejection was not enforced: " + label)

    with tempfile.TemporaryDirectory(prefix="septic27-independent-metadata-") as temporary:
        base = Path(temporary).resolve()
        output = base / "output"
        output.mkdir(mode=0o700)
        author = base / "toy-author.bin"
        author.write_bytes(b"toy attestation only; contains no physical result")
        toy_blocks = [{"spin": 901, "w_j": 2, "n_j": 2}, {"spin": 900, "w_j": 2, "n_j": 3}]
        toy_H = []
        for index, block in enumerate(toy_blocks):
            path = base / f"toy-bank-{index}.bin"
            path.write_bytes(b"toy!" * (block["w_j"] * block["n_j"]))
            binding, _ = file_binding(path)
            toy_H.append({"spin": block["spin"], "path": path.name,
                          "shape": [block["w_j"], block["n_j"]],
                          "bytes": binding["bytes"], "sha256": binding["sha256"]})
        manifest = {"schema": "septic27-degree-ten-retained-H-v1", "prime": PRIME,
                    "coefficient_text_sha256": COEFFICIENT_TEXT_SHA256,
                    "coefficient_vector_sha256": COEFFICIENT_VECTOR_SHA256,
                    "author_execution": {"path": author.name, "sha256": file_binding(author)[0]["sha256"], "status": "FULL_PASS"},
                    "ordering": dict(ORDERING), "H": toy_H}

        def check_manifest(value):
            banks, attestation = manifest_contract(value, base, toy_blocks, output)
            for bank in banks:
                unchanged(retained_bank_binding(bank))
            unchanged(attestation)

        check_manifest(manifest)
        passed.append("toy_manifest_and_original_file_binding")

        def reject_manifest(label, mutate):
            bad = json.loads(json.dumps(manifest))
            mutate(bad)
            rejects(label, lambda: check_manifest(bad))

        reject_manifest("digest_object_rejected", lambda x: x["H"][0].update(sha256={"sha256": toy_H[0]["sha256"]}))
        reject_manifest("short_digest_rejected", lambda x: x["H"][0].update(sha256="1234"))
        reject_manifest("nonhex_digest_rejected", lambda x: x["H"][0].update(sha256="z" * 64))
        reject_manifest("validly_encoded_wrong_H_digest_rejected", lambda x: x["H"][0].update(sha256="0" * 64))
        reject_manifest("author_digest_object_rejected", lambda x: x["author_execution"].update(sha256={"sha256": "0" * 64}))
        reject_manifest("author_hash_mismatch_rejected", lambda x: x["author_execution"].update(sha256="0" * 64))
        reject_manifest("omitted_spin_rejected", lambda x: x["H"].pop())
        reject_manifest("reordered_spin_rejected", lambda x: x["H"].reverse())
        reject_manifest("author_incomplete_status_rejected", lambda x: x["author_execution"].update(status="RUNNING"))
        reject_manifest("layout_mismatch_rejected", lambda x: x["ordering"].update(storage="row-major"))
        reject_manifest("shape_mismatch_rejected", lambda x: x["H"][0].update(shape=[1, 4]))
        reject_manifest("byte_count_mismatch_rejected", lambda x: x["H"][0].update(bytes=20))
        reject_manifest("coefficient_binding_mismatch_rejected", lambda x: x.update(coefficient_text_sha256="0" * 64))
        reject_manifest("unknown_field_rejected", lambda x: x.update(author_determinant=1))
        reject_manifest("duplicate_path_rejected", lambda x: x["H"][1].update(path=toy_H[0]["path"]))
        rejects("existing_output_directory_rejected", lambda: output.mkdir(exist_ok=False))

        json_path = base / "toy.json"
        for label, text in (("duplicate_JSON_key", '{"a":{"x":1,"x":2}}'),
                            ("NaN_JSON", '{"x":NaN}'), ("infinite_JSON", '{"x":Infinity}'),
                            ("overflowing_JSON_float", '{"x":1e309}')):
            json_path.write_text(text)
            rejects(label, lambda: read_json(json_path))
        write_json(json_path, {"toy": 1})
        require(read_json(json_path)[0] == {"toy": 1}, "synthetic JSON round trip failed")
        rejects("nonfinite_output_rejected", lambda: write_json(json_path, {"x": float("inf")}))
        require(not json_path.with_name(json_path.name + ".tmp").exists(), "failed serialization left a temporary")
        passed.append("failed_JSON_serialization_preserves_no_temporary")

        scratch = output / "toy-scratch.bin"
        scratch.write_bytes(b"abcd")
        binding = artifact_binding(scratch, output)
        unchanged(binding)
        scratch.write_bytes(b"dcba")
        rejects("same_length_mutation_rejected", lambda: unchanged(binding))
        rejects("changed_scratch_identity_rejected", lambda: remove_scratch(binding, output))
        binding = artifact_binding(scratch, output)
        alias = output / "toy-hardlink.bin"
        os.link(scratch, alias)
        rejects("scratch_hardlink_rejected", lambda: remove_scratch(binding, output))
        alias.unlink()
        binding = artifact_binding(scratch, output)
        link = output / "toy-symlink.bin"
        link.symlink_to(scratch)
        rejects("artifact_symlink_rejected", lambda: artifact_binding(link, output))
        link.unlink()
        remove_scratch(binding, output)
        require(not scratch.exists(), "owned scratch was not removed")
        passed.append("owned_hashed_scratch_removed")
        rejects("outside_scratch_rejected", lambda: remove_scratch(file_binding(author)[0], output))
        info = output.stat()
        rejects("replaced_output_identity_rejected", lambda: owned_directory(output, (info.st_dev, info.st_ino + 1)))

        block = {"spin": 901, "w_j": 3, "n_j": 2, "raising_width": 2}
        detail = {"spin": 901, "prime": PRIME, "width": 3, "order": 2, "raising_width": 2,
                  "H_entries_checked": 6, "raising_residual_entries_checked": 4,
                  "image_entries_reconstructed": 6, "Gram_entries_reconstructed": 4,
                  "Gram_triangle_entries": 3, "full_Gram_multiply_accumulates": 12,
                  "raising_nnz": 2, "kernel_nnz": 3, "nonsingular": True,
                  "determinant": PRIME - 6, "pivots": [2, 3], "pivot_rows": [1, 1]}
        sizes = {"-source-mask.bin": 12, "-raising-target-mask.bin": 8, "-coefficient.bin": 4 * 19138,
                 "-image.bin": 24, "-gram-full.bin": 16, "-gram-upper.bin": 12,
                 "-raising.csr": 44, "-kernel.csr": 56}
        artifacts = {key: {"bytes": value, "sha256": COEFFICIENT_VECTOR_SHA256} for key, value in sizes.items()}
        validate_detail(detail, block, artifacts)
        passed.append("toy_complete_coverage_and_pivot_product")
        for field in ("H_entries_checked", "raising_residual_entries_checked", "image_entries_reconstructed",
                      "Gram_entries_reconstructed", "Gram_triangle_entries", "full_Gram_multiply_accumulates"):
            bad = dict(detail)
            bad[field] += 1
            rejects("incomplete_" + field, lambda: validate_detail(bad, block, artifacts))
        bad = {**detail, "determinant": True}
        rejects("boolean_determinant_rejected", lambda: validate_detail(bad, block, artifacts))
        bad = {**detail, "determinant": 6}
        rejects("wrong_pivot_product_rejected", lambda: validate_detail(bad, block, artifacts))
        bad = {**detail, "pivot_rows": [1, 0]}
        rejects("invalid_pivot_row_rejected", lambda: validate_detail(bad, block, artifacts))
        bad = {**detail, "pivots": [0, 3]}
        rejects("zero_pivot_rejected", lambda: validate_detail(bad, block, artifacts))
        bad_artifacts = {**artifacts, "-coefficient.bin": {"bytes": 4 * 19138, "sha256": "0" * 64}}
        rejects("reconstructed_coefficient_digest_rejected", lambda: validate_detail(detail, block, bad_artifacts))
        returncode = run_child([sys.executable, "-B", "-c", "raise SystemExit(7)"], output / "toy-child.log")
        require(returncode == 7, "nonzero toy child status lost")
        passed.append("child_failure_returned_without_retry")
    print(json.dumps({"status": "PASS", "physical_execution": False,
                      "scope": "toy metadata, toy file safety and trivial child status only",
                      "checks": passed, "check_count": len(passed)}, indent=2, sort_keys=True))


def execute(build_path: Path, manifest_path: Path, output: Path) -> None:
    started = time.monotonic()
    built, built_binding = read_json(build_path)
    require(built.get("schema") == "septic27-degree-ten-independent-build-v1"
            and built.get("status") == "BUILD_CONTRACT_PASS" and built.get("physical_execution") is False, "build contract has not passed")
    character = character_contract()
    require(built["character"] == character and built["character_sha256"] == hashlib.sha256(canonical_json(character)).hexdigest(), "built character contract mismatch")
    inputs, sources = input_binding(), source_binding()
    require(inputs == built["input"] and sources == built["source"], "source/input binding differs from frozen build")
    static = {"build_record": built_binding, "executable": built["executable"], "assembly": built["assembly"],
              "compile_log": built["compile_log"], "contract_log": built["contract_log"]}
    check_bindings(static)
    manifest, manifest_binding = read_json(manifest_path)
    output = output.resolve()
    require(not output.exists(), "independent output directory already exists")
    banks, author = manifest_contract(manifest, Path(manifest_binding["path"]).parent, character["block"], output)
    static.update({"minimal_H_manifest": manifest_binding, "author_execution_raw_bytes": author})
    output.mkdir(mode=0o700, parents=True, exist_ok=False)
    output_identity = (output.stat().st_dev, output.stat().st_ino)
    storage = storage_contract(character["block"])
    storage["free_bytes_at_start"] = shutil.disk_usage(output).free
    record = {"schema": "septic27-degree-ten-independent-result-v1", "status": "RUNNING",
              "scope": "complete retained-H witness certification; original seeded projections are not replayed",
              "author_FULL_PASS_scope": "root-supplied manifest attestation; author result bytes hashed only",
              "author_Gram_or_determinant_read": False, "input": inputs, "source": sources,
              "provenance": static, "character": character, "storage": storage,
              "platform": platform.platform(), "block": []}
    result_path = output / "independent-result.json"
    write_json(result_path, record)
    try:
        require(storage["free_bytes_at_start"] >= storage["required_free_bytes"],
                "insufficient disk for one independent block plus retained evidence")
        for block, bank in zip(character["block"], banks, strict=True):
            check_bindings(inputs)
            check_bindings(sources)
            check_bindings(static)
            owned_directory(output, output_identity)
            h_before = retained_bank_binding(bank)
            spin, w, n, raising = (block[k] for k in ("spin", "w_j", "n_j", "raising_width"))
            prefix = output / f"spin-{spin:02d}"
            require(all(not Path(str(prefix) + suffix).exists() and not Path(str(prefix) + suffix).is_symlink()
                        for suffix in KEEP_SUFFIX + SCRATCH_SUFFIX), "independent block output already exists")
            command = [built["executable"]["path"], str(spin), str(w), str(n), bank["path"], str(HERE / COEFFICIENT_NAME), str(prefix), str(raising)]
            print(f"Independent spin {spin}: width {w}, order {n}; immutable H hash passed", flush=True)
            block_started = time.monotonic()
            log_path = output / f"spin-{spin:02d}.log"
            record["active_block"] = {"spin": spin, "retained_H_before": h_before, "command": command,
                                      "log_path": str(log_path), "postflight_passed": False}
            write_json(result_path, record)
            try:
                returncode = run_child(command, log_path)
            finally:
                owned_directory(output, output_identity)
                unchanged(h_before)
                check_bindings(inputs)
                check_bindings(sources)
                check_bindings(static)
                record["active_block"]["postflight_passed"] = True
            record["active_block"]["returncode"] = returncode
            detail_path = Path(str(prefix) + "-result.json")
            require(detail_path.exists(), f"spin {spin} stopped without a result; child code {returncode}")
            detail, detail_binding = read_json(detail_path)
            record["active_block"]["raw_result"] = detail_binding
            artifacts = {suffix: {**artifact_binding(Path(str(prefix) + suffix), output), "retained": suffix in KEEP_SUFFIX}
                         for suffix in KEEP_SUFFIX + SCRATCH_SUFFIX}
            require(all(artifacts["-result.json"][key] == value for key, value in detail_binding.items()), "child result changed while binding artifacts")
            validate_detail(detail, block, artifacts)
            unchanged(detail_binding)
            check_bindings(inputs)
            check_bindings(sources)
            check_bindings(static)
            record["block"].append({"result": detail, "raw_result": detail_binding, "artifact": artifacts,
                                    "retained_H_before_after": h_before, "command": command,
                                    "returncode": returncode, "log": artifact_binding(log_path, output),
                                    "wrapper_elapsed_seconds": time.monotonic() - block_started})
            del record["active_block"]
            write_json(result_path, record)
            # Only these exact newly generated scratch files are removed. Their
            # complete hashes and identities are already durably recorded.
            for suffix in SCRATCH_SUFFIX:
                owned_directory(output, output_identity)
                remove_scratch(artifacts[suffix], output)
            require(returncode == 0 and detail["nonsingular"] and detail["determinant"] != 0, f"independent determinant failed at spin {spin}")
        require([entry["result"]["spin"] for entry in record["block"]] == [b["spin"] for b in character["block"]], "incomplete independent block coverage")
        totals = {
            "H_entries": sum(e["result"]["H_entries_checked"] for e in record["block"]),
            "Gram_entries": sum(e["result"]["Gram_entries_reconstructed"] for e in record["block"]),
            "Gram_triangle_entries": sum(e["result"]["Gram_triangle_entries"] for e in record["block"]),
            "weighted_n_sum": sum((2 * e["result"]["spin"] + 1) * e["result"]["order"] for e in record["block"]),
        }
        require(all(value == character["total"][key] for key, value in totals.items()), "complete independent coverage total mismatch")
        # Rehash every retained independent result/artifact before sealing PASS.
        for entry in record["block"]:
            unchanged(entry["retained_H_before_after"])
            unchanged(entry["raw_result"])
            for artifact in entry["artifact"].values():
                if artifact["retained"]:
                    unchanged({k: v for k, v in artifact.items() if k != "retained"})
        check_bindings(inputs)
        check_bindings(sources)
        check_bindings(static)
        record["total"] = totals
        record["status"] = "PASS: all complete retained-H and independently reconstructed physical Gram witnesses verified"
    except BaseException as error:
        record["status"] = "STOPPED: " + str(error)
        raise
    finally:
        record["elapsed_seconds"] = time.monotonic() - started
        owned_directory(output, output_identity)
        write_json(result_path, record)
    final_binding = file_binding(result_path)[0]
    print(json.dumps({"result": str(result_path), "sha256": final_binding["sha256"], "status": record["status"],
                      "author_comparison": "separate subsequent operation; no author Gram/determinant was read"}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--contract", action="store_true", help="independent character DP only; no physical objects")
    mode.add_argument("--synthetic-check", action="store_true", help="toy metadata/file-safety checks only")
    mode.add_argument("--build-only", type=Path, metavar="NEW_BUILD_DIRECTORY")
    mode.add_argument("--execute-retained-witness", action="store_true")
    parser.add_argument("--build-record", type=Path)
    parser.add_argument("--H-manifest", type=Path, dest="h_manifest")
    parser.add_argument("--output-directory", type=Path)
    args = parser.parse_args()
    if args.contract:
        print(json.dumps(character_contract(), indent=2, sort_keys=True))
    elif args.synthetic_check:
        synthetic_check()
    elif args.build_only:
        build(args.build_only)
    else:
        require(args.build_record is not None and args.h_manifest is not None and args.output_directory is not None,
                "execution requires --build-record, root-supplied --H-manifest and a new --output-directory")
        execute(args.build_record, args.h_manifest, args.output_directory)


if __name__ == "__main__":
    main()
