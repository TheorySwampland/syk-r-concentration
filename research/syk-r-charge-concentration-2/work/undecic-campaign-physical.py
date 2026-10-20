"""Validate retained campaign physical preparation and B/D construction.

No wrapper is imported or modified, and no preparation, construction, or numerical
work is launched. The caller supplies fixed paths, accepted source hashes, and
the artifact verifier and one immutable campaign profile entry. Both public
functions return the parsed retained JSON.
"""

import hashlib
import json
import math
from pathlib import Path
import struct


def _require(condition, message):
    if not condition:
        raise RuntimeError(message)


def _digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _read(path):
    value = json.loads(Path(path).read_bytes())
    _require(type(value) is dict, f"expected JSON object: {path}")
    return value


def _fields(document, expected, label):
    for key, value in expected.items():
        actual = document.get(key)
        _require(key in document and type(actual) is type(value) and actual == value,
                 f"{label} differs: {key}")


def _integer(value, label, minimum=0):
    _require(type(value) is int and value >= minimum, f"invalid {label}")
    return value


def _number(value, label, maximum):
    _require(type(value) in (int, float) and math.isfinite(value)
             and 0 <= value <= maximum, f"invalid or excessive {label}")
    return value


def _size(item):
    value = _integer(item.get("byte_count", item.get("bytes")), "artifact byte count")
    if "byte_count" in item and "bytes" in item:
        _require(type(item["bytes"]) is int and item["bytes"] == value,
                 "artifact byte counts disagree")
    digest = item["sha256"]
    _require(type(digest) is str and len(digest) == 64
             and all(letter in "0123456789abcdef" for letter in digest),
             "invalid artifact SHA256")
    return value


def _same_path(actual, expected):
    return Path(actual).resolve() == Path(expected).resolve()


def _verify(item, expected_path, verify):
    _size(item)
    _require(_same_path(item["path"], expected_path), "artifact path differs")
    verify(item, expected_path, hash_contents=True)


def _same_artifact(actual, expected, label):
    _require(_same_path(actual["path"], expected["path"])
             and actual["sha256"] == expected["sha256"]
             and _size(actual) == _size(expected), f"{label} artifact differs")


def _profile_artifact(actual, expected, label):
    relative = Path(expected["path"])
    unit = Path(__file__).resolve().parent.parent
    _require(not relative.is_absolute() and ".." not in relative.parts,
             f"campaign profile has a nonlocal artifact path: {label}")
    _same_artifact(actual, {**expected, "path": str(unit / relative)}, label)


def _case(case, profile, source_pin):
    allowed = {"230", "122", "131", "032", "113", "023", "041", "014", "005"}
    profile_path = Path(__file__).resolve().parent / "undecic-campaign-profile.json"
    _require(_digest(profile_path) == source_pin[profile_path.name],
             "accepted campaign profile changed")
    document = _read(profile_path)
    _fields(document, {"schema": "undecic-campaign-profile-v1"}, "campaign profile")
    _require(set(document["case"]) == allowed and case["label"] in allowed
             and profile == document["case"][case["label"]],
             "selected profile is not an immutable remaining campaign case")
    common = document["common"]
    charges = [label << (3 * block) for block in range(5) for label in range(1, 8)]
    _fields(common, {
        "prime": 251, "ambient_dimension": 35, "source_degree": 12,
        "coefficient_degree": 11, "target_degree": 23, "quotient_vector_encoded": 4681,
        "coordinate_charges": charges, "coefficient_old_character": [0, 4681],
        "coefficient_old_dimension": [10430, 12890], "coefficient_space_dimension": 23320,
        "coefficient_record_bytes": 10, "coefficient_binary_bytes": 233200,
        "nonzero_coefficient_count": 23223,
        "nonzero_coefficient_count_by_old_character": {"0": 10388, "4681": 12835},
        "rng_called": False, "historical_origin_prefix": "tmp/undecic-pilot-050",
    }, "campaign common physical profile")
    _fields(common["limit"], {
        "array_cap_bytes": 3 << 30, "resident_cap_bytes": 8 << 30,
        "stage_time_limit_seconds": 300, "workspace_reserve_bytes": 3 << 30,
        "metadata_reserve_bytes": 64 << 20, "free_reserve_bytes": 16 << 30,
        "cumulative_raw_output_cap_bytes": 55 << 30,
    }, "campaign common resource limit")
    origin = common["coefficient_origin"]
    _fields(case, {
        "label": profile["type_label"], "type": profile["type"], "prime": 251,
        "seed": common["inherited_seed"],
        "origin_manifest_sha256": origin["origin_manifest"]["sha256"],
        "coefficient_binary_sha256": origin["coefficient_binary"]["sha256"],
        "coefficient_json_sha256": origin["coefficient_json"]["sha256"],
        "source_old_character": profile["source_old_character"],
        "rows": profile["row_count"], "cols": profile["column_count"],
        "free_size": profile["residual_dimension_if_full_row_rank"],
        "source_dimension": profile["source_dimension"],
        "star_coordinate": profile["star_coordinate"],
        "incoming_dimension": profile["incoming_dimension"],
        "incoming_coordinate": profile["incoming_coordinate"],
    }, "fixed campaign physical case")
    m = _integer(case["rows"], "case rows", 1)
    n = _integer(case["cols"], "case columns", 1)
    h = _integer(case["free_size"], "case free size", 1)
    coordinate = _integer(case["star_coordinate"], "star coordinate")
    _require(n == m + h and m + n == case["source_dimension"]
             and sum(profile["source_old_dimension"]) == m + n
             and case["type"] == [int(value) for value in case["label"]]
             and len(case["source_old_character"]) == 2
             and (case["source_old_character"][0] ^ case["source_old_character"][1]) == 4681
             and coordinate < 35
             and case["incoming_dimension"] == int(case["label"] == "041")
             and case["incoming_coordinate"] == ([30] if case["label"] == "041" else [])
             and coordinate not in case["incoming_coordinate"],
             "fixed physical dimensions differ")
    return common


