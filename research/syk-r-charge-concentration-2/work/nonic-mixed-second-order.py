"""One bounded production stage of the literal mixed-character deformation.

    uv run --no-project python <this.py> --stage kernel|factor|cross|coupling

Every numerical stage has a 300-second process-group limit. The integration
check imports the command builders and exercises them on actual exterior forms.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import signal
import struct
import subprocess
import tempfile
import time


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TMP = UNIT / "tmp"
PREFIX = "nonic-mixed-second-order"
SOURCES = [
    "nonic-wall-rank-engine.cpp", "nonic-wall-schur-engine.cpp",
    "nonic-mixed-kernel-engine.cpp", "nonic-mixed-second-order-engine.cpp",
    "nonic-mixed-cross-stream.cpp", "nonic-wall-star-stream.cpp",
]


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while block := stream.read(8 << 20):
            digest.update(block)
    return digest.hexdigest()


def source_digest():
    return {name: sha(WORK / name) for name in SOURCES}


def read_json(path):
    return json.loads(Path(path).read_text())


def publish(path, value):
    path = Path(path)
    temporary = path.with_name(path.name + f".partial.{os.getpid()}")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def resolve(path):
    path = Path(path)
    return path if path.is_absolute() else UNIT / path


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path), "bytes": path.stat().st_size}


def index_file(path, values):
    values = list(values)
    Path(path).write_bytes(struct.pack(f"<{len(values)}I", *values))
    return str(Path(path).resolve())


def run(command, timeout=300):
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
    if process.returncode:
        raise RuntimeError(f"exit {process.returncode}\n{stdout}\n{stderr}")
    return stdout, stderr, time.monotonic() - started


def build(name):
    source = WORK / name
    dependencies = [source, WORK / (
        "nonic-wall-star-stream.cpp" if name == "nonic-mixed-cross-stream.cpp"
        else "nonic-wall-rank-engine.cpp"
    )]
    digest = hashlib.sha256(b"".join(p.read_bytes() for p in dependencies)).hexdigest()
    binary = Path(tempfile.gettempdir()) / f"{source.stem}-{digest[:20]}"
    if not binary.exists():
        flags = []
        if name != "nonic-mixed-cross-stream.cpp":
            config = "/opt/homebrew/opt/fflas-ffpack/bin/fflas-ffpack-config"
            for option in ("--cflags", "--libs", "--blas-libs"):
                flags += shlex.split(subprocess.check_output([config, option], text=True))
            flags += ["-framework", "Accelerate"]
        run(["clang++", "-std=c++17", "-O3", "-DNDEBUG",
             "-Wno-deprecated-declarations", source, "-o", binary, *flags], 180)
    return binary


def kernel_command(rank_path, solve_path, schur_path, temporary, output,
                   kernel_output, check=False):
    rank, solve, schur = map(read_json, (rank_path, solve_path, schur_path))
    assert schur["rank_certificate_sha256"] == sha(rank_path)
    assert schur["solve_certificate_sha256"] == sha(solve_path)
    assert solve["metadata"]["factor_certificate_sha256"] == sha(rank_path)
    factor, coefficient = rank["factorization"], solve["kernel_coefficient"]
    r, h, s = rank["rank"], solve["kernel_dimension"], schur["residual_rank"]
    assert r == rank["rows"] and r + h == rank["cols"]
    temporary = Path(temporary)
    rows = index_file(temporary.with_suffix(".b-row.u32"), factor["row_order"])
    cols = index_file(temporary.with_suffix(".b-column.u32"), factor["column_order"])
    sr = index_file(temporary.with_suffix(".s-row.u32"), schur["minor"]["row_index"])
    sc = index_file(temporary.with_suffix(".s-column.u32"), schur["minor"]["column_index"])
    command = [
        build("nonic-mixed-kernel-engine.cpp"),
        "--pivot-size", r, "--free-size", h, "--schur-rank", s, "--prime", 251,
        "--b-factor", resolve(factor["path"]), "--b-factor-sha256", factor["sha256"],
        "--b-row-order", rows, "--b-column-order", cols,
        "--x", resolve(coefficient["path"]), "--x-sha256", coefficient["sha256"],
        "--d", resolve(schur["d_input_path"]), "--d-sha256", schur["d_sha256"],
        "--schur", resolve(schur["matrix"]["path"]),
        "--schur-sha256", schur["matrix"]["sha256"],
        "--schur-pivot-rows", sr, "--schur-pivot-columns", sc,
        "--schur-factor-output", temporary.with_suffix(".schur-factor.f32"),
        "--kernel-output", kernel_output, "--output", output,
    ]
    if check:
        command += ["--check-schur-kernel"]
    occupied = set(schur["minor"]["column_index"])
    free = [i for i in range(h) if i not in occupied]
    coordinate_rows = [r + factor["column_order"][r + i] for i in free]
    return command, coordinate_rows


def coupling_command(factor_path, kernel_input, g_input, rows, cols,
                     temporary, output, u_output, z_output, matrix_output,
                     incoming_input=None, incoming_cols=0, coordinate_rows=None):
    factor_record = read_json(factor_path)
    factor = factor_record["factorization"]
    assert factor_record["rows"] == factor_record["cols"] == factor_record["rank"]
    temporary = Path(temporary)
    row = index_file(temporary.with_suffix(".row.u32"), factor["row_order"])
    col = index_file(temporary.with_suffix(".column.u32"), factor["column_order"])
    command = [
        build("nonic-mixed-second-order-engine.cpp"),
        "--b-size", factor_record["rank"], "--kernel-rows", rows,
        "--kernel-cols", cols, "--prime", 251,
        "--g-input", g_input, "--g-sha256", sha(g_input),
        "--kernel-input", kernel_input, "--kernel-sha256", sha(kernel_input),
        "--factor-input", resolve(factor["path"]), "--factor-sha256", factor["sha256"],
        "--row-order", row, "--row-order-sha256", sha(row),
        "--column-order", col, "--column-order-sha256", sha(col),
        "--u-output", u_output, "--z-output", z_output,
        "--matrix-output", matrix_output, "--output", output,
    ]
    if incoming_input is not None:
        coordinate = index_file(temporary.with_suffix(".coordinate-row.u32"), coordinate_rows)
        command += [
            "--incoming-input", incoming_input, "--incoming-sha256", sha(incoming_input),
            "--incoming-cols", incoming_cols, "--kernel-coordinate-rows", coordinate,
            "--kernel-coordinate-rows-sha256", sha(coordinate),
        ]
    return command


def exterior_sign(left, right):
    if left & right:
        return 0
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left -= bit
    return -1 if parity else 1


def incoming_file(manifest, coordinate_rows):
    """Construct the ten actual C0 wedge u vectors, without a wall matrix."""
    import itertools
    basis = [x[0] for x in struct.iter_unpack(
        "<I", resolve(manifest["row_basis"]["combined_basis"]["path"]).read_bytes()
    )]
    position = {mask: i for i, mask in enumerate(basis)}
    coefficient = list(struct.iter_unpack(
        "<IH", resolve(manifest["old_coefficient_binary"]["path"]).read_bytes()
    ))
    charges = read_json(WORK / "nonic-finite-star-manifest.json")["coordinate_charges"]
    supports = [((1 << i) | (1 << j)) for i, j in itertools.combinations(range(31), 2)
                if charges[i] ^ charges[j] == 64]
    assert len(supports) == 10
    path = TMP / f"{PREFIX}-incoming.bin"
    entries = []
    for j, support in enumerate(supports):
        for mask, value in coefficient:
            sign = exterior_sign(mask, support)
            if sign and value:
                entries.append((position[mask | support], j, sign * value % 251))
    path.write_bytes(b"".join(struct.pack("<IIH", *entry) for entry in entries))
    return path, {
        "status": "literal C0 wedge degree-two basis constructed",
        "degree_two_support_mask": supports, "column_count": 10,
        "row_count": len(basis), "entry_count": len(entries),
        "file": record(path), "kernel_coordinate_rows": coordinate_rows,
    }


def preflight():
    check = read_json(WORK / f"{PREFIX}-check.json")
    if check["status"] != "actual_exterior_second_order_integration_passed":
        raise RuntimeError("new physical integration check has not passed")
    if check["source_sha256"] != source_digest():
        raise RuntimeError("native source changed after physical integration check")
    if check["wrapper_sha256"] != sha(Path(__file__)):
        raise RuntimeError("stage wrapper changed after physical integration check")
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    manifest = read_json(manifest_path)
    def inspect(node):
        if isinstance(node, dict):
            if {"path", "sha256", "bytes"} <= node.keys():
                path = resolve(node["path"])
                if path.stat().st_size != node["bytes"] or sha(path) != node["sha256"]:
                    raise RuntimeError(f"manifest mismatch: {path}")
            for value in node.values():
                inspect(value)
        elif isinstance(node, list):
            for value in node:
                inspect(value)
    inspect(manifest)
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=("kernel", "factor", "cross", "coupling"), required=True)
    args = parser.parse_args()
    manifest = preflight()
    output = WORK / f"{PREFIX}-{args.stage}.json"
    if output.exists():
        raise RuntimeError(f"refusing to repeat or overwrite completed stage: {output}")
    kernel_path = TMP / f"{PREFIX}-kernel.f32"
    factor_path = WORK / f"{PREFIX}-factor.json"
    rank010 = WORK / "nonic-finite-case-010-rank.json"
    solve010 = WORK / "nonic-finite-case-010-solve.json"
    schur010 = WORK / "nonic-finite-case-010-schur-rank.json"
    old211 = WORK / "nonic-finite-case-211-rank.json"
    baseline = {str(p): sha(p) for p in (rank010, solve010, schur010, old211)}
    if args.stage == "kernel":
        command, coordinate_rows = kernel_command(
            rank010, solve010, schur010, TMP / f"{PREFIX}-kernel-index",
            output, kernel_path,
        )
        stdout, stderr, elapsed = run(command)
        result = read_json(output)
        result["kernel_coordinate_rows"] = coordinate_rows
        result["kernel_file"] = record(kernel_path)
    elif args.stage == "factor":
        old = read_json(old211)
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
            "--rows", old["rows"], "--cols", old["cols"], "--prime", 251,
            "--input", resolve(old["input_path"]), "--output", output,
            "--factor-output", TMP / f"{PREFIX}-211-factor.f32",
            "--coefficient-sha256", old["metadata"]["coefficient_sha256"],
            "--row-basis-sha256", old["metadata"]["row_basis_sha256"],
            "--column-basis-sha256", old["metadata"]["column_basis_sha256"],
            "--timeout-seconds", 300,
        ]
        stdout, stderr, elapsed = run(command)
        result = read_json(output)
        assert result["rank"] == old["rank"] == old["rows"]
        assert result["input_sha256"] == old["input_sha256"]
        result["purpose"] = "necessary solve-factor materialization of already certified full B211"
        result["old_rank_certificate"] = record(old211)
    elif args.stage == "cross":
        g_input = resolve(manifest["planned_sparse_stream"])
        if g_input.exists():
            raise RuntimeError("physical cross stream already exists; inspect instead of rerun")
        command = [
            build("nonic-mixed-cross-stream.cpp"),
            "--row-basis", resolve(manifest["row_basis"]["combined_basis"]["path"]),
            "--column-basis", resolve(manifest["column_basis"]["combined_basis"]["path"]),
            "--coeff", resolve(manifest["perturbation_binary"]["path"]),
            "--prime", 251, "--output", g_input,
        ]
        stdout, stderr, elapsed = run(command)
        result = {"status": "literal mixed cross stream generated",
                  "construction": json.loads(stdout), "matrix": record(g_input)}
        assert result["construction"]["rows"] == manifest["rows"]
        assert result["construction"]["columns"] == manifest["columns"]
    else:
        kernel = read_json(WORK / f"{PREFIX}-kernel.json")
        coordinate_rows = kernel["kernel_coordinate_rows"]
        incoming, incoming_record = incoming_file(manifest, coordinate_rows)
        g_input = resolve(manifest["planned_sparse_stream"])
        cross = read_json(WORK / f"{PREFIX}-cross.json")
        assert sha(g_input) == cross["matrix"]["sha256"]
        command = coupling_command(
            factor_path, kernel_path, g_input, manifest["rows"],
            manifest["row_old_wall_nullity"], TMP / f"{PREFIX}-coupling-index",
            output, TMP / f"{PREFIX}-U.f32", TMP / f"{PREFIX}-Z.f32",
            TMP / f"{PREFIX}-H2.f32", incoming, 10, coordinate_rows,
        )
        stdout, stderr, elapsed = run(command)
        result = read_json(output)
        result["incoming_construction"] = incoming_record
        result["kernel_certificate"] = record(WORK / f"{PREFIX}-kernel.json")
        result["factor_certificate"] = record(factor_path)
        result["cross_certificate"] = record(WORK / f"{PREFIX}-cross.json")
        result["target_rank"] = 442
        result["old_wall_rank_sum"] = 38754 + 39124
        result["formal_wall_rank_lower_bound"] = 38754 + 39124 + result["rank"]
        result["formal_wall_nullity_upper_bound"] = 78330 - result["formal_wall_rank_lower_bound"]
        result["target_met"] = result["rank"] == 442
        result["formal_identity"] = "Schur=A010+t^2*G*A211^-1*G^T; kernel leading term=t^2*H2+O(t^4)"
        result["scope"] = "one mixed character orbit (00,b=1); no complete mixed-family claim"
    if {str(p): sha(p) for p in (rank010, solve010, schur010, old211)} != baseline:
        raise RuntimeError("closed base certificate changed during stage")
    result.update({
        "stage": args.stage, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed,
        "source_sha256": source_digest(), "preparation_manifest": record(WORK / f"{PREFIX}-manifest.json"),
        "closed_certificate_sha256": baseline, "closed_certificate_unchanged": True,
    })
    publish(output, result)
    print(json.dumps({k: result[k] for k in (
        "stage", "status", "rank", "target_met", "formal_wall_nullity_upper_bound",
        "peak_resident_bytes", "wall_seconds",
    ) if k in result}, indent=2))


if __name__ == "__main__":
    main()
