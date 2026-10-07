"""Complete post-reconstruction byte and determinant comparison, without arithmetic replay."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
AUTHOR = HERE / "strong-quintic25-sl2-degree-ten-artifact"
INDEPENDENT = HERE / "strong-quintic25-sl2-degree-ten-audit-artifact-v2"
OUTPUT = HERE / "strong-quintic25-sl2-degree-ten-audit-comparison.json"
INDEX_SHA = "9ca492657a41426de3fdff84b1e18d5f1a96ee0ef03356853821c38124ebc7df"
RESULT_SHA = "69249c2a931fc6df7ed9f5dd6dfd568513b507e73a337cdff6975f708df70641"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def bound_json(path, expected, expected_bytes=None):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == expected, f"JSON hash mismatch: {path}")
    if expected_bytes is not None:
        require(len(data) == expected_bytes, f"JSON byte count mismatch: {path}")
    return json.loads(data)


def compare_bytes(left, right, left_binding, right_binding, count):
    for path, binding in ((left, left_binding), (right, right_binding)):
        require(binding["bytes"] == count and path.stat().st_size == count,
                f"Gram triangle byte count mismatch: {path}")
    left_hash, right_hash = hashlib.sha256(), hashlib.sha256()
    compared = 0
    with left.open("rb") as author, right.open("rb") as independent:
        while chunk := author.read(4 * 1024 * 1024):
            other = independent.read(len(chunk))
            require(chunk == other, f"Gram triangle bytes differ at or after offset {compared}: {left.name}")
            left_hash.update(chunk)
            right_hash.update(other)
            compared += len(chunk)
        require(independent.read(1) == b"", f"Trailing independent Gram bytes: {right}")
    require(compared == count, f"Incomplete Gram byte comparison: {left.name}")
    require(left_hash.hexdigest() == left_binding["sha256"], f"Author Gram archive hash mismatch: {left}")
    require(right_hash.hexdigest() == right_binding["sha256"], f"Independent Gram archive hash mismatch: {right}")
    return left_hash.hexdigest()


require(not OUTPUT.exists(), "Comparison output already exists; refusing to replay")
index = bound_json(AUTHOR / "certificate-index.json", INDEX_SHA)
result = bound_json(INDEPENDENT / "independent-result.json", RESULT_SHA)
require(result["status"] == "PASS: all complete retained-H and physical Gram witnesses verified",
        "Independent physical reconstruction did not complete successfully")
blocks = result["block"]
require([row["spin"] for row in blocks] == [j for j in range(75, -1, -1) if j != 74],
        "Completed independent block order is incomplete")
record = {
    "status": "running post-reconstruction comparison",
    "started_utc": datetime.now(timezone.utc).isoformat(),
    "author_index_sha256": INDEX_SHA,
    "independent_result_sha256": RESULT_SHA,
    "comparison_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "Every archived upper-triangle byte, every determinant and every pivot row/value. No physical reconstruction or elimination is rerun.",
    "author_output_used_as_reconstruction_input": False,
    "block": [],
}


def save():
    OUTPUT.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")


save()
try:
    for independent in blocks:
        spin, order = independent["spin"], independent["order"]
        stem = f"spin-{spin:03d}"
        certificate_binding = index["artifact_sha256"][stem + ".json"]
        author = bound_json(AUTHOR / (stem + ".json"),
                            certificate_binding["sha256"], certificate_binding["bytes"])
        require(author["spin"] == spin and author["raw_weight_dimension"] == independent["width"]
                and author["required_quotient_rank"] == order, f"Block identity mismatch at spin {spin}")
        require(independent["nonsingular"] and independent["returncode"] == 0,
                f"Independent block is not successful at spin {spin}")
        count = 2 * order * (order + 1)
        author_name = stem + "-Gram-upper.u32le"
        independent_name = f"spin-{spin:02d}-gram-upper.bin"
        digest = compare_bytes(AUTHOR / author_name, INDEPENDENT / independent_name,
                               index["artifact_sha256"][author_name],
                               independent["artifact"]["-gram-upper.bin"], count)
        require(author["determinant_mod_65521"] == independent["determinant"] != 0,
                f"Determinant mismatch at spin {spin}")
        require(author["pivot_rows"] == independent["pivot_rows"],
                f"Pivot row record mismatch at spin {spin}")
        require(author["pivot_values"] == independent["pivots"],
                f"Raw pivot value record mismatch at spin {spin}")
        require(len(independent["pivots"]) == order, f"Incomplete pivot coverage at spin {spin}")
        record["block"].append({
            "spin": spin, "order": order, "triangle_bytes_compared": count,
            "triangle_sha256": digest, "determinant_mod_65521": independent["determinant"],
            "pivot_rows_and_values_compared": order,
            "author_certificate_sha256": certificate_binding["sha256"],
            "complete_triangle_bytes_equal": True,
            "determinant_equal": True, "pivot_rows_equal": True, "pivot_values_equal": True,
        })
        save()
    record.update({
        "status": "PASS: all 75 complete Gram triangles, determinants and pivot records agree",
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "total_blocks_compared": len(record["block"]),
        "total_Gram_triangle_bytes_compared": sum(row["triangle_bytes_compared"] for row in record["block"]),
        "total_pivot_rows_and_values_compared": sum(row["pivot_rows_and_values_compared"] for row in record["block"]),
        "independent_coverage": {
            "retained_H_entries_checked": result["total_H_entries_checked"],
            "raising_residual_entries_checked": sum(row["raising_residual_entries_checked"] for row in blocks),
            "image_entries_reconstructed": sum(row["image_entries_reconstructed"] for row in blocks),
            "complete_Gram_entries_reconstructed": result["total_Gram_entries_reconstructed"],
            "Gram_triangle_entries_retained": result["total_Gram_triangle_entries_retained"],
            "physical_rank_certified": result["physical_rank_certified"],
            "elapsed_seconds": result["elapsed_seconds"],
            "maximum_process_rss_bytes": max(row["max_rss_native"] for row in blocks),
        },
    })
    require(record["total_Gram_triangle_bytes_compared"] == 234913560,
            "Complete Gram triangle byte count differs from frozen coverage")
except BaseException as error:
    record["status"] = "STOPPED: " + str(error)
    record["stopped_utc"] = datetime.now(timezone.utc).isoformat()
    save()
    raise
save()
print(json.dumps({"status": record["status"], "report": str(OUTPUT),
                  "sha256": hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
                  "triangle_bytes_compared": record["total_Gram_triangle_bytes_compared"],
                  "pivot_pairs_compared": record["total_pivot_rows_and_values_compared"],
                  "independent_coverage": record["independent_coverage"]}, indent=2))
