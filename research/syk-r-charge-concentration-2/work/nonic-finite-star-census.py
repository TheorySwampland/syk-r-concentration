"""Exact light coordinate-star census for the 18 finite G11 character types.

No multiplication matrix, dense array, or rank calculation is constructed.
"""

from collections import Counter
import hashlib
from itertools import product
import json
from math import comb
from pathlib import Path
import time


DIRECTORY = Path(__file__).resolve().parent
CHARGES = (
    [label << (3 * block) for block in range(2) for label in range(1, 8)]
    + [(label & 3) << (6 + 2 * block) for block in range(2) for label in range(1, 8)]
    + [1024, 1024, 0]
)
MATRIX_CAP_BYTES = 2**31


def half_basis(charges, offset):
    buckets = {}
    degrees = [0] * (1 << len(charges))
    characters = [0] * (1 << len(charges))
    for mask in range(1 << len(charges)):
        if mask:
            bit = mask & -mask
            previous = mask ^ bit
            degrees[mask] = degrees[previous] + 1
            characters[mask] = characters[previous] ^ charges[bit.bit_length() - 1]
        buckets.setdefault((degrees[mask], characters[mask]), []).append(mask << offset)
    return buckets


def source_census(left, right, character):
    dimension = 0
    coordinate_count = [0] * len(CHARGES)
    for (degree, left_character), left_masks in left.items():
        right_masks = right.get((11 - degree, character ^ left_character), ())
        dimension += len(left_masks) * len(right_masks)
        if not right_masks:
            continue
        for masks, multiplier in ((left_masks, len(right_masks)), (right_masks, len(left_masks))):
            for mask in masks:
                while mask:
                    bit = mask & -mask
                    coordinate_count[bit.bit_length() - 1] += multiplier
                    mask ^= bit
    assert sum(coordinate_count) == 11 * dimension
    return dimension, coordinate_count


def incoming_dimension(character):
    return sum(
        CHARGES[i] ^ CHARGES[j] == character
        for i in range(len(CHARGES))
        for j in range(i + 1, len(CHARGES))
    )


