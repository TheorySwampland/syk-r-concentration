"""Character-supported incoming obstruction for the 24 positive H3 families.

The accepted common-annihilator totals and H2 character census are read only.
A new support-budget bound excludes 23 cases.  Only w1097 needs a new,
charge-filtered two-branch local-signature computation.  No physical exterior
basis, physical matrix, random coefficient, or numerical rank is constructed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import resource
import subprocess
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path


WORK = Path(__file__).resolve().parent
SCRIPT = Path(__file__).resolve()
OLD_CENSUS = WORK / "nonic-five-fano-33-h2-kernel-census.json"
EXTENSION_CENSUS = WORK / "nonic-five-fano-33-eight-charge-gate.json"
OUTPUT = WORK / "nonic-five-fano-33-character-obstruction.json"
FULL = tuple(range(1, 8))
PARTIAL = (3, 4, 5, 6, 7)
H2 = (0, 585, 3 << 12, 585 ^ (3 << 12))
DEGREE_MASK = (1 << 10) - 1
TARGET = 105
ARTIFACT_CAP = 10 << 20


def resident_bytes() -> int:
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == "darwin" else value * 1024


def guard(start: float) -> None:
    if time.perf_counter() - start >= 28:
        raise RuntimeError("Lightweight stage reached its elapsed-time guard")
    if resident_bytes() >= 240 << 20:
        raise MemoryError("Lightweight stage reached its resident-memory guard")


def record(path: Path) -> dict:
    raw = path.read_bytes()
    if len(raw) >= ARTIFACT_CAP:
        raise RuntimeError("Source or result artifact reaches 10 MiB")
    return {
        "path": str(path),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def decode(value: int) -> tuple[int, ...]:
    return tuple((value >> (3 * i)) & 7 for i in range(5))


def canonical(value: int) -> int:
    return min(value ^ shift for shift in H2)


def orbit_key(value: int) -> tuple[int, int, int, int]:
    character = decode(value)
    zeros, ones = character[:4].count(0), character[:4].count(1)
    partial = character[4]
    return (
        min(zeros, ones),
        max(zeros, ones),
        4 - zeros - ones,
        0 if partial in (0, 3) else 1 if partial in (1, 2) else 4,
    )


def read_character_data() -> tuple[dict, dict, dict[int, int], set[int]]:
    old = json.loads(OLD_CENSUS.read_text())
    extension = json.loads(EXTENSION_CENSUS.read_text())
    by_key = {tuple(row["key"]): row for row in old["old_character_orbit"]}
    incoming = {}
    positive = set()
    for value in range(1 << 15):
        if value != canonical(value):
            continue
        row = by_key[orbit_key(value)]
        incoming[value] = row["incoming_dimension"]
        if row["common_kernel_dimension"]:
            positive.add(value)
    if len(incoming) != 8192 or len(positive) != 360:
        raise RuntimeError("Accepted H2 character data has an unexpected size")
    return old, extension, incoming, positive


def merged_character(value: int, shift: int) -> int:
    return min(value, canonical(value ^ shift))


def charge(mask: int, labels: tuple[int, ...]) -> int:
    result = 0
    for index, label in enumerate(labels):
        if mask >> index & 1:
            result ^= label
    return result


@lru_cache(None)
def local_signature(
    labels: tuple[int, ...],
    complement_charge: int,
    targets: tuple[tuple[int, ...], tuple[int, ...]],
) -> tuple:
    """Count charge-filtered local complements by two attainable degree sets."""
    result = Counter()
    for mask in range(1 << len(labels)):
        if charge(mask, labels) != complement_charge:
            continue
        bits = [0, 0]
        subset = mask
        while True:
            value = charge(subset, labels)
            degree = 1 << subset.bit_count()
            for branch, allowed in enumerate(targets):
                if value in allowed:
                    bits[branch] |= degree
            if not subset:
                break
            subset = (subset - 1) & mask
        result[(mask.bit_count(), *bits)] += 1
    return tuple(sorted(result.items()))


@lru_cache(None)
def convolution(left: int, right: int) -> int:
    result = 0
    while right:
        bit = right & -right
        result |= left << (bit.bit_length() - 1)
        right ^= bit
    return result & DEGREE_MASK


def refine_w1097() -> dict:
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    start = time.perf_counter()
    _, extension, incoming, positive = read_character_data()
    case = next(row for row in extension["case"] if row["case_id"] == "w1097")
    if tuple(x ^ a for x, a in zip(case["representative"], (1, 1, 1, 1, 0))) != (0, 0, 0, 3, 0):
        raise RuntimeError("The prescribed reduced charge is not w1097+a")
    maximum_states = 0
    updates = 0

    @lru_cache(None)
    def count_from_signature(full_signature: tuple, partial_signature: tuple) -> int:
        nonlocal maximum_states, updates
        current = Counter({(0, 1, 1): 1})
        for block, local in enumerate(full_signature):
            following = Counter()
            remaining_capacity = (3 - block) * 7 + 5
            for (degree, zero, one), multiplicity in current.items():
                for (local_degree, local_zero, local_one), count in local:
                    total = degree + local_degree
                    if total > 21 or total + remaining_capacity < 21:
                        continue
                    following[
                        total,
                        convolution(zero, local_zero),
                        convolution(one, local_one),
                    ] += multiplicity * count
                    updates += 1
                    if updates % 8192 == 0:
                        guard(start)
            current = following
            maximum_states = max(maximum_states, len(current))
        bad = 0
        for (degree, zero, one), multiplicity in current.items():
            for (local_degree, local_zero, local_one), count in partial_signature:
                if degree + local_degree != 21:
                    continue
                available = convolution(zero | one, local_zero | local_one)
                if not (available >> 9 & 1):
                    bad += multiplicity * count
        return bad

    old_character_count = {}
    for old_character in sorted(positive):
        count = 0
        for h in H2:
            source = decode(old_character ^ h)
            first_three = tuple(sorted(
                local_signature(FULL, source[i], ((0,), (1,))) for i in range(3)
            ))
            fourth = local_signature(FULL, source[3], ((0, 3), (1, 2)))
            partial = local_signature(PARTIAL, source[4] ^ 3, ((0, 3), (0, 3)))
            count += count_from_signature(first_three + (fourth,), partial)
        old_character_count[old_character] = count
        guard(start)
    merged = Counter()
    shift = case["representative_encoded"]
    for old_character, count in old_character_count.items():
        merged[merged_character(old_character, shift)] += count
    positive_record = []
    for value, count in sorted(merged.items()):
        if not count:
            continue
        incoming_dimension = incoming[value] + incoming[canonical(value ^ shift)]
        positive_record.append({
            "character_encoded": value,
            "character_representative": decode(value),
            "common_annihilator_dimension": count,
            "incoming_dimension_upper_bound": incoming_dimension,
            "cohomology_lower_bound": max(count - incoming_dimension, 0),
        })
    total = sum(row["common_annihilator_dimension"] for row in positive_record)
    if total != case["common_annihilator_dimension"]:
        raise RuntimeError("Refined total disagrees with the retained coarse total")
    guard(start)
    return {
        "status": "complete exact character refinement",
        "case_id": "w1097",
        "representative": case["representative"],
        "equivalent_extra_charge_after_adding_a": [0, 0, 0, 3, 0],
        "method": (
            "Charge-filtered local complements: targets0/1 on the first three "
            "full blocks, targets{0,3}/{1,2} on the fourth, and independent "
            "targets{0,3} on the partial block. Preserve the two epsilon branches."
        ),
        "old_H2_characters_evaluated": len(old_character_count),
        "literal_old_characters_evaluated": 4 * len(old_character_count),
        "local_signature_equivalence_count": count_from_signature.cache_info().currsize,
        "maximum_dynamic_state_count": maximum_states,
        "dynamic_state_update_count": updates,
        "common_annihilator_dimension": total,
        "positive_H3_character_count": len(positive_record),
        "incoming_on_actual_positive_common_support": sum(
            row["incoming_dimension_upper_bound"] for row in positive_record
        ),
        "characterwise_cohomology_lower_bound": sum(
            row["cohomology_lower_bound"] for row in positive_record
        ),
        "positive_H3_character": positive_record,
        "positive_old_H2_character": [
            {"character_encoded": value, "common_annihilator_dimension": count}
            for value, count in old_character_count.items() if count
        ],
        "elapsed_seconds": time.perf_counter() - start,
        "peak_resident_bytes": resident_bytes(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worker-w1097", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.worker_w1097:
        print(json.dumps(refine_w1097()))
        return

    start = time.perf_counter()
    _, extension, incoming, positive = read_character_data()
    rows = []
    for case in extension["case"]:
        total = case["common_annihilator_dimension"]
        if not total:
            continue
        shift = case["representative_encoded"]
        support = {merged_character(value, shift) for value in positive}
        budget_histogram = Counter(
            incoming[value] + incoming[canonical(value ^ shift)] for value in support
        )
        budget = sum(value * count for value, count in budget_histogram.items())
        bound = max(total - budget, 0)
        rows.append({
            "case_id": case["case_id"],
            "representative_encoded": shift,
            "representative": case["representative"],
            "coefficient_dimension": case["coefficient_dimension"],
            "normalizer_orbit_multiplicity": case["normalizer_orbit_multiplicity"],
            "retained_common_annihilator_dimension": total,
            "possible_positive_H3_character_count": len(support),
            "incoming_budget_on_possible_common_support": budget,
            "incoming_budget_histogram": [
                {"incoming_dimension": value, "character_count": count}
                for value, count in sorted(budget_histogram.items())
            ],
            "support_budget_cohomology_lower_bound": bound,
            "cohomology_lower_bound": bound,
            "excludes_cohomology_target": bound > TARGET,
            "bound_method": "retained common total minus incoming on projected old support",
        })
    unresolved = [row["case_id"] for row in rows if not row["excludes_cohomology_target"]]
    if len(rows) != 24 or unresolved != ["w1097"]:
        raise RuntimeError("Unexpected positive family set or support-bound frontier")
    coarse_stage_seconds = time.perf_counter() - start
    guard(start)
    try:
        worker = subprocess.run(
            [sys.executable, str(SCRIPT), "--worker-w1097"],
            check=False, capture_output=True, text=True, timeout=29,
        )
        if worker.returncode:
            raise RuntimeError(f"Refinement worker exit {worker.returncode}: {worker.stderr[-1000:]}")
        refinement = json.loads(worker.stdout)
    except (subprocess.TimeoutExpired, RuntimeError, json.JSONDecodeError) as error:
        refinement = {
            "status": "resource_or_execution_failure",
            "case_id": "w1097",
            "error": str(error),
            "no_retry_or_resampling": True,
        }
    if refinement["status"] == "complete exact character refinement":
        row = next(item for item in rows if item["case_id"] == "w1097")
        row["cohomology_lower_bound"] = refinement["characterwise_cohomology_lower_bound"]
        row["excludes_cohomology_target"] = row["cohomology_lower_bound"] > TARGET
        row["bound_method"] = "exact new H3 characterwise common count minus incoming"
    result = {
        "status": (
            "complete bounded character obstruction"
            if refinement["status"] == "complete exact character refinement"
            else "support-budget bound complete; refinement stopped at its resource gate"
        ),
        "q": 9,
        "wall_variable_count": 33,
        "target_dimension": 34,
        "wall_degree": 12,
        "incoming_degree": 3,
        "cohomology_target": TARGET,
        "H2_generator": [[1, 1, 1, 1, 0], [0, 0, 0, 0, 3]],
        "old_positive_common_character_count": len(positive),
        "old_positive_common_character": sorted(positive),
        "incoming_dimension_on_old_positive_common_support": sum(incoming[x] for x in positive),
        "positive_extension_count": len(rows),
        "support_budget_excluded_count": sum(
            row["support_budget_cohomology_lower_bound"] > TARGET for row in rows
        ),
        "excluded_positive_extension_count": sum(row["excludes_cohomology_target"] for row in rows),
        "positive_extension_not_excluded": [
            row["case_id"] for row in rows if not row["excludes_cohomology_target"]
        ],
        "zero_common_annihilator_cases_retained_without_new_computation": [
            row["case_id"] for row in extension["case"] if not row["common_annihilator_dimension"]
        ],
        "case": rows,
        "refinement": refinement,
        "proof": {
            "grading": "G/H3; coefficient characters are neutral in this quotient",
            "cohomology_bound": "h^12(C)>=sum_chi max(dim A_H3,chi-dim(Lambda^3 V)_chi,0)",
            "support_inclusion": "A_H3 subset A_H2, so new quotient support lies in the projection of the360 old positive characters",
            "support_budget_bound": "h^12(C)>=dim A_H3-sum_chi_in_projected_support dim(Lambda^3 V)_chi",
            "incoming_rank_assumption": "None; source dimension is only an upper bound on incoming image dimension",
        },
        "source": {
            "adapter": record(SCRIPT),
            "retained_H2_census": record(OLD_CENSUS),
            "retained_extension_census": record(EXTENSION_CENSUS),
        },
        "resource": {
            "time_limit_seconds_per_light_stage": 30,
            "resident_limit_bytes_per_light_stage": 256 << 20,
            "worker_cpu_limit_seconds": 25,
            "worker_elapsed_guard_seconds": 28,
            "worker_parent_timeout_seconds": 29,
            "worker_resident_guard_bytes": 240 << 20,
            "artifact_byte_cap": ARTIFACT_CAP,
            "support_budget_stage_seconds": coarse_stage_seconds,
            "total_elapsed_seconds": time.perf_counter() - start,
            "parent_peak_resident_bytes": resident_bytes(),
        },
        "unchanged_coarse_DP_rerun": False,
        "physical_wall_basis_enumerated": False,
        "common_support_basis_enumerated": False,
        "physical_matrix_constructed": False,
        "numerical_rank_computed": False,
        "random_coefficient_generated": False,
        "scope": (
            "The26 prescribed extensions of the fixed H2 only. Exclusion means "
            "no coefficient in that family meets h12<=105. Neither retained "
            "zero-common family is asserted to have an actual successful wall."
        ),
    }
    raw = json.dumps(result, indent=2) + "\n"
    if len(raw.encode()) >= ARTIFACT_CAP:
        raise RuntimeError("Result artifact reaches 10 MiB")
    with args.output.open("x") as stream:
        stream.write(raw)
    print(json.dumps({
        "status": result["status"],
        "support_budget_excluded_count": result["support_budget_excluded_count"],
        "excluded_positive_extension_count": result["excluded_positive_extension_count"],
        "refined_w1097_bound": next(row["cohomology_lower_bound"] for row in rows if row["case_id"] == "w1097"),
        "refinement_seconds": refinement.get("elapsed_seconds"),
        "refinement_peak_resident_bytes": refinement.get("peak_resident_bytes"),
        "result": record(args.output.resolve()),
    }, indent=2))


if __name__ == "__main__":
    main()
