# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0"]
# ///
"""Reproduce the bounded septic terminal completion.

    uv run colored-matching-terminal.py --write
    uv run colored-matching-terminal.py

The first 5000 colors are the recorded NumPy seed-20261020 prefix.
Remaining colors are processed in lexicographic support order. A color
with no edge on the initial survivors can be omitted permanently.
The native program only enumerates pairs of those 13522 survivors.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import time

import numpy as np


def sha256(value):
    return hashlib.sha256(
        json.dumps(value, separators=(",", ":")).encode()
    ).hexdigest()


def run(prefix_override=None):
    started = time.monotonic()
    directory = Path(__file__).parent
    spec = importlib.util.spec_from_file_location(
        "colored_matching", directory / "colored-matching-experiment.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    summary, state = module.probe_q7(return_state=True, color_prefix=prefix_override)
    prior = json.loads((directory / "colored-matching-experiment.json").read_text())
    assert summary == prior["scaling_probe"]
    ids = state["survivor_id"]
    masks = state["masks"]
    prefix = state["prefix"]
    assert len(ids) == 13522 and len(prefix) == len(set(prefix)) == 5000
    rows = ["23 5000 13522", *map(str, prefix)]
    rows.extend(f"{i} {masks[i]}" for i in ids)
    native_source = directory / "colored-matching-terminal.cpp"
    with tempfile.TemporaryDirectory(prefix="colored-matching-terminal-") as tmp:
        executable = Path(tmp) / "terminal"
        subprocess.run(
            ["c++", "-O3", "-std=c++17", str(native_source), "-o", str(executable)],
            check=True,
            timeout=60,
        )
        completed = subprocess.run(
            [str(executable)],
            input="\n".join(rows) + "\n",
            capture_output=True,
            text=True,
            check=True,
            timeout=240,
        )
    result = json.loads(completed.stdout)
    assert result["input_survivor_count"] == 13522
    assert result["candidate_pair_checks"] == 13522 * 13521 // 2
    assert result["unmatched_count"] + 2 * result["additional_pair_count"] == 13522
    assert result["terminal_pairwise_intersecting"]
    # Check every returned survivor against the exact prefix's vertex table.
    assert len({i for i, _ in result["unmatched_vertex"]}) == result["unmatched_count"]
    assert all(int(masks[i]) == m for i, m in result["unmatched_vertex"])
    initial_survivor_ids = set(map(int, ids))
    assert all(i in initial_survivor_ids for i, _ in result["unmatched_vertex"])
    result.update(
        {
            "q": 7,
            "n": 23,
            "degree": 8,
            "total_vertex_count": 490314,
            "prefix_seed": 20261020,
            "prefix_color_count": 5000,
            "prefix_active_color_count": summary["active_color_count"],
            "continuation_order": "Lexicographic order of unused 7-subset supports.",
            "prefix_color_mask_sha256": sha256(prefix),
            "prefix_color_mask": prefix,
            "input_survivor_sha256": sha256(
                [[int(i), int(masks[i])] for i in ids]
            ),
            "unmatched_vertex_sha256": sha256(result["unmatched_vertex"]),
            "total_pair_count": (490314 - result["unmatched_count"]) // 2,
            "combined_active_color": state["active_color"]
            + result["active_continuation_color"],
            "coordinate_maximum_fraction": max(result["coordinate_occurrence"])
            / result["unmatched_count"],
            "numpy_version": np.__version__,
            "wall_seconds_including_prefix_and_compile": time.monotonic() - started,
            "physical_matrix_allocated": False,
        }
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    target = Path(__file__).with_suffix(".json")
    expected = json.loads(target.read_text()) if target.exists() else None
    prefix_override = expected.get("prefix_color_mask") if expected else None
    result = run(prefix_override)
    assert sum(count for _, count in result["combined_active_color"]) == result[
        "total_pair_count"
    ]
    if args.write:
        target.write_text(json.dumps(result, indent=2) + "\n")
    else:
        ignored = {
            "native_elapsed_seconds",
            "wall_seconds_including_prefix_and_compile",
            "numpy_version",
        }
        assert {k: v for k, v in result.items() if k not in ignored} == {
            k: v for k, v in expected.items() if k not in ignored
        }
    print(
        json.dumps(
            {
                k: v
                for k, v in result.items()
                if k not in {
                    "unmatched_vertex",
                    "active_continuation_color",
                    "prefix_color_mask",
                    "combined_active_color",
                }
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
