"""Source closure and artifact validation for the separate Schur capture entry."""

import hashlib
import importlib.util
from pathlib import Path
import struct
import sys

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
CONTRACT = "undecic-safe-schur-factor-capture-v1"
CLOSED_HELPER_SHA256 = "b512adfacac5dcf7634a460c52bcf5ad5fc51e3dfec32810a83d65045accb1e2"
CLOSED_SCHUR_WRAPPER_SHA256 = "eb2fcd3f49c39d02a2d7d95a73e8cd31faa1650096519e7074416b0f102396fc"
NEW_SOURCE = (
    "undecic-pluq-schur-capture-adapter.h",
    "undecic-wall-safe-capture-schur-engine.cpp",
    "undecic-wall-safe-capture-schur-engine.py",
    "undecic-schur-capture-backend.py",
)
SUFFIX = {
    "factor": ".factor.f32",
    "row_lapack": ".row-lapack.u32",
    "column_lapack": ".column-lapack.u32",
    "row_order": ".row-order.u32",
    "column_order": ".column-order.u32",
    "capture": ".capture.json",
}


def file_sha256(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


if file_sha256(WORK / "undecic-safe-backend.py") != CLOSED_HELPER_SHA256:
    raise RuntimeError("the closed safe build/provenance helper changed")
backend = load_module("undecic_capture_closed_backend", WORK / "undecic-safe-backend.py")


def closed_schur_wrapper():
    source = WORK / "undecic-wall-safe-schur-engine.py"
    backend.require(file_sha256(source) == CLOSED_SCHUR_WRAPPER_SHA256,
                    "the closed safe Schur wrapper changed")
    return load_module("undecic_capture_closed_schur", source)


def build_manifest():
    """Extend the closed Schur closure without changing any parent rank key."""
    original = backend.build_manifest("schur")
    material = {key: value for key, value in original.items() if key != "cache_key_sha256"}
    code = dict(original["code"])
    for name in NEW_SOURCE:
        code[name] = backend.record(WORK / name)
    material.update({
        "kind": "capture-schur",
        "code": code,
        "capture_contract": CONTRACT,
        "parent_schur_cache_key_sha256": original["cache_key_sha256"],
        "capture_entry": "FFPACK::PLUQ_undecic_capture_safe_st",
        "factor_capture": "after the one completed unique safe PLUQ; no second factorization",
    })
    return {**material, "cache_key_sha256": backend.canonical_hash(material)}


def build_engine(manifest):
    # The closed builder derives the source and /tmp cache names from kind.
    # Its postcompile check sees the extended code closure above.
    return backend.build_engine(manifest)


def allowed_output(path):
    resolved = Path(path).resolve()
    backend.require(any(resolved.is_relative_to(root)
                        for root in (UNIT.resolve(), Path("/tmp").resolve())),
                    "capture output must be inside this research unit or /tmp")
    return resolved


def capture_paths(prefix):
    prefix = allowed_output(prefix)
    return {name: prefix.with_name(prefix.name + suffix) for name, suffix in SUFFIX.items()}


def read_u32(item, expected_path, count, permutation=False):
    backend.require(Path(item["path"]).resolve() == expected_path.resolve()
                    and item["format"] == "uint32-le"
                    and item["byte_count"] == 4 * count
                    and item["count"] == count and item["index_base"] == 0,
                    "captured permutation path, format or length is invalid")
    source = backend.verify_artifact(item)
    values = [entry[0] for entry in struct.iter_unpack("<I", source.read_bytes())]
    backend.require(len(values) == count and all(value < count for value in values),
                    "captured permutation has an out-of-range index")
    if permutation:
        backend.require(sorted(values) == list(range(count)),
                        "captured mathematical order is not bijective")
    return values


def decode_lapack(values):
    # Same documented gather conversion as LAPACKPerm2MathPerm: apply the
    # complete ordered transposition sequence to the identity list.
    order = list(range(len(values)))
    for index, pivot in enumerate(values):
        order[index], order[pivot] = order[pivot], order[index]
    return order


def validate_capture(prefix, native_report, trace_record):
    paths = capture_paths(prefix)
    capture_record = backend.record(paths["capture"])
    capture, _ = backend.read_json(paths["capture"])
    size = backend.checked_integer(native_report["residual_dimension"], "Schur dimension", True)
    rank = backend.checked_integer(native_report["residual_rank"], "Schur candidate rank")
    backend.require(rank <= size, "Schur candidate rank exceeds its dimension")
    expected = {
        "status": "complete_safe_schur_factor_capture",
        "entry_function": "FFPACK::_PLUQ_nonic_safe_st",
        "adapter_function": "FFPACK::PLUQ_undecic_capture_safe_st",
        "local_pluq_sha256": backend.LOCAL_PLUQ_SHA256,
        "prime": 251, "entry_bytes": 4,
        "rows": size, "cols": size, "leading_dimension": size, "rank": rank,
    }
    backend.require(all(capture.get(key) == value for key, value in expected.items()),
                    "capture certificate disagrees with the completed Schur PLUQ")
    backend.validate_trace(trace_record, size, size, rank)
    factor = capture["factor"]
    backend.require(Path(factor["path"]).resolve() == paths["factor"].resolve()
                    and factor["rows"] == factor["cols"] == size
                    and factor["format"] == "float32-le-row-major"
                    and factor["byte_count"] == 4 * size * size <= backend.ARRAY_CAP,
                    "captured factor path, format or dimensions are invalid")
    backend.verify_artifact(factor)
    orders = {
        name: read_u32(capture[name], paths[name], size, name.endswith("_order"))
        for name in ("row_lapack", "column_lapack", "row_order", "column_order")
    }
    backend.require(decode_lapack(orders["row_lapack"]) == orders["row_order"]
                    and decode_lapack(orders["column_lapack"]) == orders["column_order"],
                    "captured raw and decoded full permutations disagree")
    minor = native_report["minor"]
    backend.require(minor["size"] == rank
                    and minor["row_index"] == orders["row_order"][:rank]
                    and minor["column_index"] == orders["column_order"][:rank]
                    and minor["order"] == "factorization_order_not_sorted",
                    "captured factor order differs from the Schur ordered minor")
    factorization = {
        **factor, **orders,
        "rank": rank,
        "diagonal_convention": "unit L; stored U diagonal",
        "capture_certificate": capture_record["path"],
        "capture_certificate_sha256": capture_record["sha256"],
    }
    artifacts = {"certificate": capture_record, **{name: capture[name] for name in SUFFIX if name != "capture"}}
    return factorization, artifacts


def validate_unfactored_matrix(report, expected_path):
    item = report["matrix"]
    size = report["residual_dimension"]
    backend.require(Path(item["path"]).resolve() == expected_path.resolve()
                    and item["format"] == "float32-le-row-major"
                    and item["byte_count"] == 4 * size * size <= backend.ARRAY_CAP,
                    "retained unfactored Schur array has an invalid path, shape or format")
    backend.verify_artifact(item)
    return {**item, "rows": size, "cols": size,
            "meaning": "S retained before the one in-place safe PLUQ"}
