"""Run one explicitly selected stage of the explicit-profile literal-coefficient undecic campaign.

--build-only prepares one immutable source/build receipt; it runs no case
preparation or matrix operation. Numerical stages never advance automatically.
Each stage reserves a durable exclusive marker, preserves failure artifacts,
and refuses a retry. Each selected profile is explicit; target rank is never assumed by a gate.
Closed raw artifacts must be restored at their recorded logical paths before use.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import struct
import sys
import tempfile

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
TIME_CAP, RSS_CAP, ARRAY_CAP = 300, 8 << 30, 3 << 30
RESERVE, TEXT_ALLOWANCE = 16 << 30, 64 << 20
PROFILE_FILE = "undecic-campaign-profile.json"
BUILD_FILE = "undecic-campaign-build-v2.json"
LABEL = ("230", "122", "131", "032", "113", "023", "041", "014", "005")
LITERAL = {
    "prime": 251, "seed": 202610200351211251,
    "coefficient_binary_sha256": "fb60c73694d36b7e4c0ce5dc2f006f72ce14844e87037bd70223ebc10d37e3f9",
    "coefficient_json_sha256": "4725b0f551f7319f6ba0bc37acc74d9915d132dd0317188bb4a22c355832a93a",
    "origin_manifest_sha256": "2ed9fb4190d52c3f24a50d27396cd73f1f1c9a9015ef0ee390d1479f616bfb06",
}
PIN = {
    "undecic-case-identity.py": "9901cd6eb7a0f7eaa34141fc3d3c8157c2af4a36ae7238a6ae1a50607b509936",
    "undecic-campaign-physical.py": "ce7684436589d1c244da9b759b62ce9156e0467939c5f49bb6c6feef64b75e38",
    "undecic-campaign-profile.json": "d1bea5cf80ac7a9ef19ac7e092c1ad043b8eab39b741d064f95d26bf19ccc648",
    "undecic-campaign-prepare.py": "40def97b1ed672999780aa2ce3f51befac9988de50c0a17ed03fb75b8515ea90",
    "undecic-pilot-140.py": "94bcbad03746ec51579ff0456d162ee7f0d740c532382554a51948ed476d2148",
    "undecic-pilot-140-physical.py": "d0e0a6c1e79d25f40f481b9a8e12aca2d9bbbe6f156417894c289dc3a877518b",
    "undecic-case-physical.py": "96a101bd6a6217f2707d9e859fe1829fff79be681225df020c19469d5456d08d",
    "undecic-pilot-case.py": "f7e3c1554d67eb7fb763c85eb9429f7bde3c3654d6672650143dbea3de9c78d9",
    "undecic-pilot-140-plan.md": "e17f91d6162152f2544f5c1d800dd5897fab65f992ed18a1c26b88c42a9125d0",
    "undecic-pilot-140-prepare.py": "d54e7094fb107ecc4046a451e4d437235e512a3d43c1c0503cea8de11b648193",
    "undecic-safe-backend.py": "b512adfacac5dcf7634a460c52bcf5ad5fc51e3dfec32810a83d65045accb1e2",
    "undecic-wall-safe-rank-engine.py": "6acf850a6c95fe477a3703702f41d8a380cbe84317355c46a4fb5239fa3bd564",
    "undecic-schur-capture-backend.py": "2d2af8321397515fdfa5c2b499ca00a7799115b55ee3486290efabea67864481",
    "undecic-wall-safe-capture-schur-engine.py": "66a913a678ecfde1b1ff7b6c547990be13bf84b261a2f85c7454eb526528d28f",
    "undecic-pluq-schur-capture-adapter.h": "47893a608e4d96ee460ff085d06235908524d0cb107fffed3a6ab89fcde69716",
    "undecic-wall-safe-capture-schur-engine.cpp": "e472915f33def7ef84e50c6ba7e58714532f9f557da2aadc9f231414f215244e",
    "undecic-star-prepare.py": "2519cad7ad4fb82ab46abe8dd525ae0de65a4fb74631eece8fd3087fc589ca07",
    "undecic-wall-stream.py": "23d25b36994aa491286489ef4816e36b5969127443e2437d2f861217147d09a9",
    "undecic-wall-stream.cpp": "9cce88f493547af162e02633c8899bb21cc6bed5073b58a5047f8565652ce76f",
    "nonic-wall-star-stream.cpp": "3080002288aa77b4dcc5a4fdd54c836f9d63913a8e3b2da797fc852c5c26958e",
    "nonic-wall-D-stream.cpp": "6d316f88a34a5e5942065b9f57ee154cb38a858c01b5472deaef0c66566f7c8f",
    "nonic-star-provenance.py": "3eca2c5b87ad11ea110654257bac69f03d913cabe18958bbefc7e6ac9fec8ac2",
    "nonic-star-provenance-engine.cpp": "d813edd849084be43ddd36d30296355a6a6eff6f44bed6a3d15109c91da79105",
    "nonic-retained-star-factor-check.py": "fa1843be2402c4b9d548bd2f79845f487e620a2fe07b2af317e42fa984ef904f",
    "nonic-pluq-safe-full-residual-engine.cpp": "827bfa6cfc09456cd2de54d1408f9e4abf97b553c8328e61b0663d191e156321",
    "nonic-pluq-safe-dense-residual-engine.cpp": "b4c61cf7c36f0f9b1fe6fa6a4bdd945806ced623e267285248eff8ce1890524e",
}
PREDECESSOR_BUILD_SHA256 = "603dd26f4254807bb3f4b92efec15854c2dfeea0510f409258c4d20df1056097"
STAGE = ("construct-b", "factor-b", "check-b", "solve", "check-x",
         "construct-d", "capture-s", "check-s", "check-s-factor")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def load(filename):
    require(digest(WORK / filename) == PIN[filename], f"frozen source changed: {filename}")
    spec = importlib.util.spec_from_file_location("case_" + filename.replace("-", "_"), WORK / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify(item, expected_path=None, hash_contents=True):
    source = Path(item["path"]).resolve()
    require(expected_path is None or source == Path(expected_path).resolve(),
            f"artifact path differs: {source}")
    count = item.get("byte_count", item.get("bytes"))
    require(type(count) is int and source.stat().st_size == count,
            f"artifact size differs: {source}")
    if hash_contents:
        require(digest(source) == item["sha256"], f"artifact SHA256 differs: {source}")
    return source


def read(path):
    return json.loads(Path(path).read_bytes())


def record(path):
    source = Path(path).resolve()
    return {"path": str(source), "sha256": digest(source), "byte_count": source.stat().st_size}


def descriptor(item):
    return {"path": str(Path(item["path"]).resolve()), "sha256": item["sha256"],
            "byte_count": item.get("byte_count", item.get("bytes"))}


def publish_once(path, value):
    with Path(path).open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    directory = os.open(Path(path).parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def fresh(*paths):
    require(len(paths) == len(set(map(str, paths))), "output paths are not distinct")
    for path in paths:
        require(not os.path.lexists(path), f"retained output blocks launch/retry: {path}")


def suffix(prefix, ending):
    return prefix.with_name(prefix.name + ending)


def case_data(profile):
    return {
        "label": profile["type_label"], "type": profile["type"],
        "rows": profile["row_count"], "cols": profile["column_count"],
        "free_size": profile["residual_dimension_if_full_row_rank"],
        "source_dimension": profile["source_dimension"],
        "source_old_character": profile["source_old_character"],
        "star_coordinate": profile["star_coordinate"],
        "incoming_dimension": profile["incoming_dimension"],
        "incoming_coordinate": profile["incoming_coordinate"], **LITERAL,
    }


def target(profile):
    case = case_data(profile)
    return {"B_rank": case["rows"], "S_rank": profile["expected_schur_rank_if_B_full_row_rank"],
            "wall_rank": profile["expected_wall_rank"], "raw_nullity": profile["expected_raw_nullity"]}


def resource_profile(profile):
    case, resource = case_data(profile), profile["resource"]
    m, n, h = case["rows"], case["cols"], case["free_size"]
    require(case["label"] in LABEL and n == m + h and m + n == case["source_dimension"],
            "profile dimensions differ")
    stage = resource["stage"]
    require(set(stage) == set(STAGE), "profile stage set differs")
    require(resource["preparation_raw_bytes"] + sum(value["new_normal_bytes"] for value in stage.values())
            == resource["complete_normal_raw_bytes"], "profile raw retention accounting differs")
    require(resource["initial_free_bytes"] == resource["complete_normal_raw_bytes"]
            + 10 * m * n + TEXT_ALLOWANCE + RESERVE, "profile initial free-space guard differs")
    arrays = {"B_or_factor": 4 * m * n, "X": 4 * m * h, "S_or_factor": 4 * h * h}
    require(max(arrays.values()) < ARRAY_CAP, "planned array exceeds the fixed cap")
    expected = {
        "construct-b": (10 * resource["B_support_record_bound"], 0),
        "factor-b": (4 * m * n, 0), "check-b": (4 * (m + n), 10 * m * n),
        "solve": (4 * m * h, 0), "check-x": (4 * n, 10 * m * h),
        "construct-d": (10 * resource["D_support_record_bound"], 0),
        "capture-s": (8 * h * h + 16 * h, 0),
        "check-s": (0, 10 * h * h), "check-s-factor": (0, 10 * h * h),
    }
    for name, (normal, residual) in expected.items():
        require(stage[name]["new_normal_bytes"] == normal
                and stage[name]["failed_residual_bytes"] == residual,
                f"profile stage byte count differs: {name}")
    schur_peak = (2 * arrays["X"] + arrays["S_or_factor"]
                  + 12 * resource["D_support_record_bound"] + ARRAY_CAP + TEXT_ALLOWANCE)
    require(schur_peak == resource["schur_peak_with_workspace_reserve_bytes"] < RSS_CAP,
            "profile Schur memory estimate differs")
    return {"profile": record(WORK / PROFILE_FILE), "case": case["label"],
            "array_bytes": arrays, **resource, "reserve_bytes": RESERVE,
            "metadata_allowance_bytes": TEXT_ALLOWANCE, "time_limit_seconds": TIME_CAP,
            "resident_byte_cap": RSS_CAP, "single_array_byte_cap": ARRAY_CAP}


def paths(profile):
    label = profile["type_label"]
    require(label in LABEL, "unknown fixed campaign profile")
    a, j = UNIT / f"tmp/undecic-pilot-{label}", WORK / f"undecic-pilot-{label}"
    require(a.resolve() == (UNIT / profile["output_prefix"]).resolve(),
            "selected profile output prefix differs")
    archive = WORK / "undecic-pilot-050-input"
    p = {"A": a, "J": j, "prep": suffix(a, "-manifest.json"),
         "build": WORK / BUILD_FILE, "admission": suffix(j, "-campaign-admission.json")}
    for name, ending in {
        "coefficient_binary": "-coefficient.bin", "coefficient_json": "-coefficient.json",
        "source_mask": "-source-mask.bin", "row_mask": "-row-mask.bin", "column_mask": "-column-mask.bin",
        "B": "-B.bin", "D": "-D.bin", "B_factor": "-B-factor.f32", "X": "-X.f32", "S": "-S.f32",
        "B_residual": "-B-factor-residual.bin", "X_residual": "-X-residual.bin",
        "S_residual": "-S-schur-residual.bin", "S_factor_residual": "-S-factor-residual.bin",
        "B_row_order": "-row-order.u32", "B_column_order": "-column-order.u32",
        "X_column_order": "-X-column-order.u32", "capture_prefix": "-S-capture",
    }.items():
        p[name] = suffix(a, ending)
    for name, ending in {
        "B_construction": "-B-construction.json", "D_construction": "-D-construction.json",
        "B_rank": "-B-rank.json", "B_identity": "-B-factor-identity.json", "B_certificate": "-B-certificate.json",
        "solve": "-solve.json", "X_identity": "-X-identity.json", "X_certificate": "-X-certificate.json",
        "capture": "-schur.json", "S_identity": "-S-schur-identity.json",
        "S_certificate": "-S-schur-certificate.json", "S_factor_identity": "-S-factor-identity.json",
        "S_factor_certificate": "-S-factor-certificate.json",
    }.items():
        p[name] = suffix(j, ending)
    p.update({name: archive / ending for name, ending in (
        ("origin_manifest", "manifest.json"), ("origin_binary", "coefficient.bin"),
        ("origin_json", "coefficient.json"), ("origin_archive", "archive.json"))})
    return p


def modules():
    return {name: load(filename) for name, filename in (
        ("backend", "undecic-safe-backend.py"), ("capture", "undecic-schur-capture-backend.py"),
        ("physical", "undecic-campaign-physical.py"), ("identity", "undecic-case-identity.py"),
        ("oracle", "nonic-star-provenance.py"), ("constructor", "undecic-wall-stream.py"))}


def accepted_140_metadata():
    """Bind closed predecessor evidence without reopening any retained raw array."""
    build_path = WORK / "undecic-pilot-140-build-v2.json"
    build_ref = record(build_path)
    require(build_ref["sha256"] == PREDECESSOR_BUILD_SHA256,
            "accepted predecessor source/build closure changed")
    predecessor_build = read(build_path)
    require(predecessor_build["source"]["undecic-pilot-140.py"]["sha256"]
            == PIN["undecic-pilot-140.py"], "predecessor runner source pin differs")
    records = {}
    for stem, stage in (("S-schur", "check-s"), ("S-factor", "check-s-factor")):
        path = WORK / f"undecic-pilot-140-{stem}-certificate.json"
        report = read(path)
        require(report["status"] == "accepted" and report["accepted"] is True
                and report["stage"] == stage and report["build_receipt"] == build_ref
                and report["case"] == predecessor_build["case"]
                and report["physical_S_identity_verified"] is True and report["failure"] is None
                and report["no_retry"] is True and report["no_refactor"] is True,
                "campaign requires both accepted 140 Schur gates")
        native_path = WORK / f"undecic-pilot-140-{stem}-identity.json"
        verify(report["native_result"], native_path)
        launch_path = WORK / f"undecic-pilot-140-{stage}-launch.json"
        completion_path = WORK / f"undecic-pilot-140-{stage}-stage.json"
        verify(report["launch"], launch_path)
        verify(report["stage_record"], completion_path)
        launch, completion, native = read(launch_path), read(completion_path), read(native_path)
        require(completion["status"] == "completed" and completion["accepted"] is True
                and completion["failure"] is None and completion["stage"] == stage
                and completion["build_receipt"] == launch["build_receipt"] == build_ref
                and completion["command"] == launch["command"]
                and launch["data"] == report["data"]
                and native["nonzero_residual_count"] == 0,
                "accepted predecessor launch/native/completion evidence differs")
        if stage == "check-s":
            require(native["status"] == "exact_star_schur_identity_verified",
                    "predecessor physical Schur identity was not accepted")
        else:
            rank = report["certified_S_rank"]
            require(type(rank) is int and 0 <= rank <= 15906
                    and report["exact_S_rank_certified"] is True
                    and native["status"] == "exact_factor_identity_verified"
                    and native["rank_certified_by_full_identity"] is True
                    and native["certified_rank"] == native["claimed_rank"] == rank
                    and report["physical_wall_rank"] == 34628 + rank
                    and report["physical_wall_nullity"] == 15907 - rank
                    and report["incoming_kernel_nullity_bound_consistent"] is True,
                    "predecessor exact rank or incoming-kernel consistency differs")
        records[stem] = {
            "certificate": record(path), "native_result": report["native_result"],
            "launch": report["launch"], "stage_record": report["stage_record"],
        }
    require(report["data"]["physical_S_gate"] == records["S-schur"]["certificate"],
            "predecessor saved-factor gate is not bound to the accepted physical Schur gate")
    return {"build_receipt": build_ref, "gate": records, "raw_array_read": False}


def case_admission(profile, p, build_ref, create=False):
    """Freeze accepted predecessor metadata separately for each explicit first stage."""
    material = {
        "status": "accepted_predecessor_metadata_bound_for_explicit_case",
        "case": case_data(profile), "profile": record(WORK / PROFILE_FILE),
        "build_receipt": build_ref, "accepted_140": accepted_140_metadata(),
        "raw_storage_contract": "required raw bytes must exist at their recorded logical paths before a stage",
        "archive_restoration_and_campaign_storage_admission": "external root policy; no automatic archive admission",
        "automatic_case_progression": False, "no_retry": True,
    }
    if create:
        publish_once(p["admission"], material)
    else:
        require(read(p["admission"]) == material,
                "case admission differs from current profile/build/predecessor metadata")
    return record(p["admission"])


def checker(dense):
    name = "nonic-retained-schur-minor-27-manifest.json" if dense else "nonic-pluq-safe-full-manifest.json"
    manifest_path = WORK / name
    manifest = read(manifest_path)
    cpp = "nonic-pluq-safe-dense-residual-engine.cpp" if dense else "nonic-pluq-safe-full-residual-engine.cpp"
    source = manifest["source"][str(WORK / cpp)] if dense else manifest["code"]["residual"]
    binary = manifest["binary"]["residual"]
    expected = ("dc84f226e136061a789e5e3494b9dc306ae2f3e2431a89948208e09c3fae5b38"
                if dense else "52e13029a7185d3edaa7fb95dda088cb4898a69428e86f4ec7e21199b8b3bfe2")
    require(source["sha256"] == PIN[cpp] and binary["sha256"] == expected,
            "retained independent checker identity differs")
    verify(source, WORK / cpp)
    verify(binary)
    if dense:
        verify(binary["receipt"])
        receipt = read(binary["receipt"]["path"])
        require(receipt["build_key_sha256"] == binary["build_key_sha256"]
                and receipt["binary"] == {key: binary[key] for key in ("path", "sha256", "bytes")},
                "dense checker receipt differs")
    return {"manifest": record(manifest_path), "source": source, "binary": binary}


def build_receipt(m, create=False):
    build_path = WORK / BUILD_FILE
    os.environ["TMPDIR"] = "/tmp"
    tempfile.tempdir = "/tmp"
    source = {name: record(WORK / name) for name in PIN}
    for name, item in source.items():
        require(item["sha256"] == PIN[name], f"source changed: {name}")
    source[Path(__file__).name] = record(__file__)
    profiles = read(WORK / PROFILE_FILE)
    require(profiles["schema"] == "undecic-campaign-profile-v1"
            and set(profiles["case"]) == set(LABEL), "fixed campaign profile set differs")
    common = profiles["common"]
    require(common["case_order"] == list(LABEL)
            and common["prime"] == LITERAL["prime"] and common["inherited_seed"] == LITERAL["seed"]
            and common["rng_called"] is False, "common literal profile differs")
    for key, origin in (("origin_manifest_sha256", "origin_manifest"),
                        ("coefficient_binary_sha256", "coefficient_binary"),
                        ("coefficient_json_sha256", "coefficient_json")):
        require(common["coefficient_origin"][origin]["sha256"] == LITERAL[key],
                "profile changes the archived literal coefficient")
    for key, value in (("array_cap_bytes", ARRAY_CAP), ("resident_cap_bytes", RSS_CAP),
                       ("stage_time_limit_seconds", TIME_CAP), ("workspace_reserve_bytes", ARRAY_CAP),
                       ("metadata_reserve_bytes", TEXT_ALLOWANCE), ("free_reserve_bytes", RESERVE)):
        require(common["limit"][key] == value, f"profile resource limit differs: {key}")
    b, c, oracle, constructor = m["backend"], m["capture"], m["oracle"], m["constructor"]
    rank_manifest, capture_manifest = b.build_manifest("rank"), c.build_manifest()
    if create:
        _, rank_binary = b.build_engine(rank_manifest)
        _, capture_binary = c.build_engine(capture_manifest)
    else:
        _, rank_binary = b.verify_cached_engine(rank_manifest)
        _, capture_binary = b.verify_cached_engine(capture_manifest)
    chain = oracle.toolchain()
    if create:
        oracle_binary = oracle.build(chain)
        _, constructor_build = constructor.build(constructor.source_provenance())
    else:
        prior = read(build_path)
        oracle_binary = prior["oracle"]["binary"]
        constructor_build = prior["constructor"]
        verify(oracle_binary)
        verify(oracle_binary["receipt"])
        verify(constructor_build["executable"])
    material = {
        "status": "source_and_build_receipt_no_case_computation",
        "source": source, "profile": {"file": record(WORK / PROFILE_FILE), "document": profiles},
        "resource": {label: resource_profile(profile) for label, profile in profiles["case"].items()},
        "target_not_assumed": {label: target(profile) for label, profile in profiles["case"].items()},
        "predecessor_gate": "accepted 140 metadata bound at each case first-stage admission; not required for build",
        "rank": {"manifest": rank_manifest, "binary": rank_binary},
        "capture": {"manifest": capture_manifest, "binary": capture_binary},
        "oracle": {"material": oracle.material(chain), "binary": oracle_binary},
        "constructor": constructor_build, "sparse_checker": checker(False), "dense_checker": checker(True),
        "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP, "single_array_byte_cap": ARRAY_CAP,
    }
    oracle_receipt = read(oracle_binary["receipt"]["path"])
    require(oracle_receipt["material"] == material["oracle"]["material"]
            and oracle_receipt["build_key_sha256"] == oracle_binary["build_key_sha256"],
            "independent oracle build receipt differs")
    if build_path.exists():
        require(read(build_path) == material, "immutable case build receipt differs from current sources")
    else:
        require(create, "run --build-only before launching a case stage")
        publish_once(build_path, material)
    return material, record(build_path)


def order_descriptor(path, order):
    require(all(type(value) is int for value in order) and sorted(order) == list(range(len(order))),
            "mathematical order is not a complete bijection")
    raw = struct.pack(f"<{len(order)}I", *order)
    return raw, {"path": str(path.resolve()), "sha256": hashlib.sha256(raw).hexdigest(),
                 "byte_count": len(raw), "format": "uint32-le"}


def star_plan(data, schur):
    m, n, h = data["rows"], data["cols"], data["free_size"]
    panel, tile = min(256, h), min(1024, h)
    sparse = data["D" if schur else "B"]
    z = sparse["byte_count"] // 10
    q = n if schur else m
    arrays = {
        "X_mapping": 4 * m * h, "S_mapping": 4 * h * h if schur else 0,
        "negative_X_uint16_tile": 2 * m * tile, "sparse_product_int64_tile": 8 * q * tile,
        "pivot_product_double_tile": 8 * m * tile if schur else 0,
        "X_transpose_double_panel": 8 * panel * m if schur else 0,
        "gemm_product_double_panel": 8 * panel * tile if schur else 0,
        "sparse_entry_capacity": 12 * z, "row_offset": 8 * (q + 1),
    }
    base = sum(arrays.values()) + 64 * (m + n) + (8 << 20)
    require(max(arrays.values()) < ARRAY_CAP and base + (1 << 30) < RSS_CAP
            and m * 250 * 250 < 1 << 53, "star checker resource plan exceeds a cap")
    return {"array_bytes": arrays, "base_bytes": base, "planned_peak_bytes": base + (1 << 30),
            "checked_entries": (h if schur else m) * h}


def stage_paths(p, stage):
    return {key: suffix(p["J"] if key in ("launch", "completion") else p["A"],
                        f"-{stage}-{ending}")
            for key, ending in (("launch", "launch.json"), ("completion", "stage.json"),
                                ("stdout", "stdout"), ("stderr", "stderr"))}


class Context:
    def __init__(self, profile, p, m, build, build_ref, admission_ref=None):
        self.profile, self.case, self.admission_ref = profile, case_data(profile), admission_ref
        self.p, self.m, self.build, self.build_ref = p, m, build, build_ref
        self.cache = {}
        self.prep = m["physical"].validate_preparation(self.case, p, verify, PIN, profile)

    def get(self, key, compute):
        if key not in self.cache:
            self.cache[key] = compute()
        return self.cache[key]

    def constructed(self, mode):
        return self.get(mode + "_construction", lambda: self.m["physical"].validate_construction(
            mode, self.case, self.p, self.prep, verify, PIN, self.profile))

    def rank(self):
        def compute():
            con = self.constructed("B")
            rank = read(self.p["B_rank"])
            b = self.m["backend"]
            factor = b.validate_parent(rank, self.build["rank"]["manifest"], self.build["rank"]["binary"])
            require(factor == self.p["B_factor"].resolve()
                    and (rank["rows"], rank["cols"], rank["prime"]) == (self.case["rows"], self.case["cols"], 251)
                    and type(rank["rank"]) is int and 0 <= rank["rank"] <= self.case["rows"]
                    and Path(rank["input_path"]).resolve() == self.p["B"].resolve()
                    and rank["input_sha256"] == con["output_sha256"],
                    "B candidate does not match the fixed physical matrix")
            expected = {"coefficient_seed": str(self.case["seed"]),
                        "constructor_sha256": PIN["undecic-wall-stream.cpp"],
                        **{key: con[key] for key in ("coefficient_sha256", "row_basis_sha256",
                                                    "column_basis_sha256")}}
            require(all(rank["metadata"].get(key) == value for key, value in expected.items()),
                    "B candidate coefficient/basis metadata differs")
            bounded_report(rank)
            return rank
        return self.get("rank", compute)

    def factor_data(self, schur=False):
        if not schur:
            rank = self.rank()
            _, row = order_descriptor(self.p["B_row_order"], rank["factorization"]["row_order"])
            _, col = order_descriptor(self.p["B_column_order"], rank["factorization"]["column_order"])
            return {"rows": self.case["rows"], "cols": self.case["cols"], "rank": rank["rank"],
                    "matrix": descriptor(self.constructed("B")["output"]),
                    "factor": descriptor(rank["factorization"]), "row_order": row, "column_order": col,
                    "minor_determinant": rank["minor"]["determinant_mod_prime"], "dense_source": False,
                    "preparation": record(self.p["prep"]), "construction": record(self.p["B_construction"]),
                    "candidate": record(self.p["B_rank"])}
        report, factor, artifacts = self.captured()
        return {"rows": self.case["free_size"], "cols": self.case["free_size"], "rank": report["residual_rank"],
                "matrix": descriptor(report["unfactored_matrix"]), "factor": descriptor(factor),
                "row_order": descriptor(artifacts["row_order"]), "column_order": descriptor(artifacts["column_order"]),
                "minor_determinant": report["minor"]["determinant_mod_prime"], "dense_source": True,
                "candidate": record(self.p["capture"]), "physical_S_gate": record(self.p["S_certificate"])}

    def gate(self, certificate_key, native_key, data, validator, residual_key, plan=None):
        certificate, native = read(self.p[certificate_key]), read(self.p[native_key])
        require(certificate["status"] == "accepted" and certificate["accepted"] is True
                and certificate["case"] == self.case and certificate["build_receipt"] == self.build_ref
                and certificate["campaign_admission"] == self.admission_ref
                and certificate["data"] == data and certificate["failure"] is None,
                f"required accepted gate differs: {certificate_key}")
        verify(certificate["native_result"], self.p[native_key])
        verify(certificate["launch"])
        verify(certificate["stage_record"])
        completion = read(certificate["stage_record"]["path"])
        launch = read(certificate["launch"]["path"])
        require(completion["status"] == "completed" and completion["failure"] is None
                and completion["build_receipt"] == launch["build_receipt"] == self.build_ref
                and completion["campaign_admission"] == launch["campaign_admission"] == self.admission_ref
                and launch["data"] == data and completion["command"] == launch["command"],
                "gate launch/completion provenance differs")
        args = (native, data, plan, self.p[residual_key], verify) if plan is not None else (
            native, data, self.p[residual_key], verify)
        require(validator(*args), f"retained complete identity is not accepted: {native_key}")
        return certificate, native

    def accepted_b(self):
        def compute():
            data = self.factor_data()
            result = self.gate("B_certificate", "B_identity", data,
                               self.m["identity"].validate_factor, "B_residual")
            require(result[0]["full_row_rank"] is True and data["rank"] == self.case["rows"],
                    "certified B is deficient; the direct star route stops before solve")
            return result
        return self.get("accepted_b", compute)

    def solved(self):
        def compute():
            self.accepted_b()
            solve = read(self.p["solve"])
            parent_path, parent_hash, parent, x = self.m["backend"].validate_solve(
                solve, self.build["rank"]["manifest"], self.build["rank"]["binary"])
            require(parent_path == self.p["B_rank"].resolve() and parent == self.rank()
                    and parent_hash == digest(self.p["B_rank"]) and x == self.p["X"].resolve()
                    and (solve["rows"], solve["cols"], solve["rank"], solve["kernel_dimension"])
                    == (self.case["rows"], self.case["cols"], self.case["rows"], self.case["free_size"]),
                    "saved X is not the solve of the accepted full-row B factor")
            bounded_report(solve)
            order_descriptor(self.p["X_column_order"], solve["kernel_column_order"])
            return solve
        return self.get("solve", compute)

    def star_data(self, schur=False):
        solve = self.solved()
        _, order = order_descriptor(self.p["X_column_order"], solve["kernel_column_order"])
        data = {"rows": self.case["rows"], "cols": self.case["cols"], "free_size": self.case["free_size"], "prime": 251,
                "B": descriptor(self.constructed("B")["output"]), "X": descriptor(solve["kernel_coefficient"]),
                "column_order": order, "layout": {"column_order_sha256": order["sha256"]},
                "accepted_B": record(self.p["B_certificate"]), "solve": record(self.p["solve"])}
        if schur:
            self.accepted_x()
            report, _, _ = self.captured()
            data.update({"D": descriptor(self.constructed("D")["output"]),
                         "S": descriptor(report["unfactored_matrix"]),
                         "accepted_X": record(self.p["X_certificate"]),
                         "D_construction": record(self.p["D_construction"]),
                         "capture": record(self.p["capture"]), "symmetry": "symmetric"})
        return data

    def accepted_x(self):
        def compute():
            data = self.star_data()
            verify(data["column_order"], self.p["X_column_order"])
            return self.gate("X_certificate", "X_identity", data, self.m["identity"].validate_x,
                             "X_residual", star_plan(data, False))
        return self.get("accepted_x", compute)

    def captured(self):
        def compute():
            self.accepted_x()
            construction = self.constructed("D")
            solve = self.solved()
            report = read(self.p["capture"])
            b, c = self.m["backend"], self.m["capture"]
            b.validate_provenance(report, "schur", self.build["capture"]["manifest"], self.build["capture"]["binary"])
            require(report["status"] == "candidate_physical_schur_with_saved_factor"
                    and report["native_status"] == "exact_physical_schur_rank"
                    and report["capture_contract"] == c.CONTRACT and report["single_factorization_capture"] is True
                    and report["rank_certified"] is False and report["schur_identity_certified"] is False
                    and (report["prime"], report["pivot_size"], report["residual_dimension"])
                    == (251, self.case["rows"], self.case["free_size"])
                    and type(report["residual_rank"]) is int and 0 <= report["residual_rank"] <= self.case["free_size"],
                    "Schur capture is not the fixed bounded candidate")
            bounded_report(report)
            for key, path_key in (("solve_certificate", "solve"), ("rank_certificate", "B_rank"),
                                  ("d_construction_certificate", "D_construction")):
                require(Path(report[key]).resolve() == self.p[path_key].resolve()
                        and report[key + "_sha256"] == digest(self.p[path_key]),
                        f"captured parent differs: {key}")
            require(report["physical_B_input_sha256"] == self.rank()["input_sha256"]
                    and report["x_sha256"] == solve["kernel_coefficient"]["sha256"]
                    and report["d_sha256"] == construction["output_sha256"]
                    and Path(report["d_input_path"]).resolve() == self.p["D"].resolve()
                    and report["coefficient_provenance"] == solve["coefficient_provenance"]
                    and Path(report["capture_prefix"]).resolve() == self.p["capture_prefix"].resolve(),
                    "captured physical inputs differ")
            verify(report["pluq_trace"], b.trace_path(self.p["capture"]))
            factor, artifacts = c.validate_capture(self.p["capture_prefix"], report, report["pluq_trace"])
            unfactored = c.validate_unfactored_matrix(report, self.p["S"])
            require(factor == report["factorization"] and artifacts == report["factor_capture"]
                    and unfactored == report["unfactored_matrix"], "capture artifacts differ from report")
            return report, factor, artifacts
        return self.get("capture", compute)

    def accepted_s(self):
        def compute():
            data = self.star_data(True)
            return self.gate("S_certificate", "S_identity", data, self.m["identity"].validate_schur,
                             "S_residual", star_plan(data, True))
        return self.get("accepted_s", compute)


def bounded_report(report):
    runtime = report["runtime"]
    require(runtime["returncode"] == 0 and 0 < runtime["process_limit_seconds"] <= TIME_CAP
            and 0 < runtime["process_peak_byte_cap"] <= RSS_CAP
            and report["peak_resident_bytes"] < RSS_CAP,
            "native stage did not complete within the fixed resource caps")


def sign(order):
    visited = [False] * len(order)
    cycles = 0
    for at in range(len(order)):
        if not visited[at]:
            cycles += 1
            while not visited[at]:
                visited[at] = True
                at = order[at]
    return -1 if (len(order) - cycles) % 2 else 1


def determinant_summary(ctx, native):
    report, factor, _ = ctx.captured()
    r, h, m = report["residual_rank"], ctx.case["free_size"], ctx.case["rows"]
    require(h - r >= ctx.case["incoming_dimension"],
            "checked Schur rank contradicts the validated nonzero incoming literal kernel witness")
    minor = native["ordered_pivot_minor_determinant_mod_prime"]
    natural = sign(factor["row_order"]) * sign(factor["column_order"]) * minor % 251 if r == h else 0
    b_minor = ctx.accepted_b()[1]["ordered_pivot_minor_determinant_mod_prime"]
    multiplier = (-1 if m % 2 else 1) * b_minor * b_minor % 251
    require(0 < minor < 251 and 0 < b_minor < 251,
            "independent ordered pivot determinant must be nonzero")
    s_rows, s_columns = factor["row_order"][:r], factor["column_order"][:r]
    require(report["minor"]["size"] == r and report["minor"]["row_index"] == s_rows
            and report["minor"]["column_index"] == s_columns
            and report["minor"]["determinant_mod_prime"] == minor,
            "candidate S minor differs from the independently checked ordered minor")
    b_rank, solve = ctx.rank(), ctx.solved()
    w = b_rank["factorization"]["row_order"]
    q = solve["kernel_column_order"]
    require(len(w) == m and w == b_rank["minor"]["row_index"]
            and q[:m] == b_rank["minor"]["column_index"],
            "actual B pivot order differs from the independently checked B minor")
    common = w + [m + index for index in q[:m]]
    wall_rows = common + [m + q[m + index] for index in s_rows]
    wall_columns = common + [m + q[m + index] for index in s_columns]
    wall_size = 2 * m + r
    require(len(wall_rows) == len(set(wall_rows)) == wall_size
            and len(wall_columns) == len(set(wall_columns)) == wall_size,
            "lifted wall minor order is not injective")
    wall_minor = multiplier * minor % 251
    candidate_wall = report["physical_minor"]
    require(candidate_wall["size"] == wall_size
            and candidate_wall["row_index"] == wall_rows
            and candidate_wall["column_index"] == wall_columns
            and candidate_wall["determinant_mod_prime"] == wall_minor,
            "candidate wall minor differs from the ordered block determinant identity")
    require(report["residual_determinant_mod_prime"] == natural
            and report["physical_wall_determinant_mod_prime"] == multiplier * natural % 251
            and report["physical_wall_rank"] == wall_size
            and report["residual_nullity"] == h - r,
            "independent pivots/order signs disagree with candidate natural determinants")
    return {"certified_S_rank": r, "physical_wall_rank": 2 * m + r,
            "physical_wall_nullity": h - r, "certified_S_determinant_mod_prime": natural,
            "physical_wall_determinant_mod_prime": multiplier * natural % 251,
            "physical_wall_determinant_multiplier": multiplier,
            "certified_B_ordered_pivot_minor_determinant_mod_prime": b_minor,
            "certified_S_ordered_minor": {
                "size": r, "index_base": 0, "row_index": s_rows, "column_index": s_columns,
                "order": "exact mathematical factorization order; no sorting",
                "determinant_mod_prime": minor,
                "determinant_source": "independent complete saved-factor identity pivot product",
                "row_order": descriptor(ctx.captured()[2]["row_order"]),
                "column_order": descriptor(ctx.captured()[2]["column_order"]),
            },
            "certified_physical_wall_ordered_minor": {
                "size": wall_size, "index_base": 0,
                "basis": "original star row basis followed by original star column basis",
                "row_index": wall_rows, "column_index": wall_columns,
                "order": "(B factor row order, actual B pivot columns, selected actual free columns)",
                "determinant_mod_prime": wall_minor,
                "determinant_multiplier": multiplier,
                "identity": "det Q[(W,P,I),(W,P,J)]=(-1)^m*det B[W,P]^2*det S[I,J]",
                "principal_minor_assumed": False,
            },
            "target_not_assumed": target(ctx.profile),
            "target_achieved": r == target(ctx.profile)["S_rank"] and h - r == target(ctx.profile)["raw_nullity"],
            "incoming_literal_witness": ctx.prep["incoming_literal_witness"],
            "incoming_witness_role": "optional literal incoming image and algebraic C wedge C=0; not a numerical rank gate",
            "incoming_kernel_nullity_lower_bound": ctx.case["incoming_dimension"],
            "incoming_kernel_nullity_bound_consistent": True,
            "full_wall_incoming_vector_numeric_gate_performed": False,
            "rank_identity": "rank([[0,B],[B^T,D]])=2*rank(B)+rank(S)",
            "determinant_identity": "det(wall)=(-1)^m*det(B_pivot)^2*det(S)"}


def disk_guard(profile, stage):
    resource = resource_profile(profile)
    position = STAGE.index(stage)
    stages = resource["stage"]
    remaining = sum(stages[key]["new_normal_bytes"] for key in STAGE[position:])
    future_residual = max(stages[key]["failed_residual_bytes"] for key in STAGE[position:])
    current = stages[stage]
    stage_minimum = RESERVE + TEXT_ALLOWANCE + current["new_normal_bytes"] + current["failed_residual_bytes"]
    required = RESERVE + TEXT_ALLOWANCE + remaining + future_residual
    if stage == "construct-b":
        required = max(required, resource["initial_free_bytes"])
    free = shutil.disk_usage(UNIT).free
    require(free >= required, f"free disk {free} is below this stage's future-artifact guard {required}")
    return {"free_bytes": free, "required_bytes": required, "reserve_bytes": RESERVE,
            "metadata_allowance_bytes": TEXT_ALLOWANCE,
            "stage_minimum_free_bytes": stage_minimum, "stage": current,
            "future_normal_raw_bytes": remaining, "one_future_failed_residual_bytes": future_residual,
            "complete_normal_raw_bytes": resource["complete_normal_raw_bytes"],
            "initial_complete_raw_plus_one_failure_guard": resource["initial_free_bytes"],
            "no_existing_raw_artifact_subtracted": True}


def stage_command(ctx, stage):
    p, build = ctx.p, ctx.build
    wrapper = lambda name: [sys.executable, str(WORK / name)]
    data, writes, extra, cert, residual, plan = {}, [], [], None, None, None
    if stage in ("construct-b", "construct-d"):
        mode = "B" if stage == "construct-b" else "D"
        if mode == "D":
            ctx.accepted_x()
        data = {"preparation": record(p["prep"]), "mode": mode,
                "coefficient": descriptor(ctx.prep["file"]["coefficient_binary"])}
        if mode == "D":
            data["accepted_X"] = record(p["X_certificate"])
        command = wrapper("undecic-wall-stream.py") + [
            "--mode", mode, "--coordinate", str(ctx.case["star_coordinate"]), "--row-basis", str(p["row_mask"] if mode == "B" else p["column_mask"]),
            "--column-basis", str(p["column_mask"]), "--coeff", str(p["coefficient_binary"]),
            "--output", str(p[mode]), "--prepare-manifest", str(p["prep"]), "--report", str(p[mode + "_construction"])]
        result, extra = p[mode + "_construction"], [p[mode]]
    elif stage == "factor-b":
        con = ctx.constructed("B")
        data = {"preparation": record(p["prep"]), "construction": record(p["B_construction"]),
                "B": descriptor(con["output"]), "rank_certified": False}
        command = wrapper("undecic-wall-safe-rank-engine.py") + [
            "--rows", str(ctx.case["rows"]), "--cols", str(ctx.case["cols"]), "--prime", "251",
            "--input", str(p["B"]), "--output", str(p["B_rank"]), "--factor-output", str(p["B_factor"]),
            "--seed", str(ctx.case["seed"]), "--source-sha256", PIN["undecic-wall-stream.cpp"],
            "--coefficient-sha256", con["coefficient_sha256"], "--row-basis-sha256", con["row_basis_sha256"],
            "--column-basis-sha256", con["column_basis_sha256"]]
        result, extra = p["B_rank"], [p["B_factor"], ctx.m["backend"].trace_path(p["B_rank"])]
    elif stage == "solve":
        ctx.accepted_b()
        data = {"accepted_B": record(p["B_certificate"]), "candidate": record(p["B_rank"])}
        command = wrapper("undecic-wall-safe-rank-engine.py") + [
            "--solve-certificate", str(p["B_rank"]), "--kernel-output", str(p["X"]), "--output", str(p["solve"])]
        result, extra = p["solve"], [p["X"]]
    elif stage == "capture-s":
        ctx.accepted_x()
        ctx.constructed("D")
        data = {"accepted_X": record(p["X_certificate"]), "solve": record(p["solve"]),
                "D_construction": record(p["D_construction"])}
        command = wrapper("undecic-wall-safe-capture-schur-engine.py") + [
            "--solve-certificate", str(p["solve"]), "--d-input", str(p["D"]),
            "--d-certificate", str(p["D_construction"]), "--matrix-output", str(p["S"]),
            "--output", str(p["capture"]), "--capture-prefix", str(p["capture_prefix"])]
        result = p["capture"]
        extra = [p["S"], ctx.m["backend"].trace_path(result), *ctx.m["capture"].capture_paths(p["capture_prefix"]).values()]
    elif stage in ("check-b", "check-s-factor"):
        schur = stage == "check-s-factor"
        if schur:
            ctx.accepted_s()
        data = ctx.factor_data(schur)
        result = p["S_factor_identity" if schur else "B_identity"]
        residual = p["S_factor_residual" if schur else "B_residual"]
        cert = p["S_factor_certificate" if schur else "B_certificate"]
        command = [build["dense_checker" if schur else "sparse_checker"]["binary"]["path"],
                   "--rows", str(data["rows"]), "--cols", str(data["cols"]), "--rank", str(data["rank"]), "--prime", "251",
                   "--factor-input", data["factor"]["path"], "--factor-format", "float32-le-row-major",
                   "--factor-sha256", data["factor"]["sha256"], "--input", data["matrix"]["path"],
                   "--input-sha256", data["matrix"]["sha256"], "--row-order", data["row_order"]["path"],
                   "--row-order-sha256", data["row_order"]["sha256"], "--column-order", data["column_order"]["path"],
                   "--column-order-sha256", data["column_order"]["sha256"]]
        if schur:
            command += ["--input-rows", str(data["rows"]), "--input-cols", str(data["cols"])]
        else:
            rank = ctx.rank()
            writes = [(p[key], order_descriptor(p[key], rank["factorization"][field])[0])
                      for key, field in (("B_row_order", "row_order"), ("B_column_order", "column_order"))]
    else:
        schur = stage == "check-s"
        data = ctx.star_data(schur)
        plan = star_plan(data, schur)
        result = p["S_identity" if schur else "X_identity"]
        residual = p["S_residual" if schur else "X_residual"]
        cert = p["S_certificate" if schur else "X_certificate"]
        command = [build["oracle"]["binary"]["path"], "--stage", "schur" if schur else "x",
                   "--rows", str(ctx.case["rows"]), "--cols", str(ctx.case["cols"]), "--prime", "251",
                   "--column-order", data["column_order"]["path"], "--column-order-sha256", data["column_order"]["sha256"],
                   "--x-input", data["X"]["path"], "--x-sha256", data["X"]["sha256"]]
        if schur:
            command += ["--d-input", data["D"]["path"], "--d-sha256", data["D"]["sha256"],
                        "--schur-input", data["S"]["path"], "--schur-sha256", data["S"]["sha256"], "--symmetry", "symmetric"]
        else:
            command += ["--input", data["B"]["path"], "--input-sha256", data["B"]["sha256"]]
            writes = [(p["X_column_order"], order_descriptor(p["X_column_order"], ctx.solved()["kernel_column_order"])[0])]
    if residual is not None:
        command += ["--row-panel", "256", "--column-tile", "1024", "--residual-output", str(residual), "--output", str(result)]
        extra.append(residual)
    return {"command": command, "data": data, "writes": writes, "extra": extra,
            "result": result, "certificate": cert, "residual": residual, "plan": plan}


def validate_completed(ctx, stage, spec, native):
    identity = ctx.m["identity"]
    if stage in ("construct-b", "construct-d"):
        ctx.constructed("B" if stage == "construct-b" else "D")
        return True, {"physical_construction_verified": True}
    if stage == "factor-b":
        rank = ctx.rank()
        return True, {"candidate_rank": rank["rank"], "exact_rank_certified": False}
    if stage == "solve":
        ctx.solved()
        return True, {"saved_solve_validated": True, "x_identity_verified": False}
    if stage == "capture-s":
        report, _, _ = ctx.captured()
        return True, {"candidate_rank": report["residual_rank"], "exact_rank_certified": False,
                      "physical_S_identity_verified": False}
    data = spec["data"]
    if stage in ("check-b", "check-s-factor"):
        accepted = identity.validate_factor(native, data, spec["residual"], verify)
        if stage == "check-b":
            return accepted, {"exact_rank_certified": accepted, "certified_rank": data["rank"] if accepted else None,
                              "full_row_rank": accepted and data["rank"] == ctx.case["rows"],
                              "direct_star_stopped": not accepted or data["rank"] != ctx.case["rows"]}
        summary = determinant_summary(ctx, native) if accepted else {}
        return accepted, {"exact_S_rank_certified": accepted, "physical_S_identity_verified": True, **summary}
    validator = identity.validate_schur if stage == "check-s" else identity.validate_x
    accepted = validator(native, data, spec["plan"], spec["residual"], verify)
    return accepted, {"physical_S_identity_verified" if stage == "check-s" else "x_identity_verified": accepted,
                      "exact_rank_certified": False}


def run_stage(profile, stage, p, m, build, build_ref):
    guard = stage_paths(p, stage)
    fresh(*guard.values())
    admission_ref = None
    if stage == "construct-b":
        fresh(p["admission"])
    else:
        admission_ref = case_admission(profile, p, build_ref)
    ctx = Context(profile, p, m, build, build_ref, admission_ref)
    spec = stage_command(ctx, stage)
    destinations = [spec["result"], *spec["extra"], *(path for path, _ in spec["writes"])]
    if spec["certificate"]:
        destinations.append(spec["certificate"])
    fresh(*destinations)
    disk = disk_guard(profile, stage)
    if stage == "construct-b":
        admission_ref = case_admission(profile, p, build_ref, create=True)
        ctx.admission_ref = admission_ref
    marker = {"status": "launch_reserved_no_retry", "created_utc": datetime.now(timezone.utc).isoformat(),
              "pid": os.getpid(), "stage": stage, "case": ctx.case, "build_receipt": build_ref,
              "campaign_admission": admission_ref,
              "command": spec["command"], "data": spec["data"], "resource_plan": spec["plan"],
              "disk": disk, "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP,
              "single_array_byte_cap": ARRAY_CAP, "no_retry": True}
    publish_once(guard["launch"], marker)
    execution = native = failure = None
    accepted, summary = False, {}
    try:
        for path, raw in spec["writes"]:
            with path.open("xb") as stream:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
        execution = m["oracle"].helper.bounded_run(spec["command"], guard)
        native = read(spec["result"])
        accepted, summary = validate_completed(ctx, stage, spec, native)
        verify(build_ref, p["build"])
        for item in build["source"].values():
            verify(item)
        for binary in (build["rank"]["binary"], build["capture"]["binary"], build["oracle"]["binary"],
                       build["constructor"]["executable"], build["sparse_checker"]["binary"], build["dense_checker"]["binary"]):
            verify(binary)
        for path, raw in spec["writes"]:
            require(path.read_bytes() == raw, "retained stage order bytes changed")
    except Exception as error:
        failure, accepted = str(error), False
    retained = {"native_result": record(spec["result"])} if spec["result"].exists() else {}
    for key in ("stdout", "stderr"):
        if guard[key].exists():
            retained[key] = record(guard[key])
    if spec["residual"] is not None and spec["residual"].exists():
        retained["complete_residual_stream"] = record(spec["residual"])
    completion = {"status": "completed" if failure is None else "incomplete_or_invalid",
                  "stage": stage, "case": ctx.case, "build_receipt": build_ref,
                  "campaign_admission": admission_ref,
                  "launch": record(guard["launch"]), "command": spec["command"],
                  "execution": execution, "failure": failure, "accepted": accepted,
                  "retained_artifact": retained, "no_retry": True, **summary}
    publish_once(guard["completion"], completion)
    if spec["certificate"] is not None:
        publish_once(spec["certificate"], {
            "status": "accepted" if accepted else "not_accepted", "accepted": accepted,
            "stage": stage, "case": ctx.case, "build_receipt": build_ref,
            "campaign_admission": admission_ref, "data": spec["data"],
            "native_result": retained.get("native_result"), "launch": record(guard["launch"]),
            "stage_record": record(guard["completion"]), "failure": failure,
            "no_retry": True, "no_refactor": True, **summary,
        })
    print(json.dumps({"stage": stage, "accepted": accepted, "stage_record": record(guard["completion"]),
                      "certificate": record(spec["certificate"]) if spec["certificate"] else None,
                      "failure": failure, **summary}, indent=2))
    if not accepted:
        raise RuntimeError(failure or "complete independent identity was not accepted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=LABEL)
    parser.add_argument("--build-only", action="store_true")
    parser.add_argument("--stage", choices=STAGE)
    args = parser.parse_args()
    require(args.build_only != (args.stage is not None), "choose --build-only or one --stage")
    require(args.case is None if args.build_only else args.case is not None,
            "build once without --case; a numerical stage requires one explicit --case")
    m = modules()
    build, ref = build_receipt(m, create=args.build_only)
    if args.build_only:
        print(json.dumps({"status": "shared_source_and_build_ready_no_case_computation", "case": list(LABEL),
                          "build_receipt": ref, "stage": list(STAGE)}, indent=2))
    else:
        profile = build["profile"]["document"]["case"][args.case]
        run_stage(profile, args.stage, paths(profile), m, build, ref)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, RuntimeError) as error:
        raise SystemExit(f"undecic-campaign: {error}") from error
