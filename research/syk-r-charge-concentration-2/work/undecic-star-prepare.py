"""Preserve one literal undecic form and one safe coordinate-star basis.

Production parameters are fixed at (n, p, q, prime) = (35, 12, 11, 251).
Only the selected pair of old source characters and coefficient characters
0 and v are joined from 17/18-coordinate meet-in-the-middle buckets. This
script constructs no physical matrix and computes no rank.
"""

from __future__ import annotations

import argparse
from array import array
from collections import Counter
import hashlib
import json
from pathlib import Path
import platform
import random
import struct
import sys
import time


DIRECTORY = Path(__file__).resolve().parent
UNIT_DIRECTORY = DIRECTORY.parent
AMBIENT_DIMENSION = 35
SOURCE_DEGREE = 12
COEFFICIENT_DEGREE = 11
PRIME = 251
DEFAULT_SEED = 202610200351211251
HALF_SPLIT = 17
CHARGES = tuple(
    label << (3 * block) for block in range(5) for label in range(1, 8)
)
QUOTIENT_VECTOR = sum(1 << (3 * block) for block in range(5))
SAFE_COORDINATE = {
    "050": 1, "140": 1, "230": 15, "041": 1,
    "131": 8, "221": 1, "032": 1, "122": 8,
    "023": 1, "113": 1, "014": 1, "005": 0,
}
MASK_RECORD = struct.Struct("<Q")
COEFFICIENT_RECORD = struct.Struct("<QH")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            hasher.update(block)
    return hasher.hexdigest()


def file_record(path: Path, **extra: object) -> dict:
    return {
        "path": str(path.resolve()),
        "sha256": digest(path),
        "bytes": path.stat().st_size,
        **extra,
    }


def old_character(mask: int) -> int:
    result = 0
    while mask:
        bit = mask & -mask
        result ^= CHARGES[bit.bit_length() - 1]
        mask ^= bit
    return result


def dimension(character: int, degree: int, coordinate: int | None = None) -> int:
    """Small local Hilbert convolution, independent of the mask join."""
    polynomial = [1]
    for block in range(5):
        local = [0] * 8
        charge = (character >> (3 * block)) & 7
        for mask in range(128):
            if coordinate is not None and coordinate // 7 == block:
                if not mask & (1 << (coordinate % 7)):
                    continue
            local_charge = 0
            for index in range(7):
                if mask & (1 << index):
                    local_charge ^= index + 1
            if local_charge == charge:
                local[mask.bit_count()] += 1
        product = [0] * min(degree + 1, len(polynomial) + 7)
        for first_degree, first_count in enumerate(polynomial):
            for second_degree, second_count in enumerate(local):
                if first_degree + second_degree < len(product):
                    product[first_degree + second_degree] += first_count * second_count
        polynomial = product
    return polynomial[degree] if degree < len(polynomial) else 0


def selected_entry(document: dict, orbit_type: list[int], label: str) -> dict:
    entries = [
        entry for entry in document["orbit"] if entry["type"] == orbit_type
    ]
    require(len(entries) == 1, f"{label} must contain exactly one selected orbit")
    return entries[0]


