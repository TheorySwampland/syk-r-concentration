"""One frozen, exact 84-by-84 physical common-space pairing gate.

Every stage is bounded by 28 wall seconds, 25 CPU seconds, 256 MiB observed
resident memory, and 10 MiB of new artifacts.  The source stage enumerates
charge-filtered local subsets with exact suffix-DP pruning.  Rank uses only
Python integer arithmetic over F_251; check verifies the whole LU identity.
Existing source/result files and one-shot launch records cannot be overwritten.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import resource
import signal
import sys
import time
import traceback
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
PREFIX = "nonic-five-fano-33-pairing-84"
FULL = tuple(range(1, 8))
PARTIAL = (3, 4, 5, 6, 7)
LABEL = (FULL, FULL, FULL, FULL, PARTIAL)
OFFSET = (0, 7, 14, 21, 28)
ALL_MASK = (1 << 33) - 1
A = (1, 1, 1, 1, 0)
B = (0, 0, 0, 0, 3)
H2 = ((0,) * 5, A, B, (1, 1, 1, 1, 3))
W = (0, 1, 1, 1, 0)
CHI = (2, 0, 0, 0, 1)
PSI = (3, 0, 0, 0, 1)
PRIME = 251
SIZE = 84
SEED = "SYK-R/q9/n33/H2/w584/common84/2026-10-20/v1"
DEGREE_MASK = (1 << 10) - 1
START = time.perf_counter()
STAGE = ""


def path(suffix: str) -> Path:
    return DIRECTORY / f"{PREFIX}-{suffix}.json"


def write_new(suffix: str, value: dict) -> None:
    destination = path(suffix)
    with destination.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def read(suffix: str) -> dict:
    return json.loads(path(suffix).read_text())


def sha256(file: Path) -> str:
    return hashlib.sha256(file.read_bytes()).hexdigest()


def descriptor(file: Path) -> dict:
    return {"path": str(file), "bytes": file.stat().st_size, "sha256": sha256(file)}


def resource_record() -> dict:
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    artifacts = list(DIRECTORY.glob(f"{PREFIX}-*.json"))
    artifact_bytes = sum(file.stat().st_size for file in artifacts)
    result = {
        "elapsed_seconds": time.perf_counter() - START,
        "peak_resident_bytes": peak,
        "current_json_artifact_bytes": artifact_bytes,
    }
    if result["elapsed_seconds"] >= 30 or peak >= 256 * 1024 * 1024:
        raise RuntimeError("Authorized per-stage resource bound exceeded")
    if artifact_bytes + Path(__file__).stat().st_size >= 10 * 1024 * 1024:
        raise RuntimeError("Authorized artifact bound exceeded")
    return result


def xor(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(left, right))


def local_charge(mask: int, label: tuple[int, ...]) -> int:
    result = 0
    for index, value in enumerate(label):
        if mask >> index & 1:
            result ^= value
    return result


def physical_charge(mask: int) -> tuple[int, ...]:
    return tuple(
        local_charge((mask >> offset) & ((1 << len(label)) - 1), label)
        for label, offset in zip(LABEL, OFFSET)
    )


@lru_cache(None)
def convolution(left: int, right: int) -> int:
    result = 0
    while right:
        bit = right & -right
        result |= left << (bit.bit_length() - 1)
        right ^= bit
    return result & DEGREE_MASK


@lru_cache(None)
def complement_group(label: tuple[int, ...], wanted_charge: int,
                     target: tuple[int, int]) -> tuple:
    grouped = defaultdict(list)
    for mask in range(1 << len(label)):
        if local_charge(mask, label) != wanted_charge:
            continue
        bits = [0, 0]
        subset = mask
        while True:
            value = local_charge(subset, label)
            for index, wanted in enumerate(target):
                if value == wanted:
                    bits[index] |= 1 << subset.bit_count()
            if subset == 0:
                break
            subset = (subset - 1) & mask
        grouped[(mask.bit_count(), *bits)].append(mask)
    return tuple((key, tuple(masks)) for key, masks in sorted(grouped.items()))


def common_basis_old(character: tuple[int, ...]) -> tuple[list[int], dict]:
    groups = [
        complement_group(FULL, character[index], (0, 1)) for index in range(4)
    ]
    groups.append(complement_group(PARTIAL, character[4] ^ 3, (0, 3)))
    visited = 0

    @lru_cache(None)
    def count(index: int, degree: int, zero: int, one: int) -> int:
        nonlocal visited
        visited += 1
        if degree > 21 or degree + sum(len(label) for label in LABEL[index:]) < 21:
            return 0
        if index == 4:
            result = 0
            for (local_degree, local_zero, local_three), masks in groups[4]:
                if degree + local_degree == 21:
                    bits = convolution(zero | one, local_zero | local_three)
                    if not (bits >> 9 & 1):
                        result += len(masks)
            return result
        result = 0
        for (local_degree, local_zero, local_one), masks in groups[index]:
            result += len(masks) * count(
                index + 1, degree + local_degree,
                convolution(zero, local_zero), convolution(one, local_one),
            )
        return result

    expected = count(0, 0, 1, 1)
    output = []

    def emit(index: int, degree: int, zero: int, one: int, complement: int) -> None:
        if index == 4:
            for (local_degree, local_zero, local_three), masks in groups[4]:
                if degree + local_degree != 21:
                    continue
                bits = convolution(zero | one, local_zero | local_three)
                if bits >> 9 & 1:
                    continue
                for mask in masks:
                    output.append(ALL_MASK ^ (complement | (mask << OFFSET[4])))
            return
        for (local_degree, local_zero, local_one), masks in groups[index]:
            next_zero = convolution(zero, local_zero)
            next_one = convolution(one, local_one)
            if count(index + 1, degree + local_degree, next_zero, next_one) == 0:
                continue
            for mask in masks:
                emit(index + 1, degree + local_degree, next_zero, next_one,
                     complement | (mask << OFFSET[index]))

    if expected:
        emit(0, 0, 1, 1, 0)
    assert len(output) == expected
    assert len(set(output)) == expected
    assert all(mask.bit_count() == 12 and physical_charge(mask) == character for mask in output)
    return output, {
        "old_character": character,
        "common_dimension": expected,
        "suffix_dp_states": visited,
        "enumerated_output_count": len(output),
        "local_mask_count_after_charge_filter": [
            sum(len(masks) for _, masks in group) for group in groups
        ],
    }


def common_basis(quotient_character: tuple[int, ...]) -> dict:
    masks = []
    old = []
    for shift in H2:
        output, report = common_basis_old(xor(quotient_character, shift))
        masks.extend(output)
        old.append(report)
    assert len(masks) == SIZE and len(set(masks)) == SIZE
    masks.sort()
    return {
        "basis_convention": "e_S with increasing coordinate index; basis ordered by integer support mask",
        "quotient_character_representative": quotient_character,
        "degree": 12,
        "dimension": SIZE,
        "support_mask": masks,
        "old_character_enumeration": old,
        "common_kernel_membership": "Complement has no degree-nine subset of charge in H2",
    }


def coefficient_support_old(character: tuple[int, ...]) -> list[int]:
    choices = [
        tuple((mask.bit_count(), mask) for mask in range(1 << len(label))
              if local_charge(mask, label) == wanted)
        for label, wanted in zip(LABEL, character)
    ]

    @lru_cache(None)
    def count(index: int, remaining: int) -> int:
        if remaining < 0 or remaining > sum(len(label) for label in LABEL[index:]):
            return 0
        if index == 5:
            return int(remaining == 0)
        return sum(count(index + 1, remaining - degree) for degree, _ in choices[index])

    result = []

    def emit(index: int, remaining: int, mask: int) -> None:
        if index == 5:
            assert remaining == 0
            result.append(mask)
            return
        for degree, local_mask in choices[index]:
            if count(index + 1, remaining - degree):
                emit(index + 1, remaining - degree, mask | (local_mask << OFFSET[index]))

    expected = count(0, 9)
    emit(0, 9, 0)
    assert len(result) == expected
    return result


def coefficient_value(mask: int) -> int:
    data = SEED.encode("ascii") + b":" + mask.to_bytes(8, "little", signed=False)
    return int.from_bytes(hashlib.sha256(data).digest(), "big") % PRIME


def wedge_sign(left: int, right: int) -> int:
    assert left & right == 0
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if parity else 1


def prepare() -> None:
    # Any existing source-stage output makes this immutable attempt non-repeatable.
    for suffix in ("basis-a", "basis-b", "coefficient", "entry", "matrix", "manifest"):
        if path(suffix).exists():
            raise FileExistsError(f"Refusing to replace {path(suffix)}")
    basis_a = common_basis(CHI)
    basis_b = common_basis(PSI)
    write_new("basis-a", basis_a)
    write_new("basis-b", basis_b)
    coefficient_characters = tuple(xor(W, shift) for shift in H2)
    supports = sorted(
        mask for character in coefficient_characters
        for mask in coefficient_support_old(character)
    )
    assert len(supports) == 6893 and len(set(supports)) == 6893
    assert all(mask.bit_count() == 9 and physical_charge(mask) in coefficient_characters for mask in supports)
    values = [coefficient_value(mask) for mask in supports]
    coefficient = {
        "field_prime": PRIME,
        "seed": SEED,
        "assignment": "int.from_bytes(SHA256(seed_ascii + b':' + mask.to_bytes(8,'little')).digest(),'big') mod 251",
        "zero_values_retained": True,
        "resampling_permitted": False,
        "old_character": coefficient_characters,
        "coefficient_dimension": len(supports),
        "support_mask": supports,
        "value": values,
        "nonzero_coefficient_count": sum(value != 0 for value in values),
    }
    write_new("coefficient", coefficient)
    index = {mask: position for position, mask in enumerate(supports)}
    signed_index = []
    matrix = []
    structural_nonzero = 0
    for left in basis_a["support_mask"]:
        entry_row = []
        value_row = []
        for right in basis_b["support_mask"]:
            if left & right:
                entry_row.append(0)
                value_row.append(0)
                continue
            middle = ALL_MASK ^ (left | right)
            assert middle.bit_count() == 9 and middle in index
            sign = wedge_sign(left, middle) * wedge_sign(left | middle, right)
            position = index[middle]
            entry_row.append(sign * (position + 1))
            value_row.append(sign * values[position] % PRIME)
            structural_nonzero += 1
        signed_index.append(entry_row)
        matrix.append(value_row)
    write_new("entry", {
        "rows": SIZE, "columns": SIZE,
        "convention": "top(e_S wedge D wedge e_T); 0 means structural zero, otherwise sign*(coefficient_index+1)",
        "signed_coefficient_index": signed_index,
        "structural_nonzero_entry_count": structural_nonzero,
        "distinct_used_coefficient_count": len({abs(item) for row in signed_index for item in row if item}),
    })
    write_new("matrix", {
        "field_prime": PRIME, "rows": SIZE, "columns": SIZE, "value": matrix,
        "nonzero_entry_count": sum(value != 0 for row in matrix for value in row),
        "rank_not_computed": True,
    })
    predecessor = [
        DIRECTORY / "nonic-five-fano-33-h2-kernel-census.json",
        DIRECTORY / "nonic-five-fano-33-eight-charge-gate.json",
    ]
    manifest = {
        "status": "source_and_single_coefficient_assignment_frozen_before_rank",
        "q": 9, "n": 33, "p": 12, "field_prime": PRIME,
        "coordinate_block_labels": LABEL, "coordinate_block_offset": OFFSET,
        "h2": H2, "new_charge": W, "left_character": CHI, "right_character": PSI,
        "seed": SEED, "coefficient_assignment": coefficient["assignment"],
        "single_assignment_no_resampling_or_retry": True,
        "source_dimension": [SIZE, SIZE],
        "source": {suffix: descriptor(path(suffix))
                   for suffix in ("basis-a", "basis-b", "coefficient", "entry", "matrix")},
        "producer": descriptor(Path(__file__).resolve()),
        "predecessor": [descriptor(file) for file in predecessor],
        "structural_nonzero_entry_count": structural_nonzero,
        "coefficient_dimension": len(supports),
        "resource": resource_record(),
        "rank_not_computed": True,
    }
    write_new("manifest", manifest)
    print(json.dumps({
        "status": manifest["status"],
        "source_dimension": [SIZE, SIZE],
        "coefficient_dimension": len(supports),
        "structural_nonzero_entry_count": structural_nonzero,
        "matrix_nonzero_entry_count": sum(value != 0 for row in matrix for value in row),
        "manifest_sha256": sha256(path("manifest")),
        "resource": resource_record(),
    }, indent=2))


def frozen_source() -> tuple[dict, list[list[int]]]:
    manifest = read("manifest")
    assert manifest["status"] == "source_and_single_coefficient_assignment_frozen_before_rank"
    assert manifest["seed"] == SEED
    assert manifest["producer"]["sha256"] == sha256(Path(__file__).resolve())
    for item in list(manifest["source"].values()) + manifest["predecessor"]:
        file = Path(item["path"])
        assert file.stat().st_size == item["bytes"] and sha256(file) == item["sha256"]
    matrix = read("matrix")["value"]
    assert len(matrix) == SIZE and all(len(row) == SIZE for row in matrix)
    assert all(type(value) is int and 0 <= value < PRIME for row in matrix for value in row)
    return manifest, matrix


def rank() -> None:
    manifest, original = frozen_source()
    write_new("rank-launch", {
        "status": "single_fixed_matrix_rank_attempt_started",
        "manifest_sha256": sha256(path("manifest")),
        "producer_sha256": manifest["producer"]["sha256"],
        "seed": SEED,
        "resampling_or_retry_permitted": False,
    })
    compact = [row[:] for row in original]
    row_order = list(range(SIZE))
    column_order = list(range(SIZE))
    pivots = []
    for k in range(SIZE):
        found = next(
            ((i, j) for i in range(k, SIZE) for j in range(k, SIZE) if compact[i][j]),
            None,
        )
        if found is None:
            break
        i, j = found
        if i != k:
            compact[k], compact[i] = compact[i], compact[k]
            row_order[k], row_order[i] = row_order[i], row_order[k]
        if j != k:
            for row in compact:
                row[k], row[j] = row[j], row[k]
            column_order[k], column_order[j] = column_order[j], column_order[k]
        pivot = compact[k][k]
        pivots.append(pivot)
        inverse = pow(pivot, -1, PRIME)
        for i in range(k + 1, SIZE):
            factor = compact[i][k] * inverse % PRIME
            compact[i][k] = factor
            if factor:
                for j in range(k + 1, SIZE):
                    compact[i][j] = (compact[i][j] - factor * compact[k][j]) % PRIME
    r = len(pivots)
    determinant = math.prod(pivots) % PRIME
    lower = [[1 if i == k else compact[i][k] if i > k else 0 for k in range(r)]
             for i in range(SIZE)]
    upper = [[compact[k][j] if j >= k else 0 for j in range(SIZE)] for k in range(r)]
    write_new("rank", {
        "status": "candidate_pending_complete_factor_identity",
        "field_prime": PRIME, "rank_candidate": r,
        "manifest_sha256": sha256(path("manifest")),
        "row_gather_order": row_order, "column_gather_order": column_order,
        "lower": lower, "upper": upper,
        "pivot_diagonal": pivots,
        "ordered_minor": {
            "row_index": row_order[:r], "column_index": column_order[:r],
            "value": [[original[i][j] for j in column_order[:r]] for i in row_order[:r]],
            "determinant_mod_prime_from_factor": determinant,
            "positive_order": r > 0,
        },
        "resource": resource_record(),
    })
    print(json.dumps({
        "status": "candidate_pending_complete_factor_identity",
        "rank_candidate": r,
        "ordered_minor_determinant_candidate": determinant,
        "resource": resource_record(),
    }, indent=2))


def check() -> None:
    manifest, original = frozen_source()
    candidate = read("rank")
    assert candidate["manifest_sha256"] == sha256(path("manifest"))
    write_new("check-launch", {
        "status": "complete_integer_factor_identity_check_started",
        "manifest_sha256": sha256(path("manifest")),
        "candidate_sha256": sha256(path("rank")),
        "factor_or_rank_elimination_in_checker": False,
    })
    r = candidate["rank_candidate"]
    assert type(r) is int and 0 <= r <= SIZE
    p = candidate["row_gather_order"]
    q = candidate["column_gather_order"]
    assert sorted(p) == list(range(SIZE)) and sorted(q) == list(range(SIZE))
    lower = candidate["lower"]
    upper = candidate["upper"]
    assert len(lower) == SIZE and all(len(row) == r for row in lower)
    assert len(upper) == r and all(len(row) == SIZE for row in upper)
    assert all(type(value) is int and 0 <= value < PRIME for row in lower + upper for value in row)
    assert all(lower[i][k] == 0 for i in range(SIZE) for k in range(r) if i < k)
    assert all(lower[k][k] == 1 for k in range(r))
    assert all(upper[k][j] == 0 for k in range(r) for j in range(k))
    assert all(upper[k][k] != 0 for k in range(r))
    coefficient = read("coefficient")
    entry = read("entry")["signed_coefficient_index"]
    assert all(coefficient_value(mask) == value
               for mask, value in zip(coefficient["support_mask"], coefficient["value"]))
    assert len(coefficient["support_mask"]) == len(coefficient["value"]) == 6893
    failures = []
    for i in range(SIZE):
        for j in range(SIZE):
            encoded = entry[i][j]
            expected = 0 if encoded == 0 else (
                (1 if encoded > 0 else -1) * coefficient["value"][abs(encoded) - 1] % PRIME
            )
            assert original[i][j] == expected
            value = sum(lower[i][k] * upper[k][j] for k in range(r)) % PRIME
            target = original[p[i]][q[j]]
            if value != target:
                failures.append({"row": i, "column": j, "product": value, "target": target})
    minor = candidate["ordered_minor"]
    assert minor["row_index"] == p[:r] and minor["column_index"] == q[:r]
    assert minor["value"] == [[original[i][j] for j in q[:r]] for i in p[:r]]
    determinant = math.prod(upper[k][k] for k in range(r)) % PRIME
    assert determinant == minor["determinant_mod_prime_from_factor"]
    status = (
        "exact_physical_pairing_rank_certified"
        if not failures and r > 0 else
        "exact_zero_pairing_negative_gate"
        if not failures else "factor_identity_failed"
    )
    report = {
        "status": status,
        "field_prime": PRIME,
        "rank": r if not failures else None,
        "rank_lower_bound": r if not failures else None,
        "rank_upper_bound": r if not failures else None,
        "identity": "T[row_gather_order,column_gather_order] = L U mod 251",
        "all_factor_identity_entry_count": SIZE * SIZE,
        "all_assignment_table_entry_count": SIZE * SIZE,
        "factor_identity_mismatch_count": len(failures),
        "factor_identity_mismatch": failures,
        "permutations_bijective": True,
        "lower_unit_trapezoidal": True,
        "upper_trapezoidal_with_nonzero_pivots": True,
        "ordered_minor_order": r,
        "ordered_minor_determinant_mod_prime": determinant,
        "ordered_minor_positive_order": r > 0,
        "manifest": descriptor(path("manifest")),
        "candidate": descriptor(path("rank")),
        "producer": descriptor(Path(__file__).resolve()),
        "source": manifest["source"],
        "scope": (
            "Rank of this fixed physical common-space rectangle only. "
            "No completeness of an actual old wall kernel, no global wall bound, "
            "and no new RC dimension are asserted."
        ),
        "resource": resource_record(),
    }
    write_new("identity", report)
    if failures:
        raise RuntimeError("Complete factor identity failed; no retry permitted")
    print(json.dumps({
        "status": status, "rank": r,
        "ordered_minor_determinant_mod_prime": determinant,
        "all_factor_identity_entry_count": SIZE * SIZE,
        "factor_identity_mismatch_count": len(failures),
        "resource": resource_record(),
    }, indent=2))


def timeout_handler(signum: int, _frame: object) -> None:
    raise TimeoutError(f"Stage exceeded fixed time limit; signal {signum}")


def main() -> None:
    global STAGE, START
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=("prepare", "rank", "check"), required=True)
    args = parser.parse_args()
    STAGE = args.stage
    START = time.perf_counter()
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.signal(signal.SIGXCPU, timeout_handler)
    signal.alarm(28)
    try:
        {"prepare": prepare, "rank": rank, "check": check}[STAGE]()
    except BaseException as error:
        suffix = f"{STAGE}-failure"
        if not path(suffix).exists():
            write_new(suffix, {
                "status": "failed_attempt_preserved_no_retry",
                "stage": STAGE, "error_type": type(error).__name__,
                "error": str(error), "traceback": traceback.format_exc(),
                "elapsed_seconds": time.perf_counter() - START,
            })
        raise
    finally:
        signal.alarm(0)


if __name__ == "__main__":
    main()
