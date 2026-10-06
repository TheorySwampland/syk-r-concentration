#!/usr/bin/env python3
"""Independent p5 witness reconstruction, written before author code access.

Scope: import the accepted invariant chart; reconstruct all 49 new source
charts and all entries of selected physical minors, not complete target images.
The minimal selected-row JSON is supplied only after this source is frozen.
Run only after the author's prescribed run passes:
    uv run --with numpy <this file> <minimal-row-selection.json>

Selection format: {"author_certificate_sha256": str,
 "blocks": [{"spin": int, "row_indices": [...], "row_tuples": [[...],...]}]}.
It contains no source coefficients, minor entries, or determinant values.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import platform
import resource
import time

import numpy as np


HERE = Path(__file__).resolve().parent
PREFIX = HERE / "strong-quintic25-sl2-degree-five-independent"
PLAN_MD = HERE / "strong-quintic25-sl2-degree-five-plan.md"
PLAN_JSON = HERE / "strong-quintic25-sl2-degree-five-plan.json"
PLAN_MD_HASH = "8988c242e5d7b60407511b8a252ba998fb956c4a906e5466e0e7b6567bc03dbc"
PLAN_JSON_HASH = "9f1fde7752afb95c28f762610cb61ac385e3745cebf4ef6ca654e59c504307b2"
OLD_HELPER = HERE / "strong-quintic25-sl2-product-independent.py"
OLD_HELPER_HASH = "d7f87daf110b3f690222a6808430d08c8766e4f5f755fe8093caa0071567c84c"
OLD_ARRAY = HERE / "strong-quintic25-sl2-product-independent.npz"
OLD_ARRAY_HASH = "9918685793809112736a58d739176e7cdd820a28a760a897ae860f22eaf1f558"
OLD_RESULT = HERE / "strong-quintic25-sl2-product-independent.json"
OLD_RESULT_HASH = "71cf22a3e060db018a6df98c0c2e494a5f5e2bf12f8b85c8b614fb8cfda9b3ff"
OLD_REVIEW = HERE / "strong-quintic25-sl2-product-review.md"
OLD_REVIEW_HASH = "5f553fa9bafbb226e94cd546fe5a3f41d537acadfc49d06d8ff4175f1a0c6d8c"
PRIME = 65521


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def array_hash(array):
    return hashlib.sha256(np.asarray(array, dtype="<u4").tobytes()).hexdigest()


def mask(indices):
    return sum(1 << int(i) for i in indices)


@lru_cache(maxsize=None)
def suffix_count(start, size, total):
    """Physical tuple count solely for validating selected-row lex indices."""
    if size == 0:
        return int(total == 0)
    if start + size > 25:
        return 0
    if not size * (2 * start + size - 1) // 2 <= total <= size * (49 - size) // 2:
        return 0
    return sum(suffix_count(i + 1, size - 1, total - i)
               for i in range(start, 26 - size))


def lex_index(indices, total):
    rank = 0
    first = 0
    left = len(indices)
    for current in indices:
        for skipped in range(first, current):
            rank += suffix_count(skipped + 1, left - 1, total - skipped)
        first = current + 1
        left -= 1
        total -= current
    assert total == 0
    return rank


def physical_minor(rows, coefficient, source_lookup, highest):
    """Rebuild each row by all C-support partitions inside its physical 10-set."""
    result = np.zeros((len(rows), highest.shape[1]), dtype=np.int64)
    partitions_used = 0
    choices = list(itertools.combinations(range(10), 5))
    for row_number, raw in enumerate(rows):
        row = tuple(raw)
        for positions in choices:
            left_mask = sum(1 << row[i] for i in positions)
            value = coefficient.get(left_mask, 0)
            if not value:
                continue
            right_mask = mask(row) ^ left_mask
            column = source_lookup[right_mask]
            # Positions count the number of right factors preceding left factors.
            sign = -1 if (sum(positions) - 10) % 2 else 1
            result[row_number] += sign * value * highest[column]
            partitions_used += 1
    assert len(choices) * (PRIME - 1) ** 2 < 2 ** 63
    return result % PRIME, partitions_used


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("selection", type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    bindings = {
        PLAN_MD: PLAN_MD_HASH, PLAN_JSON: PLAN_JSON_HASH,
        OLD_HELPER: OLD_HELPER_HASH, OLD_ARRAY: OLD_ARRAY_HASH,
        OLD_RESULT: OLD_RESULT_HASH, OLD_REVIEW: OLD_REVIEW_HASH,
    }
    for path, expected in bindings.items():
        assert digest(path) == expected, path.name
    plan = json.loads(PLAN_JSON.read_text())
    selection = json.loads(args.selection.read_text())
    assert set(selection) <= {"author_certificate_sha256", "blocks", "description"}
    assert len(selection["author_certificate_sha256"]) == 64
    records = selection["blocks"]
    for record in records:
        assert set(record) == {"spin", "row_indices", "row_tuples"}
    selections = {record["spin"]: record for record in records}
    assert len(selections) == 49
    assert set(selections) == {b["spin"] for b in plan["block"] if b["spin"]}
    assert plan["prime"] == PRIME
    assert plan["fixed_coefficients_in_frozen_C0_through_C4_basis"] == [1] * 5

    spec = importlib.util.spec_from_file_location("independent_product_helper", OLD_HELPER)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)  # Definitions only; the earlier physical run is not invoked.
    prior = json.loads(OLD_RESULT.read_text())
    old_arrays = np.load(OLD_ARRAY, allow_pickle=False)
    invariant_basis = old_arrays["degree5_kernel"].astype(np.int64)
    invariant_tuples = old_arrays["degree5_weight_zero_tuples"]
    fixed = np.sum(invariant_basis, axis=1) % PRIME
    assert np.all(fixed[prior["source_charts"]["5"]["free_columns"]] == 1)
    coefficient = {mask(row): int(value) for row, value in zip(invariant_tuples, fixed) if value}
    report = {
        "prime": PRIME,
        "fixed_tuple": [1] * 5,
        "independent_source_sha256": digest(Path(__file__)),
        "input_sha256": {path.name: value for path, value in bindings.items()},
        "minimal_row_selection_sha256": digest(args.selection),
        "author_certificate_sha256_for_later_comparison": selection["author_certificate_sha256"],
        "provenance": "Written before author p5 code or results; execution reads only selected target rows, not author source charts or minor values.",
        "new_physical_scope": "All 49 nonsinglet source charts and complete selected physical minors only; no full raw target image and no new singlet product.",
        "fixed_coefficient_nonzero_entries": len(coefficient),
        "fixed_coefficient_uint32_le_sha256": array_hash(fixed),
        "block": [],
    }
    arrays = {"fixed_invariant_coefficient": fixed.astype(np.uint32)}

    # Small derived singlet witness from the already reviewed ten-row product minor.
    old_pivots = prior["degree10_product"]["earliest_independent_row_indices"]
    old_minor = old_arrays["degree10_product"][old_pivots].astype(np.int64)
    pairs = [(a, b) for a in range(5) for b in range(a + 1, 5)]
    q_matrix = np.array([[int(b == i) - int(a == i) for i in range(4)]
                         for a, b in pairs], dtype=np.int64)
    derived = old_minor @ q_matrix % PRIME
    singlet_selected = helper.earliest_rows(derived)
    assert len(singlet_selected) == 4
    singlet_minor = derived[singlet_selected]
    singlet_det = helper.determinant(singlet_minor)
    assert singlet_det
    report["singlet_import"] = {
        "rank": 4, "coefficient_basis_columns": [0, 1, 2, 3],
        "selected_within_imported_ten_rows": singlet_selected,
        "physical_row_indices": [old_pivots[i] for i in singlet_selected],
        "physical_row_tuples": old_arrays["degree10_weight_zero_tuples"][[old_pivots[i] for i in singlet_selected]].tolist(),
        "minor_entries": singlet_minor.tolist(),
        "determinant_mod_prime": singlet_det,
    }
    arrays["singlet_minor"] = singlet_minor.astype(np.uint32)
    physical_rank = 4
    source_entries = 0
    minor_entries = 16
    for block in plan["block"]:
        spin = block["spin"]
        if spin == 0:
            continue
        section_start = time.perf_counter()
        source = helper.basis(5, 60 - spin)
        target = helper.basis(5, 59 - spin)
        raising = helper.derivative(source, target, -1)
        assert raising.shape == (block["raising_rows"], block["source_weight_dimension"])
        highest, chart = helper.normalized_chart(raising)
        required = block["required_multiplicity_rank"]
        assert highest.shape == (block["source_weight_dimension"], required)
        assert len(chart["free_columns"]) == block["source_multiplicity"]
        assert np.all(raising @ highest % PRIME == 0)
        assert np.array_equal(highest[chart["free_columns"]], np.eye(required, dtype=np.int64))
        chosen = selections[spin]
        rows = [tuple(row) for row in chosen["row_tuples"]]
        indices = chosen["row_indices"]
        assert len(rows) == len(indices) == required
        assert len(set(rows)) == required
        assert indices == sorted(indices)
        assert suffix_count(0, 10, 120 - spin) == block["target_raw_weight_dimension"]
        for row, index in zip(rows, indices):
            assert len(row) == 10 and tuple(sorted(set(row))) == row
            assert all(0 <= x < 25 for x in row) and sum(row) == 120 - spin
            assert lex_index(row, 120 - spin) == index
        source_lookup = {mask(row): i for i, row in enumerate(source)}
        minor, partitions_used = physical_minor(rows, coefficient, source_lookup, highest)
        determinant = helper.determinant(minor)
        if determinant == 0:
            raise RuntimeError(f"Independent selected minor is singular at spin {spin}; stop without retry")
        report["block"].append({
            "spin": spin, "multiplicity_rank_certified": required,
            "source_chart": chart,
            "source_tuple_uint32_le_sha256": array_hash(source),
            "selected_row_indices": indices, "selected_row_tuples": rows,
            "minor_entries": minor.tolist(), "minor_uint32_le_sha256": array_hash(minor),
            "minor_determinant_mod_prime": determinant,
            "nonzero_partitions_accumulated": partitions_used,
            "elapsed_seconds": time.perf_counter() - section_start,
        })
        arrays[f"spin{spin}_source_tuples"] = np.asarray(source, dtype=np.uint32)
        arrays[f"spin{spin}_source_chart"] = highest.astype(np.uint32)
        arrays[f"spin{spin}_minor"] = minor.astype(np.uint32)
        physical_rank += (2 * spin + 1) * required
        source_entries += highest.size
        minor_entries += minor.size
        print(f"Independent spin {spin}: chart rank {chart['rank']}, selected {required}-minor determinant {determinant}", flush=True)
    assert len(report["block"]) == 49
    assert physical_rank == 53129
    assert source_entries == 993492
    assert minor_entries == 57679
    archive = PREFIX.with_suffix(".npz")
    np.savez_compressed(archive, **arrays)
    report.update({
        "success": True, "certified_physical_degree_five_rank": physical_rank,
        "new_source_chart_entries_reconstructed": int(source_entries),
        "physical_minor_entries_reconstructed_including_imported_singlet": int(minor_entries),
        "complete_source_chart_and_minor_archive": archive.name,
        "archive_sha256": digest(archive),
        "elapsed_seconds": time.perf_counter() - started,
        "max_rss_native_units": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "platform": platform.platform(), "numpy_version": np.__version__,
        "rss_units_note": "Darwin reports bytes; Linux reports KiB",
    })
    PREFIX.with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ("success", "certified_physical_degree_five_rank", "elapsed_seconds", "max_rss_native_units", "archive_sha256")}))


if __name__ == "__main__":
    main()
