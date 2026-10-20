"""Preserve one literal finite-character physical nine-form and its star bases.

This enumerates only the coefficient/source bases; the separate native
constructor builds the rectangular pairing matrix. No rank is computed here.
"""

import hashlib
import json
from pathlib import Path
import random
import struct
import time


DIRECTORY = Path(__file__).resolve().parent
PREFIX = DIRECTORY / "nonic-finite-star"
PRIME = 251
SEED = 202610213111485251
CHARACTER = 329
STAR_COORDINATE = 0
CHARGES = (
    [label << (3 * block) for block in range(2) for label in range(1, 8)]
    + [(label & 3) << (6 + 2 * block) for block in range(2) for label in range(1, 8)]
    + [1024, 1024, 0]
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def half_basis(charges, offset):
    buckets = {}
    degree = [0] * (1 << len(charges))
    character = [0] * (1 << len(charges))
    for mask in range(1 << len(charges)):
        if mask:
            bit = mask & -mask
            previous = mask ^ bit
            degree[mask] = degree[previous] + 1
            character[mask] = character[previous] ^ charges[bit.bit_length() - 1]
        buckets.setdefault((degree[mask], character[mask]), []).append(mask << offset)
    return buckets


def basis(left, right, degree, character):
    result = []
    for (left_degree, left_character), left_masks in left.items():
        right_masks = right.get((degree - left_degree, character ^ left_character), ())
        result.extend(a | b for a in left_masks for b in right_masks)
    return sorted(result)


def save_json(suffix, value):
    destination = PREFIX.with_name(PREFIX.name + suffix)
    destination.write_text(json.dumps(value, indent=2) + "\n")
    return destination


def save_mask(suffix, masks):
    destination = PREFIX.with_name(PREFIX.name + suffix)
    destination.write_bytes(b"".join(struct.pack("<I", mask) for mask in masks))
    return destination


def main():
    started = time.monotonic()
    assert len(CHARGES) == 31
    total_charge = 0
    for charge in CHARGES:
        total_charge ^= charge
    assert total_charge == 0
    left = half_basis(CHARGES[:15], 0)
    right = half_basis(CHARGES[15:], 15)
    source = basis(left, right, 11, CHARACTER)
    coefficient_support = basis(left, right, 9, 0)
    incoming = basis(left, right, 2, CHARACTER)
    star_bit = 1 << STAR_COORDINATE
    rows = [mask for mask in source if mask & star_bit]
    columns = [mask for mask in source if not mask & star_bit]
    assert (len(source), len(coefficient_support), len(incoming)) == (44564, 11485, 0)
    assert (len(rows), len(columns)) == (15808, 28756)
    rng = random.Random(SEED)
    coefficients = [rng.randrange(PRIME) for _ in coefficient_support]
    coefficient_json = save_json("-coefficient.json", {
        "status": "one fixed physical invariant nine-form over the finite field",
        "prime": PRIME,
        "seed": SEED,
        "sampling": "Python random.Random(seed).randrange(prime), in increasing support-mask order",
        "coordinate_count": len(CHARGES),
        "coordinate_charges": CHARGES,
        "degree": 9,
        "character": 0,
        "basis_order": "increasing unsigned 31-bit support mask",
        "term_count_including_zero": len(coefficients),
        "nonzero_term_count": sum(value != 0 for value in coefficients),
        "term": [
            {"mask": mask, "coefficient": value}
            for mask, value in zip(coefficient_support, coefficients)
        ],
    })
    coefficient_binary = PREFIX.with_name(PREFIX.name + "-coefficient.bin")
    coefficient_binary.write_bytes(b"".join(
        struct.pack("<IH", mask, value)
        for mask, value in zip(coefficient_support, coefficients)
    ))
    source_binary = save_mask("-source-mask.bin", source)
    row_binary = save_mask("-row-mask.bin", rows)
    column_binary = save_mask("-column-mask.bin", columns)
    manifest = {
        "status": "literal coefficient and source bases preserved; no rank computed",
        "prime": PRIME,
        "seed": SEED,
        "coordinate_charges": CHARGES,
        "source_degree": 11,
        "source_character": CHARACTER,
        "coefficient_degree": 9,
        "coefficient_character": 0,
        "source_dimension": len(source),
        "incoming_dimension": len(incoming),
        "coefficient_space_dimension": len(coefficient_support),
        "nonzero_coefficient_count": sum(value != 0 for value in coefficients),
        "star_coordinate": STAR_COORDINATE,
        "row_count": len(rows),
        "column_count": len(columns),
        "residual_dimension_if_full_row_rank": len(columns) - len(rows),
        "basis_order": "increasing unsigned 31-bit support mask within each piece",
        "mask_binary_format": "little-endian uint32, no header",
        "coefficient_binary_format": "packed little-endian uint32 mask then uint16 residue, no header",
        "matrix_pairing": "Q(row,column)=top(row wedge C wedge column)",
        "dense_float_bytes": 4 * len(rows) * len(columns),
        "preparation_script_sha256": digest(Path(__file__).resolve()),
        "elapsed_seconds": time.monotonic() - started,
        "file": {
            key: {"path": path.name, "sha256": digest(path), "bytes": path.stat().st_size}
            for key, path in (
                ("coefficient_json", coefficient_json),
                ("coefficient_binary", coefficient_binary),
                ("source_mask", source_binary),
                ("row_mask", row_binary),
                ("column_mask", column_binary),
            )
        },
    }
    save_json("-manifest.json", manifest)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
