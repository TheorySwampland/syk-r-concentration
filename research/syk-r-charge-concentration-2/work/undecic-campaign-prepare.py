"""Prepare one remaining undecic case from a pinned explicit campaign profile.

Select --case and its fixed --output-prefix under this research unit's tmp.
Parameters are n=35, p=12, q=11, prime=251. A pinned helper enumerates only
that case's degree-12 source-character pair through a 17/18-coordinate join.
The archived type-050 coefficient binary and JSON are copied byte for byte;
no coefficient support enumeration, random draw, matrix, solve, or rank occurs.
For the incoming case 041, one archived nonzero coefficient gives a small
nonzero C wedge e30 witness; its kernel relation follows algebraically.
"""

from __future__ import annotations

import argparse
from bisect import bisect_left
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import struct
import sys
import time


DIRECTORY = Path(__file__).resolve().parent
UNIT_DIRECTORY = DIRECTORY.parent
OUTPUT_DIRECTORY = UNIT_DIRECTORY / "tmp"
HELPER_PATH = DIRECTORY / "undecic-star-prepare.py"
HELPER_SHA256 = "2519cad7ad4fb82ab46abe8dd525ae0de65a4fb74631eece8fd3087fc589ca07"
ORIGIN_DIRECTORY = DIRECTORY / "undecic-pilot-050-input"
HISTORICAL_ORIGIN_PREFIX = OUTPUT_DIRECTORY / "undecic-pilot-050"
ARCHIVE_SHA256 = "c3a407181537e457070d878e4547832928d028deb735effe251d1490f9462aad"
ORIGIN_MANIFEST_SHA256 = "2ed9fb4190d52c3f24a50d27396cd73f1f1c9a9015ef0ee390d1479f616bfb06"
ORIGIN_BINARY_SHA256 = "fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9"
ORIGIN_JSON_SHA256 = "4725b0f551f7319f6ba0bc37acc74d9915d132dd0317188bb4a22c355832a93a"
INHERITED_SEED = 202610200351211251
ORIGIN_STAR_COORDINATE = 1
PROFILE_PATH = DIRECTORY / "undecic-campaign-profile.json"
PROFILE_SHA256 = "d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648"
CASE_LABELS = ("230", "122", "131", "032", "113", "023", "041", "014", "005")
AMBIENT_DIMENSION = 35
SOURCE_DEGREE = 12
COEFFICIENT_DEGREE = 11
PRIME = 251
QUOTIENT_VECTOR = 4681
COEFFICIENT_COUNT = 23320
MASK_RECORD = struct.Struct("<Q")
COEFFICIENT_RECORD = struct.Struct("<QH")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def file_record(path: Path, **extra: object) -> dict:
    return {
        "path": str(path.resolve()),
        "sha256": digest(path),
        "bytes": path.stat().st_size,
        **extra,
    }


def artifact_path(prefix: Path, suffix: str) -> Path:
    return prefix.with_name(prefix.name + suffix)


def output_path(value: str, case: dict) -> Path:
    prefix = Path(value).expanduser().absolute().resolve()
    root = OUTPUT_DIRECTORY.resolve()
    require(prefix.is_relative_to(root) and prefix != root,
            "output prefix must be inside this research unit's tmp directory")
    expected = (UNIT_DIRECTORY / case["output_prefix"]).resolve()
    require(prefix == expected
            and expected == (root / f"undecic-pilot-{case['type_label']}"),
            "output prefix must match the selected case's fixed campaign prefix")
    require(not prefix.is_dir(), "output prefix must not be an existing directory")
    return prefix