def _sources(source_pin, names):
    work = Path(__file__).resolve().parent
    for name in names:
        _require(Path(name).name == name and _digest(work / name) == source_pin[name],
                 f"accepted physical source changed: {name}")


def _validate_incoming_witness(prep, literal, basis, case, charges):
    """Bind the optional incoming term to the literal and its retained bases."""
    if case["incoming_dimension"] == 0:
        _fields(prep, {"incoming_literal_witness": None}, "absent campaign incoming witness")
        return
    coordinate = case["incoming_coordinate"][0]
    generator = 1 << coordinate
    generator_character = charges[coordinate]
    selected = next(((index, term) for index, term in enumerate(literal["term"])
                     if term["coefficient"] != 0 and not term["mask"] & generator), None)
    _require(selected is not None, "fixed literal has no nonzero incoming witness")
    index, term = selected
    mask, residue = term["mask"], term["coefficient"]
    support = [coordinate for coordinate in range(35) if mask & (1 << coordinate)]
    character = 0
    for support_coordinate in support:
        character ^= charges[support_coordinate]
    output_mask = mask | generator
    output_support = sorted([coordinate, *support])
    split = "row_mask" if output_mask & (1 << case["star_coordinate"]) else "column_mask"
    inversions = (mask >> (coordinate + 1)).bit_count()
    sign = -1 if inversions % 2 else 1
    _require(len(support) == 11 and character in (0, 4681)
             and 0 < residue < case["prime"]
             and (character ^ generator_character) in case["source_old_character"]
             and output_mask in basis["source_mask"] and output_mask in basis[split],
             "incoming literal term does not belong to the fixed source bases")
    witness = prep["incoming_literal_witness"]
    _fields(witness, {
        "schema": "undecic-incoming-literal-witness-v1",
        "selection": "first_nonzero_archived_record_avoiding_generator",
        "generator_coordinate": coordinate, "generator_mask": generator,
        "generator_old_character": generator_character,
        "coefficient_binary_sha256": case["coefficient_binary_sha256"],
        "coefficient_json_sha256": case["coefficient_json_sha256"],
        "coefficient_record_index": index, "coefficient_mask": mask,
        "coefficient_support": support, "coefficient_old_character": character,
        "coefficient_residue": residue, "coefficient_avoids_generator": True,
        "wedge_order": f"C wedge e{coordinate}", "wedge_inversion_count": inversions,
        "wedge_sign": sign, "wedge_sign_mod_prime": sign % case["prime"],
        "output_mask": output_mask, "output_support": output_support,
        "output_old_character": character ^ generator_character,
        "output_coefficient_mod_prime": (sign * residue) % case["prime"],
        "source_basis_index": basis["source_mask"].index(output_mask),
        "split_basis": split, "split_basis_index": basis[split].index(output_mask),
        "basis_membership_verified": True,
        "source_old_character_pair": case["source_old_character"],
        "incoming_dimension": 1, "incoming_image_nonzero": True,
        "kernel_proof_method": "odd_degree_square_zero_over_odd_characteristic",
        "kernel_argument": (
            "deg(C)=11 and prime=251 imply C wedge C=0; hence "
            f"Q(u,C wedge e{coordinate})=top(u wedge C wedge C wedge e{coordinate})=0. "
            "The unique selected literal term has nonzero output coefficient, "
            f"so C wedge e{coordinate} is nonzero in the selected source-character pair."
        ),
        "full_wall_numeric_gate_performed": False, "measured_rank_certified": False,
    }, "literal incoming witness")


