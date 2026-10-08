# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Independent reconstruction of one fixed septic's degree-three incoming map.

Run with uv run <this-file> <new-output-directory>.  No author code is imported
or executed.  No map out of exterior degree ten is constructed.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import platform
import struct
import sys
import time
from pathlib import Path

import numpy as np

P = 65521
HERE = Path(__file__).resolve().parent
UNIT = HERE.parent
AUTHOR = HERE / "strong-septic27-sl2-candidate-artifact"
EXECUTION_SHA = "7f09782d98a710d92715e250cf480e4f4fa30cc0b02312ceb736d4b954ed2710"
SOURCE_SHA = {
    "msg/strong-septic27-sl2-candidate.cpp": "ee9c4c6fe808de92bf19ba9a26d1b6f83fb9b4ad266ce178a4a02a2901d95631",
    "msg/strong-septic27-sl2-candidate.md": "fec1932dfd4c7919bddb808422a61a3291697a3af3f092d7ae2114759127580b",
    "msg/strong-quintic25-sl2-degree-ten-shake.hpp": "ecf1dfde5153ce982251a82f98e734ccc29bad162c6ffea7acc2a2b443338210",
    "msg/strong-septic27-sl2-candidate-preflight-review.md": "9b064ba8f46a7ab522b2c54debae1970ac8c92d93ede29bf8240980426457afd",
    "work/strong-septic27-sl2-candidate-build/generator": "2a96084666da638d5eb1426de3dca20fb416ac5a161ffd4c7bde6e71f8ec18aa",
}
COEFFICIENT_SEED = b"syk-r-charge-concentration/strong-septic27/c7-invariant-v1\0"
HIGHEST_SEED = b"syk-r-charge-concentration/strong-septic27/d3-highest-v1\0"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def u32_bytes(values: np.ndarray) -> bytes:
    return np.asarray(values, dtype="<u4").tobytes(order="C")


def read_u32(name: str) -> np.ndarray:
    data = (AUTHOR / name).read_bytes()
    require(len(data) % 4 == 0, f"Unaligned array: {name}")
    return np.frombuffer(data, dtype="<u4").astype(np.int64)


def seed(data: bytes, length: int) -> np.ndarray:
    raw = hashlib.shake_256(data).digest(2 * length)
    return np.frombuffer(raw, dtype="<u2").astype(np.int64) % P


def masks(tuples: list[tuple[int, ...]]) -> np.ndarray:
    return np.array([sum(1 << i for i in t) for t in tuples], dtype=np.int64)


def weight_bank(degree: int, weights: set[int]) -> dict[int, list[tuple[int, ...]]]:
    result: dict[int, list[tuple[int, ...]]] = {j: [] for j in weights}
    for t in itertools.combinations(range(27), degree):
        j = 13 * degree - sum(t)
        if j in result:
            result[j].append(t)
    return result


class DirectOperator:
    """Source-oriented derivation; moving an index by one creates no crossing."""

    def __init__(self, source: list[tuple[int, ...]], target: list[tuple[int, ...]], step: int):
        require(step in (-1, 1), "Invalid operator step")
        target_index = {t: r for r, t in enumerate(target)}
        require(len(target_index) == len(target), "Duplicate target tuple")
        rows, columns, factors = [], [], []
        for column, t in enumerate(source):
            for position, i in enumerate(t):
                moved = i + step
                if moved < 0 or moved > 26 or moved in t:
                    continue
                destination = t[:position] + (moved,) + t[position + 1 :]
                require(destination == tuple(sorted(destination)), "Unexpected exterior crossing")
                rows.append(target_index[destination])
                columns.append(column)
                factors.append(i if step == -1 else 26 - i)
        self.rows = np.array(rows, dtype=np.int64)
        self.columns = np.array(columns, dtype=np.int64)
        self.factors = np.array(factors, dtype=np.int64)
        self.target_size = len(target)
        self.source_size = len(source)

    def apply(self, vector: np.ndarray) -> np.ndarray:
        require(vector.shape == (self.source_size,), "Operator shape mismatch")
        result = np.zeros(self.target_size, dtype=np.int64)
        np.add.at(result, self.rows, self.factors * vector[self.columns])
        return result % P


def spectral_project(
    vector: np.ndarray, raising: DirectOperator, lowering: DirectOperator, j: int, top: int
) -> np.ndarray:
    """Product in FE, distinct from the author's alternating F^a E^a sum."""
    result = vector.copy()
    for ell in range(j + 1, top + 1):
        denominator = (ell - j) * (ell + j + 1)
        require(0 < denominator < P, "Nonunit spectral denominator")
        result = (result - pow(denominator, -1, P) * lowering.apply(raising.apply(result))) % P
    require(not np.any(raising.apply(result)), f"Highest equation failed at spin {j}")
    return result


def subset_sum_character(degree: int) -> list[int]:
    # Independent exact subset DP; Python integers avoid any machine overflow.
    count = [[0] * (26 * degree + 1) for _ in range(degree + 1)]
    count[0][0] = 1
    for index in range(27):
        for k in range(min(degree, index + 1), 0, -1):
            for total in range(index, 26 * degree + 1):
                count[k][total] += count[k - 1][total - index]
    require(sum(count[degree]) == math.comb(27, degree), "Character total mismatch")
    return count[degree]


