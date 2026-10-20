"""Build and run the native in-place rank engine without installing dependencies.

    uv run --no-project python <this.py> --rows M --cols N --prime 32003 \
        --input <triplet.bin> --output <certificate.json> --seed <seed>

The default input is a headerless little-endian <IIH> triplet stream.
Use --build-only to print the cached executable path. Native rank jobs have
a default 300-second process limit and a 2-GiB matrix-entry allocation limit.
An explicitly authorized job may pass --timeout-seconds 600.

Retain factors with --factor-output <raw.bin>. Subsequently solve for a kernel
basis without another factorization:
    uv run --no-project python <this.py> --solve-certificate <rank.json> \
        --kernel-output <x.bin> --output <solve.json>
The raw X file has the native float format stated in solve.json. Its associated
kernel basis, in kernel_column_order, is [-X; I].
"""

import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile


def main():
    source = Path(__file__).with_suffix(".cpp").resolve()
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    target = Path(tempfile.gettempdir()) / f"nonic-wall-rank-engine-{digest[:20]}"
    config = Path("/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config")
    if not target.exists():
        flags = []
        for option in ("--cflags", "--libs", "--blas-libs"):
            flags.extend(shlex.split(subprocess.check_output(
                [str(config), option], text=True
            )))
        # Explicit Accelerate also supplies BLAS for header-instantiated calls.
        command = [
            "clang++", "-std=c++17", "-O3", "-DNDEBUG",
            "-Wno-deprecated-declarations", str(source), "-o", str(target),
            *flags, "-framework", "Accelerate",
        ]
        subprocess.run(command, check=True, timeout=180)
    argument = sys.argv[1:]
    if argument == ["--build-only"]:
        print(target)
        return
    def extract(option):
        if argument.count(option) > 1:
            raise SystemExit(f"repeated option: {option}")
        if option not in argument:
            return None
        index = argument.index(option)
        if index + 1 == len(argument):
            raise SystemExit(f"missing value for {option}")
        value = argument[index + 1]
        del argument[index:index + 2]
        return value

    timeout = int(extract("--timeout-seconds") or 300)
    if not 1 <= timeout <= 600:
        raise SystemExit("process limit must be between 1 and 600 seconds")
    certificate_path = extract("--solve-certificate")
    parent = None
    if certificate_path:
        forbidden = (
            "--rows", "--cols", "--prime", "--input", "--factor-rank",
            "--factor-sha256", "--solve-factor", "--factor-certificate-sha256",
        )
        if any(option in argument for option in forbidden):
            raise SystemExit("solve-certificate supplies its own matrix and factor arguments")
        certificate_path = Path(certificate_path).resolve()
        certificate_bytes = certificate_path.read_bytes()
        parent = json.loads(certificate_bytes)
        factor = parent["factorization"]
        if factor["rows"] != parent["rows"] or factor["cols"] != parent["cols"]:
            raise SystemExit("factor and rank certificate dimensions disagree")
        if sorted(factor["column_order"]) != list(range(parent["cols"])):
            raise SystemExit("factor column permutation is invalid")
        factor_path = Path(factor["path"])
        if not factor_path.is_absolute():
            # Engine paths are relative to the working directory of its run,
            # which the wrapper records in newly generated rank certificates.
            factor_path = Path(parent.get("working_directory", Path.cwd())) / factor_path
        argument += [
            "--solve-factor", "--input", str(factor_path.resolve()),
            "--rows", str(parent["rows"]), "--cols", str(parent["cols"]),
            "--prime", str(parent["prime"]), "--factor-rank", str(parent["rank"]),
            "--factor-sha256", factor["sha256"], "--factor-certificate-sha256",
            hashlib.sha256(certificate_bytes).hexdigest(),
        ]
    if "--engine-sha256" in argument:
        raise SystemExit("engine source digest is supplied automatically")
    environment = dict(os.environ)
    environment.setdefault("OMP_NUM_THREADS", "1")
    environment.setdefault("VECLIB_MAXIMUM_THREADS", "4")
    command = [str(target), *argument, "--engine-sha256", digest]
    try:
        result = subprocess.run(command, env=environment, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise SystemExit(f"native process exceeded {timeout} seconds; process terminated")
    if result.returncode == 0 and "--output" in argument:
        output_path = Path(argument[argument.index("--output") + 1])
        report = json.loads(output_path.read_bytes())
        report["working_directory"] = str(Path.cwd())
        report["process_limit_seconds"] = timeout
        if parent is not None:
            report["factor_certificate"] = str(certificate_path)
            report["coefficient_provenance"] = parent.get("metadata", {})
            report["physical_input_sha256"] = parent["input_sha256"]
            report["kernel_column_order"] = parent["factorization"]["column_order"]
            report["pivot_row_order"] = parent["factorization"]["row_order"]
        temporary = output_path.with_name(output_path.name + f".wrapper.{os.getpid()}")
        temporary.write_text(json.dumps(report, indent=2) + "\n")
        temporary.replace(output_path)
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
