"""Certify one actual incoming map C0 wedge Lambda^2 over F_251.

Run with uv run --no-project python <this.py> --character <chi>
    --basis <physical-W-then-U.u32> --coefficient <C0.bin>
    --charges-manifest <manifest.json> --output <certificate.json>
    --sparse-output <V.bin> [--expected-count <L>].

The basis order is preserved. Both outputs must be new paths. No native
backend, old wall, or previously computed kernel is loaded or executed.
"""

import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import struct
import time


PRIME = 251
COEFFICIENT_DEGREE = 9
INCOMING_DEGREE = 2
SOURCE_DEGREE = 11
MAXIMUM_WIDTH = 8


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def describe(path, data):
    return {"path": str(path), "sha256": digest(data), "bytes": len(data)}


def character(mask, charges):
    value = 0
    while mask:
        bit = mask & -mask
        value ^= charges[bit.bit_length() - 1]
        mask ^= bit
    return value


def exterior_sign(left, right):
    """Coefficient of e_(left union right) in e_left wedge e_right."""
    if left & right:
        return 0
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if parity else 1


def thin_rank(rows, width):
    """Eliminate sparse physical rows, retaining an ordered original minor."""
    echelon = []
    selected_rows, selected_columns, diagonal = [], [], []
    visited = 0
    for row_index in sorted(rows):
        visited += 1
        row = [rows[row_index].get(j, 0) for j in range(width)]
        # Every retained row has zeros at all previously selected columns.
        for pivot, previous in echelon:
            scale = row[pivot]
            if scale:
                row = [(x - scale * y) % PRIME for x, y in zip(row, previous)]
        pivot = next((j for j, value in enumerate(row) if value), None)
        if pivot is None:
            continue
        value = row[pivot]
        inverse = pow(value, -1, PRIME)
        echelon.append((pivot, [x * inverse % PRIME for x in row]))
        selected_rows.append(row_index)
        selected_columns.append(pivot)
        diagonal.append(value)
        if len(echelon) == width:
            break
    determinant = 1
    for value in diagonal:
        determinant = determinant * value % PRIME
    return {
        "rank": len(echelon),
        "nonzero_rows_eliminated": visited,
        "all_nonzero_rows_eliminated": visited == len(rows),
        "upper_bound_reason": (
            "full column rank equals the number of incoming columns"
            if len(echelon) == width
            else "every remaining physical row reduced to zero"
        ),
        "minor": {
            "size": len(echelon),
            "row_index": selected_rows,
            "column_index": selected_columns,
            "order": "row discovery order and corresponding pivot column order",
            "entry_mod_prime": [
                [rows[i].get(j, 0) for j in selected_columns] for i in selected_rows
            ],
            "upper_diagonal_mod_prime": diagonal,
            "determinant_mod_prime": determinant,
            "empty_minor_determinant_convention": 1,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--character", type=lambda value: int(value, 0), required=True)
    parser.add_argument("--basis", type=Path, required=True)
    parser.add_argument("--coefficient", type=Path, required=True)
    parser.add_argument("--charges-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sparse-output", type=Path, required=True)
    parser.add_argument("--expected-count", type=int)
    args = parser.parse_args()
    start = time.monotonic()
    for path in (args.output, args.sparse_output):
        require(not os.path.lexists(path), f"refusing to overwrite output: {path}")

    basis_path, coefficient_path, manifest_path, output_path, sparse_path = (
        path.resolve() for path in (
            args.basis, args.coefficient, args.charges_manifest, args.output, args.sparse_output
        )
    )
    require(output_path != sparse_path, "the two output paths must be distinct")
    for path in (output_path, sparse_path):
        require(not os.path.lexists(path), f"refusing to overwrite output: {path}")
        require(path.parent.is_dir(), f"output parent directory does not exist: {path.parent}")
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    charges = manifest["coordinate_charges"]
    require(len(charges) == 31, "this nonic helper requires 31 coordinate charges")
    require(all(type(value) is int and 0 <= value < 2048 for value in charges),
            "coordinate charges must be 11-bit nonnegative integers")
    require(manifest["prime"] == PRIME, "the charges manifest must use prime 251")
    require(manifest["coefficient_degree"] == COEFFICIENT_DEGREE
            and manifest["coefficient_character"] == 0, "expected a charge-zero nine-form")
    require(manifest["source_degree"] == SOURCE_DEGREE, "expected source degree eleven")
    require(0 <= args.character < 2048, "character must lie in the old 11-bit charge group")
    full_mask = (1 << len(charges)) - 1

    basis_bytes = basis_path.read_bytes()
    require(len(basis_bytes) % 4 == 0, "basis byte count must be divisible by four")
    basis = [item[0] for item in struct.iter_unpack("<I", basis_bytes)]
    require(len(set(basis)) == len(basis), "physical basis masks must be unique")
    require(all(mask & ~full_mask == 0 and mask.bit_count() == SOURCE_DEGREE
                and character(mask, charges) == args.character for mask in basis),
            "every physical basis mask must have degree eleven and the requested character")
    row_index = {mask: i for i, mask in enumerate(basis)}

    coefficient_bytes = coefficient_path.read_bytes()
    require(len(coefficient_bytes) % 6 == 0,
            "coefficient byte count must be divisible by six")
    expected_coefficient_hash = manifest.get("file", {}).get("coefficient_binary", {}).get("sha256")
    if expected_coefficient_hash is not None:
        require(digest(coefficient_bytes) == expected_coefficient_hash,
                "coefficient hash does not match the charges manifest's preserved C0")
    coefficient = list(struct.iter_unpack("<IH", coefficient_bytes))
    require(len({mask for mask, _ in coefficient}) == len(coefficient),
            "coefficient masks must be unique")
    require(all(mask & ~full_mask == 0 and mask.bit_count() == COEFFICIENT_DEGREE
                and character(mask, charges) == 0 and 0 <= value < PRIME
                for mask, value in coefficient),
            "coefficient records must be canonical residues on charge-zero degree-nine masks")
    support = [
        (1 << i) | (1 << j)
        for i, j in itertools.combinations(range(len(charges)), INCOMING_DEGREE)
        if charges[i] ^ charges[j] == args.character
    ]
    width = len(support)
    require(width <= MAXIMUM_WIDTH, f"incoming width exceeds this helper's limit {MAXIMUM_WIDTH}")
    if args.expected_count is not None:
        require(width == args.expected_count, "degree-two support count differs from --expected-count")

    # A fixed support and output mask determine a unique coefficient mask.
    rows = {}
    for column, incoming_mask in enumerate(support):
        for mask, value in coefficient:
            if not value or mask & incoming_mask:
                continue
            output_mask = mask | incoming_mask
            require(output_mask in row_index,
                    f"physical basis misses nonzero wedge output mask {output_mask}")
            row = row_index[output_mask]
            rows.setdefault(row, {})[column] = value * exterior_sign(mask, incoming_mask) % PRIME
    rank_result = thin_rank(rows, width)
    minor = rank_result["minor"]
    minor["row_support_mask"] = [basis[i] for i in minor["row_index"]]
    minor["column_support_mask"] = [support[j] for j in minor["column_index"]]
    sparse_bytes = b"".join(
        struct.pack("<IIH", row, column, value)
        for row in sorted(rows)
        for column, value in sorted(rows[row].items())
    )
    rank = rank_result["rank"]
    result = {
        "status": "exact_actual_incoming_rank_certified",
        "prime": PRIME,
        "ambient_dimension": len(charges),
        "coordinate_charges": charges,
        "character": args.character,
        "coefficient_degree": COEFFICIENT_DEGREE,
        "coefficient_character": 0,
        "incoming_degree": INCOMING_DEGREE,
        "source_degree": SOURCE_DEGREE,
        "source_dimension": len(basis),
        "incoming_dimension": width,
        "incoming_degree_two_dimension": width,
        "incoming_rank": rank,
        "incoming_nullity": width - rank,
        "rank": rank,
        "full_column_rank": rank == width,
        "incoming_support_mask": support,
        "incoming_support_coordinate": [
            [i for i in range(len(charges)) if mask >> i & 1] for mask in support
        ],
        "incoming_support_order": "lexicographic coordinate pairs (i,j), i<j",
        "physical_row_order": "exact order of supplied basis; no sorting or transport",
        "matrix_identity": "V[:,j] is C0 wedge e_incoming_support_mask[j] in the supplied basis",
        "basis_wedge_output_closure_verified": True,
        "coefficient_manifest_hash_verified": expected_coefficient_hash is not None,
        "coefficient_record_count": len(coefficient),
        "coefficient_nonzero_count": sum(value != 0 for _, value in coefficient),
        "nonzero_entry_count": len(sparse_bytes) // 10,
        "nonzero_row_count": len(rows),
        "kernel_identity": {
            "identity": "C0 wedge V = C0 wedge C0 wedge Lambda^2 = 0",
            "justification": "C0 has odd degree nine and 2 is invertible in F_251",
            "verification": "structural exterior-algebra identity; no wall or kernel product executed",
        },
        "rank_method": "exact incremental row elimination over F_251 on the thin sparse matrix",
        "rank_certificate": rank_result,
        "minor": minor,
        "basis": describe(basis_path, basis_bytes),
        "coefficient": describe(coefficient_path, coefficient_bytes),
        "charges_manifest": describe(manifest_path, manifest_bytes),
        "matrix": describe(sparse_path, sparse_bytes) | {
            "rows": len(basis), "cols": width,
            "format": "packed little-endian uint32 row, uint32 column, uint16 residue; no header",
            "entry_order": "increasing physical row index then incoming column index",
            "indices": "zero-based",
        },
        "source": describe(Path(__file__).resolve(), Path(__file__).read_bytes()),
        "native_invocation_count": 0,
        "expected_count": args.expected_count,
        "elapsed_seconds": time.monotonic() - start,
    }
    certificate_text = json.dumps(result, indent=2) + "\n"
    with sparse_path.open("xb") as stream:
        stream.write(sparse_bytes)
    with output_path.open("x") as stream:
        stream.write(certificate_text)
    print(json.dumps({
        key: result[key] for key in (
            "status", "character", "source_dimension", "incoming_dimension",
            "incoming_rank", "incoming_nullity", "nonzero_entry_count", "elapsed_seconds"
        )
    }, indent=2))


if __name__ == "__main__":
    main()
