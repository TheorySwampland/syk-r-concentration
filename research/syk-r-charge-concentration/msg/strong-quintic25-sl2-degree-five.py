"""Verify frozen inputs and execute the sole fixed degree-five calculation.

Run with uv run <this file> /tmp/strong-quintic25-sl2-degree-five.
This runner does not compile a program, select a tuple, retry a run, or replay
the accepted product gate. It reads that gate's stored ten-row minor only.
"""

import hashlib
import json
from pathlib import Path
import platform
import struct
import subprocess
import sys
import time


PRIME = 65521
CPP_SHA256 = "0eeb0485eadc117d357ad16d889c598e4cc3512cb0207a9d0810d8d80daa6417"
FROZEN = {
    "strong-quintic25-sl2-degree-five-plan.md":
        "8988c242e5d7b60407511b8a252ba998fb956c4a906e5466e0e7b6567bc03dbc",
    "strong-quintic25-sl2-degree-five-plan.json":
        "9f1fde7752afb95c28f762610cb61ac385e3745cebf4ef6ca654e59c504307b2",
    "strong-quintic25-sl2-product-plan.json":
        "990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72",
    "strong-quintic25-sl2-product-review.md":
        "5f553fa9bafbb226e94cd546fe5a3f41d537acadfc49d06d8ff4175f1a0c6d8c",
    "strong-quintic25-sl2-product-certificate.json":
        "9ef5f8f0220365960e264abd7cf58ba6c46133a2c021ed412bfcfd777e5bb4f9",
    "strong-quintic25-sl2-product-degree-ten.bin":
        "8a48b48996c1cefbf6a8aa48000d5fe3ef3712b86f3fa1677f3ab33f4ad256ea",
    "strong-quintic25-sl2-character-count.json":
        "9a0e871369e1db43b130afd39e5c0e1b27277e736161801a08fbb26aa7327c99",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: uv run degree-five.py compiled-executable")
    runner = Path(__file__).resolve()
    base = runner.parent
    source = runner.with_suffix(".cpp")
    executable = Path(sys.argv[1]).resolve()
    if digest(source) != CPP_SHA256:
        raise SystemExit("The C++ source differs from the frozen generator")
    for name, expected in FROZEN.items():
        if digest(base / name) != expected:
            raise SystemExit(f"Frozen input hash mismatch: {name}")
    plan = json.loads((base / "strong-quintic25-sl2-degree-five-plan.json").read_text())
    old = json.loads((base / "strong-quintic25-sl2-product-certificate.json").read_text())
    assert plan["prime"] == old["prime"] == PRIME
    assert plan["fixed_coefficients_in_frozen_C0_through_C4_basis"] == [1] * 5
    expected_spins = list(range(1, 49)) + [50]
    nonsinglets = [item for item in plan["block"] if item["spin"] != 0]
    assert [item["spin"] for item in nonsinglets] == expected_spins
    assert sum(
        (2 * item["spin"] + 1) * item["required_multiplicity_rank"]
        for item in plan["block"]
    ) == 53129

    chart = next(item for item in old["source_charts"] if item["degree"] == 5)
    assert chart["complete"] and chart["raising_check"] and chart["lowering_check"]
    assert chart["raising_rank"] == 1389
    masks = chart["source_masks_in_lex_tuple_order"]
    basis = chart["normalized_kernel_columns"]
    assert len(masks) == 1394 and len(basis) == 5
    assert all(len(column) == 1394 for column in basis)
    coefficient = [sum(column[row] for column in basis) % PRIME for row in range(1394)]
    assert [coefficient[column] for column in chart["free_columns"]] == [1] * 5

    product = next(item for item in old["products"] if item["degree"] == 10)
    assert product["rank"] == product["columns"] == 10
    assert product["minor_determinant"] == 6387
    rows = product["pivot_row_indices"]
    row_masks = product["pivot_row_masks"]
    pairs = [(a, b) for a in range(5) for b in range(a + 1, 5)]
    restricted = []
    # Import exactly the reviewed physical ten-row witness. No wedge products
    # or old physical matrices are regenerated here.
    with (base / "strong-quintic25-sl2-product-degree-ten.bin").open("rb") as stream:
        for row in rows:
            stream.seek(row * 10 * 2)
            stored = struct.unpack("<10H", stream.read(20))
            restricted.append([
                sum(value * (int(b == i) - int(a == i))
                    for value, (a, b) in zip(stored, pairs)) % PRIME
                for i in range(4)
            ])

    prefix = base / "strong-quintic25-sl2-degree-five"
    input_path = Path(str(prefix) + "-input.txt")
    certificate_path = Path(str(prefix) + "-certificate.json")
    record_path = Path(str(prefix) + "-run.json")
    for path in (input_path, certificate_path, record_path):
        if path.exists():
            raise SystemExit(f"Refusing a repeat or overwrite: {path.name}")
    lines = ["QUINTIC25_FIXED_DEGREE_FIVE_V1", str(PRIME), str(len(masks))]
    lines += [f"{mask} {value}" for mask, value in zip(masks, coefficient)]
    lines.append("10 4")
    lines += [
        " ".join(map(str, [row, mask] + values))
        for row, mask, values in zip(rows, row_masks, restricted)
    ]
    lines.append("49")
    lines += [
        " ".join(map(str, [
            item["spin"], item["source_weight_dimension"], item["raising_rows"],
            item["source_multiplicity"], item["target_raw_weight_dimension"],
        ]))
        for item in nonsinglets
    ]
    input_path.write_text("\n".join(lines) + "\n")
    runner_sha = digest(runner)
    input_sha = digest(input_path)
    command = [
        "/usr/bin/time", "-l", str(executable), str(input_path), str(certificate_path),
        CPP_SHA256, runner_sha, input_sha,
    ]
    start = time.perf_counter()
    process = subprocess.Popen(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output_lines = []
    assert process.stdout is not None and process.stderr is not None
    for line in process.stdout:
        output_lines.append(line)
        print(line, end="", flush=True)
    time_stderr = process.stderr.read()
    returncode = process.wait()
    elapsed = time.perf_counter() - start
    print(time_stderr, end="", flush=True)
    checks = {}
    if certificate_path.exists():
        certificate = json.loads(certificate_path.read_text())
        blocks = certificate["nonsinglet_blocks"]
        checks = {
            "generator_binding": certificate["generator_sha256"] == CPP_SHA256,
            "runner_binding": certificate["runner_sha256"] == runner_sha,
            "input_binding": certificate["input_sha256"] == input_sha,
            "fixed_prime_and_tuple":
                certificate["prime"] == PRIME and certificate["fixed_tuple"] == [1] * 5,
            "ascending_block_prefix":
                [item["spin"] for item in blocks] == expected_spins[:len(blocks)],
            "coefficient_matches_import":
                certificate["coefficient_values_mod_prime"] == coefficient,
            "pair_count_bound":
                sum(item["nonzero_coefficient_pair_checks"] for item in blocks)
                <= plan["cost"]["new_literal_wedge_pair_checks_upper"],
            "source_elimination_update_bound":
                sum(item["chart"]["elimination_update_slots"] for item in blocks)
                <= plan["cost"]["new_naive_raising_row_update_slots_upper"],
            "raw_image_rank_update_bound":
                sum(item["minor"]["elimination_update_slots"] for item in blocks)
                <= plan["cost"]["new_naive_raw_image_rank_update_slots_upper"],
            "peak_raw_image_slot_bound":
                max((item["target_weight_dimension"] * item["required_rank"] for item in blocks),
                    default=0) <= plan["cost"]["peak_raw_image_slots"],
        }
    artifacts = {}
    for path in (source, runner, input_path, certificate_path):
        if path.exists():
            artifacts[path.name] = {"bytes": path.stat().st_size, "sha256": digest(path)}
    record = {
        "execution_status": "completed" if returncode == 0 else "stopped_without_retry",
        "platform": platform.platform(),
        "accepted_product_commit_reported_by_parent": "32e3d2c",
        "verified_frozen_input_sha256": FROZEN,
        "generator_sha256": CPP_SHA256,
        "runner_sha256": runner_sha,
        "executable_sha256": digest(executable),
        "compile_command": [
            "clang++", "-O3", "-std=c++20", "-Wall", "-Wextra", "-pedantic",
            str(source), "-o", str(executable),
        ],
        "command": command,
        "returncode": returncode,
        "observed_outer_elapsed_seconds": elapsed,
        "stdout": "".join(output_lines),
        "time_stderr": time_stderr,
        "coefficient_nonzero_terms": sum(value != 0 for value in coefficient),
        "postrun_arithmetic_and_binding_check": checks,
        "planned_count_bounds": plan["cost"],
        "measurement_scope": (
            "Observed generator process time and maximum resident set size from "
            "/usr/bin/time -l; macOS reports that RSS in bytes. These observations "
            "are separate from count-based array and arithmetic bounds. No "
            "independent reconstruction is included."
        ),
        "artifacts": artifacts,
        "scope": (
            "One fixed all-ones invariant quintic at65521; stored singlet reuse and "
            "49 ascending nonsinglet degree-five RREF blocks only. Stop on first "
            "failure, no retries, coefficient/prime/degree change, or projector."
        ),
    }
    record_path.write_text(json.dumps(record, indent=2) + "\n")
    print("run_record_sha256", digest(record_path), flush=True)
    if checks and not all(checks.values()):
        raise SystemExit("Stopped: a postrun binding or count-bound check failed")
    raise SystemExit(returncode)


if __name__ == "__main__":
    main()