def validate_preparation(case, paths, verify, source_pin, profile):
    """Authenticate the fixed adapter, retained bases, and literal archive copies."""
    common = _case(case, profile, source_pin)
    prep = _read(paths["prep"])
    work = Path(__file__).resolve().parent
    charges = [label << (3 * block) for block in range(5) for label in range(1, 8)]
    adapter = "undecic-campaign-prepare.py"
    helper = "undecic-star-prepare.py"
    _sources(source_pin, (adapter, helper, "undecic-wall-stream.cpp",
                          "undecic-wall-stream.py", "nonic-wall-star-stream.cpp",
                          "nonic-wall-D-stream.cpp", "undecic-campaign-profile.json"))
    _fields(prep, {
        "schema": "undecic-star-preparation-v1",
        "status": (f"archived literal coefficient and selected type-{case['label']} source bases "
                   "preserved; no matrix or rank computed"),
        "type_label": case["label"], "type": case["type"], "prime": case["prime"],
        "seed": case["seed"],
        "seed_role": "inherited coefficient provenance; no sampling performed",
        "sampling": "none; exact binary and JSON literal copy from archived type 050",
        "rng_called": False, "ambient_dimension": 35, "coordinate_count": 35,
        "coordinate_charges": charges, "source_degree": 12, "coefficient_degree": 11,
        "target_degree": 23, "star_coordinate": case["star_coordinate"],
        "quotient_vector_encoded": 4681,
        "source_old_character": case["source_old_character"],
        "source_old_character_blocks": profile["source_old_character_blocks"],
        "source_old_dimension": profile["source_old_dimension"],
        "source_dimension": case["source_dimension"],
        "row_count": case["rows"], "column_count": case["cols"],
        "residual_dimension_if_full_row_rank": case["free_size"],
        "incoming_dimension": case["incoming_dimension"],
        "incoming_coordinate": case["incoming_coordinate"],
        "coefficient_old_character": [0, 4681], "coefficient_space_dimension": 23320,
        "coefficient_old_dimension": [10430, 12890], "nonzero_coefficient_count": 23223,
        "nonzero_coefficient_count_by_old_character": {"0": 10388, "4681": 12835},
        "basis_order": "increasing unsigned 35-bit support mask within source, row, and column",
        "coordinate_partition": "stable source partition: row contains star coordinate; column avoids it",
        "wall_basis_order": "row basis followed by column basis",
        "mask_binary_format": "packed little-endian <Q>, no header",
        "coefficient_binary_format": "packed little-endian <QH>, including zero residues, no header",
        "matrix_pairing": "Q(row,column)=top(row wedge C wedge column)",
        "wall_symmetry": "symmetric", "meet_in_the_middle_split": [17, 18],
        "half_mask_count": 393216,
        "enumerated_full_basis": (f"only type-{case['label']} degree-12 old-character pair; "
                                  "coefficient support reused literally"),
        "preparation_script_sha256": source_pin[adapter],
        "basis_helper_sha256": source_pin[helper], "optional_source_missing": [],
        "campaign_profile_sha256": source_pin["undecic-campaign-profile.json"],
    }, "fixed physical preparation")

    reuse = prep["coefficient_reuse"]
    _fields(reuse, {"mode": "literal_copy", "no_random_draws": True,
                    "inherited_seed": case["seed"], "all_literal_records_verified": 23320,
                    "zero_literal_records_verified": 97, "coefficient_support_enumerated": False},
            "literal coefficient reuse")
    archive_path = Path(paths["origin_manifest"]).parent / "archive.json"
    _require(archive_path.resolve() == (work / "undecic-pilot-050-input/archive.json").resolve(),
             "coefficient origin is not the durable archive")
    _verify(reuse["archive"], archive_path, verify)
    _profile_artifact(reuse["archive"], common["coefficient_origin"]["archive"],
                      "campaign coefficient archive")
    _require(reuse["archive"]["sha256"]
             == "c3a407181537e457070d878e4547832928d028deb735effe251d1490f9462aad",
             "accepted coefficient archive mapping changed")
    archive = _read(archive_path)
    origin = _read(paths["origin_manifest"])
    _fields(origin, {
        "schema": "undecic-star-preparation-v1", "type_label": "050", "type": [0, 5, 0],
        "prime": case["prime"], "seed": case["seed"], "coordinate_count": 35,
        "ambient_dimension": 35, "coordinate_charges": charges,
        "source_degree": 12, "coefficient_degree": 11, "target_degree": 23,
        "star_coordinate": 1, "source_old_character": [4681, 0],
        "coefficient_old_character": [0, 4681], "quotient_vector_encoded": 4681,
        "coefficient_space_dimension": 23320, "coefficient_old_dimension": [10430, 12890],
        "preparation_script_sha256": source_pin[helper],
    }, "accepted coefficient origin")
    origins = (
        ("origin_manifest", "origin_manifest", "manifest.json", "-manifest.json",
         case["origin_manifest_sha256"], 7752),
        ("coefficient_binary", "origin_binary", "coefficient.bin", "-coefficient.bin",
         case["coefficient_binary_sha256"], 233200),
        ("coefficient_json", "origin_json", "coefficient.json", "-coefficient.json",
         case["coefficient_json_sha256"], 1482803),
    )
    for key, path_key, filename, suffix, digest, size in origins:
        actual = Path(paths[path_key])
        _require(actual.resolve() == (archive_path.parent / filename).resolve(),
                 f"durable coefficient origin path differs: {key}")
        _verify(reuse[key], actual, verify)
        _profile_artifact(reuse[key], common["coefficient_origin"][key],
                          f"campaign coefficient origin {key}")
        _require(reuse[key]["sha256"] == digest and _size(reuse[key]) == size,
                 f"accepted coefficient origin bytes differ: {key}")
        historical = work.parent / "tmp" / f"undecic-pilot-050{suffix}"
        matches = [entry for entry in archive["record"]
                   if _same_path(entry["archive_path"], actual)]
        _require(len(matches) == 1 and _same_path(matches[0]["original_path"], historical)
                 and matches[0]["sha256"] == digest and _size(matches[0]) == size,
                 f"coefficient archive mapping differs: {key}")
        historical_record = reuse["historical_origin"][key]
        _require(_same_path(historical_record["path"], historical)
                 and historical_record["sha256"] == digest
                 and _size(historical_record) == size,
                 f"historical coefficient origin descriptor differs: {key}")
        if key != "origin_manifest":
            _require(historical_record == origin["file"][key],
                     f"historical coefficient descriptor differs from its manifest: {key}")
            _fields(reuse[key], {"record_count": 23320}, "literal archive record count")

    # Historical tmp paths describe the archived origin; only durable archive
    # files are opened. Existing type-050 matrices and factors are not inputs.
    expected_source = {
        "preparation_script": adapter, "basis_helper": helper,
        "resource_plan_script": "undecic-star-resource-plan.py",
        "census_script": "undecic-five-fano-census.py",
        "reference_preparation_script": "nonic-finite-star-prepare.py",
        "constructor_source": "undecic-wall-stream.cpp",
        "constructor_wrapper": "undecic-wall-stream.py",
    }
    _require(set(prep["source_file"]) == set(expected_source),
             "preparation source set differs")
    for key, filename in expected_source.items():
        item = prep["source_file"][key]
        _verify(item, work / filename, verify)
        if key != "preparation_script":
            origin_key = "preparation_script" if key == "basis_helper" else key
            _same_artifact(item, origin["source_file"][origin_key], f"frozen source {key}")
            _profile_artifact(item, common["source_file"][key], f"campaign source {key}")
        if filename in source_pin:
            _require(item["sha256"] == source_pin[filename], f"source pin differs: {filename}")
    input_mapping = {
        "resource_plan": work / "undecic-star-resource-plan.json",
        "census": work / "undecic-five-fano-census.json",
        "campaign_profile": work / "undecic-campaign-profile.json",
        "coefficient_origin_archive": archive_path,
        "coefficient_origin_manifest": paths["origin_manifest"],
        "coefficient_origin_binary": paths["origin_binary"],
        "coefficient_origin_json": paths["origin_json"],
    }
    _require(set(prep["input_file"]) == set(input_mapping), "preparation input set differs")
    for key, expected_path in input_mapping.items():
        item = prep["input_file"][key]
        _verify(item, expected_path, verify)
        if key in origin["input_file"]:
            parent = origin["input_file"][key]
            _profile_artifact(item, common["input_file"][key], f"campaign input {key}")
        elif key == "campaign_profile":
            _require(item["sha256"] == source_pin[expected_path.name],
                     "preparation campaign profile differs from accepted source")
            continue
        else:
            parent = reuse[{"coefficient_origin_archive": "archive",
                            "coefficient_origin_manifest": "origin_manifest",
                            "coefficient_origin_binary": "coefficient_binary",
                            "coefficient_origin_json": "coefficient_json"}[key]]
        _same_artifact(item, parent, f"preparation input {key}")
    resource = _read(input_mapping["resource_plan"])
    selected = [item for item in resource["orbit"] if item["type"] == case["type"]]
    _require(len(selected) == 1
             and prep["resource_plan_orbit"] == profile["resource_plan_orbit"] == selected[0],
             "preparation resource orbit differs from accepted plan")

    expected_file = {"coefficient_binary", "coefficient_json",
                     "source_mask", "row_mask", "column_mask"}
    _require(set(prep["file"]) == expected_file, "preparation artifact set differs")
    for key in expected_file:
        _verify(prep["file"][key], paths[key], verify)
    for key, path_key, count, record_format, size in (
        ("coefficient_binary", "origin_binary", 23320, "<QH", 233200),
        ("coefficient_json", "origin_json", 23320,
         "JSON literal mask/coefficient term, including zero", 1482803),
    ):
        item = prep["file"][key]
        _fields(item, {"record_count": count, "record_format": record_format,
                       "sha256": reuse[key]["sha256"]}, f"copied literal {key}")
        _require(_size(item) == size
                 and Path(paths[key]).read_bytes() == Path(paths[path_key]).read_bytes(),
                 f"literal coefficient copy differs: {key}")
    _fields(prep["file"]["coefficient_binary"], {"record_bytes": 10},
            "literal coefficient binary encoding")
    literal = _read(paths["coefficient_json"])
    _fields(literal, {
        "prime": case["prime"], "seed": case["seed"], "coordinate_count": 35,
        "coordinate_charges": charges, "degree": 11, "allowed_old_character": [0, 4681],
        "term_count_including_zero": 23320, "nonzero_term_count": 23223,
        "sampling": origin["sampling"], "python_version": reuse["inherited_python_version"],
    }, "literal coefficient JSON")
    _require(reuse["inherited_sampling"] == origin["sampling"]
             and len(literal["term"]) == 23320, "inherited coefficient provenance differs")
    for (mask, value), term in zip(
        struct.iter_unpack("<QH", Path(paths["coefficient_binary"]).read_bytes()), literal["term"]
    ):
        _fields(term, {"mask": mask, "coefficient": value}, "literal JSON/binary record")

    basis = {}
    for key, count in (("source_mask", case["source_dimension"]),
                       ("row_mask", case["rows"]), ("column_mask", case["cols"])):
        item = prep["file"][key]
        _fields(item, {"record_count": count, "record_format": "<Q", "record_bytes": 8},
                f"physical {key}")
        _require(_size(item) == 8 * count, f"physical {key} byte count differs")
        masks = [record[0] for record in struct.iter_unpack("<Q", Path(paths[key]).read_bytes())]
        previous = -1
        for mask in masks:
            _require(previous < mask < 1 << 35 and mask.bit_count() == 12,
                     f"physical {key} is not an ordered degree-12 basis")
            character = 0
            remaining = mask
            while remaining:
                bit = remaining & -remaining
                character ^= charges[bit.bit_length() - 1]
                remaining ^= bit
            _require(character in case["source_old_character"],
                     f"physical {key} has an incorrect old character")
            previous = mask
        basis[key] = masks
    coordinate_mask = 1 << case["star_coordinate"]
    _require(basis["row_mask"] == [mask for mask in basis["source_mask"] if mask & coordinate_mask]
             and basis["column_mask"] == [
                 mask for mask in basis["source_mask"] if not mask & coordinate_mask
             ],
             "physical bases are not the complete stable coordinate partition")
    _validate_incoming_witness(prep, literal, basis, case, charges)
    return prep


