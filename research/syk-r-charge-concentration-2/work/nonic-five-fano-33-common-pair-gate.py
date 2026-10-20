"""Exact all-common-space support gate for directions 584 and 576.

Use natural-coordinate-normalizer representatives of old character pairs.
The accepted 84-by-84 partial-type-1 zero is inherited without repeating it.
Only the other eight relevant rectangles are tested for literal disjointness.
No coefficient is sampled, and no physical wall basis or rank is constructed.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import resource
import signal
import sys
import time
import traceback
from collections import Counter
from pathlib import Path


sys.dont_write_bytecode = True
DIRECTORY = Path(__file__).resolve().parent
PREFIX = "nonic-five-fano-33-common-pair-gate"
FROZEN_PRODUCER = DIRECTORY / "nonic-five-fano-33-pairing-84.py"
H2 = ((0,) * 5, (1, 1, 1, 1, 0), (0, 0, 0, 0, 3), (1, 1, 1, 1, 3))
TAU = (0, 0, 0, 0, 3)
ALL_MASK = (1 << 33) - 1
START = time.perf_counter()


def encode(character: tuple[int, ...]) -> int:
    return sum(value << (3 * index) for index, value in enumerate(character))


def decode(value: int) -> tuple[int, ...]:
    return tuple((value >> (3 * index)) & 7 for index in range(5))


def xor(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(left, right))


H2_CODE = tuple(encode(shift) for shift in H2)


def canonical(character: tuple[int, ...]) -> tuple[int, ...]:
    return decode(min(encode(character) ^ shift for shift in H2_CODE))


def file(suffix: str) -> Path:
    return DIRECTORY / f"{PREFIX}-{suffix}.json"


def write_new(suffix: str, value: dict) -> None:
    with file(suffix).open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def descriptor(path: Path) -> dict:
    return {
        "path": str(path),
        "bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def resources() -> dict:
    elapsed = time.perf_counter() - START
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    size = sum(path.stat().st_size for path in DIRECTORY.glob(f"{PREFIX}-*.json"))
    size += Path(__file__).stat().st_size
    if elapsed >= 30 or peak >= 256 * 1024 * 1024 or size >= 10 * 1024 * 1024:
        raise RuntimeError("Authorized source-only resource bound exceeded")
    return {"elapsed_seconds": elapsed, "peak_resident_bytes": peak, "artifact_bytes": size}


def old_type(character: tuple[int, ...]) -> tuple[int, int, int, int]:
    zero = character[:4].count(0)
    one = character[:4].count(1)
    other = 4 - zero - one
    partial = 0 if character[4] in (0, 3) else 1 if character[4] in (1, 2) else 4
    return min(zero, one), max(zero, one), other, partial


def common_dimension(character: tuple[int, ...]) -> int:
    return {
        (0, 3, 1, 1): 84,
        (0, 3, 1, 4): 84,
        (1, 2, 1, 1): 144,
        (0, 2, 2, 1): 288,
    }.get(old_type(character), 0)


def direction_584() -> list[dict]:
    result = []
    for first, first_multiplicity in ((0, 1), (2, 3)):
        for other in range(4):
            for one in range((3 - other) // 2 + 1):
                zero = 3 - other - one
                tail = (0,) * zero + (1,) * one + (2,) * other
                multiplicity = math.factorial(3) * 6**other // (
                    math.factorial(zero) * math.factorial(one) * math.factorial(other)
                )
                if zero == one:
                    multiplicity //= 2
                for partial, partial_multiplicity in ((0, 1), (1, 1), (4, 2)):
                    left = (first,) + tail + (partial,)
                    # 584 equals this support-one direction modulo old H2.
                    right = xor(left, (1, 0, 0, 0, 0))
                    result.append({
                        "normalizer_type": {
                            "first_quotient_type": first,
                            "remaining_full_count": [zero, one, other],
                            "partial_type": partial,
                        },
                        "representative_left": left,
                        "representative_right": right,
                        "pair_multiplicity": first_multiplicity * multiplicity * partial_multiplicity,
                    })
    assert len(result) == 36
    return result


def direction_576() -> list[dict]:
    local = (((0, 0), 1), ((0, 1), 1), ((0, 2), 12), ((2, 2), 18))
    result = []
    for first_index, (first, first_multiplicity) in enumerate(local):
        for second_index in range(first_index, len(local)):
            second, second_multiplicity = local[second_index]
            multiplicity = first_multiplicity * second_multiplicity
            if first_index != second_index:
                multiplicity *= 2
            for partial, partial_multiplicity in ((0, 1), (1, 1), (4, 2)):
                left = first + second + (partial,)
                right = xor(left, (0, 0, 1, 1, 0))
                result.append({
                    "normalizer_type": {
                        "first_two_block_type": first_index,
                        "second_two_block_type": second_index,
                        "partial_type": partial,
                    },
                    "representative_left": left,
                    "representative_right": right,
                    "pair_multiplicity": multiplicity * partial_multiplicity,
                })
    assert len(result) == 30
    return result


def timeout_handler(signum: int, _frame: object) -> None:
    raise TimeoutError(f"Fixed source-stage time limit, signal {signum}")


def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.signal(signal.SIGXCPU, timeout_handler)
    signal.alarm(28)
    write_new("launch", {
        "status": "new_source_only_common_pair_gate_started",
        "old_84_gate_not_repeated": True,
        "no_coefficient_sampling": True,
        "no_rank": True,
    })
    try:
        frozen_manifest_path = DIRECTORY / "nonic-five-fano-33-pairing-84-manifest.json"
        frozen_manifest = json.loads(frozen_manifest_path.read_text())
        assert descriptor(FROZEN_PRODUCER)["sha256"] == frozen_manifest["producer"]["sha256"]
        spec = importlib.util.spec_from_file_location("frozen_common84_constructor", FROZEN_PRODUCER)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        census_path = DIRECTORY / "nonic-five-fano-33-h2-kernel-census.json"
        census = json.loads(census_path.read_text())
        accepted_pair_histogram = {
            row["w_encoded"]: Counter({
                tuple(item["dimension"]): item["multiplicity"]
                for item in row["pair_dimension_histogram"]
            })
            for row in census["extra_direction"]
            if row["w_encoded"] in (584, 576)
        }
        basis = {}

        def get_basis(character: tuple[int, ...]) -> str:
            representative = canonical(character)
            key = str(encode(representative))
            if key in basis:
                return key
            inherited_path = None
            if representative == (2, 0, 0, 0, 1):
                inherited_path = DIRECTORY / "nonic-five-fano-33-pairing-84-basis-a.json"
            elif representative == (3, 0, 0, 0, 1):
                inherited_path = DIRECTORY / "nonic-five-fano-33-pairing-84-basis-b.json"
            if inherited_path is not None:
                source = json.loads(inherited_path.read_text())
                basis[key] = {
                    "character": representative,
                    "dimension": source["dimension"],
                    "support_mask": source["support_mask"],
                    "inherited_from": descriptor(inherited_path),
                    "common_basis_not_recomputed": True,
                }
                return key
            supports = []
            reports = []
            for shift in H2:
                local, report = module.common_basis_old(xor(representative, shift))
                supports.extend(local)
                reports.append(report)
            supports.sort()
            assert len(supports) == len(set(supports)) == common_dimension(representative)
            basis[key] = {
                "character": representative,
                "dimension": len(supports),
                "support_mask": supports,
                "old_character_source_report": reports,
                "construction": "charge-filtered local complement enumeration with suffix-DP pruning",
            }
            return key

        direction = []
        for encoded, w, rows in (
            (584, (0, 1, 1, 1, 0), direction_584()),
            (576, (0, 0, 1, 1, 0), direction_576()),
        ):
            assert sum(row["pair_multiplicity"] for row in rows) == 4096
            histogram = Counter()
            for number, row in enumerate(rows):
                left = row["representative_left"]
                right = row["representative_right"]
                dimensions = [common_dimension(left), common_dimension(right)]
                row["orbit_number"] = number
                row["common_dimension"] = dimensions
                histogram[tuple(sorted(dimensions))] += row["pair_multiplicity"]
                row["inherited_closed_84_zero"] = (
                    encoded == 584
                    and canonical(left) == (2, 0, 0, 0, 1)
                    and canonical(right) == (3, 0, 0, 0, 1)
                )
                if all(dimensions):
                    row["left_basis_key"] = get_basis(left)
                    row["right_basis_key"] = get_basis(right)
            assert histogram == accepted_pair_histogram[encoded]
            direction.append({
                "w": w, "w_encoded": encoded,
                "pair_orbit_count": len(rows),
                "nonzero_rectangle_orbit_count": sum(all(row["common_dimension"]) for row in rows),
                "orbit": rows,
            })
        write_new("source", {
            "status": "literal_common_space_sources_and_pair_orbits",
            "h2": H2, "basis": basis, "direction": direction,
            "physical_basis_scope": "Only nonzero common-space representatives; no full old wall basis",
            "resource": resources(),
        })
        write_new("manifest", {
            "status": "source_frozen_before_new_support_tests",
            "producer": descriptor(Path(__file__).resolve()),
            "frozen_common_constructor": descriptor(FROZEN_PRODUCER),
            "source": descriptor(file("source")),
            "accepted_h2_kernel_census": descriptor(census_path),
            "accepted_84_zero_manifest": descriptor(frozen_manifest_path),
            "accepted_84_zero_structural_entry_count": frozen_manifest["structural_nonzero_entry_count"],
            "new_coefficient_assignment": None,
            "no_rank_no_randomness": True,
        })
        checked = 0
        result_direction = []
        for group in direction:
            rows = []
            allowed_charge = {xor(group["w"], shift) for shift in H2}
            for row in group["orbit"]:
                output = {key: value for key, value in row.items()
                          if key not in ("left_basis_key", "right_basis_key")}
                if not all(row["common_dimension"]):
                    output.update(status="zero_by_empty_common_space",
                                  new_support_pair_checks=0, disjoint_support_pair_count=0)
                elif row["inherited_closed_84_zero"]:
                    output.update(status="inherited_closed_structural_zero",
                                  new_support_pair_checks=0, disjoint_support_pair_count=0,
                                  inherited_pair_count=84 * 84)
                else:
                    left = basis[row["left_basis_key"]]["support_mask"]
                    right = basis[row["right_basis_key"]]["support_mask"]
                    disjoint = 0
                    witness = None
                    for i, support_left in enumerate(left):
                        for j, support_right in enumerate(right):
                            checked += 1
                            if support_left & support_right:
                                continue
                            support_coefficient = ALL_MASK ^ (support_left | support_right)
                            assert support_coefficient.bit_count() == 9
                            coefficient_charge = module.physical_charge(support_coefficient)
                            assert coefficient_charge in allowed_charge
                            disjoint += 1
                            if witness is None:
                                sign = module.wedge_sign(support_left, support_coefficient)
                                sign *= module.wedge_sign(
                                    support_left | support_coefficient, support_right
                                )
                                witness = {
                                    "left_basis_key": row["left_basis_key"],
                                    "right_basis_key": row["right_basis_key"],
                                    "row_index": i, "column_index": j,
                                    "left_support_mask": support_left,
                                    "right_support_mask": support_right,
                                    "coefficient_support_mask": support_coefficient,
                                    "coefficient_old_character": coefficient_charge,
                                    "physical_top_wedge_sign": sign,
                                    "entry": "sign times the actual coefficient of the displayed support",
                                }
                    output.update(
                        status="nonzero_literal_entry_found" if disjoint else "all_literal_pairs_intersect",
                        new_support_pair_checks=len(left) * len(right),
                        disjoint_support_pair_count=disjoint,
                        first_nonzero_literal_entry=witness,
                    )
                rows.append(output)
            result_direction.append({
                "w": group["w"], "w_encoded": group["w_encoded"],
                "pair_orbit_count": len(rows),
                "nonzero_rectangle_orbit_count": group["nonzero_rectangle_orbit_count"],
                "all_common_pairings_identically_zero": all(
                    row["disjoint_support_pair_count"] == 0 for row in rows
                ),
                "nonzero_literal_entry_orbit_count": sum(
                    row["disjoint_support_pair_count"] > 0 for row in rows
                ),
                "nonzero_literal_entry_pair_count": sum(
                    row["pair_multiplicity"] for row in rows
                    if row["disjoint_support_pair_count"] > 0
                ),
                "orbit": rows,
            })
        write_new("result", {
            "status": "exact_source_only_common_pair_support_gate_complete",
            "source": descriptor(file("source")),
            "manifest": descriptor(file("manifest")),
            "basis_count": len(basis),
            "recorded_common_basis_vector_count": sum(row["dimension"] for row in basis.values()),
            "new_literal_support_pair_check_count": checked,
            "accepted_84_pair_not_retested": True,
            "direction": result_direction,
            "no_coefficient_assignment": True,
            "no_rank_or_old_factor": True,
            "resource": resources(),
        })
        print(json.dumps({
            "direction": [{
                key: group[key] for key in (
                    "w_encoded", "pair_orbit_count", "nonzero_rectangle_orbit_count",
                    "all_common_pairings_identically_zero",
                    "nonzero_literal_entry_orbit_count", "nonzero_literal_entry_pair_count",
                )
            } for group in result_direction],
            "new_literal_support_pair_check_count": checked,
            "basis_count": len(basis),
            "recorded_common_basis_vector_count": sum(row["dimension"] for row in basis.values()),
            "resource": resources(),
        }, indent=2))
    except BaseException as error:
        write_new("failure", {
            "status": "failed_source_attempt_preserved",
            "error": str(error), "traceback": traceback.format_exc(),
        })
        raise
    finally:
        signal.alarm(0)


if __name__ == "__main__":
    main()