def load_plan(kind: str, requested_coordinate: int | None) -> tuple:
    census_path = DIRECTORY / "undecic-five-fano-census.json"
    resource_path = DIRECTORY / "undecic-star-resource-plan.json"
    census_script = DIRECTORY / "undecic-five-fano-census.py"
    resource_script = DIRECTORY / "undecic-star-resource-plan.py"
    reference_script = DIRECTORY / "nonic-finite-star-prepare.py"
    census = json.loads(census_path.read_text())
    resource = json.loads(resource_path.read_text())
    require(resource["prime"] == PRIME, "resource plan prime differs from 251")
    require(resource["census_sha256"] == digest(census_path),
            "resource plan census hash is stale")
    require(resource["script_sha256"] == digest(resource_script),
            "resource plan script hash is stale")
    reference_hash = resource["closed_q9_source_sha256"][reference_script.name]
    require(reference_hash == digest(reference_script),
            "reference preparation source differs from the resource-plan snapshot")
    require(
        (
            census["dimension"], census["source_degree"],
            census["coefficient_degree"], census["target_degree"],
            census["quotient_vector_encoded"],
        ) == (35, 12, 11, 23, QUOTIENT_VECTOR),
        "census ambient dimension, degree, or quotient vector is incompatible",
    )
    orbit_type = [int(value) for value in kind]
    census_entry = selected_entry(census, orbit_type, "census")
    plan = selected_entry(resource, orbit_type, "resource plan")
    coordinate = plan["coordinate_zero_based"]
    require(coordinate == SAFE_COORDINATE[kind],
            "resource-plan coordinate differs from the accepted safe table")
    if requested_coordinate is not None:
        require(requested_coordinate == coordinate,
                f"type {kind} requires resource-plan coordinate {coordinate}")
    pair = (plan["representative_encoded"], plan["partner_encoded"])
    require(
        pair == (
            census_entry["representative_encoded"],
            census_entry["partner_encoded"],
        ) and pair[0] ^ pair[1] == QUOTIENT_VECTOR,
        "resource plan and census disagree on the old-character pair",
    )
    character_blocks = [(pair[0] >> (3 * block)) & 7 for block in range(5)]
    require(character_blocks == plan["old_character"]
            == census_entry["representative_old_character"],
            "literal representative character does not match its encoding")
    partner_blocks = [(pair[1] >> (3 * block)) & 7 for block in range(5)]
    require(partner_blocks == census_entry["partner_old_character"],
            "literal partner character does not match its encoding")
    counts = [
        character_blocks.count(0), character_blocks.count(1),
        sum(value not in (0, 1) for value in character_blocks),
    ]
    require(counts == orbit_type, "literal representative does not have the selected type")
    incoming_coordinates = [i for i, charge in enumerate(CHARGES) if charge in pair]
    require(len(incoming_coordinates) == plan["incoming_dimension"]
            == int(kind in ("140", "041")),
            "incoming dimension differs from the selected resource plan")
    require(coordinate not in incoming_coordinates,
            "selected coordinate is the incoming unit radical character")
    old_dimensions = [dimension(character, SOURCE_DEGREE) for character in pair]
    require(old_dimensions == census_entry["old_source_dimensions"],
            "local source dimensions disagree with the census")
    source_dimension = sum(old_dimensions)
    row_count = sum(dimension(character, SOURCE_DEGREE, coordinate) for character in pair)
    column_count = source_dimension - row_count
    require(
        source_dimension == census_entry["merged_source_dimension"]
        == census_entry["target_dimension"] == plan["wall_dimension"],
        "wall dimensions disagree between local counts, census, and resource plan",
    )
    require((row_count, column_count) == (plan["row_dimension"], plan["column_dimension"]),
            "safe coordinate-star dimensions disagree with the resource plan")
    require(0 < row_count <= column_count,
            "safe coordinate-star dimensions are inadmissible")
    residual_count = column_count - row_count
    require(residual_count == plan["residual_dimension_if_B_full_row_rank"],
            "residual dimension disagrees with the resource plan")
    require(4 * row_count * column_count == plan["B_float32_bytes"],
            "cross-array storage disagrees with the resource plan")
    coefficient_dimensions = [
        dimension(character, COEFFICIENT_DEGREE)
        for character in (0, QUOTIENT_VECTOR)
    ]
    require(
        coefficient_dimensions == [
            census["coefficient_dimension_old_zero"],
            census["coefficient_dimension_old_v"],
        ] and sum(coefficient_dimensions) == census["coefficient_dimension_total"] == 23320,
        "coefficient dimensions disagree with the census",
    )
    input_file = {
        "resource_plan": file_record(resource_path),
        "census": file_record(census_path),
    }
    source_file = {
        "preparation_script": file_record(Path(__file__).resolve()),
        "resource_plan_script": file_record(resource_script),
        "census_script": file_record(census_script),
        "reference_preparation_script": file_record(
            reference_script, resource_plan_snapshot_sha256=reference_hash,
        ),
    }
    missing_source = []
    for key, name in (
        ("constructor_source", "undecic-wall-stream.cpp"),
        ("constructor_wrapper", "undecic-wall-stream.py"),
    ):
        path = DIRECTORY / name
        if path.exists():
            source_file[key] = file_record(path)
        else:
            missing_source.append(str(path))
    return (
        census, census_entry, plan, pair, coordinate,
        incoming_coordinates, input_file, source_file, missing_source,
    )