def write_json(path: Path, value: dict) -> None:
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def load_campaign_profile(label: str) -> tuple:
    require(label in CASE_LABELS, "case is outside the remaining-nine campaign")
    payload = PROFILE_PATH.read_bytes()
    require(hashlib.sha256(payload).hexdigest() == PROFILE_SHA256,
            "immutable campaign profile SHA-256 has changed")
    document = json.loads(payload)
    require(document["schema"] == "undecic-campaign-profile-v1"
            and document["common"]["case_order"] == list(CASE_LABELS)
            and set(document["case"]) == set(CASE_LABELS),
            "campaign profile schema or case set is incompatible")
    common = document["common"]
    expected_common = {
        "prime": PRIME,
        "ambient_dimension": AMBIENT_DIMENSION,
        "source_degree": SOURCE_DEGREE,
        "coefficient_degree": COEFFICIENT_DEGREE,
        "target_degree": SOURCE_DEGREE + COEFFICIENT_DEGREE,
        "quotient_vector_encoded": QUOTIENT_VECTOR,
        "coefficient_old_character": [0, QUOTIENT_VECTOR],
        "coefficient_old_dimension": [10430, 12890],
        "coefficient_space_dimension": COEFFICIENT_COUNT,
        "coefficient_record_bytes": COEFFICIENT_RECORD.size,
        "coefficient_binary_bytes": COEFFICIENT_COUNT * COEFFICIENT_RECORD.size,
        "nonzero_coefficient_count": 23223,
        "nonzero_coefficient_count_by_old_character": {"0": 10388, "4681": 12835},
        "inherited_seed": INHERITED_SEED,
        "rng_called": False,
        "historical_origin_prefix": "tmp/undecic-pilot-050",
    }
    for key, value in expected_common.items():
        require(common[key] == value, f"campaign common field differs: {key}")
    for key, filename, expected_sha in (
        ("archive", "archive.json", ARCHIVE_SHA256),
        ("origin_manifest", "manifest.json", ORIGIN_MANIFEST_SHA256),
        ("coefficient_binary", "coefficient.bin", ORIGIN_BINARY_SHA256),
        ("coefficient_json", "coefficient.json", ORIGIN_JSON_SHA256),
    ):
        record = common["coefficient_origin"][key]
        require((UNIT_DIRECTORY / record["path"]).resolve()
                == (ORIGIN_DIRECTORY / filename).resolve()
                and record["sha256"] == expected_sha,
                f"campaign literal origin differs: {key}")
    case = document["case"][label]
    require(case["type_label"] == label and case["type"] == [int(x) for x in label],
            "campaign case label or orbit type is incompatible")
    return common, case, {
        "path": str(PROFILE_PATH.resolve()),
        "sha256": PROFILE_SHA256,
        "bytes": len(payload),
    }


def load_helper(common: dict):
    profile_helper = common["source_file"]["basis_helper"]
    require((UNIT_DIRECTORY / profile_helper["path"]).resolve() == HELPER_PATH
            and profile_helper["sha256"] == HELPER_SHA256,
            "campaign profile basis helper differs from the frozen helper")
    require(digest(HELPER_PATH) == HELPER_SHA256,
            "frozen basis helper SHA-256 differs from the accepted source")
    specification = importlib.util.spec_from_file_location(
        "undecic_campaign_frozen_basis_helper", HELPER_PATH,
    )
    require(specification is not None and specification.loader is not None,
            "cannot load frozen basis helper")
    helper = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(helper)
    # The helper imports random, but this adapter never calls helper.prepare,
    # instantiates a generator, or invokes any random-number function.
    require((helper.AMBIENT_DIMENSION, helper.SOURCE_DEGREE,
             helper.COEFFICIENT_DEGREE, helper.PRIME, helper.HALF_SPLIT,
             helper.QUOTIENT_VECTOR) == (35, 12, 11, 251, 17, 4681),
            "frozen basis helper constants are incompatible")
    require(list(helper.CHARGES) == common["coordinate_charges"],
            "campaign coordinate charges differ from the frozen helper")
    return helper


