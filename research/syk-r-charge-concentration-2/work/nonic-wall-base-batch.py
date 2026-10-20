"""Probe the 29 canonical physical wall blocks of dimension at most 127.

Run:
    uv run --no-project sage -python <this file> --output <record.json>

The coefficient is fixed by nonic-wall-coefficient.json. Existing matching
records are reused; the previously completed five-dimensional block is not
ranked again. This batch never allocates a large wall matrix.
"""

import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import sys
import time
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    directory = Path(__file__).parent
    probe_path = directory / "nonic-wall-probe.py"
    specification = importlib.util.spec_from_file_location("wall_probe", probe_path)
    probe = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(probe)
    coefficient_path = directory / "nonic-wall-coefficient.json"
    coefficient = probe.coefficient_record(coefficient_path)
    coefficient_digest = hashlib.sha256(coefficient_path.read_bytes()).hexdigest()
    original_coefficient_reader = probe.coefficient_record

    def cached_coefficient(path):
        if path.resolve() != coefficient_path.resolve():
            return original_coefficient_reader(path)
        return coefficient

    probe.coefficient_record = cached_coefficient
    census_path = directory / "nonic-wall-character-census.json"
    census = json.loads(census_path.read_text())
    selected = [
        record for record in census["record"]
        if 0 < record["E11"] <= 127
    ]
    if len(selected) != 29:
        raise AssertionError(("selected canonical case count", len(selected)))
    destination = directory / "nonic-wall-base-block"
    destination.mkdir(exist_ok=True)
    records = []
    started = time.monotonic()
    for case in selected:
        if time.monotonic() - started > 240:
            raise RuntimeError("The bounded batch reached its four-minute launch limit.")
        special = (
            case["block_type"] == ["long", "long", "double_short", "double_short"]
            and case["spectator_type"] == "zero"
        )
        name = "-".join(case["block_type"] + [case["spectator_type"]]) + ".json"
        output = (
            directory / "nonic-wall-five-probe.json"
            if special else destination / name
        )
        reused = False
        if output.exists():
            record = json.loads(output.read_text())
            reused = (
                record["coefficient_record_sha256"] == coefficient_digest
                and record["prime"] == probe.PRIME
                and record["local_type"] == case["block_type"]
                and record["spectator_type"] == case["spectator_type"]
            )
            if not reused:
                raise AssertionError("An existing block record has different coefficients.")
        else:
            previous_argv = sys.argv
            try:
                sys.argv = [
                    str(probe_path), "--type", *case["block_type"],
                    "--spectator", case["spectator_type"],
                    "--output", str(output),
                ]
                with contextlib.redirect_stdout(io.StringIO()):
                    probe.main()
            finally:
                sys.argv = previous_argv
            record = json.loads(output.read_text())
        if (
            record["column_count"] != case["E11"]
            or len(record["incoming_source_basis_mask"]) != case["incoming_E2"]
        ):
            raise AssertionError("The physical basis disagrees with the character census.")
        entry = {
            "local_type": case["block_type"],
            "spectator_type": case["spectator_type"],
            "weight": record["weight"],
            "orbit_weight_count": case["orbit_weight_count"],
            "matrix_dimension": record["column_count"],
            "rank": record["rank"],
            "nullity": record["nullity"],
            "incoming_rank": record["incoming_rank"],
            "cohomology_dimension": record["cohomology_dimension"],
            "weighted_cohomology_dimension": (
                case["orbit_weight_count"] * record["cohomology_dimension"]
            ),
            "recorded_census_parity_lower_bound": case.get(
                "forced_h11_effective_pairing", 0
            ),
            "cyclic_frobenius_lower_bound": int(
                "short" not in case["block_type"]
                and (
                    2 * case["block_type"].count("long")
                    + 3 * case["block_type"].count("double_short")
                    + (case["spectator_type"] == "nonzero")
                ) in (4, 8, 10)
            ),
            "record": str(output.relative_to(directory)),
            "record_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            "existing_rank_record_reused": reused,
        }
        records.append(entry)
        print(json.dumps(entry), flush=True)
    result = {
        "status": "bounded physical full-coefficient wall-block exploration",
        "prime": probe.PRIME,
        "seed": probe.SEED,
        "same_physical_coefficient_in_all_tested_blocks": True,
        "coefficient_record": coefficient_path.name,
        "coefficient_record_sha256": coefficient_digest,
        "census_record": census_path.name,
        "census_record_sha256": hashlib.sha256(census_path.read_bytes()).hexdigest(),
        "canonical_case_count": len(records),
        "rank_record_reused_count": sum(record["existing_rank_record_reused"] for record in records),
        "new_rank_count": sum(not record["existing_rank_record_reused"] for record in records),
        "maximum_matrix_dimension": max(record["matrix_dimension"] for record in records),
        "maximum_dense_bytes": 127**2 * 8,
        "weighted_cohomology_dimension_on_tested_type_orbits": sum(
            record["weighted_cohomology_dimension"] for record in records
        ),
        "weighted_census_parity_lower_bound_on_tested_type_orbits": sum(
            record["recorded_census_parity_lower_bound"] * record["orbit_weight_count"]
            for record in records
        ),
        "weighted_cyclic_frobenius_lower_bound_on_tested_type_orbits": sum(
            record["cyclic_frobenius_lower_bound"] * record["orbit_weight_count"]
            for record in records
        ),
        "matches_cyclic_frobenius_lower_bound_casewise": all(
            record["cohomology_dimension"] == record["cyclic_frobenius_lower_bound"]
            for record in records
        ),
        "generic_interpretation": (
            "Representative ranks give nonempty opens and hence generic upper "
            "bounds on each transported type orbit. They do not assert that "
            "all signed weights have been ranked at the stored coefficient. "
            "An equality claim needs a matching independent lower bound."
        ),
        "full_wall_rank_tested": False,
        "elapsed_seconds": time.monotonic() - started,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "probe_script_sha256": hashlib.sha256(probe_path.read_bytes()).hexdigest(),
        "block": records,
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "block"}), flush=True)


if __name__ == "__main__":
    main()
