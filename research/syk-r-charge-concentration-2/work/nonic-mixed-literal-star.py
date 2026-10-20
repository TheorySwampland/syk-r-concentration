"""Run one bounded star stage for a prepared literal-character manifest.

    uv run --no-project python <this.py> --prefix nonic-mixed-chi344 \
        --stage cross|factor|solve|D|schur

Each invocation finishes its certificate metadata before another stage can
consume that certificate. Existing streams, factors, and stages are preserved.
"""

import argparse
import importlib.util
import json
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("literal_chi91", WORK / "nonic-mixed-chi91.py")
chi91 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(chi91)
p = chi91.p
ARRAY_LIMIT = 2 << 30
PROCESS_LIMIT = 300


def inspect_record(node):
    if isinstance(node, dict):
        if {"path", "sha256", "bytes"} <= node.keys():
            path = p.resolve(node["path"])
            if path.stat().st_size != node["bytes"] or p.sha(path) != node["sha256"]:
                raise RuntimeError(f"manifest or artifact mismatch: {path}")
        for value in node.values():
            inspect_record(value)
    elif isinstance(node, list):
        for value in node:
            inspect_record(value)


def require_fresh(path):
    if path.exists():
        raise RuntimeError(f"refusing to repeat or overwrite completed output: {path}")


def load_stage(path, stage, manifest_record, character):
    value = p.read_json(path)
    if (not value.get("literal_stage_metadata_complete")
            or value.get("stage") != stage
            or value.get("literal_old_character") != character
            or value.get("preparation_manifest", {}).get("sha256") != manifest_record["sha256"]):
        raise RuntimeError(f"stage metadata is incomplete or belongs to another manifest: {path}")
    return value


