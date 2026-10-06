#!/usr/bin/env python3
"""Independent reconstruction of the two frozen SL2 product tests only.

Written from the declarative plan before viewing the author's generator/results.
Run with: uv run --with numpy <this file>
All stored matrix arrays use rows first; canonical hashes use uint32 LE bytes.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import resource
import time

import numpy as np


PRIME = 65521
HERE = Path(__file__).resolve().parent
PLAN = HERE / "strong-quintic25-sl2-product-plan.json"
PLAN_HASH = "990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72"
COUNT = HERE / "strong-quintic25-sl2-character-count.md"
COUNT_HASH = "f569abcafd60a8b61a030732e4f840838c45a969baa581f1a5459df1ad93fd41"
PREFIX = HERE / "strong-quintic25-sl2-product-independent"


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def array_hash(array):
    return hashlib.sha256(np.asarray(array, dtype="<u4").tobytes()).hexdigest()


def basis(degree, index_sum):
    """Lexicographic bounded-composition recursion, no exterior rank work."""
    result = []

    def visit(first, remaining, total, prefix):
        if remaining == 0:
            if total == 0:
                result.append(tuple(prefix))
            return
        if first + remaining > 25:
            return
        least = remaining * (2 * first + remaining - 1) // 2
        greatest = remaining * (49 - remaining) // 2
        if not least <= total <= greatest:
            return
        for value in range(first, 26 - remaining):
            visit(value + 1, remaining - 1, total - value, prefix + [value])

    visit(0, degree, index_sum, [])
    assert result == sorted(set(result))
    return result


def derivative(source, target, direction):
    """Build E or F by an exact signed exterior derivation."""
    positions = {t: i for i, t in enumerate(target)}
    out = np.zeros((len(target), len(source)), dtype=np.int64)
    for col, indices in enumerate(source):
        for position, value in enumerate(indices):
            replacement = value + direction
            coefficient = value if direction == -1 else 24 - value
            if coefficient == 0 or replacement in indices:
                continue
            changed = list(indices)
            changed[position] = replacement
            inversions = sum(changed[i] > changed[j]
                             for i in range(len(changed))
                             for j in range(i + 1, len(changed)))
            row = positions[tuple(sorted(changed))]
            out[row, col] += coefficient * (-1 if inversions % 2 else 1)
    return out


def normalized_chart(integer_matrix):
    """Literal prescribed Gauss-Jordan rule, retaining original-column pivot."""
    work = integer_matrix.copy() % PRIME
    row_count, col_count = work.shape
    pivots = []
    pivot_rows_before_swap = []
    raw_pivots = []
    det = 1
    swaps = 0
    for column in range(col_count):
        pivot_row = len(pivots)
        candidates = np.flatnonzero(work[pivot_row:, column])
        if not len(candidates):
            continue
        chosen = pivot_row + int(candidates[0])
        pivot_rows_before_swap.append(chosen)
        if chosen != pivot_row:
            work[[chosen, pivot_row], :] = work[[pivot_row, chosen], :]
            det = -det
            swaps += 1
        raw = int(work[pivot_row, column])
        raw_pivots.append(raw)
        det = det * raw % PRIME
        work[pivot_row, column:] = work[pivot_row, column:] * pow(raw, -1, PRIME) % PRIME
        affected = np.flatnonzero(work[:, column])
        affected = affected[affected != pivot_row]
        factors = work[affected, column].copy()
        work[affected, column:] = (
            work[affected, column:]
            - factors[:, None] * work[pivot_row, column:][None, :]
        ) % PRIME
        pivots.append(column)
        if len(pivots) == row_count:
            break
    if len(pivots) != row_count:
        raise RuntimeError("Prescribed source chart deficient; no follow-up permitted")
    free = [c for c in range(col_count) if c not in set(pivots)]
    kernel = np.zeros((col_count, len(free)), dtype=np.int64)
    kernel[free, :] = np.eye(len(free), dtype=np.int64)
    kernel[pivots, :] = -work[:, free] % PRIME
    assert np.array_equal(work[:, pivots], np.eye(row_count, dtype=np.int64))
    assert np.all(integer_matrix @ kernel % PRIME == 0)
    return kernel, {
        "rank": row_count,
        "pivot_columns": pivots,
        "free_columns": free,
        "selected_row_before_each_swap": pivot_rows_before_swap,
        "unnormalized_pivot_values": raw_pivots,
        "row_swaps": swaps,
        "source_pivot_determinant_mod_prime": int(det % PRIME),
        "raising_matrix_uint32_le_sha256": array_hash(integer_matrix),
        "rref_uint32_le_sha256": array_hash(work),
        "kernel_uint32_le_sha256": array_hash(kernel),
    }


def masks(tuples):
    return [sum(1 << i for i in item) for item in tuples]


def wedge_sign(first, second_mask):
    count = sum((second_mask & ((1 << i) - 1)).bit_count() for i in first)
    return -1 if count % 2 else 1


def tensor_product(quintic_tuples, quintics, quartic_tuples, quartics, target):
    """All 20 products in one pass over disjoint physical support pairs."""
    out = np.zeros((len(target), 20), dtype=np.int64)
    row_by_mask = {mask: i for i, mask in enumerate(masks(target))}
    c_masks, b_masks = masks(quintic_tuples), masks(quartic_tuples)
    disjoint = 0
    for i, first in enumerate(quintic_tuples):
        for j, second_mask in enumerate(b_masks):
            if c_masks[i] & second_mask:
                continue
            row = row_by_mask[c_masks[i] | second_mask]
            out[row] += wedge_sign(first, second_mask) * np.outer(quintics[i], quartics[j]).reshape(20)
            disjoint += 1
    # Even accumulating every pair without reduction stays below signed int64.
    assert len(quintic_tuples) * len(quartic_tuples) * (PRIME - 1) ** 2 < 2 ** 63
    return out % PRIME, disjoint


def exterior_product(quintic_tuples, quintics, target):
    """Ten products: combine both support orders by odd antisymmetry."""
    out = np.zeros((len(target), 10), dtype=np.int64)
    row_by_mask = {mask: i for i, mask in enumerate(masks(target))}
    source_masks = masks(quintic_tuples)
    left = np.array([a for a in range(5) for b in range(a + 1, 5)])
    right = np.array([b for a in range(5) for b in range(a + 1, 5)])
    disjoint = 0
    for i, first in enumerate(quintic_tuples):
        for j in range(i + 1, len(quintic_tuples)):
            if source_masks[i] & source_masks[j]:
                continue
            row = row_by_mask[source_masks[i] | source_masks[j]]
            coefficients = quintics[i, left] * quintics[j, right] - quintics[j, left] * quintics[i, right]
            out[row] += wedge_sign(first, source_masks[j]) * coefficients
            disjoint += 1
    assert len(quintic_tuples) ** 2 * (PRIME - 1) ** 2 < 2 ** 63
    return out % PRIME, disjoint


def determinant(matrix):
    """Small square modular determinant, separate plain-Python elimination."""
    a = [[int(x) % PRIME for x in row] for row in matrix]
    result = 1
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result = -result
        result = result * a[j][j] % PRIME
        inverse = pow(a[j][j], -1, PRIME)
        for i in range(j + 1, len(a)):
            factor = a[i][j] * inverse % PRIME
            for k in range(j, len(a)):
                a[i][k] = (a[i][k] - factor * a[j][k]) % PRIME
    return result % PRIME


def earliest_rows(matrix):
    """Incremental exact row-space basis; scan every row until full rank."""
    echelon = {}
    selected = []
    for row_index, row in enumerate(matrix):
        v = [int(x) for x in row]
        for col in sorted(echelon):
            factor = v[col]
            if factor:
                v = [(x - factor * y) % PRIME for x, y in zip(v, echelon[col])]
        pivot = next((j for j, value in enumerate(v) if value), None)
        if pivot is None:
            continue
        inverse = pow(v[pivot], -1, PRIME)
        echelon[pivot] = [value * inverse % PRIME for value in v]
        selected.append(row_index)
        if len(selected) == matrix.shape[1]:
            break
    return selected


def product_record(matrix, target, disjoint):
    selected = earliest_rows(matrix)
    rank = len(selected)
    full = rank == matrix.shape[1]
    minor = matrix[selected, :] if full else None
    det = determinant(minor) if full else None
    if full:
        assert det != 0
    return {
        "shape": list(matrix.shape),
        "rank_mod_prime": rank,
        "full_column_rank": full,
        "entry_uint32_le_sha256": array_hash(matrix),
        "nonzero_entries": int(np.count_nonzero(matrix)),
        "disjoint_support_pairs_accumulated": disjoint,
        "earliest_independent_row_indices": selected,
        "selected_row_tuples": [target[i] for i in selected],
        "selected_minor_entries": minor.tolist() if full else None,
        "selected_minor_determinant_mod_prime": det,
    }


def main():
    started = time.perf_counter()
    assert file_hash(PLAN) == PLAN_HASH
    assert file_hash(COUNT) == COUNT_HASH
    assert all(PRIME % d for d in range(2, int(PRIME ** 0.5) + 1))
    assert determinant([[1, 2], [3, 4]]) == PRIME - 2
    assert determinant([[0, 1], [1, 0]]) == PRIME - 1
    assert determinant([[1, 1], [1, 1]]) == 0
    arrays = {}
    report = {
        "prime": PRIME,
        "plan_sha256": PLAN_HASH,
        "count_note_sha256": COUNT_HASH,
        "independent_source_sha256": file_hash(Path(__file__)),
        "numpy_version": np.__version__,
        "provenance": "Independent recipe reconstruction; no author physical generator or output read before completion.",
        "source_charts": {},
    }
    sources = {}
    for degree, expected in [(4, (358, 362)), (5, (1389, 1394))]:
        section_start = time.perf_counter()
        zero = basis(degree, 12 * degree)
        one = basis(degree, 12 * degree - 1)
        minus_one = basis(degree, 12 * degree + 1)
        raising = derivative(zero, one, -1)
        lowering = derivative(zero, minus_one, 1)
        assert raising.shape == expected
        kernel, record = normalized_chart(raising)
        assert kernel.shape[1] == degree
        assert np.all(lowering @ kernel % PRIME == 0)
        record.update({
            "source_shape": list(raising.shape),
            "raising_nonzero_entries": int(np.count_nonzero(raising)),
            "raising_and_lowering_kill_entire_kernel": True,
            "elapsed_seconds": time.perf_counter() - section_start,
        })
        report["source_charts"][str(degree)] = record
        arrays[f"degree{degree}_weight_zero_tuples"] = np.asarray(zero, dtype=np.uint32)
        arrays[f"degree{degree}_raising"] = raising.astype(np.uint32)
        arrays[f"degree{degree}_lowering"] = lowering.astype(np.uint32)
        arrays[f"degree{degree}_kernel"] = kernel.astype(np.uint32)
        sources[degree] = (zero, kernel)
        print(f"Independent degree-{degree} chart: rank {record['rank']}, determinant {record['source_pivot_determinant_mod_prime']}, E/F checks pass", flush=True)
    quintic_tuples, quintics = sources[5]
    quartic_tuples, quartics = sources[4]
    for degree, expected_rows in [(9, 45207), (10, 70922)]:
        section_start = time.perf_counter()
        target = basis(degree, 12 * degree)
        assert len(target) == expected_rows
        if degree == 9:
            matrix, pairs = tensor_product(quintic_tuples, quintics, quartic_tuples, quartics, target)
        else:
            matrix, pairs = exterior_product(quintic_tuples, quintics, target)
        record = product_record(matrix, target, pairs)
        record["elapsed_seconds"] = time.perf_counter() - section_start
        report[f"degree{degree}_product"] = record
        arrays[f"degree{degree}_weight_zero_tuples"] = np.asarray(target, dtype=np.uint32)
        arrays[f"degree{degree}_product"] = matrix.astype(np.uint32)
        print(f"Independent degree-{degree} product: rank {record['rank_mod_prime']}, determinant {record['selected_minor_determinant_mod_prime']}", flush=True)
    archive = PREFIX.with_suffix(".npz")
    np.savez_compressed(archive, **arrays)
    report["complete_array_archive"] = archive.name
    report["complete_array_archive_sha256"] = file_hash(archive)
    report["elapsed_seconds"] = time.perf_counter() - started
    report["max_rss_native_units"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    report["rss_units_note"] = "macOS reports bytes; Linux reports KiB; raw getrusage value retained"
    report["success"] = all(report[f"degree{d}_product"]["full_column_rank"] for d in (9, 10))
    PREFIX.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ("success", "elapsed_seconds", "max_rss_native_units", "complete_array_archive_sha256")}))


if __name__ == "__main__":
    main()