def load_literal_coefficient(helper) -> tuple:
    archive_path = ORIGIN_DIRECTORY / "archive.json"
    archive_record = file_record(archive_path)
    require(archive_record["sha256"] == ARCHIVE_SHA256,
            "durable type-050 archive mapping has changed")
    archive = json.loads(archive_path.read_bytes())
    mapping = {}
    historical_origin = {}
    for key, filename, suffix, expected_sha, expected_bytes in (
        ("origin_manifest", "manifest.json", "-manifest.json",
         ORIGIN_MANIFEST_SHA256, 7752),
        ("coefficient_binary", "coefficient.bin", "-coefficient.bin",
         ORIGIN_BINARY_SHA256, 233200),
        ("coefficient_json", "coefficient.json", "-coefficient.json",
         ORIGIN_JSON_SHA256, 1482803),
    ):
        path = (ORIGIN_DIRECTORY / filename).resolve()
        historical_path = artifact_path(HISTORICAL_ORIGIN_PREFIX, suffix).resolve()
        entries = [entry for entry in archive["record"]
                   if Path(entry["archive_path"]).resolve() == path]
        require(len(entries) == 1,
                f"durable archive must map exactly one {key}")
        entry = entries[0]
        require(Path(entry["original_path"]).resolve() == historical_path
                and (entry["sha256"], entry["byte_count"]) ==
                (expected_sha, expected_bytes),
                f"durable archive {key} mapping differs from the accepted origin")
        mapping[key] = path
        historical_origin[key] = {
            "path": str(historical_path),
            "sha256": expected_sha,
            "bytes": expected_bytes,
        }
    origin_manifest_path = mapping["origin_manifest"]
    origin_manifest_record = file_record(origin_manifest_path)
    require(origin_manifest_record["sha256"] == ORIGIN_MANIFEST_SHA256,
            "archived type-050 preparation manifest has changed")
    origin = json.loads(origin_manifest_path.read_bytes())
    expected_origin = {
        "schema": "undecic-star-preparation-v1",
        "type": [0, 5, 0],
        "type_label": "050",
        "prime": PRIME,
        "coordinate_count": AMBIENT_DIMENSION,
        "ambient_dimension": AMBIENT_DIMENSION,
        "source_degree": SOURCE_DEGREE,
        "coefficient_degree": COEFFICIENT_DEGREE,
        "target_degree": 23,
        "star_coordinate": ORIGIN_STAR_COORDINATE,
        "source_old_character": [4681, 0],
        "coefficient_old_character": [0, QUOTIENT_VECTOR],
        "quotient_vector_encoded": QUOTIENT_VECTOR,
        "coefficient_space_dimension": COEFFICIENT_COUNT,
        "coefficient_old_dimension": [10430, 12890],
        "seed": INHERITED_SEED,
        "preparation_script_sha256": HELPER_SHA256,
    }
    for key, expected in expected_origin.items():
        require(origin[key] == expected, f"archived manifest disagrees on {key}")
    require(origin["coordinate_charges"] == list(helper.CHARGES),
            "archived manifest has incompatible coordinate charges")
    payload = {}
    descriptor = {}
    for key, expected_sha, expected_bytes in (
        ("coefficient_binary", ORIGIN_BINARY_SHA256, 233200),
        ("coefficient_json", ORIGIN_JSON_SHA256, 1482803),
    ):
        path = mapping[key]
        archived = origin["file"][key]
        require(Path(archived["path"]).resolve() ==
                Path(historical_origin[key]["path"]),
                f"archived manifest {key} points to an unexpected historical path")
        require((archived["sha256"], archived["bytes"],
                 archived["record_count"]) ==
                (expected_sha, expected_bytes, COEFFICIENT_COUNT),
                f"archived manifest {key} descriptor differs from the accepted literal")
        data = path.read_bytes()
        require(len(data) == expected_bytes
                and hashlib.sha256(data).hexdigest() == expected_sha,
                f"archived literal {key} bytes have changed")
        payload[key] = data
        descriptor[key] = {
            **archived, "path": str(path),
        }
        historical_origin[key] = dict(archived)

    literal = json.loads(payload["coefficient_json"])
    expected_literal = {
        "prime": PRIME,
        "seed": INHERITED_SEED,
        "coordinate_count": AMBIENT_DIMENSION,
        "coordinate_charges": list(helper.CHARGES),
        "degree": COEFFICIENT_DEGREE,
        "allowed_old_character": [0, QUOTIENT_VECTOR],
        "term_count_including_zero": COEFFICIENT_COUNT,
        "nonzero_term_count": 23223,
    }
    for key, expected in expected_literal.items():
        require(literal[key] == expected, f"archived coefficient JSON disagrees on {key}")
    require(literal["sampling"] == origin["sampling"],
            "archived sampling metadata differs between literal and manifest")
    terms = literal["term"]
    require(len(terms) == COEFFICIENT_COUNT,
            "archived coefficient JSON has the wrong literal term count")
    support_count = Counter()
    nonzero_count = Counter()
    previous = -1
    for index, (mask, value) in enumerate(
        COEFFICIENT_RECORD.iter_unpack(payload["coefficient_binary"])
    ):
        term = terms[index]
        require(type(term["mask"]) is int and type(term["coefficient"]) is int
                and (term["mask"], term["coefficient"]) == (mask, value),
                f"literal JSON/binary mismatch at coefficient record {index}")
        require(previous < mask < 1 << AMBIENT_DIMENSION
                and mask.bit_count() == COEFFICIENT_DEGREE,
                f"invalid or unordered coefficient support at record {index}")
        character = helper.old_character(mask)
        require(character in (0, QUOTIENT_VECTOR) and 0 <= value < PRIME,
                f"invalid coefficient character or residue at record {index}")
        support_count[character] += 1
        if value:
            nonzero_count[character] += 1
        previous = mask
    require([support_count[c] for c in (0, QUOTIENT_VECTOR)] == [10430, 12890],
            "literal coefficient support character counts are incompatible")
    require([nonzero_count[c] for c in (0, QUOTIENT_VECTOR)] == [10388, 12835]
            and sum(nonzero_count.values()) == origin["nonzero_coefficient_count"],
            "literal coefficient nonzero counts are incompatible")
    require({str(c): nonzero_count[c] for c in (0, QUOTIENT_VECTOR)}
            == origin["nonzero_coefficient_count_by_old_character"],
            "literal coefficient nonzero character counts differ from the origin")
    reuse = {
        "mode": "literal_copy",
        "no_random_draws": True,
        **descriptor,
        "origin_manifest": origin_manifest_record,
        "archive": archive_record,
        "historical_origin": historical_origin,
        "inherited_seed": INHERITED_SEED,
        "inherited_sampling": origin["sampling"],
        "inherited_python_version": literal["python_version"],
        "all_literal_records_verified": COEFFICIENT_COUNT,
        "zero_literal_records_verified": COEFFICIENT_COUNT - sum(nonzero_count.values()),
        "coefficient_support_enumerated": False,
    }
    return origin, payload, reuse, nonzero_count