def half_basis(charges: tuple[int, ...], offset: int) -> dict:
    """Bucket all half masks once; never enumerate the ambient degree-12 basis."""
    buckets = {}
    size = 1 << len(charges)
    degrees = bytearray(size)
    characters = array("H", [0]) * size
    for mask in range(size):
        if mask:
            bit = mask & -mask
            previous = mask ^ bit
            degrees[mask] = degrees[previous] + 1
            characters[mask] = characters[previous] ^ charges[bit.bit_length() - 1]
        buckets.setdefault((degrees[mask], characters[mask]), []).append(mask << offset)
    return buckets


def selected_basis(left: dict, right: dict, degree: int, character: int) -> list[int]:
    result = []
    for (left_degree, left_character), left_masks in left.items():
        right_masks = right.get((degree - left_degree, character ^ left_character), ())
        result.extend(first | second for first in left_masks for second in right_masks)
    result.sort()
    return result


def validate_basis(masks: list[int], degree: int, characters: tuple[int, ...],
                   expected_count: int, label: str) -> None:
    require(len(masks) == expected_count, f"{label} count disagrees with the census")
    require(all(first < second for first, second in zip(masks, masks[1:])),
            f"{label} masks must be unique and strictly increasing")
    require(all(
        0 <= mask < 1 << AMBIENT_DIMENSION
        and mask.bit_count() == degree and old_character(mask) in characters
        for mask in masks
    ), f"{label} contains an invalid mask, degree, or old character")


def artifact_path(prefix: Path, suffix: str) -> Path:
    return prefix.with_name(prefix.name + suffix)


def output_path(value: str) -> Path:
    path = Path(value).expanduser().absolute()
    require(path.name not in ("", ".", ".."), "output prefix must have a file-name component")
    resolved = path.resolve()
    allowed_roots = (UNIT_DIRECTORY.resolve(), Path("/tmp").resolve())
    require(any(resolved.is_relative_to(root) for root in allowed_roots),
            "output prefix must be inside this research unit or /tmp")
    require(not resolved.is_dir(), "output prefix must not be an existing directory")
    return resolved


def write_json(path: Path, value: dict) -> None:
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def verify_provenance(input_file: dict, source_file: dict) -> None:
    for group in (input_file, source_file):
        for record in group.values():
            path = Path(record["path"])
            require(path.stat().st_size == record["bytes"]
                    and digest(path) == record["sha256"],
                    f"provenance source changed during preparation: {path}")


