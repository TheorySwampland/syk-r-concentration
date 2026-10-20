"""Necessary literal chi91 star production, one bounded stage per invocation."""

import argparse
import importlib.util
import json
from pathlib import Path
import tempfile


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("checked_mixed", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-chi91"


def stream_binary(name):
    source = WORK / name
    dependency = WORK / "nonic-wall-star-stream.cpp"
    key = p.sha(source)[:16] + p.sha(dependency)[:16]
    target = Path(tempfile.gettempdir()) / f"{source.stem}-{key}"
    if not target.exists():
        p.run(["clang++", "-std=c++17", "-O3", source, "-o", target], 180)
    return target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=("cross", "factor", "solve", "D", "schur"), required=True)
    stage = parser.parse_args().stage
    p.preflight()
    manifest_path = WORK / f"{PREFIX}-manifest.json"
    m = p.read_json(manifest_path)
    def inspect(node):
        if isinstance(node, dict):
            if {"path", "sha256", "bytes"} <= node.keys():
                file = p.resolve(node["path"])
                assert file.stat().st_size == node["bytes"] and p.sha(file) == node["sha256"]
            for value in node.values():
                inspect(value)
        elif isinstance(node, list):
            for value in node:
                inspect(value)
    inspect(m)
    row_count, column_count = 16078, 27508
    assert m["row_basis"]["bytes"] == row_count * 4
    assert m["column_basis"]["bytes"] == column_count * 4
    names = {"cross": "B-construction", "factor": "rank", "solve": "solve",
             "D": "D-construction", "schur": "schur"}
    output = WORK / f"{PREFIX}-{names[stage]}.json"
    if output.exists():
        raise RuntimeError(f"refusing to repeat completed stage: {output}")
    rank_path, solve_path = WORK / f"{PREFIX}-rank.json", WORK / f"{PREFIX}-solve.json"
    if stage in ("cross", "D"):
        source = "nonic-wall-star-stream.cpp" if stage == "cross" else "nonic-wall-D-stream.cpp"
        command = [str(stream_binary(source)), *m[
            "planned_B_argv" if stage == "cross" else "planned_D_argv"
        ][1:]]
        raw_path = p.resolve(command[command.index("--output") + 1])
        if raw_path.exists():
            raise RuntimeError("stream already exists; inspect rather than rerun")
        stdout, stderr, elapsed = p.run(command)
        construction = json.loads(stdout)
        assert construction["rows"] == (row_count if stage == "cross" else column_count)
        assert construction["columns"] == column_count
        result = {"status": "literal chi91 physical stream generated",
                  "construction": construction, "matrix": p.record(raw_path),
                  "generator_source": p.record(WORK / source),
                  "included_source": p.record(WORK / "nonic-wall-star-stream.cpp")}
    elif stage == "factor":
        cross = p.read_json(WORK / f"{PREFIX}-B-construction.json")
        raw_path = p.resolve(cross["matrix"]["path"])
        assert p.sha(raw_path) == cross["matrix"]["sha256"]
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
            "--rows", row_count, "--cols", column_count, "--prime", 251,
            "--input", raw_path, "--output", output,
            "--factor-output", p.TMP / f"{PREFIX}-factor.f32",
            "--seed", 202610213111485251,
            "--coefficient-sha256", m["old_coefficient_json"]["sha256"],
            "--row-basis-sha256", m["row_basis"]["sha256"],
            "--column-basis-sha256", m["column_basis"]["sha256"],
            "--source-sha256", p.sha(WORK / "nonic-wall-star-stream.cpp"),
            "--timeout-seconds", 300,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        result["full_row_rank"] = result["rank"] == row_count
    elif stage == "solve":
        rank = p.read_json(rank_path)
        if rank["rank"] != row_count:
            raise RuntimeError("unexpected B deficiency; stop before a new reduction")
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-rank-engine.py",
            "--solve-certificate", rank_path, "--kernel-output", p.TMP / f"{PREFIX}-X.f32",
            "--output", output, "--timeout-seconds", 300,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
    else:
        d = p.read_json(WORK / f"{PREFIX}-D-construction.json")
        raw_path = p.resolve(d["matrix"]["path"])
        assert p.sha(raw_path) == d["matrix"]["sha256"]
        command = [
            "uv", "run", "--no-project", "python", WORK / "nonic-wall-schur-engine.py",
            "--solve-certificate", solve_path, "--d-input", raw_path,
            "--matrix-output", p.TMP / f"{PREFIX}-schur.f32", "--output", output,
        ]
        stdout, stderr, elapsed = p.run(command)
        result = p.read_json(output)
        assert result["physical_wall_dimension"] == row_count + column_count
        result["physical_provenance"] = {
            "coefficient_json": m["old_coefficient_json"],
            "coefficient_binary": m["old_coefficient_binary"],
            "row_basis": m["row_basis"], "column_basis": m["column_basis"],
            "D_construction": p.record(WORK / f"{PREFIX}-D-construction.json"),
        }
        result["scope"] = "new literal old character 91; canonical old210 was not rerun"
    result.update({
        "stage": stage, "command": list(map(str, command)),
        "process_limit_seconds": 300, "wall_seconds": elapsed,
        "preparation_manifest": p.record(manifest_path),
        "source_sha256": p.source_digest(), "wrapper_sha256": p.sha(Path(__file__)),
        "literal_old_character": 91, "coefficient_seed": 202610213111485251,
        "star_coordinate": 21, "expected_incoming_dimension": 0,
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "stage", "status", "rank", "full_row_rank", "physical_wall_rank",
        "physical_wall_dimension", "residual_nullity",
        "peak_resident_bytes", "wall_seconds",
    ) if key in result}, indent=2))


if __name__ == "__main__":
    main()
