"""Compile and run the independent immutable-mask certificate verifier.

Run from any directory with `uv run python <path-to-this-file>`.
Only Python's standard library and a C++17 compiler are required.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def certificate_input(data: dict) -> str:
    assert len(data["colors"]) == len(data["counts"])
    scalar = [data["q"], data["p"], data["n"], len(data["colors"])]
    for color, count in zip(data["colors"], data["counts"]):
        scalar.extend([color, count])
    scalar.append(len(data["remaining"]))
    scalar.extend(data["remaining"])
    scalar.append(len(data["tail_component"]))
    for component in data["tail_component"]:
        scalar.append(len(component))
        scalar.extend(component)
    assert all(type(value) is int and value >= 0 for value in scalar)
    return " ".join(map(str, scalar)) + "\n"


def main() -> None:
    compiler = shutil.which("clang++") or shutil.which("g++")
    if compiler is None:
        raise RuntimeError("C++17 compiler unavailable")
    source = HERE / "nonic-symmetric-review.cpp"
    output = {
        "method": "independent bitmap membership with exhaustive complement enumeration or live-mask scan, followed by full residual replay",
        "source_sha256": digest(source),
        "driver_sha256": digest(Path(__file__)),
        "certificate": [],
    }
    with tempfile.TemporaryDirectory(prefix="nonic-symmetric-review-") as temporary:
        executable = Path(temporary) / "review"
        subprocess.run(
            [compiler, "-std=c++17", "-O2", "-Wall", "-Wextra", "-pedantic", str(source), "-o", str(executable)],
            check=True,
        )
        for q in (9,):
            path = HERE / f"nonic-symmetric-q{q}-certificate.json"
            data = json.loads(path.read_text())
            assert digest(path) == "603374399317b304b17d09c4f13a9dc30fa42031e3889295207465a8d4e6656a"
            result = subprocess.run(
                [str(executable)], input=certificate_input(data), text=True, stdout=subprocess.PIPE, check=True
            )
            replay = json.loads(result.stdout)
            assert replay["initial_vertex_count"] == data["initial_vertex_count"]
            assert replay["residual_vertex_count"] == data["singleton_vertex_count"]
            assert replay["residual_edge_count"] == data["singleton_edge_count"]
            assert replay["omitted_count"] == data["singleton_isolated_count"]
            assert replay["tail_vertex_count"] == data["double_cover_matching_size"]
            assert replay["odd_cycle_count"] == data["odd_cycle_count"]
            assert replay["monomial_total_degree"] == replay["certified_rank"]
            replay["certificate_file"] = path.name
            replay["certificate_sha256"] = digest(path)
            output["certificate"].append(replay)
    destination = HERE / "nonic-symmetric-review.json"
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