def stream_command(stage, manifest, prefix):
    source = "nonic-wall-star-stream.cpp" if stage == "cross" else "nonic-wall-D-stream.cpp"
    planned = list(manifest["planned_B_argv" if stage == "cross" else "planned_D_argv"])
    arguments = planned[1:]
    if len(arguments) % 2 or len(set(arguments[::2])) != len(arguments[::2]):
        raise RuntimeError("planned stream arguments must contain distinct option/value pairs")
    options = dict(zip(arguments[::2], arguments[1::2]))
    expected = {
        "--coeff": manifest["old_coefficient_binary"]["path"],
        "--prime": str(manifest["prime"]),
        "--coordinate": str(manifest["coordinate"]),
        "--output": str(p.TMP / f"{prefix}-{'cross-block' if stage == 'cross' else 'D'}.bin"),
    }
    if stage == "cross":
        expected.update({"--row-basis": manifest["row_basis"]["path"],
                         "--column-basis": manifest["column_basis"]["path"]})
    else:
        expected["--basis"] = manifest["column_basis"]["path"]
    if set(options) != set(expected):
        raise RuntimeError("planned stream options do not match the checked constructor interface")
    for key, value in expected.items():
        if key in ("--prime", "--coordinate"):
            same = str(options[key]) == value
        else:
            same = p.resolve(options[key]).resolve() == p.resolve(value).resolve()
        if not same:
            raise RuntimeError(f"planned stream argument disagrees with manifest: {key}")
    raw_path = p.resolve(options["--output"])
    require_fresh(raw_path)
    return [chi91.stream_binary(source), *arguments], raw_path, source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", required=True)
    parser.add_argument("--stage", choices=("cross", "factor", "solve", "D", "schur"),
                        required=True)
    args = parser.parse_args()
    prefix, stage = args.prefix, args.stage
    if not re.fullmatch(r"nonic-mixed-chi[0-9]+", prefix):
        parser.error("prefix must have the form nonic-mixed-chi<literal character>")
    p.preflight()
    manifest_path = WORK / f"{prefix}-manifest.json"
    m = p.read_json(manifest_path)
    inspect_record(m)
    manifest_record = p.record(manifest_path)
    row_count, column_count = m["row_count"], m["column_count"]
    character, coordinate, seed = m["literal_character"], m["coordinate"], m["coefficient_seed"]
    incoming = m["incoming_degree_two_dimension"]
    if int(prefix.removeprefix("nonic-mixed-chi")) != character:
        raise RuntimeError("prefix and literal character disagree")
    if (not 0 < row_count <= column_count or row_count + column_count != m["source_dimension"]
            or m["prime"] != 251 or incoming < 0
            or not 0 <= coordinate < len(m["coordinate_charges"])):
        raise RuntimeError("invalid physical star dimensions, prime, coordinate, or incoming count")
    if (m["row_basis"]["bytes"] != 4 * row_count
            or m["column_basis"]["bytes"] != 4 * column_count
            or m["source_basis"]["bytes"] != 4 * m["source_dimension"]):
        raise RuntimeError("basis byte counts disagree with manifest dimensions")
    array_limit = min(m.get("planned_rank_array_limit_bytes", ARRAY_LIMIT), ARRAY_LIMIT)
    if row_count * column_count * 4 > array_limit:
        raise RuntimeError("planned factor array exceeds the existing rank-engine cap")
    names = {"cross": "B-construction", "factor": "rank", "solve": "solve",
             "D": "D-construction", "schur": "schur"}
    output = WORK / f"{prefix}-{names[stage]}.json"
    require_fresh(output)
    rank_path, solve_path = WORK / f"{prefix}-rank.json", WORK / f"{prefix}-solve.json"
    dependencies = {}
    if stage in ("cross", "D"):
        command, raw_path, source = stream_command(stage, m, prefix)
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        construction = json.loads(stdout)
        if (construction["rows"] != (row_count if stage == "cross" else column_count)
                or construction["columns"] != column_count):
            raise RuntimeError("constructed stream dimensions disagree with manifest")
        result = {
            "status": "literal physical stream generated", "construction": construction,
            "matrix": p.record(raw_path), "generator_source": p.record(WORK / source),
            "included_source": p.record(WORK / "nonic-wall-star-stream.cpp"),
        }
    elif stage == "factor":
        cross_path = WORK / f"{prefix}-B-construction.json"
        cross = load_stage(cross_path, "cross", manifest_record, character)
        inspect_record(cross["matrix"])
        raw_path = p.resolve(cross["matrix"]["path"])
        factor_output = p.TMP / f"{prefix}-factor.f32"
        require_fresh(factor_output)
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
            "--rows", row_count, "--cols", column_count, "--prime", m["prime"],
            "--input", raw_path, "--output", output, "--factor-output", factor_output,
            "--seed", seed, "--coefficient-sha256", m["old_coefficient_json"]["sha256"],
            "--row-basis-sha256", m["row_basis"]["sha256"],
            "--column-basis-sha256", m["column_basis"]["sha256"],
            "--source-sha256", p.sha(WORK / "nonic-wall-star-stream.cpp"),
            "--max-matrix-bytes", array_limit, "--timeout-seconds", PROCESS_LIMIT,
        ]
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        result = p.read_json(output)
        result["full_row_rank"] = result["rank"] == row_count
        dependencies["B_construction"] = p.record(cross_path)
    elif stage == "solve":
        rank = load_stage(rank_path, "factor", manifest_record, character)
        if (rank["rank"] != row_count or rank["rows"] != row_count
                or rank["cols"] != column_count or not rank["full_row_rank"]):
            raise RuntimeError("B is not full row rank; a different reduction is required")
        kernel_output = p.TMP / f"{prefix}-X.f32"
        require_fresh(kernel_output)
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
            "--solve-certificate", rank_path, "--kernel-output", kernel_output,
            "--output", output, "--timeout-seconds", PROCESS_LIMIT,
        ]
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        result = p.read_json(output)
        dependencies["rank"] = p.record(rank_path)
    else:
        solve = load_stage(solve_path, "solve", manifest_record, character)
        if solve["rank"] != row_count or solve["cols"] != column_count:
            raise RuntimeError("solve dimensions disagree with the full-row-rank star")
        d_path = WORK / f"{prefix}-D-construction.json"
        d = load_stage(d_path, "D", manifest_record, character)
        inspect_record(d["matrix"])
        raw_path = p.resolve(d["matrix"]["path"])
        matrix_output = p.TMP / f"{prefix}-schur.f32"
        require_fresh(matrix_output)
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-schur-engine.py",
            "--solve-certificate", solve_path, "--d-input", raw_path,
            "--matrix-output", matrix_output, "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command, PROCESS_LIMIT)
        result = p.read_json(output)
        if result["physical_wall_dimension"] != m["source_dimension"]:
            raise RuntimeError("Schur result has the wrong physical dimension")
        dependencies.update({"solve": p.record(solve_path), "D_construction": p.record(d_path)})
    source_hash = p.source_digest()
    source_hash.update({name: p.sha(WORK / name) for name in (
        "nonic-wall-D-stream.cpp", "nonic-wall-rank-engine.py",
        "nonic-wall-schur-engine.py", "nonic-mixed-chi91.py", "nonic-mixed-second-order.py",
    )})
    result.update({
        "stage": stage, "prefix": prefix, "command": list(map(str, command)),
        "process_limit_seconds": PROCESS_LIMIT, "wall_seconds": elapsed,
        "preparation_manifest": manifest_record, "source_sha256": source_hash,
        "wrapper_sha256": p.sha(Path(__file__)), "literal_old_character": character,
        "coefficient_seed": seed, "star_coordinate": coordinate,
        "expected_incoming_dimension": incoming, "source_dimension": m["source_dimension"],
        "stage_input": dependencies, "literal_stage_metadata_complete": True,
        "physical_provenance": {
            "coefficient_json": m["old_coefficient_json"],
            "coefficient_binary": m["old_coefficient_binary"],
            "row_basis": m["row_basis"], "column_basis": m["column_basis"],
        },
        "scope": f"literal old character {character}; physical star coordinate {coordinate}",
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "full_row_rank", "physical_wall_rank",
        "physical_wall_dimension", "residual_nullity", "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
