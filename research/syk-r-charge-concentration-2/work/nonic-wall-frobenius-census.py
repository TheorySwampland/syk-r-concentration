#!/usr/bin/env python3
"""Count forced odd alternating sectors using only finite polynomial arithmetic.

No multiplication matrix is constructed and no rank is computed.  The local
zero-weight characters are enumerated from the 128 exterior monomials in a
seven-dimensional block.  Extreme-weight cyclic Frobenius modules are supplied
by their explicit exterior-monomial descriptions in the companion proof.
"""

from __future__ import annotations

import argparse
import json
from itertools import product
from math import comb, prod
from pathlib import Path


def multiply(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def zero_character(weights: list[tuple[int, ...]]) -> list[int]:
    result = [0] * 8
    for mask in range(128):
        weight = tuple(
            sum(weights[i][j] for i in range(7) if mask & (1 << i))
            for j in range(len(weights[0]))
        )
        if not any(weight):
            result[mask.bit_count()] += 1
    return result


def sector(name: str, shift: int, multiplicity: int, hilbert: list[int]) -> dict:
    return {
        "name": name,
        "shift": shift,
        "multiplicity": multiplicity,
        "effective_hilbert": hilbert,
        "socle_degree": len(hilbert) - 1,
    }


def architecture_record(kinds: list[str], local: dict) -> dict:
    rows = []
    raw_parity = 0
    genuine = 0
    shift_count: dict[int, int] = {}
    for selected in product(*(local[kind] for kind in kinds)):
        shift = sum(value["shift"] for value in selected)
        multiplicity = prod(value["multiplicity"] for value in selected)
        hilbert = [1, 3, 3, 1]
        for value in selected:
            hilbert = multiply(hilbert, value["effective_hilbert"])
        source_degree = 11 - shift
        socle = 31 - 2 * shift
        assert len(hilbert) - 1 == socle
        assert hilbert == hilbert[::-1]
        assert all(
            (coefficient - comb(socle, degree)) % 2 == 0
            for degree, coefficient in enumerate(hilbert)
        )
        if source_degree < 0:
            continue
        source_dimension = hilbert[source_degree]
        forced = source_degree % 2 == 1 and source_dimension % 2 == 1
        if not forced:
            continue
        incoming_dimension = hilbert[2 - shift] if shift <= 2 else 0
        raw_parity += multiplicity
        if incoming_dimension == 0:
            genuine += multiplicity
            shift_count[shift] = shift_count.get(shift, 0) + multiplicity
        rows.append(
            {
                "sector": [value["name"] for value in selected],
                "shift": shift,
                "multiplicity": multiplicity,
                "effective_socle": socle,
                "source_degree": source_degree,
                "source_dimension": source_dimension,
                "incoming_dimension": incoming_dimension,
                "forced_genuine": incoming_dimension == 0,
            }
        )

    shift_polynomial = [1]
    local_shift_polynomial = {
        "full": [1, 0, 6, 6],
        "long_wall": [1, 0, 0, 2],
        "short_wall": [1, 0, 2],
        "free": [1],
    }
    for kind in kinds:
        shift_polynomial = multiply(shift_polynomial, local_shift_polynomial[kind])
    formula = sum(
        shift_polynomial[b] if b < len(shift_polynomial) else 0
        for b in (4, 8, 10)
    )
    assert genuine == formula
    return {
        "architecture": kinds,
        "torus_rank": sum(
            {"full": 2, "long_wall": 1, "short_wall": 1, "free": 0}[kind]
            for kind in kinds
        ),
        "shift_multiplicity_polynomial": shift_polynomial,
        "forced_raw_parity_without_incoming": raw_parity,
        "forced_genuine_h11": genuine,
        "genuine_contribution_by_shift": shift_count,
        "generic_incoming_rank": 465,
        "universal_raw_lower_bound_using_genericity": 465 + genuine,
        "excluded_by_raw_target_920": 465 + genuine > 920,
        "forced_sector": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_suffix(".json"),
    )
    arguments = parser.parse_args()
    full_zero = zero_character(
        [(0, 0), (1, 0), (0, 1), (-1, -1), (-1, 0), (0, -1), (1, 1)]
    )
    long_wall_zero = zero_character([(0,), (1,), (1,), (-2,), (-1,), (-1,), (2,)])
    short_wall_zero = zero_character([(0,), (0,), (1,), (-1,), (0,), (-1,), (1,)])
    assert full_zero == [1, 1, 3, 5, 5, 3, 1, 1]
    assert long_wall_zero == [1, 1, 5, 7, 7, 5, 1, 1]
    assert short_wall_zero == [1, 3, 7, 13, 13, 7, 3, 1]
    local = {
        "full": [
            sector("zero", 0, 1, full_zero),
            sector("long", 2, 6, [1, 1, 1, 1]),
            sector("double_short", 3, 6, [1, 1]),
        ],
        "long_wall": [
            sector("zero", 0, 1, long_wall_zero),
            sector("extreme_4", 3, 2, [1, 1]),
        ],
        "short_wall": [
            sector("zero", 0, 1, short_wall_zero),
            sector("extreme_2", 2, 2, [1, 3, 3, 1]),
        ],
        "free": [sector("regular", 0, 1, [comb(7, degree) for degree in range(8)])],
    }
    records = []
    for full in range(5):
        for long_wall in range(5 - full):
            for short_wall in range(5 - full - long_wall):
                free = 4 - full - long_wall - short_wall
                kinds = (
                    ["full"] * full
                    + ["long_wall"] * long_wall
                    + ["short_wall"] * short_wall
                    + ["free"] * free
                )
                records.append(architecture_record(kinds, local))
    records.sort(
        key=lambda row: (
            -row["torus_rank"],
            -row["forced_genuine_h11"],
            row["architecture"],
        )
    )
    result = {
        "method": "Exterior-monomial character enumeration and polynomial arithmetic only; no rank experiment.",
        "scope": "Selected cyclic Frobenius sectors only; nonlisted weight sectors can have further obstruction.",
        "dimension": 31,
        "form_degree": 9,
        "source_degree": 11,
        "spectator_dimension": 3,
        "local_module": local,
        "parity_formula": "[x^4+x^8+x^10] (1+6x^2+6x^3)^full (1+2x^3)^long_wall (1+2x^2)^short_wall",
        "incoming_qualification": "Rank 465 holds on a nonempty open by the existing full-torus certificate. Upper semicontinuity of raw kernel dimension makes 465 plus the displayed unconditional cohomology bound a universal raw lower bound within each irreducible invariant coefficient family.",
        "architecture": records,
    }
    arguments.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} architecture records to {arguments.output}")
    for row in records:
        if row["torus_rank"] >= 5:
            print(
                ",".join(row["architecture"]),
                "rank",
                row["torus_rank"],
                "H11>=",
                row["forced_genuine_h11"],
                "raw>=",
                row["universal_raw_lower_bound_using_genericity"],
            )


if __name__ == "__main__":
    main()
