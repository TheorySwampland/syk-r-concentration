"""Bind a completed septic author run to a minimal independent H manifest.

This reads completed author metadata, not physical matrix entries. The separate
independent wrapper hashes and reads each original highest bank in place.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
AUTHOR = HERE / "strong-septic27-sl2-degree-ten-artifact"
OUTPUT = HERE / "strong-septic27-sl2-degree-ten-independent-H-manifest.json"
BUILD = HERE / "strong-septic27-sl2-degree-ten-independent-build.json"
BUILD_SHA256 = "c9ce4b4bd48e92871e47672f7d369422dcd89437b14410b4d31a0ff31da57f8b"
COEFFICIENT_TEXT_SHA256 = "95ad9bda2359660bfcdb360b271d26a6cdfcb12054ef847bcf222782b2111798"
COEFFICIENT_VECTOR_SHA256 = "774d71596a41d574670bbd49395d9a48eac0f40bfd602ac4e7fb164cc64dc327"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def snapshot(path: Path) -> tuple[dict, str, int]:
    payload = path.read_bytes()
    value = json.loads(payload)
    require(type(value) is dict, "Expected a metadata object: " + str(path))
    return value, hashlib.sha256(payload).hexdigest(), len(payload)


def main() -> None:
    require(not OUTPUT.exists(), "Refusing an existing handoff manifest")
    execution, execution_hash, _ = snapshot(AUTHOR / "execution.json")
    require(type(execution["returncode"]) is int and execution["returncode"] == 0,
            "Author execution did not complete successfully")
    require(execution["binding_after_execution"] == execution["binding"],
            "Author bindings changed during execution")
    require(execution["binding"]["msg/strong-septic27-sl2-candidate-artifact/coefficient.txt"]
            == COEFFICIENT_TEXT_SHA256, "Author coefficient differs")

    def author_metadata(name: str) -> dict:
        value, digest, length = snapshot(AUTHOR / name)
        require(execution["artifact"][name] == {"bytes": length, "sha256": digest},
                "Completed author metadata binding differs: " + name)
        return value

    certificate = author_metadata("generator-certificate.json")
    require(certificate["status"] == "all-required-determinants-nonzero"
            and certificate["error"] == "" and certificate["completed_blocks"] == 85
            and certificate["certified_physical_rank_lower_bound"] == 8433360
            and certificate["required_physical_rank"] == 8433360
            and certificate["prime"] == 65521, "Author certificate is incomplete")
    built, built_hash, _ = snapshot(BUILD)
    require(built_hash == BUILD_SHA256 and built["status"] == "BUILD_CONTRACT_PASS",
            "Independent static character/build binding differs")
    blocks = built["character"]["block"]
    spins = [85, *range(83, -1, -1)]
    require([block["spin"] for block in blocks] == spins, "Independent spin coverage differs")
    require(certificate["block_record"] == [f"spin-{spin:03d}.json" for spin in spins],
            "Author block coverage differs")
    banks = []
    for block in blocks:
        spin, width, order = block["spin"], block["w_j"], block["n_j"]
        detail = author_metadata(f"spin-{spin:03d}.json")
        require(detail["spin"] == spin and detail["raw_weight_dimension"] == width
                and detail["required_quotient_rank"] == order and detail["candidate_count"] == order
                and detail["rank_certified"] == order and detail["first_zero_pivot_column"] == -1
                and type(detail["determinant_mod_65521"]) is int
                and 0 < detail["determinant_mod_65521"] < 65521,
                "Author block is not fully successful")
        require(all(detail[key] is True for key in (
            "highest_weight_all_entries_checked", "physical_kernel_symmetry_checked", "Gram_symmetry_checked"
        )), "Author block checks are incomplete")
        name = f"spin-{spin:03d}-H.u32le"
        retained = execution["artifact"][name]
        require(retained["bytes"] == 4 * width * order == (AUTHOR / name).stat().st_size,
                "Retained highest-bank size differs")
        digest = retained["sha256"]
        require(type(digest) is str and len(digest) == 64
                and all(char in "0123456789abcdef" for char in digest), "Invalid bank digest")
        banks.append({"spin": spin, "path": str((AUTHOR / name).relative_to(HERE)),
                      "shape": [width, order], **retained})
    require(sum(bank["bytes"] for bank in banks) == 56166271292, "Complete bank length differs")
    manifest = {
        "schema": "septic27-degree-ten-retained-H-v1", "prime": 65521,
        "coefficient_text_sha256": COEFFICIENT_TEXT_SHA256,
        "coefficient_vector_sha256": COEFFICIENT_VECTOR_SHA256,
        "author_execution": {"path": str((AUTHOR / "execution.json").relative_to(HERE)),
                             "sha256": execution_hash, "status": "FULL_PASS"},
        "ordering": {"storage": "column-major uint32 little-endian",
                     "rows": "lexicographic increasing ten-tuples with index sum 130-spin"},
        "H": banks,
    }
    payload = (json.dumps(manifest, indent=2) + "\n").encode()
    with OUTPUT.open("xb") as stream:
        stream.write(payload)
    print(json.dumps({"manifest": str(OUTPUT), "sha256": hashlib.sha256(payload).hexdigest(),
                      "banks": len(banks), "bank_bytes": sum(bank["bytes"] for bank in banks),
                      "author_status": "FULL_PASS"}), flush=True)


if __name__ == "__main__":
    main()
