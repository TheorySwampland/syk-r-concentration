"""Metadata-only corrected translation; preserves the failed original adapter."""

import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
INDEX = HERE / "strong-quintic25-sl2-degree-ten-artifact/certificate-index.json"
PLAN = HERE / "strong-quintic25-sl2-degree-ten-plan.json"
OUTPUT = HERE / "strong-quintic25-sl2-degree-ten-audit-H-manifest-v2.json"
REVISION = HERE / "strong-quintic25-sl2-degree-ten-audit-adapter-revision-v2.json"
INDEX_SHA = "9ca492657a41426de3fdff84b1e18d5f1a96ee0ef03356853821c38124ebc7df"
PLAN_SHA = "cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549"


def bound_json(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError(f"Metadata binding mismatch: {path}")
    return json.loads(data)


def write_new(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")
    path.chmod(0o444)


index = bound_json(INDEX, INDEX_SHA)
plan = bound_json(PLAN, PLAN_SHA)
if index["subprocess_returncode"] != 0 or not index["complete_generator_success"]:
    raise RuntimeError("Author archive is not complete")
blocks = sorted(plan["block"], key=lambda row: row["spin"], reverse=True)
expected_spin = [spin for spin in range(75, -1, -1) if spin != 74]
if [row["spin"] for row in blocks] != expected_spin:
    raise RuntimeError("Frozen block order differs from the prescribed 75 spins")
names = [f"spin-{row['spin']:03d}-H.u32le" for row in blocks]
archived = index["artifact_sha256"]
if set(names) != {name for name in archived if name.endswith("-H.u32le")}:
    raise RuntimeError("Retained H metadata does not cover the prescribed blocks")
records = []
for row, name in zip(blocks, names, strict=True):
    width, order = row["raw_weight_dimension"], row["required_quotient_rank"]
    metadata = archived[name]
    if not isinstance(metadata, dict):
        raise RuntimeError(f"Archive metadata is not an object: {name}")
    digest = metadata["sha256"]
    if not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None:
        raise RuntimeError(f"Archive digest is not a canonical SHA-256 string: {name}")
    if type(width) is not int or type(order) is not int or min(width, order) <= 0:
        raise RuntimeError(f"Frozen shape is invalid: {name}")
    expected_bytes = 4 * width * order
    if type(metadata["bytes"]) is not int or metadata["bytes"] != expected_bytes:
        raise RuntimeError(f"Archive byte count differs from frozen shape: {name}")
    records.append({"spin": row["spin"], "shape": [width, order],
                    "path": str((INDEX.parent / name).relative_to(HERE)),
                    "sha256": digest})
manifest = {
    "plan_json_sha256": PLAN_SHA,
    "source_index": str(INDEX.relative_to(HERE)),
    "source_index_sha256": INDEX_SHA,
    "scope": "Metadata only: nested SHA-256 string and byte count validated against frozen shape; no H content or physical result read.",
    "H": records,
}
write_new(OUTPUT, manifest)
preserved_names = [
    "strong-quintic25-sl2-degree-ten-audit-manifest-adapter.py",
    "strong-quintic25-sl2-degree-ten-audit-H-manifest.json",
    "strong-quintic25-sl2-degree-ten-audit-execution.log",
    "strong-quintic25-sl2-degree-ten-audit-artifact/independent-result.json",
    "strong-quintic25-sl2-degree-ten-audit-stop.json",
]
revision = {
    "status": "PASS: all 75 metadata records validated; physical audit not yet invoked",
    "change": "Extract archived[name]['sha256'] instead of copying its enclosing object; validate digest type/format, all archive byte counts and frozen shapes/order.",
    "authorization": "Root expressly authorized metadata repair following prelaunch failure with zero physical verifier invocations.",
    "original_failure_preserved": {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in preserved_names},
    "frozen_reconstruction_changed": False,
    "physical_verifier_invocations_before_revision": 0,
    "manifest": OUTPUT.name,
    "manifest_sha256": hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
    "adapter_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "metadata_blocks_validated": len(records),
    "metadata_H_bytes": sum(4 * row["shape"][0] * row["shape"][1] for row in records),
    "source_index_sha256": INDEX_SHA,
    "plan_json_sha256": PLAN_SHA,
}
write_new(REVISION, revision)
print(json.dumps(revision, indent=2))