def validate_construction(mode, case, paths, prep, verify, source_pin, profile):
    """Authenticate a complete physical B or full symmetric D construction."""
    common = _case(case, profile, source_pin)
    _require(mode in ("B", "D"), "physical construction mode must be B or D")
    construction = _read(paths[f"{mode}_construction"])
    rows = case["rows"] if mode == "B" else case["cols"]
    _fields(construction, {
        "status": "exact physical pairing generated", "stage": "physical construction",
        "mode": mode, "ambient": 35, "ambient_dimension": 35,
        "source_degree": 12, "basis_degree": 12, "coefficient_degree": 11,
        "coordinate": case["star_coordinate"], "prime": case["prime"],
        "rows": rows, "columns": case["cols"],
        "row_count": rows, "column_count": case["cols"],
        "coefficient_records": 23320, "outside_row_basis": 0,
        "symmetry": "symmetric (source degree even)",
        "both_symmetric_entries_emitted": mode == "D",
        "pairing": "top(row wedge coefficient wedge column)",
        "basis_order": "literal input order",
        "basis_record_format": "little-endian packed <Q>",
        "coefficient_record_format": "little-endian packed <QH>",
        "record_format": "little-endian packed <IIH>",
    }, f"physical {mode} construction")

    parent = construction["preparation"]
    _verify(parent, paths["prep"], verify)
    _require(parent["sha256"] == _digest(paths["prep"])
             and parent["manifest"] == prep == _read(paths["prep"]),
             "construction preparation is not the retained validated manifest")
    _fields(parent, {"type": case["type"], "seed": case["seed"]},
            "construction preparation")
    _fields(prep, {
        "preparation_script_sha256": source_pin["undecic-campaign-prepare.py"],
        "basis_helper_sha256": source_pin["undecic-star-prepare.py"],
        "campaign_profile_sha256": source_pin["undecic-campaign-profile.json"],
    }, "separate preparation adapter and basis helper")

    names = ("undecic-wall-stream.cpp", "undecic-wall-stream.py",
             "undecic-star-prepare.py")
    original_names = ("nonic-wall-star-stream.cpp", "nonic-wall-D-stream.cpp")
    _sources(source_pin, (*names, *original_names, "undecic-campaign-prepare.py",
                          "undecic-campaign-profile.json"))
    source = {name: source_pin[name] for name in names}
    original = {name: source_pin[name] for name in original_names}
    _fields(construction, {"source_sha256": source,
                          "original_nonic_source_sha256": original},
            "physical constructor source")
    # The frozen constructor's flat field names its original preparation helper;
    # its embedded preparation manifest separately names the literal-copy adapter.
    _fields(construction, {
        "constructor_cpp_sha256": source["undecic-wall-stream.cpp"],
        "constructor_wrapper_sha256": source["undecic-wall-stream.py"],
        "preparation_script_sha256": source["undecic-star-prepare.py"],
    }, "physical constructor flat source")
    build = construction["build"]
    _fields(build, {
        "source_sha256": source, "original_nonic_source_sha256": original,
        "flags": ["-std=c++17", "-O3", "-DNDEBUG"],
    }, "physical constructor build")
    build_identity = {key: build[key] for key in
                      ("source_sha256", "original_nonic_source_sha256",
                       "compiler", "compiler_version", "flags")}
    build_hash = hashlib.sha256(json.dumps(build_identity, sort_keys=True).encode()).hexdigest()
    _require(build["cache_key_sha256"] == build_hash
             and Path(build["executable"]["path"]).name
             == f"undecic-wall-stream-{build_hash[:24]}",
             "physical constructor build identity differs")

    mapping = (
        ("row_basis", "row_mask" if mode == "B" else "column_mask", "row_basis_sha256"),
        ("column_basis", "column_mask", "column_basis_sha256"),
        ("coefficient", "coefficient_binary", "coefficient_sha256"),
    )
    _require(set(construction["input"]) == {key for key, _, _ in mapping},
             "physical constructor input set differs")
    for key, prep_key, flat_key in mapping:
        item = construction["input"][key]
        _verify(item, paths[prep_key], verify)
        _same_artifact(item, prep["file"][prep_key], f"physical {key}")
        _require(construction[flat_key] == item["sha256"],
                 f"physical constructor input hash differs: {key}")
        _fields(item, {"record_format": "<QH>" if key == "coefficient" else "<Q>"},
                f"physical {key} encoding")
    _require(construction["coefficient_sha256"] == case["coefficient_binary_sha256"],
             "physical constructor did not use the fixed literal coefficient")

    command = construction["command"]
    _require(type(command) is list and command, "missing constructor command")
    _verify(build["executable"], command[0], verify)
    expected_command = [
        command[0], "--mode", mode, "--ambient", "35",
        "--source-degree", "12", "--coefficient-degree", "11",
        "--coordinate", str(case["star_coordinate"]), "--prime", str(case["prime"]),
        "--row-basis", str(Path(paths[mapping[0][1]]).resolve()),
        "--column-basis", str(Path(paths["column_mask"]).resolve()),
        "--coeff", str(Path(paths["coefficient_binary"]).resolve()),
        "--output", str(Path(paths[mode]).resolve()),
    ]
    _require(command == expected_command, "physical constructor command differs")

    process = construction["process"]
    _fields(process, {"returncode": 0, "stop_reason": None,
                      "rss_budget_is_sampled_and_may_briefly_overshoot": True},
            "physical constructor completion")
    seconds = _number(process["process_limit_seconds"], "constructor time cap",
                      common["limit"]["stage_time_limit_seconds"])
    budget = _integer(process["process_peak_budget_bytes"], "constructor memory cap", 1)
    _require(seconds > 0 and budget <= common["limit"]["resident_cap_bytes"],
             "physical constructor resource cap differs")
    _number(process["elapsed_seconds"], "constructor elapsed time", seconds)
    _number(construction["seconds"], "native construction elapsed time", seconds)
    _require(_integer(process["observed_peak_rss_bytes"], "constructor peak RSS") < budget,
             "physical constructor reached its memory cap")
    _integer(process["rss_sample_count"], "constructor RSS sample count")
    _fields(process, {"rss_sampling_seconds": 0.05}, "constructor RSS sampling")

    coordinate_mask = 1 << case["star_coordinate"]
    counts = [0, 0, 0]
    for mask, value in struct.iter_unpack("<QH", Path(paths["coefficient_binary"]).read_bytes()):
        contains_coordinate = bool(mask & coordinate_mask)
        if contains_coordinate != (mode == "D"):
            counts[0] += 1
        elif value == 0:
            counts[1] += 1
        else:
            counts[2] += 1
    _require(sum(counts) == 23320, "literal physical coefficient record count differs")
    _fields(construction, dict(zip(
        ("coefficient_coordinate_filtered", "coefficient_selected_zero", "coefficient_used"),
        counts)), "physical coefficient partition")
    records = _integer(construction["nonzero_records"], "physical record count", 1)
    support_key = ("B_full_support_record_count" if mode == "B"
                   else "D_full_support_record_count_both_halves")
    support_limit = _integer(profile["resource_plan_orbit"][support_key],
                             "profile physical support bound", 1)
    resource = profile["resource"]
    _require(resource[f"{mode}_support_record_bound"] == support_limit
             and profile["resource_plan_orbit"][f"{mode}_triplet_max_bytes"] == 10 * support_limit
             and resource["stage"][f"construct-{mode.lower()}"]["new_normal_bytes"]
             == 10 * support_limit,
             "campaign physical support and output byte bounds disagree")
    _require(records <= support_limit <= rows * case["cols"]
             and (mode == "B" or records % 2 == 0),
             "physical record count exceeds dimensions or is not a full D")
    low = _integer(construction["minimum_row_degree"], "minimum physical row degree")
    high = _integer(construction["maximum_row_degree"], "maximum physical row degree")
    _require(low <= high <= case["cols"] and low * rows <= records <= high * rows,
             "physical row degree counts differ")
    output = construction["output"]
    _verify(output, paths[mode], verify)
    _fields(output, {"record_format": "<IIH>"}, "physical output encoding")
    _require(_same_path(construction["output_path"], paths[mode])
             and construction["output_sha256"] == output["sha256"]
             and _integer(construction["matrix_bytes"], "physical matrix byte count")
             == _size(output) == 10 * records <= 10 * support_limit,
             "physical output path, hash, or record byte count differs")
    return construction