def incoming_literal_witness(
    helper, case: dict, coefficient_binary: bytes, source: list[int],
    rows: list[int], columns: list[int],
) -> dict | None:
    """Record one nonzero incoming coordinate only for a profiled incoming case."""
    incoming = case["incoming_coordinate"]
    require(len(incoming) == case["incoming_dimension"],
            "profile incoming coordinate count is incompatible")
    if not incoming:
        return None
    require(len(incoming) == 1,
            "campaign incoming witness supports exactly one generator")
    generator_coordinate = incoming[0]
    generator_mask = 1 << generator_coordinate
    generator_character = helper.CHARGES[generator_coordinate]
    pair = case["source_old_character"]
    star_coordinate = case["star_coordinate"]
    require(generator_character in pair and COEFFICIENT_DEGREE % 2 == 1
            and PRIME % 2 == 1 and generator_coordinate != star_coordinate,
            "incoming generator or odd-degree square-zero parameters differ")
    selected = None
    for index, (mask, value) in enumerate(
        COEFFICIENT_RECORD.iter_unpack(coefficient_binary)
    ):
        if value and not mask & generator_mask:
            selected = index, mask, value
            break
    require(selected is not None,
            "archived literal has no nonzero coefficient avoiding the incoming generator")
    index, mask, value = selected
    coefficient_character = helper.old_character(mask)
    output_mask = mask | generator_mask
    output_character = helper.old_character(output_mask)
    require(mask.bit_count() == COEFFICIENT_DEGREE
            and output_mask.bit_count() == SOURCE_DEGREE
            and coefficient_character in (0, QUOTIENT_VECTOR)
            and output_character == coefficient_character ^ generator_character
            and output_character in pair,
            "incoming witness degree or source character is incompatible")
    # For C wedge e_i, moving the rightmost e_i into increasing order crosses
    # exactly the coefficient coordinates greater than i.
    inversion_count = (mask >> (generator_coordinate + 1)).bit_count()
    sign = -1 if inversion_count % 2 else 1
    output_value = sign * value % PRIME
    require(0 <= inversion_count <= COEFFICIENT_DEGREE
            and 0 < value < PRIME and output_value != 0,
            "incoming witness wedge sign or nonzero residue is incompatible")
    source_index = bisect_left(source, output_mask)
    require(source_index < len(source) and source[source_index] == output_mask,
            "incoming witness output is absent from the selected source basis")
    split_basis = "row_mask" if output_mask & (1 << star_coordinate) else "column_mask"
    split_masks = rows if split_basis == "row_mask" else columns
    split_index = bisect_left(split_masks, output_mask)
    require(split_index < len(split_masks) and split_masks[split_index] == output_mask,
            "incoming witness output is absent from its coordinate partition")
    # Literal supports are unique, so exactly one coefficient contributes to
    # this output support. No full incoming vector or physical matrix is built.
    return {
        "schema": "undecic-incoming-literal-witness-v1",
        "selection": "first_nonzero_archived_record_avoiding_generator",
        "generator_coordinate": generator_coordinate,
        "generator_mask": generator_mask,
        "generator_old_character": generator_character,
        "coefficient_binary_sha256": ORIGIN_BINARY_SHA256,
        "coefficient_json_sha256": ORIGIN_JSON_SHA256,
        "coefficient_record_index": index,
        "coefficient_mask": mask,
        "coefficient_support": [
            i for i in range(AMBIENT_DIMENSION) if mask & (1 << i)
        ],
        "coefficient_old_character": coefficient_character,
        "coefficient_residue": value,
        "coefficient_avoids_generator": True,
        "wedge_order": f"C wedge e{generator_coordinate}",
        "wedge_inversion_count": inversion_count,
        "wedge_sign": sign,
        "wedge_sign_mod_prime": sign % PRIME,
        "output_mask": output_mask,
        "output_support": [
            i for i in range(AMBIENT_DIMENSION) if output_mask & (1 << i)
        ],
        "output_old_character": output_character,
        "output_coefficient_mod_prime": output_value,
        "source_basis_index": source_index,
        "split_basis": split_basis,
        "split_basis_index": split_index,
        "basis_membership_verified": True,
        "source_old_character_pair": list(pair),
        "incoming_dimension": 1,
        "incoming_image_nonzero": True,
        "kernel_proof_method": "odd_degree_square_zero_over_odd_characteristic",
        "kernel_argument": (
            "deg(C)=11 and prime=251 imply C wedge C=0; hence "
            f"Q(u,C wedge e{generator_coordinate})="
            f"top(u wedge C wedge C wedge e{generator_coordinate})=0. "
            "The unique selected literal term has nonzero output coefficient, "
            f"so C wedge e{generator_coordinate} is nonzero in the selected source-character pair."
        ),
        "full_wall_numeric_gate_performed": False,
        "measured_rank_certified": False,
    }


