"""Run only the existing G2 fixture through the safe undecic PLUQ adapters."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


DIRECTORY = Path(__file__).resolve().parent
FROZEN_FIXTURE = DIRECTORY / "undecic-symmetric-fixture.py"
FROZEN_FIXTURE_SHA256 = "f7dcbf682ae4c40efd3116bea17d7c88294f1634cb877b744719312dbecb5988"
LOCAL_PLUQ_SHA256 = "0e9617bc6875a50d4711b235ecda47a8243f72b402640b90a624cead7afb3c31"
VALIDATED_NONIC_CERTIFICATE = DIRECTORY / "nonic-pluq-safe-full-certificate.json"
VALIDATED_NONIC_SHA256 = "8f30b0f2d40a89c47e7d75324f1a76bf8114763d96defdb42b728a97a9f0e476"
ENTRY = "FFPACK::_PLUQ_nonic_safe_st"


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def options(argument) -> dict[str, str]:
    require(len(argument) % 2 == 0, "the existing fixture must pass option/value pairs")
    result = {}
    for index in range(0, len(argument), 2):
        key = str(argument[index])
        require(key.startswith("--") and key not in result, "invalid repeated fixture option")
        result[key] = str(argument[index + 1])
    return result


def trace(report: dict, rows: int, columns: int, rank: int) -> dict:
    # The dedicated wrapper publishes the native trace as a retained artifact.
    backend = report["safe_pluq"]
    record = backend["trace"]
    path = Path(record["path"])
    require(digest(path) == record["sha256"], "safe PLUQ trace digest changed")
    value = json.loads(path.read_bytes())
    counter = value["counters"]
    require(
        value["status"] == "unique_safe_pluq_completed"
        and value["entry_function"] == ENTRY
        and value["local_pluq_sha256"] == LOCAL_PLUQ_SHA256
        and (value["rows"], value["cols"], value["rank"]) == (rows, columns, rank)
        and value["basecase_threshold"] == 256
        and counter["entered_calls"] > 0
        and counter["entered_calls"] == counter["completed_calls"]
        and counter["depth"] == 0,
        "the fixture did not complete the unique safe PLUQ entry",
    )
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-directory", type=Path,
        default=DIRECTORY / "undecic-safe-symmetric-fixture",
    )
    argument = parser.parse_args()
    output = argument.output_directory.resolve()
    require(not output.exists(), "the safe fixture destination must be fresh")
    require(digest(FROZEN_FIXTURE) == FROZEN_FIXTURE_SHA256, "the frozen fixture changed")
    previous = json.loads((DIRECTORY / "undecic-symmetric-fixture/result.json").read_bytes())
    frozen = previous["source_sha256"]
    require(
        all(digest(DIRECTORY / name) == expected for name, expected in frozen.items()),
        "a frozen undecic source changed",
    )
    require(
        digest(DIRECTORY / "nonic-pluq-safe-st.inl") == LOCAL_PLUQ_SHA256,
        "the validated local PLUQ body changed",
    )
    require(
        digest(VALIDATED_NONIC_CERTIFICATE) == VALIDATED_NONIC_SHA256,
        "the referenced whole-B validation record changed",
    )
    old = load_module("frozen_undecic_fixture", FROZEN_FIXTURE)
    count = {"constructor": 0, "rank": 0, "solve": 0, "schur": 0}
    launches = []

    def invoke(script: str, *argument) -> None:
        option = options(argument)
        selected = script
        if script == "undecic-wall-stream.py":
            row = Path(option["--row-basis"]).stat().st_size // 8
            column = Path(option["--column-basis"]).stat().st_size // 8
            specification = (
                option["--mode"], int(option["--ambient"]),
                int(option["--source-degree"]), int(option["--coefficient-degree"]),
                row, column,
            )
            require(
                specification in {
                    ("pair", 7, 2, 3, 21, 21),
                    ("B", 7, 2, 3, 6, 15),
                    ("D", 7, 2, 3, 15, 15),
                    ("pair", 35, 16, 3, 2, 2),
                },
                "fixture construction exceeds the authorized tiny physical blocks",
            )
            count["constructor"] += 1
        elif script == "undecic-wall-rank-engine.py":
            selected = "undecic-wall-safe-rank-engine.py"
            if "--solve-certificate" in option:
                parent = json.loads(Path(option["--solve-certificate"]).read_bytes())
                require(
                    (parent["rows"], parent["cols"], parent["rank"]) == (6, 15, 6),
                    "fixture solve exceeds the authorized G2 dimensions",
                )
                count["solve"] += 1
            else:
                require(
                    (int(option["--rows"]), int(option["--cols"]), int(option["--prime"]))
                    == (6, 15, 251),
                    "fixture rank exceeds the authorized G2 dimensions",
                )
                count["rank"] += 1
        elif script == "undecic-wall-schur-engine.py":
            selected = "undecic-wall-safe-schur-engine.py"
            solve = json.loads(Path(option["--solve-certificate"]).read_bytes())
            require(
                (solve["rows"], solve["cols"], solve["rank"], solve["kernel_dimension"])
                == (6, 15, 6, 9),
                "fixture Schur stage exceeds the authorized G2 dimensions",
            )
            count["schur"] += 1
        else:
            raise RuntimeError(f"unexpected fixture executable: {script}")
        require(int(option.get("--prime", 251)) == 251, "unexpected fixture field")
        command = [sys.executable, str(DIRECTORY / selected), *(str(v) for v in argument)]
        launches.append({"script": selected, "argument": [str(v) for v in argument]})
        subprocess.run(command, check=True, timeout=350)

    old.invoke = invoke
    original_argv = sys.argv
    try:
        sys.argv = [str(FROZEN_FIXTURE), "--output-directory", str(output)]
        old.main()
    finally:
        sys.argv = original_argv
    require(
        count == {"constructor": 4, "rank": 1, "solve": 1, "schur": 1},
        "the fixture did not follow its single authorized execution sequence",
    )
    rank = json.loads((output / "rank.json").read_bytes())
    schur = json.loads((output / "schur.json").read_bytes())
    rank_trace = trace(rank, 6, 15, 6)
    schur_trace = trace(schur, 9, 9, 9)
    require(
        all(digest(DIRECTORY / name) == expected for name, expected in frozen.items()),
        "a frozen source changed during the fixture",
    )
    result_path = output / "result.json"
    result = json.loads(result_path.read_bytes())
    source_names = [
        "undecic-pluq-safe-adapter.h",
        "undecic-wall-safe-rank-engine.cpp", "undecic-wall-safe-rank-engine.py",
        "undecic-wall-safe-schur-engine.cpp", "undecic-wall-safe-schur-engine.py",
        "undecic-safe-symmetric-fixture.py", "nonic-pluq-safe-st.inl",
    ]
    source_names += [
        path.name for path in sorted(DIRECTORY.glob("undecic-safe-*.py"))
        if path.name not in source_names
    ]
    result.update({
        "status": "existing G2 physical fixture passed through the unique safe PLUQ entry",
        "frozen_fixture": {"path": str(FROZEN_FIXTURE), "sha256": FROZEN_FIXTURE_SHA256},
        "frozen_undecic_source_unchanged": {name: True for name in frozen},
        "safe_backend": {
            "entry_function": ENTRY,
            "local_pluq_sha256": LOCAL_PLUQ_SHA256,
            "rank_trace": rank_trace,
            "schur_trace": schur_trace,
            "unique_entry_reached_in_both_rank_stages": True,
            "small_fixture_reaches_basecase_only": True,
            "safe_s_t_move_exercised_by_this_fixture": False,
            "previous_full_B_validation": {
                "path": str(VALIDATED_NONIC_CERTIFICATE),
                "sha256": VALIDATED_NONIC_SHA256,
                "recomputed_by_this_fixture": False,
            },
        },
        "authorized_stage_count": count,
        "launch": launches,
        "production_launched": False,
    })
    result["source_sha256"].update({
        name: digest(DIRECTORY / name) for name in source_names
    })
    result["artifact"] = {
        path.name: {"sha256": digest(path), "bytes": path.stat().st_size}
        for path in sorted(output.iterdir()) if path.is_file() and path != result_path
    }
    result_path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"safe_backend": result["safe_backend"], "result": str(result_path)}, indent=2))


if __name__ == "__main__":
    main()
