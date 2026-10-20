"""Bounded four-character common-annihilator census for the nonic 33-wall.

Each prescribed quotient orbit is evaluated in a separate resource-limited
child.  Only local subsets, integer coefficient polynomials, and Boolean
degree signatures are enumerated.
"""

from __future__ import annotations

import argparse
import json
import resource
import subprocess
import sys
import time
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path


Q = 9
N = 33
P = 12
COMPLEMENT_DEGREE = N - P
DEGREE_MASK = (1 << (Q + 1)) - 1
FULL_LABEL = tuple(range(1, 8))
PARTIAL_LABEL = (3, 4, 5, 6, 7)
TAU = (0, 0, 0, 0, 3)
V = (1, 1, 1, 1, 3)
SCRIPT = Path(__file__).resolve()
CENSUS = SCRIPT.with_name("nonic-five-fano-33-census.json")
OUTPUT = SCRIPT.with_suffix(".json")


def peak_resident_bytes():
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == "darwin" else value * 1024


def charge(mask, labels):
    value = 0
    for index, label in enumerate(labels):
        if mask >> index & 1:
            value ^= label
    return value


@lru_cache(maxsize=None)
def local_signature_counter(labels, targets):
    result = Counter()
    for mask in range(1 << len(labels)):
        bits = [0] * 4
        subset = mask
        while True:
            value = charge(subset, labels)
            degree_bit = 1 << subset.bit_count()
            for branch, wanted in enumerate(targets):
                if value == wanted:
                    bits[branch] |= degree_bit
            if not subset:
                break
            subset = (subset - 1) & mask
        result[(mask.bit_count(), *bits)] += 1
    return result


@lru_cache(maxsize=None)
def convolution(left, right):
    result = 0
    while right:
        bit = right & -right
        result |= left << (bit.bit_length() - 1)
        right ^= bit
    return result & DEGREE_MASK


@lru_cache(maxsize=None)
def local_polynomial(labels, wanted):
    result = [0] * (len(labels) + 1)
    for mask in range(1 << len(labels)):
        if charge(mask, labels) == wanted:
            result[mask.bit_count()] += 1
    return tuple(result)


def polynomial_product(left, right):
    result = [0] * min(Q + 1, len(left) + len(right) - 1)
    for left_degree, left_count in enumerate(left):
        for right_degree, right_count in enumerate(right):
            degree = left_degree + right_degree
            if degree <= Q:
                result[degree] += left_count * right_count
    return result


def coefficient_dimension(character):
    result = [1]
    for labels, wanted in zip((FULL_LABEL,) * 4 + (PARTIAL_LABEL,), character):
        result = polynomial_product(result, local_polynomial(labels, wanted))
    return result[Q]


def read_case():
    census = json.loads(CENSUS.read_text())
    result = []
    for index, orbit in enumerate(census["orbit"]):
        representative = tuple(orbit["representative"])
        if representative == (0, 0, 0, 0, 0):
            continue
        result.append(
            {
                "case_id": f"w{orbit['representative_encoded']}",
                "census_orbit_index": index,
                "representative_encoded": orbit["representative_encoded"],
                "full_block_type": orbit["full_block_type"],
                "partial_type": orbit["partial_type"],
                "representative": list(representative),
                "partner": orbit["partner"],
                "normalizer_orbit_multiplicity": orbit["multiplicity"],
            }
        )
    if len(result) != 32:
        raise AssertionError(len(result))
    return result