def main():
    started = time.monotonic()
    left = half_basis(CHARGES[:15], 0)
    right = half_basis(CHARGES[15:], 15)
    charge_count = Counter(CHARGES)
    records = []
    for full_count, partial_count, spectator in product(range(3), range(3), range(2)):
        character = sum(1 << (3 * index) for index in range(full_count))
        character ^= sum(1 << (6 + 2 * index) for index in range(partial_count))
        character ^= 1024 * spectator
        orbit = (
            comb(2, full_count) * 7**full_count
            * comb(2, partial_count) * 3**partial_count
        )
        dimension, star_dimensions = source_census(left, right, character)
        incoming = incoming_dimension(character)
        coordinates = []
        for coordinate, (charge, rows) in enumerate(zip(CHARGES, star_dimensions)):
            degree_one_character = character ^ charge
            degree_one_coordinates = [
                index for index, item in enumerate(CHARGES) if item == degree_one_character
            ]
            forced_coordinates = [index for index in degree_one_coordinates if index != coordinate]
            columns = dimension - rows
            byte_count = 4 * rows * columns
            gate = not forced_coordinates
            assert gate == (
                charge_count[degree_one_character] == (1 if character == 0 else 0)
            )
            reasons = []
            if not gate:
                reasons.append("forced degree-two incoming vectors in the coordinate star")
            if rows > columns:
                reasons.append("more rows than columns")
            if byte_count > MATRIX_CAP_BYTES:
                reasons.append("matrix exceeds two-GiB float cap")
            coordinates.append({
                "coordinate": coordinate,
                "coordinate_charge": charge,
                "row_count": rows,
                "column_count": columns,
                "residual_dimension_if_full_row_rank": columns - rows,
                "float_matrix_bytes": byte_count,
                "float_matrix_gib": byte_count / 2**30,
                "degree_one_character": degree_one_character,
                "degree_one_dimension": len(degree_one_coordinates),
                "degree_one_coordinate": degree_one_coordinates,
                "forced_incoming_two_form_count": len(forced_coordinates),
                "forced_incoming_partner_coordinate": forced_coordinates,
                "incoming_gate_passed": gate,
                "matrix_cap_passed": byte_count <= MATRIX_CAP_BYTES,
                "admissible": not reasons,
                "exclusion_reason": reasons,
            })
        admissible = [record for record in coordinates if record["admissible"]]
        assert admissible, (full_count, partial_count, spectator)
        selected = max(admissible, key=lambda record: (record["row_count"], -record["coordinate"]))
        records.append({
            "nonzero_full_block_count": full_count,
            "nonzero_partial_block_count": partial_count,
            "spectator_character": spectator,
            "canonical_character": character,
            "character_orbit_size": orbit,
            "source_dimension": dimension,
            "incoming_degree_two_dimension": incoming,
            "forced_cohomology_parity": (dimension - incoming) % 2,
            "admissible_coordinate_count": len(admissible),
            "incoming_excluded_coordinate_count": sum(
                not record["incoming_gate_passed"] for record in coordinates
            ),
            "excluded_coordinate_count_by_forced_incoming_dimension": dict(sorted(Counter(
                record["forced_incoming_two_form_count"]
                for record in coordinates if not record["incoming_gate_passed"]
            ).items())),
            "matrix_cap_excluded_coordinate_count": sum(
                not record["matrix_cap_passed"] for record in coordinates
            ),
            "selected": dict(selected),
            "coordinate": coordinates,
        })
    for record in records:
        spectator = record["spectator_character"]
        historical_coordinate = record["canonical_character"] == 329
        coordinate = 28 if spectator else (
            0 if historical_coordinate else record["selected"]["coordinate"]
        )
        preferred = dict(record["coordinate"][coordinate])
        preferred.update({
            "method": "two isotropic spectator halves" if spectator else "coordinate star and Schur",
            "historical_coordinate_retained": historical_coordinate,
            "expected_cross_block_nullity_from_incoming": (
                record["incoming_degree_two_dimension"] // 2 if spectator else 0
            ),
            "requires_full_row_rank_for_star_reduction": not spectator,
            "additional_schur_rank_required": not spectator,
            "target_wall_nullity_incoming_plus_parity": (
                record["incoming_degree_two_dimension"] + record["forced_cohomology_parity"]
            ),
        })
        if spectator:
            assert preferred["row_count"] == preferred["column_count"]
            assert record["incoming_degree_two_dimension"] % 2 == 0
            preferred["wall_rank_identity"] = "rank(A) = 2 rank(B), including deficient B"
        else:
            preferred["wall_rank_identity"] = (
                "rank(A) = 2 dim(W) + rank(S), conditional on full row rank of B"
            )
        record["preferred"] = preferred
    assert sum(record["character_orbit_size"] for record in records) == 2048
    assert sum(
        record["character_orbit_size"] * record["source_dimension"] for record in records
    ) == comb(31, 11)
    assert sum(
        record["character_orbit_size"] * record["incoming_degree_two_dimension"]
        for record in records
    ) == comb(31, 2)
    reference = json.loads((DIRECTORY / "nonic-finite-character-census.json").read_text())
    for record, old in zip(records, reference["record"]):
        assert record["source_dimension"] == old["E11"]
        assert record["incoming_degree_two_dimension"] == old["E2"]
        assert record["character_orbit_size"] == old["orbit_weight_count"]
    historical = next(record for record in records if record["canonical_character"] == 329)
    result = {
        "status": "exact coordinate-star planning census; no additional ranks",
        "character_group": "F2^11",
        "coordinate_charge": CHARGES,
        "canonical_case_count": len(records),
        "float_bytes_per_entry": 4,
        "matrix_cap_bytes": MATRIX_CAP_BYTES,
        "selection_rule": (
            "maximize row count among incoming-gate-passing stars with rows <= columns "
            "and float matrix bytes <= cap; break ties by smallest coordinate index"
        ),
        "incoming_gate": (
            "E1 at character chi XOR q_v has no coordinate other than v; equivalently "
            "it is empty if chi != 0 and is spanned only by v if chi == 0"
        ),
        "symbolic_zero_row_count": 0,
        "symbolic_zero_row_reason": (
            "The established full-family support gate has no degree-eleven monomial "
            "annihilator. For a row containing v its degree-twenty complement already "
            "excludes v, so any supported invariant nine-form gives a cross-block entry."
        ),
        "symbolic_zero_column_count_computed": False,
        "historical_first_certificate": {
            "canonical_character": 329,
            "coordinate": 0,
            "rows": 15808,
            "columns": 28756,
            "rank": 15808,
            "prime": 251,
            "rank_record": "nonic-finite-star-rank.json",
            "retained_unchanged": True,
            "census_selected_coordinate": historical["selected"]["coordinate"],
            "census_selected_rows": historical["selected"]["row_count"],
        },
        "total_incoming_dimension": 465,
        "total_forced_cohomology_parity": sum(
            record["character_orbit_size"] * record["forced_cohomology_parity"]
            for record in records
        ),
        "maximum_selected_float_matrix_bytes": max(
            record["selected"]["float_matrix_bytes"] for record in records
        ),
        "maximum_selected_residual_dimension": max(
            record["selected"]["residual_dimension_if_full_row_rank"] for record in records
        ),
        "preferred_route": (
            "nine spectator-character-one square cross blocks, allowing their forced "
            "incoming deficiency, and nine spectator-character-zero star/Schur cases; "
            "retain the completed character-329 coordinate-zero decomposition"
        ),
        "maximum_preferred_float_matrix_bytes": max(
            record["preferred"]["float_matrix_bytes"] for record in records
        ),
        "maximum_preferred_residual_dimension": max(
            record["preferred"]["residual_dimension_if_full_row_rank"] for record in records
        ),
        "elapsed_seconds": time.monotonic() - started,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "record": records,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "record"}, indent=2))
    print("| (full,partial,spectator) | Character | Incoming | Source | Coordinate | W | U | Residual | Float bytes | Excluded by incoming |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for record in records:
        selected = record["selected"]
        print(
            f"| ({record['nonzero_full_block_count']},{record['nonzero_partial_block_count']},"
            f"{record['spectator_character']}) | {record['canonical_character']} "
            f"| {record['incoming_degree_two_dimension']} | {record['source_dimension']} "
            f"| {selected['coordinate']} | {selected['row_count']} | {selected['column_count']} "
            f"| {selected['residual_dimension_if_full_row_rank']} | {selected['float_matrix_bytes']} "
            f"| {record['incoming_excluded_coordinate_count']} |"
        )


if __name__ == "__main__":
    main()
