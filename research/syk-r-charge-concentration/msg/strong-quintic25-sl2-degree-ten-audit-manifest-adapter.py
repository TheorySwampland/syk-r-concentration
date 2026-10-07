"""Metadata-only translation from the complete archive index to frozen H input."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
INDEX = HERE / "strong-quintic25-sl2-degree-ten-artifact/certificate-index.json"
PLAN = HERE / "strong-quintic25-sl2-degree-ten-plan.json"
OUTPUT = HERE / "strong-quintic25-sl2-degree-ten-audit-H-manifest.json"
INDEX_SHA = "9ca492657a41426de3fdff84b1e18d5f1a96ee0ef03356853821c38124ebc7df"
PLAN_SHA = "cbd0947c8e752f4792ac84b2354a8ec1e994dcd303cff0a4d3669631bdfc4549"


def bound_json(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError(f"Metadata binding mismatch: {path}")
    return json.loads(data)


index = bound_json(INDEX, INDEX_SHA)
plan = bound_json(PLAN, PLAN_SHA)
if index["subprocess_returncode"] != 0 or not index["complete_generator_success"]:
    raise RuntimeError("Author archive is not complete")
blocks = sorted(plan["block"], key=lambda row: row["spin"], reverse=True)
names = [f"spin-{row['spin']:03d}-H.u32le" for row in blocks]
archived = index["artifact_sha256"]
if len(blocks) != 75 or set(names) != {name for name in archived if name.endswith("-H.u32le")}:
    raise RuntimeError("Retained H metadata does not cover the prescribed blocks")
manifest = {
    "plan_json_sha256": PLAN_SHA,
    "source_index": str(INDEX.relative_to(HERE)),
    "source_index_sha256": INDEX_SHA,
    "scope": "Metadata only: path and hash from archive index; shape and descending order from frozen plan.",
    "H": [
        {
            "spin": row["spin"],
            "shape": [row["raw_weight_dimension"], row["required_quotient_rank"]],
            "path": str((INDEX.parent / name).relative_to(HERE)),
            "sha256": archived[name],
        }
        for row, name in zip(blocks, names, strict=True)
    ],
}
with OUTPUT.open("x") as stream:
    json.dump(manifest, stream, indent=2, sort_keys=True)
    stream.write("\n")
OUTPUT.chmod(0o444)
print(json.dumps({"manifest": str(OUTPUT), "sha256": hashlib.sha256(OUTPUT.read_bytes()).hexdigest(), "blocks": len(blocks)}))
