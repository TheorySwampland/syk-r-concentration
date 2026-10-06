"""Independent retained-H audit orchestration; no author generator is imported.

Build mode performs no physical calculation. Physical run mode needs separate
root authorization and an explicit --execute-retained-witness flag.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import time


HERE = Path(__file__).resolve().parent
STEM = "strong-quintic25-sl2-degree-ten-audit"
INPUT_SHA256 = {
    "strong-quintic25-sl2-degree-ten-plan.md": "7ab3352b1a68a8a3e245fd773308e42b33ffa43cb9ea8eee3c46d1dd503b6ea3",
    "strong-quintic25-sl2-degree-ten-plan.json": "cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549",
    "strong-quintic25-sl2-degree-ten-audit-plan.md": "bde8c7714d6c2caef0caf8cfe0f4299e39494c6ccd42ac21f975160dd8703afc",
    "strong-quintic25-sl2-degree-five-input.txt": "df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59",
    "strong-quintic25-sl2-degree-five.md": "499a75b19cd469ad008893736a541db12c85bf33c38ccb12505bb59d90df7522",
    "strong-quintic25-sl2-degree-five-review.md": "37f2b2c4c6e71e0d7bbc1d0fdb45555f882d224add1794b8d91c65638d41119d",
}
COEFFICIENT_SHA256 = "67be1d993c76d6ef37e167a06f7c303f52edb2f448d1b6fc3272401ce11b39af"
SOURCE_NAME = (STEM + ".cpp", STEM + "-arithmetic.hpp", STEM + ".py")
KEEP_SUFFIX = ("-source-mask.bin", "-raising-target-mask.bin", "-gram-upper.bin", "-result.json")
SCRATCH_SUFFIX = ("-coefficient.bin", "-raising.csr", "-kernel.csr", "-image.bin", "-gram-full.bin")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while block := stream.read(4 * 1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def input_binding() -> dict[str, str]:
    for name, expected in INPUT_SHA256.items():
        require(sha256(HERE / name) == expected, "frozen input hash mismatch: " + name)
    return dict(INPUT_SHA256)


def build(directory: Path) -> None:
    bindings = input_binding()
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    compiler = shutil.which("clang++")
    require(compiler is not None, "clang++ is required for the frozen build contract")
    flags = ["-std=c++20", "-O3", "-fno-fast-math", "-ffp-contract=off", "-Wall", "-Wextra", "-Wpedantic", "-Werror"]
    executable = directory / "independent-verifier"
    source = HERE / (STEM + ".cpp")
    command = [compiler, *flags, str(source), "-o", str(executable)]
    started = time.monotonic()
    compiled = subprocess.run(command, text=True, capture_output=True, check=True)
    (directory / "compile.log").write_text(compiled.stdout + compiled.stderr)
    contract = subprocess.run([str(executable), "--contract"], text=True, capture_output=True, check=True)
    parsed_contract = json.loads(contract.stdout)
    assembly = directory / "independent-verifier.s"
    assembly_command = [compiler, *flags, "-S", str(source), "-o", str(assembly)]
    subprocess.run(assembly_command, text=True, capture_output=True, check=True)
    assembly_text = assembly.read_text()
    if platform.machine() == "arm64":
        require("fmla.2d" in assembly_text or ("fmla" in assembly_text and ".2d" in assembly_text), "expected full-binary64 NEON FMA absent")
    sources = {name: sha256(HERE / name) for name in SOURCE_NAME}
    record = {
        "status": "implementation built; contract mode only; no physical input executed",
        "source_sha256": sources,
        "frozen_input_sha256": bindings,
        "compiler": compiler,
        "compiler_version": subprocess.run([compiler, "--version"], text=True, capture_output=True, check=True).stdout,
        "compile_command": command,
        "assembly_command": assembly_command,
        "executable": str(executable),
        "executable_sha256": sha256(executable),
        "assembly": str(assembly),
        "assembly_sha256": sha256(assembly),
        "compile_log_sha256": sha256(directory / "compile.log"),
        "contract": parsed_contract,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "build_elapsed_seconds": time.monotonic() - started,
        "arithmetic_scope": "Independent explicit positive binary64 FMA Gram; integer raising, sparse image and determinant. No BLAS and no author implementation.",
    }
    write_json(directory / "build.json", record)
    print(json.dumps({"build_record": str(directory / "build.json"), "sha256": sha256(directory / "build.json"), "physical_execution": False}), flush=True)


def execute(build_record: Path, manifest_file: Path, output: Path) -> None:
    started = time.monotonic()
    bindings = input_binding()
    built = json.loads(build_record.read_text())
    for name in SOURCE_NAME:
        require(sha256(HERE / name) == built["source_sha256"][name], "independent source changed after build: " + name)
    executable = Path(built["executable"])
    require(sha256(executable) == built["executable_sha256"], "independent executable changed after freeze")
    require(sha256(Path(built["assembly"])) == built["assembly_sha256"], "audited assembly changed")
    require(built["frozen_input_sha256"] == bindings, "build input bindings differ")
    plan = json.loads((HERE / "strong-quintic25-sl2-degree-ten-plan.json").read_text())
    blocks = sorted(plan["block"], key=lambda entry: entry["spin"], reverse=True)
    manifest = json.loads(manifest_file.read_text())
    require(manifest["plan_json_sha256"] == INPUT_SHA256["strong-quintic25-sl2-degree-ten-plan.json"], "minimal H manifest plan mismatch")
    h_records = manifest["H"]
    require([entry["spin"] for entry in h_records] == [entry["spin"] for entry in blocks], "manifest must contain exactly the descending prescribed blocks")
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    record = {
        "status": "running",
        "scope": "complete retained-H witness certification; original seed projections are not replayed",
        "build_record": str(build_record.resolve()),
        "build_record_sha256": sha256(build_record),
        "minimal_manifest_sha256": sha256(manifest_file),
        "frozen_input_sha256": bindings,
        "block": [],
        "platform": platform.platform(),
    }
    result_file = output / "independent-result.json"
    write_json(result_file, record)
    accepted_coefficient = HERE / "strong-quintic25-sl2-degree-five-input.txt"
    try:
        for block, retained in zip(blocks, h_records, strict=True):
            spin = block["spin"]
            w = block["raw_weight_dimension"]
            n = block["required_quotient_rank"]
            raising_width = w - block["multiplicity"]
            require(retained["shape"] == [w, n], "retained H shape metadata mismatch")
            h_file = Path(retained["path"])
            if not h_file.is_absolute():
                h_file = manifest_file.resolve().parent / h_file
            require(h_file.stat().st_size == 4 * w * n, "retained H file size mismatch")
            require(sha256(h_file) == retained["sha256"], "retained H hash mismatch")
            prefix = output / f"spin-{spin:02d}"
            command = [str(executable), str(spin), str(w), str(n), str(h_file.resolve()), str(accepted_coefficient), str(prefix), str(raising_width)]
            print(f"Independent spin {spin}: width {w}, order {n}; H binding passed", flush=True)
            block_start = time.monotonic()
            with (output / f"spin-{spin:02d}.log").open("w") as log:
                process = subprocess.Popen(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                assert process.stdout is not None
                for line in process.stdout:
                    log.write(line)
                    log.flush()
                    print(line, end="", flush=True)
                returncode = process.wait()
            block_result_path = Path(str(prefix) + "-result.json")
            if not block_result_path.exists():
                raise RuntimeError(f"independent block {spin} stopped before result, return code {returncode}")
            detail = json.loads(block_result_path.read_text())
            detail["command"] = command
            detail["returncode"] = returncode
            detail["wrapper_elapsed_seconds"] = time.monotonic() - block_start
            detail["retained_H"] = {"path": str(h_file.resolve()), "sha256": retained["sha256"], "bytes": h_file.stat().st_size}
            detail["artifact"] = {}
            for suffix in KEEP_SUFFIX + SCRATCH_SUFFIX:
                artifact = Path(str(prefix) + suffix)
                require(artifact.is_file(), "independent block artifact missing: " + suffix)
                detail["artifact"][suffix] = {"sha256": sha256(artifact), "bytes": artifact.stat().st_size, "retained": suffix in KEEP_SUFFIX}
            require(detail["artifact"]["-coefficient.bin"]["sha256"] == COEFFICIENT_SHA256, "complete fixed coefficient hash mismatch")
            require(detail["H_entries_checked"] == w * n, "H coverage mismatch")
            require(detail["raising_residual_entries_checked"] == raising_width * n, "raising coverage mismatch")
            require(detail["Gram_entries_reconstructed"] == n * n, "Gram coverage mismatch")
            require(detail["Gram_triangle_entries"] == n * (n + 1) // 2, "triangle coverage mismatch")
            require(detail["artifact"]["-gram-upper.bin"]["bytes"] == 2 * n * (n + 1), "triangle byte length mismatch")
            record["block"].append(detail)
            write_json(result_file, record)
            # These independently generated work arrays are bound above; the
            # complete proof H input and independent Gram triangle are retained.
            for suffix in SCRATCH_SUFFIX:
                Path(str(prefix) + suffix).unlink()
            require(returncode == 0 and detail["nonsingular"] and detail["determinant"] != 0, f"independent determinant failed at spin {spin}")
        record["status"] = "PASS: all complete retained-H and physical Gram witnesses verified"
        record["total_H_entries_checked"] = sum(row["H_entries_checked"] for row in record["block"])
        record["total_Gram_entries_reconstructed"] = sum(row["Gram_entries_reconstructed"] for row in record["block"])
        record["total_Gram_triangle_entries_retained"] = sum(row["Gram_triangle_entries"] for row in record["block"])
        record["physical_rank_certified"] = sum((2 * row["spin"] + 1) * row["order"] for row in record["block"])
        require(record["total_H_entries_checked"] == 2516169063, "total retained H coverage mismatch")
        require(record["total_Gram_entries_reconstructed"] == 117387251, "total Gram coverage mismatch")
        require(record["total_Gram_triangle_entries_retained"] == 58728390, "total triangle coverage mismatch")
        require(record["physical_rank_certified"] == 3215631, "weighted rank mismatch")
    except BaseException as error:
        record["status"] = "STOPPED: " + str(error)
        record["elapsed_seconds"] = time.monotonic() - started
        write_json(result_file, record)
        raise
    record["elapsed_seconds"] = time.monotonic() - started
    write_json(result_file, record)
    print(json.dumps({"result": str(result_file), "sha256": sha256(result_file), "status": record["status"]}), flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--build-only", type=Path, metavar="NEW_BUILD_DIRECTORY")
    operation.add_argument("--execute-retained-witness", action="store_true")
    parser.add_argument("--build-record", type=Path)
    parser.add_argument("--H-manifest", type=Path, dest="h_manifest")
    parser.add_argument("--output-directory", type=Path)
    arguments = parser.parse_args()
    if arguments.build_only:
        build(arguments.build_only)
    else:
        require(arguments.build_record is not None and arguments.h_manifest is not None and arguments.output_directory is not None, "execution requires build record, minimal H manifest and new output directory")
        execute(arguments.build_record, arguments.h_manifest, arguments.output_directory)


if __name__ == "__main__":
    main()
