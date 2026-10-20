"""Prepare one frozen old-H2 coefficient and the reduced 9365-square source.

This source stage builds no physical matrix and computes no rank.

    uv run --no-project --no-config --offline python <this.py>

The default output prefix is inside this unit's tmp directory. Existing output
files are never overwritten. The manifest is written last as the completion
marker. The generic physical wrapper's pair mode does not accept a preparation
manifest; the dedicated old-wall runner must validate this manifest itself.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import resource
import struct
import sys
import time


DIRECTORY = Path(__file__).resolve().parent
UNIT_DIRECTORY = DIRECTORY.parent
DEFAULT_PREFIX = UNIT_DIRECTORY / "tmp" / "nonic-five-fano-33-old-wall-pilot"
SEED = 202610200332912251
PRIME = 251
ORIGINAL_AMBIENT = 33
AMBIENT = 29
SOURCE_DEGREE = 10
COEFFICIENT_DEGREE = 9
STAR_COORDINATE = 28
STAR_BIT = 1 << STAR_COORDINATE
FULL_LABEL = tuple(range(1, 8))
PARTIAL_LABEL = (3, 4, 5, 6, 7)
C0 = (1, 1, 2, 2)
C1 = (0, 0, 3, 3)
H2 = (
    (0, 0, 0, 0, 0),
    (1, 1, 1, 1, 0),
    (0, 0, 0, 0, 3),
    (1, 1, 1, 1, 3),
)
MASK_RECORD = struct.Struct("<Q")
COEFFICIENT_RECORD = struct.Struct("<QH")
UNSIGNED_INDEX_RECORD = struct.Struct("<I")
SIGNED_INDEX_RECORD = struct.Struct("<i")
SAMPLING = (
    "Python random.Random(202610200332912251).randrange(251), exactly once "
    "per full degree-nine support in increasing unsigned 33-bit mask order"
)
FROZEN_SHA256 = {
    "nonic-five-fano-33-h2-kernel-census.py":
        "2762cd4ffacf47743b48ca93087b697aa29a474523b6bfb45b8b5ae0c1f9c2df",
    "nonic-five-fano-33-h2-kernel-census.json":
        "50fee4de221fd29d50e24087d5c943488eeaa1bf0893ed20a42388ac411e5283",
    "nonic-five-fano-33-old-wall-plan.md":
        "b8be3e85b2a6e71dec2012477fc3a19dd118cfd3004b420e6cd52514f0885e8e",
    "nonic-five-fano-33-old-wall-source-note.md":
        "3ab3e64be091d0a0158f490e7d6212b75adb09c93f30e3313753e76f08aa9a23",
    "undecic-wall-stream.cpp":
        "9cce88f493547af162e02633c8899bb21cc6bed5073b58a5047f8565652ce76f",
    "undecic-wall-stream.py":
        "23d25b36994aa491286489ef4816e36b5969127443e2437d2f861217147d09a9",
    "undecic-star-prepare.py":
        "2519cad7ad4fb82ab46abe8dd525ae0de65a4fb74631eece8fd3087fc589ca07",
    "undecic-wall-safe-rank-engine.cpp":
        "cf2e6bc64f2d9e558f5803a92867257c3a682835a33f4367c64179f05ce03bbe",
    "undecic-wall-safe-rank-engine.py":
        "6acf850a6c95fe477a3703702f41d8a380cbe84317355c46a4fb5239fa3bd564",
    "undecic-safe-backend.py":
        "b512adfacac5dcf7634a460c52bcf5ad5fc51e3dfec32810a83d65045accb1e2",
    "undecic-pluq-safe-adapter.h":
        "b29bfe5d0261113433a92330e953b72b82e3f9c02a4d05e6e5df6b7a0789a565",
}
CURRENT_SOURCE_NAME = (
    "nonic-five-fano-33-old-wall-prepare.py",
    "nonic-five-fano-33-old-wall-run.py",
    "nonic-five-fano-33-old-wall-factor-check.py",
)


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


def peak_resident_bytes() -> int:
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == "darwin" else value * 1024


def guard(started: float) -> None:
    require(time.monotonic() - started < 58, "source-stage elapsed gate reached")
    require(peak_resident_bytes() < 480 << 20, "source-stage resident-memory gate reached")


def encoded(character: tuple[int, ...]) -> int:
    return sum(value << (3 * index) for index, value in enumerate(character))


def local_charge(mask: int, labels: tuple[int, ...]) -> int:
    value = 0
    for index, label in enumerate(labels):
        if mask >> index & 1:
            value ^= label
    return value


@lru_cache(None)
def local_catalog(labels: tuple[int, ...]) -> dict[tuple[int, int], tuple[int, ...]]:
    grouped = defaultdict(list)
    for mask in range(1 << len(labels)):
        grouped[mask.bit_count(), local_charge(mask, labels)].append(mask)
    return {key: tuple(value) for key, value in grouped.items()}


def old_character(mask: int, ambient: int = ORIGINAL_AMBIENT) -> tuple[int, ...]:
    require(0 <= mask < 1 << ambient, "support outside the stated ambient dimension")
    result = []
    for block in range(4):
        result.append(local_charge((mask >> (7 * block)) & 127, FULL_LABEL))
    if ambient == 28:
        return tuple(result)
    partial_mask = mask >> 28
    result.append(local_charge(partial_mask, PARTIAL_LABEL[:ambient - 28]))
    return tuple(result)


def selected_basis(
    labels_by_block: tuple[tuple[int, ...], ...],
    character: tuple[int, ...],
    degree: int,
    started: float,
) -> list[int]:
    """Emit only products admitted by exact suffix degree counts."""
    require(len(labels_by_block) == len(character), "block/character length mismatch")
    choices = []
    offset = []
    position = 0
    for labels, wanted in zip(labels_by_block, character):
        local = local_catalog(labels)
        choices.append(tuple(
            (local_degree, local[local_degree, wanted])
            for local_degree in range(len(labels) + 1)
            if (local_degree, wanted) in local
        ))
        offset.append(position)
        position += len(labels)
    block_count = len(choices)
    suffix = [[0] * (degree + 1) for _ in range(block_count + 1)]
    suffix[block_count][0] = 1
    for block in range(block_count - 1, -1, -1):
        for total in range(degree + 1):
            suffix[block][total] = sum(
                len(masks) * suffix[block + 1][total - local_degree]
                for local_degree, masks in choices[block]
                if local_degree <= total
            )
    result = []

    def visit(block: int, remaining: int, mask: int) -> None:
        if block == block_count:
            require(remaining == 0, "suffix enumeration emitted an invalid degree")
            result.append(mask)
            return
        for local_degree, masks in choices[block]:
            if local_degree > remaining or not suffix[block + 1][remaining - local_degree]:
                continue
            for local_mask in masks:
                visit(block + 1, remaining - local_degree,
                      mask | (local_mask << offset[block]))

    visit(0, degree, 0)
    result.sort()
    require(len(result) == suffix[0][degree], "suffix count and emitted count disagree")
    require(len(result) == len(set(result)), "duplicate mask in selected basis")
    guard(started)
    return result


def validate_basis(
    masks: list[int], degree: int, ambient: int,
    characters: tuple[tuple[int, ...], ...], expected: int, label: str,
) -> None:
    require(len(masks) == expected, f"{label}: wrong dimension")
    require(masks == sorted(set(masks)), f"{label}: basis is not sorted and unique")
    require(all(
        mask.bit_count() == degree and old_character(mask, ambient) in characters
        for mask in masks
    ), f"{label}: wrong support degree or old character")


def explicit_common_full_masks() -> list[int]:
    """The 72 literal degree-nine common masks on the first four Fano blocks."""
    local = local_catalog(FULL_LABEL)
    line = local[3, 0]
    four = local[4, 3]
    pair = (
        (1 << (4 - 1)) | (1 << (7 - 1)),
        (1 << (5 - 1)) | (1 << (6 - 1)),
    )
    result = set()
    for five_block in (2, 3):
        other_block = 3 if five_block == 2 else 2
        for complement in pair:
            five = (127 ^ complement) << (7 * five_block)
            singleton = (1 << (3 - 1)) << (7 * other_block)
            for line_block in (0, 1):
                for local_line in line:
                    result.add(five | singleton | (local_line << (7 * line_block)))
            for local_four in four:
                result.add(five | (local_four << (7 * other_block)))
    return sorted(result)


def load_provenance() -> tuple[dict, dict]:
    input_file = {}
    source_file = {}
    for name, expected in FROZEN_SHA256.items():
        path = DIRECTORY / name
        require(path.is_file(), f"missing frozen source: {name}")
        entry = file_record(path, frozen_sha256=expected)
        require(entry["sha256"] == expected, f"frozen source hash changed: {name}")
        if name.endswith("-census.json"):
            input_file[name] = entry
        else:
            source_file[name] = entry
    for name in CURRENT_SOURCE_NAME:
        path = DIRECTORY / name
        require(path.is_file(), f"current pilot source is not ready: {name}")
        source_file[name] = file_record(path, current_pilot_source=True)
    return input_file, source_file


def verify_provenance(input_file: dict, source_file: dict) -> None:
    for group in (input_file, source_file):
        for entry in group.values():
            path = Path(entry["path"])
            require(path.is_file() and path.stat().st_size == entry["bytes"]
                    and digest(path) == entry["sha256"],
                    f"source changed during preparation: {path}")


def output_prefix(value: Path) -> Path:
    prefix = value.expanduser().absolute().resolve()
    require(prefix.name not in ("", ".", ".."), "invalid output prefix")
    require(any(prefix.is_relative_to(root.resolve()) for root in (UNIT_DIRECTORY, Path("/tmp"))),
            "output prefix must be inside this unit or /tmp")
    require(not prefix.is_dir(), "output prefix is an existing directory")
    return prefix


def appended(prefix: Path, suffix: str) -> Path:
    return prefix.with_name(prefix.name + suffix)


def write_records(path: Path, record: struct.Struct, values) -> None:
    with path.open("xb") as stream:
        for value in values:
            stream.write(record.pack(*value) if isinstance(value, tuple) else record.pack(value))
        stream.flush()
        os.fsync(stream.fileno())


def prepare(args: argparse.Namespace) -> dict:
    started = time.monotonic()
    resource.setrlimit(resource.RLIMIT_CPU, (55, 55))
    prefix = output_prefix(args.output_prefix)
    paths = {
        "full_coefficient_binary": appended(prefix, "-full-coefficient.bin"),
        "coefficient_binary": appended(prefix, "-coefficient.bin"),
        "projected_to_full_coefficient_index": appended(prefix, "-projected-to-full-coefficient.u32"),
        "complete_source_mask": appended(prefix, "-source-mask.bin"),
        "source_mask": appended(prefix, "-reduced-mask.bin"),
        "common_source_mask": appended(prefix, "-common-mask.bin"),
        "complete_to_reduced_index": appended(prefix, "-complete-to-reduced.i32"),
        "reduced_to_complete_index": appended(prefix, "-reduced-to-complete.u32"),
        "complete_to_common_index": appended(prefix, "-complete-to-common.i32"),
        "common_to_complete_index": appended(prefix, "-common-to-complete.u32"),
    }
    manifest_path = appended(prefix, "-manifest.json")
    for path in (*paths.values(), manifest_path):
        require(not os.path.lexists(path), f"refusing to overwrite existing output: {path}")
    input_file, source_file = load_provenance()
    census_path = DIRECTORY / "nonic-five-fano-33-h2-kernel-census.json"
    census = json.loads(census_path.read_text())
    selected = [entry for entry in census["old_character_orbit"]
                if entry["key"] == [0, 2, 2, 1]]
    require(len(selected) == 1, "selected old character must occur once in the census")
    selected = selected[0]
    require(
        selected["wall_dimension"] == 37748
        and selected["incoming_dimension"] == 0
        and selected["common_kernel_dimension"] == 288
        and selected["old_common_kernel_dimension"] == [0, 144, 0, 144],
        "selected census dimensions disagree with the frozen source",
    )

    full_blocks = (FULL_LABEL,) * 4
    e9 = [selected_basis(full_blocks, character, 9, started) for character in (C0, C1)]
    e10 = [selected_basis(full_blocks, character, 10, started) for character in (C0, C1)]
    for masks, character, expected in zip(e9, (C0, C1), (1744, 1518)):
        validate_basis(masks, 9, 28, (character,), expected, "degree-nine full source")
    for masks, character, expected in zip(e10, (C0, C1), (3304, 2871)):
        validate_basis(masks, 10, 28, (character,), expected, "degree-ten full source")
    complete_star = sorted(mask | STAR_BIT for masks in e9 for mask in masks)
    nonstar = sorted(mask for masks in e10 for mask in masks)
    complete = sorted(complete_star + nonstar)
    common_full = explicit_common_full_masks()
    validate_basis(common_full, 9, 28, (C1,), 72, "explicit common full source")
    require(set(common_full).issubset(e9[1]), "common rows are not in the selected source")
    common = [mask | STAR_BIT for mask in common_full]
    common_set = set(common)
    reduced = [mask for mask in complete if mask not in common_set]
    require((len(complete), len(reduced), len(common)) == (9437, 9365, 72),
            "complete/reduced/common source dimensions disagree")
    require(sum(bool(mask & STAR_BIT) for mask in reduced) == 3190,
            "reduced coordinate star dimension disagrees")
    require(len(nonstar) == 6175, "nonstar dimension disagrees")
    source_characters = tuple(
        character + (last,) for last in (0, 3) for character in (C0, C1)
    )
    validate_basis(complete, 10, 29, source_characters, 9437, "complete source")
    validate_basis(reduced, 10, 29, source_characters, 9365, "reduced source")
    validate_basis(common, 10, 29, (C1 + (3,),), 72, "common source")

    full_coefficient_by_character = [
        selected_basis(full_blocks + (PARTIAL_LABEL,), character, 9, started)
        for character in H2
    ]
    expected_old_dimensions = (1960, 1896, 1506, 1302)
    for masks, character, expected in zip(full_coefficient_by_character, H2, expected_old_dimensions):
        validate_basis(masks, 9, 33, (character,), expected, "full coefficient character")
    full_support = sorted(mask for masks in full_coefficient_by_character for mask in masks)
    validate_basis(full_support, 9, 33, H2, 6664, "full coefficient support")
    projected_to_full = [index for index, mask in enumerate(full_support) if mask < 1 << AMBIENT]
    projected_support = [full_support[index] for index in projected_to_full]
    validate_basis(projected_support, 9, 29, H2, 4175, "projected coefficient support")
    no_z = [mask for mask in projected_support if not mask & STAR_BIT]
    with_z = [mask for mask in projected_support if mask & STAR_BIT]
    require((len(no_z), len(with_z)) == (3116, 1059), "projected coefficient split disagrees")
    projection_counts = Counter(old_character(mask, 29) for mask in projected_support)
    require(
        [projection_counts[character] for character in H2] == [1372, 1744, 294, 765],
        "projected coefficient old-character dimensions disagree",
    )
    # A small literal support check verifies the constructor's deletion filter.
    # It creates no physical matrix and uses no coefficient values.
    common_disjoint_count = sum(
        not (source & coefficient) for source in common_full for coefficient in no_z
    )
    require(common_disjoint_count == 0, "an explicit common source has a disjoint coefficient")

    complete_position = {mask: index for index, mask in enumerate(complete)}
    reduced_position = {mask: index for index, mask in enumerate(reduced)}
    common_position = {mask: index for index, mask in enumerate(common)}
    complete_to_reduced = [reduced_position.get(mask, -1) for mask in complete]
    complete_to_common = [common_position.get(mask, -1) for mask in complete]
    reduced_to_complete = [complete_position[mask] for mask in reduced]
    common_to_complete = [complete_position[mask] for mask in common]
    require(all(
        (complete_to_reduced[index] >= 0) != (complete_to_common[index] >= 0)
        for index in range(len(complete))
    ), "source index maps are not an exact partition")
    require(all(complete_to_reduced[index] == position
                for position, index in enumerate(reduced_to_complete)),
            "reduced index maps are not inverse")
    require(all(complete_to_common[index] == position
                for position, index in enumerate(common_to_complete)),
            "common index maps are not inverse")
    verify_provenance(input_file, source_file)
    guard(started)
    prefix.parent.mkdir(parents=True, exist_ok=True)

    # This is the sole coefficient draw. Projection below consumes no RNG.
    rng = random.Random(SEED)
    full_value = [rng.randrange(PRIME) for _ in full_support]
    full_coefficient = list(zip(full_support, full_value))
    projected_coefficient = [full_coefficient[index] for index in projected_to_full]
    require([mask for mask, _ in projected_coefficient] == projected_support,
            "literal coefficient projection changed support order")
    data = {
        "full_coefficient_binary": (COEFFICIENT_RECORD, full_coefficient),
        "coefficient_binary": (COEFFICIENT_RECORD, projected_coefficient),
        "projected_to_full_coefficient_index": (UNSIGNED_INDEX_RECORD, projected_to_full),
        "complete_source_mask": (MASK_RECORD, complete),
        "source_mask": (MASK_RECORD, reduced),
        "common_source_mask": (MASK_RECORD, common),
        "complete_to_reduced_index": (SIGNED_INDEX_RECORD, complete_to_reduced),
        "reduced_to_complete_index": (UNSIGNED_INDEX_RECORD, reduced_to_complete),
        "complete_to_common_index": (SIGNED_INDEX_RECORD, complete_to_common),
        "common_to_complete_index": (UNSIGNED_INDEX_RECORD, common_to_complete),
    }
    files = {}
    for key, (record, values) in data.items():
        write_records(paths[key], record, values)
        files[key] = file_record(
            paths[key], record_count=len(values), record_format=record.format,
            record_bytes=record.size,
        )
        require(files[key]["bytes"] == len(values) * record.size,
                f"wrong artifact byte count: {key}")
        guard(started)
    verify_provenance(input_file, source_file)
    guard(started)
    original_charges = [
        label << (3 * block) for block in range(4) for label in FULL_LABEL
    ] + [label << 12 for label in PARTIAL_LABEL]
    nonzero_full = sum(value != 0 for value in full_value)
    nonzero_projected = sum(value != 0 for _, value in projected_coefficient)
    manifest = {
        "schema": "nonic-five-fano-33-old-wall-preparation-v1",
        "status": "complete literal source preparation; no physical matrix or rank",
        "prime": PRIME,
        "seed": SEED,
        "sampling": SAMPLING,
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "coordinate_count": AMBIENT,
        "ambient_dimension": AMBIENT,
        "source_degree": SOURCE_DEGREE,
        "coefficient_degree": COEFFICIENT_DEGREE,
        "target_degree": SOURCE_DEGREE + COEFFICIENT_DEGREE,
        "coordinate_charges": original_charges[:AMBIENT],
        "original_coordinate_count": ORIGINAL_AMBIENT,
        "original_source_degree": 12,
        "original_coordinate_charges": original_charges,
        "original_quotient_character": [1, 1, 2, 2, 1],
        "full_source_character_pair": [C0, C1],
        "source_old_character": [encoded(character) for character in source_characters],
        "source_old_character_blocks": source_characters,
        "complete_source_old_dimension": [3304, 2871, 1744, 1518],
        "reduced_source_old_dimension": [3304, 2871, 1744, 1446],
        "coefficient_old_character": [encoded(character) for character in H2],
        "coefficient_old_character_blocks": H2,
        "original_coefficient_space_dimension": 6664,
        "original_coefficient_old_dimension": expected_old_dimensions,
        "coefficient_space_dimension": 4175,
        "coefficient_old_dimension": [1372, 1744, 294, 765],
        "projected_coefficient_without_z_count": 3116,
        "projected_coefficient_with_z_count": 1059,
        "original_nonzero_coefficient_count": nonzero_full,
        "nonzero_coefficient_count": nonzero_projected,
        "complete_source_dimension": 9437,
        "source_dimension": 9365,
        "common_source_dimension": 72,
        "row_count": 9365,
        "column_count": 9365,
        "direct_pair_row_and_column_file": "source_mask",
        "star_coordinate": STAR_COORDINATE,
        "complete_star_row_count": 3262,
        "star_row_count": 3190,
        "star_column_count": 6175,
        "residual_dimension_if_full_row_rank": 2985,
        "incoming_dimension": 0,
        "basis_order": "increasing unsigned support mask in every basis and coefficient file",
        "index_base": 0,
        "index_map_missing_sentinel": -1,
        "index_map_scope": "complete/reduced/common twenty-nine-variable source bases",
        "source_mask_semantics": "reduced 9365-element basis used for both direct pair axes",
        "matrix_pairing": "Q(row,column)=top(row wedge C wedge column)",
        "wall_symmetry": "symmetric",
        "coefficient_projection": {
            "parent_file": "full_coefficient_binary",
            "child_file": "coefficient_binary",
            "index_file": "projected_to_full_coefficient_index",
            "mode": "literal record projection without changing coordinates, values, or signs",
            "selection": "full 33-bit support mask is less than 2^29",
            "full_rng_draw_count": 6664,
            "projection_rng_draw_count": 0,
            "no_resampling": True,
        },
        "common_source_construction": {
            "method": "explicit two pattern families in the frozen source note",
            "full_block_source_degree": 9,
            "full_block_character": C1,
            "pattern_count": [56, 16],
            "source_count": 72,
            "z_added": True,
            "coefficient_support_pair_checks": 72 * 3116,
            "disjoint_pair_count": common_disjoint_count,
        },
        "rank_reconstruction": {
            "partial_pair_basis": [[4, 5], [4, 6], [5, 7], [6, 7]],
            "partial_pair_matrix": [[0, 0, 0, 1], [0, 0, -1, 0],
                                    [0, -1, 0, 0], [1, 0, 0, 0]],
            "tensor_multiplicity": 4,
            "original_wall_dimension": 37748,
            "original_common_dimension": 288,
            "original_kernel_dimension_formula": "288 + 4 * nullity(reduced 9365-square)",
            "original_rank_formula": "4 * rank(reduced 9365-square)",
        },
        "selected_old_character_census": selected,
        "preparation_script_sha256": source_file[CURRENT_SOURCE_NAME[0]]["sha256"],
        "input_file": input_file,
        "source_file": source_file,
        "source_sha256": {name: entry["sha256"] for name, entry in source_file.items()},
        "file": files,
        "native_mode": "pair",
        "generic_prepare_manifest_accepted_by_pair_mode": False,
        "requires_dedicated_runner_manifest_validation": True,
        "no_physical_matrix": True,
        "no_rank_calculation": True,
        "resource_limit": {
            "cpu_seconds": 55,
            "elapsed_gate_seconds": 58,
            "resident_gate_bytes": 480 << 20,
            "authorized_elapsed_seconds": 60,
            "authorized_resident_bytes": 512 << 20,
        },
        "elapsed_seconds": time.monotonic() - started,
        "peak_resident_bytes": peak_resident_bytes(),
    }
    # Completion marker: earlier artifacts are retained if a prior write fails.
    with manifest_path.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    guard(started)
    return {
        "status": manifest["status"],
        "manifest": file_record(manifest_path),
        "coordinate_count": AMBIENT,
        "source_degree": SOURCE_DEGREE,
        "coefficient_degree": COEFFICIENT_DEGREE,
        "original_coefficient_count": 6664,
        "coefficient_count": 4175,
        "complete_source_count": 9437,
        "reduced_source_count": 9365,
        "common_source_count": 72,
        "original_nonzero_coefficient_count": nonzero_full,
        "nonzero_coefficient_count": nonzero_projected,
        "elapsed_seconds": time.monotonic() - started,
        "peak_resident_bytes": peak_resident_bytes(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_PREFIX)
    parser.add_argument("--seed", type=int, choices=(SEED,), default=SEED)
    parser.add_argument("--prime", type=int, choices=(PRIME,), default=PRIME)
    args = parser.parse_args()
    try:
        result = prepare(args)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"old-H2 preparation failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