def prepare(args: argparse.Namespace) -> dict:
    started = time.monotonic()
    common, case, profile_record = load_campaign_profile(args.case)
    label = case["type_label"]
    prefix = output_path(args.output_prefix, case)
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
    helper = load_helper(common)
    origin, coefficient_bytes, reuse, nonzero_count = load_literal_coefficient(helper)
    (
        census, census_entry, plan, pair, coordinate, incoming_coordinates,
        input_file, source_file, missing_source,
    ) = helper.load_plan(label, case["star_coordinate"])
    require(list(pair) == case["source_old_character"]
            and coordinate == case["star_coordinate"]
            and plan == case["resource_plan_orbit"]
            and (plan["wall_dimension"], plan["row_dimension"],
                 plan["column_dimension"], plan["residual_dimension_if_B_full_row_rank"])
            == (case["source_dimension"], case["row_count"], case["column_count"],
                case["residual_dimension_if_full_row_rank"])
            and census_entry["old_source_dimensions"] == case["source_old_dimension"]
            and [census_entry["representative_old_character"],
                 census_entry["partner_old_character"]] == case["source_old_character_blocks"]
            and incoming_coordinates == case["incoming_coordinate"]
            and plan["incoming_dimension"] == case["incoming_dimension"],
            f"type-{label} source pair, coordinate, dimensions, or incoming data differ from the profile")
    require(not missing_source, "both frozen constructor sources are required")
    # Freeze all existing helper/source and plan inputs to the accepted origin.
    # This reads small provenance sources; no type-050 matrix/factor is opened.
    for category, current in (("input_file", input_file), ("source_file", source_file)):
        for key, record in current.items():
            archived = origin[category][key]
            profile_key = "basis_helper" if category == "source_file" and key == "preparation_script" else key
            profiled = common[category][profile_key]
            require((record["sha256"], record["bytes"]) ==
                    (archived["sha256"], archived["bytes"]),
                    f"frozen {category}.{key} differs from the accepted origin")
            require((record["sha256"], record["bytes"]) ==
                    (profiled["sha256"], profiled["bytes"])
                    and Path(record["path"]).resolve()
                    == (UNIT_DIRECTORY / profiled["path"]).resolve(),
                    f"frozen {category}.{key} differs from the campaign profile")
    source_file["basis_helper"] = source_file.pop("preparation_script")
    source_file["preparation_script"] = file_record(Path(__file__).resolve())
    input_file.update({
        "coefficient_origin_archive": reuse["archive"],
        "coefficient_origin_manifest": reuse["origin_manifest"],
        "coefficient_origin_binary": reuse["coefficient_binary"],
        "coefficient_origin_json": reuse["coefficient_json"],
        "campaign_profile": profile_record,
    })
    left = helper.half_basis(helper.CHARGES[:17], 0)
    right = helper.half_basis(helper.CHARGES[17:], 17)
    old_source = [
        helper.selected_basis(left, right, SOURCE_DEGREE, character)
        for character in pair
    ]
    del left, right
    for index, masks in enumerate(old_source):
        helper.validate_basis(
            masks, SOURCE_DEGREE, (pair[index],),
            case["source_old_dimension"][index], f"type-{label} old source",
        )
    source = sorted(old_source[0] + old_source[1])
    del old_source
    helper.validate_basis(source, SOURCE_DEGREE, pair, case["source_dimension"],
                          f"type-{label} merged source")
    rows = [mask for mask in source if mask & (1 << coordinate)]
    columns = [mask for mask in source if not mask & (1 << coordinate)]
    require((len(rows), len(columns)) == (case["row_count"], case["column_count"]),
            f"enumerated type-{label} coordinate partition differs from the profile")
    incoming_witness = incoming_literal_witness(
        helper, case, coefficient_bytes["coefficient_binary"], source, rows, columns,
    )

    # Validate before publishing any artifact. Exclusive creation preserves any
    # partial run and rejects retries that would overwrite an existing artifact.
    helper.verify_provenance(input_file, source_file)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    files = {}
    for key in ("coefficient_binary", "coefficient_json"):
        with artifact[key].open("xb") as stream:
            stream.write(coefficient_bytes[key])
        files[key] = {
            **reuse[key], **file_record(artifact[key]),
        }
        require((files[key]["sha256"], files[key]["bytes"]) ==
                (reuse[key]["sha256"], reuse[key]["bytes"]),
                f"copied {key} differs from the archived literal bytes")
    for key, masks in (("source_mask", source), ("row_mask", rows),
                       ("column_mask", columns)):
        with artifact[key].open("xb") as stream:
            for mask in masks:
                stream.write(MASK_RECORD.pack(mask))
        files[key] = file_record(
            artifact[key], record_count=len(masks),
            record_format="<Q", record_bytes=MASK_RECORD.size,
        )
        require(files[key]["bytes"] == len(masks) * MASK_RECORD.size,
                f"written {key} byte length is incompatible")
    helper.verify_provenance(input_file, source_file)
    manifest = {
        "schema": "undecic-star-preparation-v1",
        "status": f"archived literal coefficient and selected type-{label} source bases preserved; no matrix or rank computed",
        "prime": PRIME,
        "seed": INHERITED_SEED,
        "seed_role": "inherited coefficient provenance; no sampling performed",
        "sampling": "none; exact binary and JSON literal copy from archived type 050",
        "rng_called": False,
        "python_version": platform.python_version(),
        "type": case["type"],
        "type_label": label,
        "campaign_profile_sha256": PROFILE_SHA256,
        "coordinate_count": AMBIENT_DIMENSION,
        "ambient_dimension": AMBIENT_DIMENSION,
        "coordinate_charges": helper.CHARGES,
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
        "incoming_literal_witness": incoming_witness,
        "coefficient_space_dimension": COEFFICIENT_COUNT,
        "coefficient_old_dimension": [
            census["coefficient_dimension_old_zero"], census["coefficient_dimension_old_v"],
        ],
        "nonzero_coefficient_count": sum(nonzero_count.values()),
        "nonzero_coefficient_count_by_old_character": {
            str(character): nonzero_count[character] for character in (0, QUOTIENT_VECTOR)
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
        "meet_in_the_middle_split": [17, 18],
        "half_mask_count": (1 << 17) + (1 << 18),
        "enumerated_full_basis": f"only type-{label} degree-12 old-character pair; coefficient support reused literally",
        "resource_plan_orbit": plan,
        "preparation_script_sha256": source_file["preparation_script"]["sha256"],
        "basis_helper_sha256": HELPER_SHA256,
        "coefficient_reuse": reuse,
        "implementation_reference": "frozen undecic-star-prepare.py basis helper; literal-copy adapter",
        "input_file": input_file,
        "source_file": source_file,
        "optional_source_missing": missing_source,
        "file": files,
        "elapsed_seconds": time.monotonic() - started,
    }
    # The manifest is the completion marker and is written last.
    write_json(manifest_path, manifest)
    return {
        "status": manifest["status"],
        "manifest": file_record(manifest_path),
        "type": label,
        "campaign_profile_sha256": PROFILE_SHA256,
        "star_coordinate": coordinate,
        "source_dimension": len(source),
        "row_count": len(rows),
        "column_count": len(columns),
        "incoming_dimension": len(incoming_coordinates),
        "incoming_image_nonzero": (
            incoming_witness["incoming_image_nonzero"] if incoming_witness is not None else None
        ),
        "coefficient_space_dimension": COEFFICIENT_COUNT,
        "nonzero_coefficient_count": sum(nonzero_count.values()),
        "coefficient_binary_sha256": files["coefficient_binary"]["sha256"],
        "coefficient_json_sha256": files["coefficient_json"]["sha256"],
        "preparation_script_sha256": manifest["preparation_script_sha256"],
        "basis_helper_sha256": HELPER_SHA256,
        "rng_called": False,
        "elapsed_seconds": manifest["elapsed_seconds"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--case", required=True, choices=CASE_LABELS,
        help="one remaining case from the immutable campaign profile",
    )
    parser.add_argument(
        "--output-prefix", required=True,
        help="fixed unit/tmp/undecic-pilot-<case> prefix for the selected case; existing outputs are rejected",
    )
    args = parser.parse_args()
    try:
        result = prepare(args)
    except (OSError, ValueError, KeyError, TypeError, ImportError) as error:
        print(f"type-{args.case} literal-reuse preparation failed: {error}", file=sys.stderr)
        raise SystemExit(1) from error
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