def prepare(args: argparse.Namespace) -> dict:
    started = time.monotonic()
    prefix = output_path(args.output_prefix)
    artifact = {
        "coefficient_json": artifact_path(prefix, "-coefficient.json"),
        "coefficient_binary": artifact_path(prefix, "-coefficient.bin"),
        "source_mask": artifact_path(prefix, "-source-mask.bin"),
        "row_mask": artifact_path(prefix, "-row-mask.bin"),
        "column_mask": artifact_path(prefix, "-column-mask.bin"),
    }
    manifest_path = artifact_path(prefix, "-manifest.json")
    for path in (*artifact.values(), manifest_path):
        require(not path.exists() and not path.is_symlink(),
                f"refusing to overwrite existing output: {path}")
    (
        census, census_entry, plan, pair, coordinate, incoming_coordinates,
        input_file, source_file, missing_source,
    ) = load_plan(args.type, args.coordinate)
    left = half_basis(CHARGES[:HALF_SPLIT], 0)
    right = half_basis(CHARGES[HALF_SPLIT:], HALF_SPLIT)
    old_source = [
        selected_basis(left, right, SOURCE_DEGREE, character) for character in pair
    ]
    for index, masks in enumerate(old_source):
        validate_basis(masks, SOURCE_DEGREE, (pair[index],),
                       census_entry["old_source_dimensions"][index], "old source")
    source = sorted(old_source[0] + old_source[1])
    coefficient_by_character = [
        selected_basis(left, right, COEFFICIENT_DEGREE, character)
        for character in (0, QUOTIENT_VECTOR)
    ]
    del left, right, old_source
    for character, masks, expected in zip(
        (0, QUOTIENT_VECTOR), coefficient_by_character,
        (census["coefficient_dimension_old_zero"], census["coefficient_dimension_old_v"]),
    ):
        validate_basis(masks, COEFFICIENT_DEGREE, (character,), expected, "coefficient")
    coefficient_support = sorted(
        coefficient_by_character[0] + coefficient_by_character[1]
    )
    del coefficient_by_character
    validate_basis(source, SOURCE_DEGREE, pair, plan["wall_dimension"], "merged source")
    validate_basis(coefficient_support, COEFFICIENT_DEGREE, (0, QUOTIENT_VECTOR),
                   census["coefficient_dimension_total"], "merged coefficient")
    star_bit = 1 << coordinate
    rows = [mask for mask in source if mask & star_bit]
    columns = [mask for mask in source if not mask & star_bit]
    require((len(rows), len(columns)) == (plan["row_dimension"], plan["column_dimension"]),
            "enumerated stable coordinate partition disagrees with the resource plan")
    rng = random.Random(args.seed)
    coefficients = [rng.randrange(PRIME) for _ in coefficient_support]
    nonzero_count = sum(value != 0 for value in coefficients)
    nonzero_by_character = Counter(
        old_character(mask) for mask, value in zip(coefficient_support, coefficients) if value
    )
    sampling = "Python random.Random(seed).randrange(251), in increasing unsigned support-mask order"
    coefficient_json = {
        "status": "one literal physical eleven-form over F_251; no matrix or rank computed",
        "prime": PRIME,
        "seed": args.seed,
        "sampling": sampling,
        "python_version": platform.python_version(),
        "coordinate_count": AMBIENT_DIMENSION,
        "coordinate_charges": CHARGES,
        "degree": COEFFICIENT_DEGREE,
        "allowed_old_character": [0, QUOTIENT_VECTOR],
        "basis_order": "increasing unsigned 35-bit support mask",
        "term_count_including_zero": len(coefficients),
        "nonzero_term_count": nonzero_count,
        "term": [
            {"mask": mask, "coefficient": value}
            for mask, value in zip(coefficient_support, coefficients)
        ],
    }
    # Complete all dimension checks before the first output. Exclusive creation
    # prevents overwrites; an interrupted run keeps its partial files for inspection.
    verify_provenance(input_file, source_file)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    with artifact["coefficient_binary"].open("xb") as stream:
        for mask, value in zip(coefficient_support, coefficients):
            stream.write(COEFFICIENT_RECORD.pack(mask, value))
    write_json(artifact["coefficient_json"], coefficient_json)
    for key, masks in (("source_mask", source), ("row_mask", rows), ("column_mask", columns)):
        with artifact[key].open("xb") as stream:
            for mask in masks:
                stream.write(MASK_RECORD.pack(mask))
    files = {
        "coefficient_json": file_record(
            artifact["coefficient_json"], record_count=len(coefficients),
            record_format="JSON literal mask/coefficient term, including zero",
        ),
        "coefficient_binary": file_record(
            artifact["coefficient_binary"], record_count=len(coefficients),
            record_format="<QH", record_bytes=COEFFICIENT_RECORD.size,
        ),
    }
    for key, masks in (("source_mask", source), ("row_mask", rows), ("column_mask", columns)):
        files[key] = file_record(
            artifact[key], record_count=len(masks),
            record_format="<Q", record_bytes=MASK_RECORD.size,
        )
    for key in ("coefficient_binary", "source_mask", "row_mask", "column_mask"):
        record = files[key]
        require(record["bytes"] == record["record_count"] * record["record_bytes"],
                f"written artifact has an incorrect byte length: {key}")
    verify_provenance(input_file, source_file)
    manifest = {
        "schema": "undecic-star-preparation-v1",
        "status": "literal coefficient and selected source bases preserved; no matrix or rank computed",
        "prime": PRIME,
        "seed": args.seed,
        "sampling": sampling,
        "python_version": platform.python_version(),
        "type": [int(value) for value in args.type],
        "type_label": args.type,
        "coordinate_count": AMBIENT_DIMENSION,
        "ambient_dimension": AMBIENT_DIMENSION,
        "coordinate_charges": CHARGES,
        "source_degree": SOURCE_DEGREE,
        "coefficient_degree": COEFFICIENT_DEGREE,
        "target_degree": SOURCE_DEGREE + COEFFICIENT_DEGREE,
        "source_old_character": list(pair),
        "source_old_character_blocks": [
            census_entry["representative_old_character"],
            census_entry["partner_old_character"],
        ],
        "coefficient_old_character": [0, QUOTIENT_VECTOR],
        "quotient_vector_encoded": QUOTIENT_VECTOR,
        "source_dimension": len(source),
        "source_old_dimension": census_entry["old_source_dimensions"],
        "incoming_dimension": len(incoming_coordinates),
        "incoming_coordinate": incoming_coordinates,
        "coefficient_space_dimension": len(coefficients),
        "coefficient_old_dimension": [
            census["coefficient_dimension_old_zero"], census["coefficient_dimension_old_v"],
        ],
        "nonzero_coefficient_count": nonzero_count,
        "nonzero_coefficient_count_by_old_character": {
            str(character): nonzero_by_character[character]
            for character in (0, QUOTIENT_VECTOR)
        },
        "star_coordinate": coordinate,
        "row_count": len(rows),
        "column_count": len(columns),
        "residual_dimension_if_full_row_rank": len(columns) - len(rows),
        "basis_order": "increasing unsigned 35-bit support mask within source, row, and column",
        "coordinate_partition": "stable source partition: row contains star coordinate; column avoids it",
        "wall_basis_order": "row basis followed by column basis",
        "mask_binary_format": "packed little-endian <Q>, no header",
        "coefficient_binary_format": "packed little-endian <QH>, including zero residues, no header",
        "matrix_pairing": "Q(row,column)=top(row wedge C wedge column)",
        "wall_symmetry": "symmetric",
        "meet_in_the_middle_split": [HALF_SPLIT, AMBIENT_DIMENSION - HALF_SPLIT],
        "half_mask_count": (1 << HALF_SPLIT) + (1 << (AMBIENT_DIMENSION - HALF_SPLIT)),
        "enumerated_full_basis": "only selected degree-12 old-character pair and degree-11 old characters 0,v",
        "resource_plan_orbit": plan,
        "preparation_script_sha256": source_file["preparation_script"]["sha256"],
        "implementation_reference": "nonic-finite-star-prepare.py; separately implemented 64-bit undecic preparation",
        "input_file": input_file,
        "source_file": source_file,
        "optional_source_missing": missing_source,
        "file": files,
        "elapsed_seconds": time.monotonic() - started,
    }
    # The manifest is the completion marker and is always written last.
    write_json(manifest_path, manifest)
    return {
        "status": manifest["status"],
        "manifest": file_record(manifest_path),
        "type": args.type,
        "star_coordinate": coordinate,
        "row_count": len(rows),
        "column_count": len(columns),
        "coefficient_space_dimension": len(coefficients),
        "nonzero_coefficient_count": nonzero_count,
        "elapsed_seconds": manifest["elapsed_seconds"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", required=True, choices=tuple(SAFE_COORDINATE),
                        help="merged five-Fano orbit type; leading zeros are required")
    parser.add_argument("--coordinate", type=int,
                        help="zero-based star coordinate; must equal the selected safe resource-plan coordinate")
    parser.add_argument("--prime", type=int, choices=(PRIME,), default=PRIME,
                        help="fixed finite-field prime (default: 251)")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED,
                        help=f"reproducible coefficient seed (default: {DEFAULT_SEED})")
    parser.add_argument("--output-prefix", required=True,
                        help="new artifact prefix inside this research unit or /tmp; existing outputs are rejected")
    args = parser.parse_args()
    try:
        result = prepare(args)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"undecic preparation failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
