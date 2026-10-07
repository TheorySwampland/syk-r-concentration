#!/usr/bin/env python3
"""Exactly two predeclared local-band samples; no search or retry.

Run from the repository root with:
uv run --no-project python research/syk-r-charge-concentration/msg/local-band-diagnostic-run.py

Only the standard library is used. All field operations are over GF(2).
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import json
import platform
import sys
from time import perf_counter


SEED = "syk-r-charge-concentration/local-band-diagnostic/v1"
CANDIDATES = ((3, 10, 3), (5, 16, 5))
OUT = Path(__file__).resolve().parent


def mask(sites: tuple[int, ...]) -> int:
    return sum(1 << (i - 1) for i in sites)


def set_bits(bits: int):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def reduce_vector(vector: int, pivots: dict[int, int]) -> int:
    while vector:
        leading = vector.bit_length() - 1
        if leading not in pivots:
            break
        vector ^= pivots[leading]
    return vector


def add_vector(vector: int, pivots: dict[int, int]) -> bool:
    vector = reduce_vector(vector, pivots)
    if not vector:
        return False
    pivots[vector.bit_length() - 1] = vector
    return True


def multiply(vector: int, columns: list[int]) -> int:
    result = 0
    for index in set_bits(vector):
        result ^= columns[index]
    return result


def independent_row_rank(columns: list[int], row_count: int) -> int:
    """Build original rows; pivot on the lowest bit (primary uses highest).

    This is called only if the fixed sample meets the exactness target.
    """
    rows = [0] * row_count
    for index, column in enumerate(columns):
        bit = 1 << index
        for row in set_bits(column):
            rows[row] |= bit
    pivots = {}
    for row in rows:
        while row:
            bit = row & -row
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def run(q: int, n: int, p: int) -> dict:
    started = perf_counter()
    width = 2 * q - 2
    domain = list(combinations(range(1, n + 1), p))
    target = list(combinations(range(1, n + 1), p + q))
    domain_index = {mask(sites): index for index, sites in enumerate(domain)}
    target_index = {mask(sites): index for index, sites in enumerate(target)}
    coefficients = []
    for sites in combinations(range(1, n + 1), q):
        if sites[-1] - sites[0] > width - 1:
            continue
        payload = f"{SEED}|q={q}|N={n}|I={','.join(map(str, sites))}"
        coefficient = sha256(payload.encode("ascii")).digest()[0] & 1
        coefficients.append({"sites": list(sites), "coefficient": coefficient})
    active = [mask(tuple(entry["sites"])) for entry in coefficients if entry["coefficient"]]
    # The fixed hash samples must themselves be nonzero. There is no replacement.
    assert active, "The predeclared sample is zero; do not retry or change its seed."
    incoming = sum(1 << domain_index[edge] for edge in active)
    assert p == q and incoming != 0
    incoming_rank = 1
    setup_done = perf_counter()

    columns = []
    for sites in domain:
        occupied = mask(sites)
        column = 0
        for edge in active:
            if not occupied & edge:
                column ^= 1 << target_index[occupied | edge]
        columns.append(column)
    matrix_done = perf_counter()

    pivots: dict[int, tuple[int, int]] = {}
    kernel = []
    kernel_free_index = []
    for index, original in enumerate(columns):
        column = original
        relation = 1 << index
        while column:
            row = column.bit_length() - 1
            if row not in pivots:
                pivots[row] = (column, relation)
                break
            pivot, provenance = pivots[row]
            column ^= pivot
            relation ^= provenance
        if not column:
            assert relation.bit_length() - 1 == index
            kernel.append(relation)
            kernel_free_index.append(index)
    outgoing_rank = len(pivots)
    elimination_done = perf_counter()

    # Retained relations have distinct highest domain bits and are independent.
    assert len(kernel) == len(domain) - outgoing_rank
    assert len(set(kernel_free_index)) == len(kernel)
    assert all(multiply(vector, columns) == 0 for vector in kernel)
    assert multiply(incoming, columns) == 0
    # Check every retained pivot's provenance, not just the kernel dependencies.
    assert all(multiply(provenance, columns) == pivot for pivot, provenance in pivots.values())
    verification_done = perf_counter()

    exactness_target = comb(n, p) - incoming_rank
    passed = outgoing_rank == exactness_target
    second_rank = None
    if passed:
        second_rank = independent_row_rank(columns, len(target))
        assert second_rank == outgoing_rank
    second_done = perf_counter()

    monomial_indices = [index for index, column in enumerate(columns) if not column]
    quotient_pivots: dict[int, int] = {}
    assert add_vector(incoming, quotient_pivots)
    coordinate_class_count = 0
    for index in monomial_indices:
        coordinate_class_count += add_vector(1 << index, quotient_pivots)
    noncoordinate = []
    for vector in kernel:
        if add_vector(vector, quotient_pivots):
            noncoordinate.append(vector)
    cohomology_dimension = len(domain) - outgoing_rank - incoming_rank
    assert coordinate_class_count + len(noncoordinate) == cohomology_dimension
    assert len(quotient_pivots) == len(kernel)
    analysis_done = perf_counter()

    result = {
        "q": q,
        "N": n,
        "p": p,
        "R": width,
        "field": "GF(2)",
        "seed": SEED,
        "coefficient_rule": "SHA256 ASCII seed|q=<q>|N=<N>|I=<comma-separated 1-based sites>; coefficient = first digest byte & 1",
        "support_order": "lexicographic increasing 1-based site tuples",
        "domain_order": "lexicographic p-element tuples of 1,...,N; bit 0 is first tuple",
        "target_order": "lexicographic (p+q)-element tuples of 1,...,N; bit 0 is first tuple",
        "allowed_support_count": len(coefficients),
        "active_support_count": len(active),
        "coefficients": coefficients,
        "domain_dimension": len(domain),
        "target_dimension": len(target),
        "matrix_nonzero_count": sum(column.bit_count() for column in columns),
        "incoming_rank": incoming_rank,
        "outgoing_rank": outgoing_rank,
        "exactness_target": exactness_target,
        "kernel_dimension": len(kernel),
        "cohomology_dimension": cohomology_dimension,
        "passes_exactness_target": passed,
        "independent_row_rank_if_passed": second_rank,
        "incoming_vector_hex": hex(incoming),
        "kernel_basis_hex": [hex(vector) for vector in kernel],
        "kernel_basis_highest_domain_index": kernel_free_index,
        "kernel_basis_weight_histogram": dict(sorted(Counter(vector.bit_count() for vector in kernel).items())),
        "monomial_cycle_support": [list(domain[index]) for index in monomial_indices],
        "monomial_cycle_count": len(monomial_indices),
        "monomial_harmonic_support": [list(domain[index]) for index in monomial_indices if not (incoming >> index) & 1],
        "coordinate_cohomology_dimension": coordinate_class_count,
        "noncoordinate_quotient_dimension": len(noncoordinate),
        "noncoordinate_quotient_representative_hex": [hex(vector) for vector in noncoordinate],
        "verification": {
            "all_kernel_vectors_multiply_to_zero": True,
            "kernel_vectors_independent_by_highest_bit": True,
            "incoming_multiply_to_zero": True,
            "all_retained_pivot_provenances_checked": True,
            "kernel_dimension_equals_domain_minus_rank": True,
            "monomial_plus_noncoordinate_quotient_spans_kernel_mod_incoming": True,
        },
        "timing_seconds": {
            "setup": setup_done - started,
            "matrix_construction": matrix_done - setup_done,
            "column_elimination": elimination_done - matrix_done,
            "retained_relation_verification": verification_done - elimination_done,
            "independent_row_elimination_if_passed": second_done - verification_done,
            "kernel_pattern_inspection": analysis_done - second_done,
            "total": analysis_done - started,
        },
    }
    result_path = OUT / f"local-band-diagnostic-q{q}-N{n}-p{p}.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return {key: result[key] for key in (
        "q", "N", "p", "R", "allowed_support_count", "active_support_count",
        "domain_dimension", "target_dimension", "incoming_rank", "outgoing_rank",
        "exactness_target", "kernel_dimension", "cohomology_dimension",
        "passes_exactness_target", "independent_row_rank_if_passed",
        "monomial_cycle_count", "coordinate_cohomology_dimension",
        "noncoordinate_quotient_dimension", "kernel_basis_weight_histogram", "timing_seconds",
    )}


def main() -> None:
    results = [run(*candidate) for candidate in CANDIDATES]
    summary = {
        "utc_time": datetime.now(timezone.utc).isoformat(),
        "python": sys.version,
        "platform": platform.platform(),
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "command": "uv run --no-project python research/syk-r-charge-concentration/msg/local-band-diagnostic-run.py",
        "candidate_count": 2,
        "retry_count": 0,
        "results": results,
    }
    (OUT / "local-band-diagnostic-result.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