def bit_parity(values: np.ndarray) -> np.ndarray:
    value = values.copy()
    for shift in (16, 8, 4, 2, 1):
        value ^= value >> shift
    return value & 1


def literal_image(
    coefficient_masks: np.ndarray,
    coefficient: np.ndarray,
    triples: list[tuple[int, ...]],
    highest: np.ndarray,
    target_count: int,
) -> tuple[np.ndarray, np.ndarray]:
    # Enumerate exactly the possible support unions, including those with zero
    # coefficients. Coordinates outside their union are identically zero.
    terms = []
    for t in triples:
        input_mask = sum(1 << i for i in t)
        valid = np.flatnonzero((coefficient_masks & input_mask) == 0)
        output_masks = coefficient_masks[valid] | input_mask
        parity = np.zeros(valid.size, dtype=np.int64)
        for i in t:
            parity ^= bit_parity(coefficient_masks[valid] >> (i + 1))
        signed_coefficient = (1 - 2 * parity) * coefficient[valid]
        terms.append((output_masks, signed_coefficient))
    output = np.unique(np.concatenate([item[0] for item in terms]))
    require(output.size <= target_count, "Too many target supports")
    image = np.zeros((output.size, highest.shape[1]), dtype=np.int64)
    # Within a fixed triple, the disjoint septic support determines its union
    # injectively. Thus advanced-index += has no repeated index in each update.
    for row, (output_masks, signed_coefficient) in enumerate(terms):
        positions = np.searchsorted(output, output_masks)
        require(np.array_equal(output[positions], output_masks), "Union lookup mismatch")
        require(np.unique(positions).size == positions.size, "Repeated within-triple union")
        image[positions] += signed_coefficient[:, None] * highest[row, :]
    # At most 85 summands, each of magnitude <=65520^2, enter any coordinate.
    require(len(triples) * (P - 1) ** 2 < 2**63, "Image accumulation bound")
    image %= P
    return output, image


def permutation_determinant(matrix: np.ndarray) -> int:
    n = matrix.shape[0]
    require(matrix.shape == (n, n) and n <= 5, "Unexpected Gram size")
    value = 0
    for permutation in itertools.permutations(range(n)):
        inversions = sum(permutation[i] > permutation[j] for i in range(n) for j in range(i + 1, n))
        term = math.prod(int(matrix[i, permutation[i]]) for i in range(n))
        value += (-1 if inversions % 2 else 1) * term
    return value % P


def verify_provenance() -> tuple[dict, dict]:
    execution_bytes = (AUTHOR / "execution.json").read_bytes()
    require(sha(execution_bytes) == EXECUTION_SHA, "Execution manifest hash differs")
    execution = json.loads(execution_bytes)
    require(execution["source_hash"] == SOURCE_SHA, "Author source binding differs")
    require(execution["returncode"] == 0, "Author run did not pass")
    require(execution["command"] == [str(UNIT / "work/strong-septic27-sl2-candidate-build/generator"),
                                     "--construct-fixed-candidate", str(AUTHOR)], "Author command differs")
    for name, expected in SOURCE_SHA.items():
        require(sha((UNIT / name).read_bytes()) == expected, f"Source hash differs: {name}")
    recorded = execution["artifact"]
    actual_names = {p.name for p in AUTHOR.iterdir() if p.is_file()}
    require(actual_names == set(recorded) | {"execution.json"}, "Artifact file set differs")
    for name, item in recorded.items():
        data = (AUTHOR / name).read_bytes()
        require(len(data) == item["bytes"] and sha(data) == item["sha256"], f"Artifact hash differs: {name}")
    require(len(recorded) == 111, "Unexpected artifact count")
    summary = json.loads((AUTHOR / "summary.json").read_text())
    require(summary["critical_degree_ten_tested"] is False, "Author scope differs")
    return execution, summary