def run_case(case):
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    start = time.perf_counter()
    w = tuple(case["representative"])
    character = (
        TAU,
        tuple(a ^ b for a, b in zip(TAU, V)),
        tuple(a ^ b for a, b in zip(TAU, w)),
        tuple(a ^ b ^ c for a, b, c in zip(TAU, V, w)),
    )
    if len(set(character)) != 4:
        raise AssertionError(character)
    current = Counter({(0, 1, 1, 1, 1): 1})
    stage_state_count = []
    local_type_count = []
    for block, labels in enumerate((FULL_LABEL,) * 4 + (PARTIAL_LABEL,)):
        targets = tuple(item[block] for item in character)
        local = local_signature_counter(labels, targets)
        local_type_count.append(len(local))
        following = Counter()
        update_count = 0
        remaining_capacity = max(0, 3 - block) * 7 + (5 if block < 4 else 0)
        for state, count in current.items():
            degree, *bits = state
            for local_state, local_count in local.items():
                local_degree, *local_bits = local_state
                new_degree = degree + local_degree
                if (
                    new_degree > COMPLEMENT_DEGREE
                    or new_degree + remaining_capacity < COMPLEMENT_DEGREE
                ):
                    continue
                key = (
                    new_degree,
                    *(convolution(left, right) for left, right in zip(bits, local_bits)),
                )
                following[key] += count * local_count
                update_count += 1
                if update_count % 8192 == 0:
                    if peak_resident_bytes() >= 240 * 1024 * 1024:
                        raise MemoryError("Worker reached its resident-memory gate.")
                    if time.perf_counter() - start >= 28:
                        raise RuntimeError("Worker exceeded its elapsed-time gate.")
        current = following
        stage_state_count.append(len(current))
        if time.perf_counter() - start >= 28:
            raise RuntimeError("Worker exceeded its elapsed-time gate.")
        if peak_resident_bytes() >= 240 * 1024 * 1024:
            raise MemoryError("Worker reached its resident-memory gate.")
    total = sum(current.values())
    if total != comb(N, P):
        raise AssertionError((total, comb(N, P)))
    annihilator = sum(
        count for (_, first, second, third, fourth), count in current.items()
        if not ((first | second | third | fourth) >> Q & 1)
    )
    original_annihilator = sum(
        count for (_, first, second, _, _), count in current.items()
        if not ((first | second) >> Q & 1)
    )
    if original_annihilator != 3415980:
        raise AssertionError(original_annihilator)
    dimensions = [coefficient_dimension(item) for item in character]
    return {
        **case,
        "status": "complete",
        "coefficient_old_character": character,
        "coefficient_dimension_by_character": dimensions,
        "coefficient_dimension": sum(dimensions),
        "local_signature_count": local_type_count,
        "stage_state_count": stage_state_count,
        "total_source_monomial_count": total,
        "common_annihilator_dimension": annihilator,
        "original_two_character_common_annihilator_dimension": original_annihilator,
        "bad_final_signature_count": sum(
            1 for (_, first, second, third, fourth) in current
            if not ((first | second | third | fourth) >> Q & 1)
        ),
        "elapsed_seconds": time.perf_counter() - start,
        "peak_resident_bytes": peak_resident_bytes(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker-index", type=int)
    args = parser.parse_args()
    case = read_case()
    if args.worker_index is not None:
        print(json.dumps(run_case(case[args.worker_index])))
        return

    start = time.perf_counter()
    result = []
    for index, item in enumerate(case):
        try:
            worker = subprocess.run(
                [sys.executable, str(SCRIPT), "--worker-index", str(index)],
                check=False,
                capture_output=True,
                text=True,
                timeout=29,
            )
            if worker.returncode != 0:
                raise RuntimeError(
                    f"Worker exit {worker.returncode}: {worker.stderr[-1000:]}"
                )
            completed = json.loads(worker.stdout)
        except (subprocess.TimeoutExpired, RuntimeError, json.JSONDecodeError) as error:
            completed = {**item, "status": "resource_or_execution_failure", "error": str(error)}
        result.append(completed)
        print(
            json.dumps(
                {key: completed[key] for key in (
                    "case_id", "representative", "status", "coefficient_dimension",
                    "common_annihilator_dimension", "elapsed_seconds",
                    "peak_resident_bytes",
                ) if key in completed}
            ),
            flush=True,
        )
    surviving = [
        item["case_id"] for item in result
        if item.get("common_annihilator_dimension") == 0
    ]
    record = {
        "status": (
            "complete exact bounded common-annihilator census"
            if all(item["status"] == "complete" for item in result)
            else "incomplete bounded census; inspect each case status"
        ),
        "q": Q,
        "n": N,
        "p": P,
        "complement_degree": COMPLEMENT_DEGREE,
        "full_label": FULL_LABEL,
        "partial_label": PARTIAL_LABEL,
        "tau": TAU,
        "fixed_v": V,
        "case_source": CENSUS.name,
        "case_count": len(result),
        "case": result,
        "zero_common_annihilator_case_id": surviving,
        "method": (
            "Four separate Boolean degree signatures for each local complement; "
            "exact weighted dynamic programming at total complement degree 21."
        ),
        "resource_limit_per_worker": {
            "cpu_seconds": 25,
            "parent_timeout_seconds": 29,
            "resident_gate_bytes": 240 * 1024 * 1024,
            "authorized_resident_bytes": 256 * 1024 * 1024,
        },
        "no_physical_basis": True,
        "no_physical_matrix": True,
        "no_hall_calculation": True,
        "no_rank_calculation": True,
        "no_randomness": True,
        "launcher_note": (
            "The initial finite RLIMIT_DATA setting was rejected by the platform "
            "before any dynamic program ran; resident memory is instead checked "
            "every 8192 updates and after every block."
        ),
        "elapsed_seconds_all_worker": time.perf_counter() - start,
    }
    OUTPUT.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"zero_common_annihilator_case_id": surviving}, indent=2))


if __name__ == "__main__":
    main()