def main() -> None:
    require(len(sys.argv) == 2, "Usage: uv run <verifier> <new-output-directory>")
    output = Path(sys.argv[1]).resolve()
    require(not output.exists(), "Output directory already exists")
    execution, summary = verify_provenance()
    output.mkdir(parents=True)
    start = time.monotonic()
    print("Provenance: all 111 author artifacts and five bound sources match", flush=True)

    septic = weight_bank(7, {-1, 0, 1})
    require(len(septic[0]) == 19138 and len(septic[0]) - len(septic[1]) == 35, "Septic character")
    raising = DirectOperator(septic[0], septic[1], -1)
    lowering = DirectOperator(septic[1], septic[0], 1)
    coefficient = spectral_project(seed(COEFFICIENT_SEED, len(septic[0])), raising, lowering, 0, 70)
    require(np.array_equal(coefficient, read_u32("coefficient.u32le")), "Full coefficient mismatch")
    require(np.count_nonzero(coefficient) == 19136, "Coefficient support differs")
    require(not np.any(DirectOperator(septic[0], septic[-1], 1).apply(coefficient)), "Coefficient F equation")
    coefficient_masks = masks(septic[0])
    index0 = {t: r for r, t in enumerate(septic[0])}
    for row, t in enumerate(septic[0]):
        reflected = tuple(26 - i for i in reversed(t))
        require(coefficient[index0[reflected]] == coefficient[row], "Coefficient Weyl equation")
    text_lines = (AUTHOR / "coefficient.txt").read_text().splitlines()
    require(text_lines[0] == "SEPTIC27_FIXED_INVARIANT_V1 65521 19138", "Coefficient text header")
    text_values = [tuple(map(int, line.split())) for line in text_lines[1:]]
    require(text_values == list(zip(map(int, coefficient_masks), map(int, coefficient))), "Coefficient text mismatch")
    print("Coefficient: all 19,138 coordinates match; E, F, Weyl checks pass", flush=True)

    triple = weight_bank(3, set(range(38)))
    triple_character = subset_sum_character(3)
    target_character = subset_sum_character(10)
    for j in range(38):
        require(len(triple[j]) == triple_character[39 - j], f"Triple character spin {j}")
    multiplicity = [len(triple[j]) - len(triple[j + 1]) for j in range(37)]
    require(all(b >= 0 for b in multiplicity), "Negative highest multiplicity")
    require(sum(multiplicity) == 85 and max(multiplicity) == 5, "Highest multiplicity totals")
    require(sum((2 * j + 1) * b for j, b in enumerate(multiplicity)) == 2925, "Source dimension")
    author_records = [json.loads(line) for line in (AUTHOR / "incoming.jsonl").read_text().splitlines()]
    require([r["spin"] for r in author_records] == [j for j, b in enumerate(multiplicity) if b], "Spin record list")
    records = []
    for author_record in author_records:
        j = author_record["spin"]
        b = multiplicity[j]
        current = triple[j]
        prefix = f"spin-{j}"
        require(np.array_equal(masks(current), read_u32(prefix + "-source-mask.u32le")), "Source mask mismatch")
        e = DirectOperator(current, triple[j + 1], -1)
        f = DirectOperator(triple[j + 1], current, 1)
        columns = [spectral_project(seed(HIGHEST_SEED + struct.pack("<II", j, a), len(current)),
                                    e, f, j, 36) for a in range(b)]
        highest = np.column_stack(columns)
        require(np.array_equal(highest.ravel(), read_u32(prefix + "-highest-rowmajor.u32le")), "Highest bank mismatch")
        target_count = target_character[130 - j]
        target_masks, image = literal_image(coefficient_masks, coefficient, current, highest, target_count)
        require(target_count * (P - 1) ** 2 < 2**63, "Gram accumulation bound")
        gram = image.T @ image % P
        require(np.array_equal(gram.ravel(), read_u32(prefix + "-image-Gram.u32le")), "Complete Gram mismatch")
        determinant = permutation_determinant(gram)
        require(determinant != 0, f"Zero Gram determinant at spin {j}")
        calculated_record = {"spin": j, "source_weight": len(current), "source_multiplicity": b,
                             "target_weight": target_count, "determinant": determinant}
        require(calculated_record == author_record, "Incoming record mismatch")
        records.append(calculated_record | {
            "highest_sha256": sha(u32_bytes(highest)),
            "Gram": gram.tolist(),
            "Gram_sha256": sha(u32_bytes(gram)),
            "reconstructed_target_supports": int(target_masks.size),
            "image_sorted_mask_sha256": sha(u32_bytes(target_masks)),
            "image_rowmajor_sha256": sha(u32_bytes(image)),
        })
        print(f"Spin {j}: {b} highest vectors, full Gram matched, determinant {determinant}", flush=True)
    verified_summary = {"prime": P, "coefficient_coordinates": len(coefficient),
                        "coefficient_nonzero_mod_prime": int(np.count_nonzero(coefficient)),
                        "incoming_highest_count": sum(multiplicity), "nonzero_incoming_determinants": len(records),
                        "certified_incoming_rank_lower_bound": sum((2 * r["spin"] + 1) * r["source_multiplicity"] for r in records),
                        "required_incoming_rank": math.comb(27, 3), "critical_degree_ten_tested": False}
    require(verified_summary == summary, "Author summary mismatch")
    # Recheck all frozen inputs after reconstruction; no author artifact is modified.
    verify_provenance()
    report = {"verdict": "PASS", "verifier_sha256": sha(Path(__file__).read_bytes()),
              "author_execution_sha256": EXECUTION_SHA, "author_source_sha256": SOURCE_SHA,
              "author_artifact_count": len(execution["artifact"]), "python": platform.python_version(),
              "numpy": np.__version__, "elapsed_seconds": time.monotonic() - start,
              "coefficient_sha256": sha(u32_bytes(coefficient)), "coefficient_E_F_Weyl_verified": True,
              "spectral_projector_seed_reconstruction": True, "summary": verified_summary, "spin": records}
    with (output / "report.json").open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print("PASS: coefficient, 85 highest vectors, all 35 physical Grams and determinants; incoming rank 2925 only", flush=True)


if __name__ == "__main__":
    main()
