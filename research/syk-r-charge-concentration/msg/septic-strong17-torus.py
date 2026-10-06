"""One deterministic, bounded actual septic17 torus candidate.

Run with: uv run --with python-flint python <this-file>
All 31 blocks use the same nonzero integer coefficient array.
The output retains every coefficient, ordered basis, modular entry, and determinant.
"""

from array import array
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import time

from flint import nmod_mat


N = 17
PRIME = 65521
ALL = (1 << N) - 1


def mask_of(indices):
    return sum(1 << i for i in indices)


def sign(left, right):
    inversions = 0
    while left:
        bit = left & -left
        inversions ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if inversions else 1


def coefficient(mask):
    digest = sha256(f"septic17-torus-v1:1707:{mask}".encode("ascii")).digest()
    residue = int.from_bytes(digest[:8], "big") % 200
    return residue - 100 if residue < 100 else residue - 99


def main():
    started = time.monotonic()
    source = Path(__file__).resolve()
    output = source.with_suffix(".json")
    if output.exists():
        raise RuntimeError("Retained result already exists; refusing a repeat trial")

    coefficients = []
    by_mask = {}
    for indices in combinations(range(N), 7):
        if sum(indices) != 56:
            continue
        mask = mask_of(indices)
        value = coefficient(mask)
        assert value
        coefficients.append({"indices_zero_based": indices, "mask": mask, "coefficient": value})
        by_mask[mask] = value
    assert len(coefficients) == 734

    bases = {weight: [] for weight in range(-30, 31)}
    for indices in combinations(range(N), 5):
        bases[sum(indices) - 40].append(mask_of(indices))
    assert len(bases[0]) == 252
    assert sum(map(len, bases.values())) == 6188
    assert all(len(bases[w]) == len(bases[-w]) for w in range(31))

    blocks = []
    for weight in range(31):
        block_started = time.monotonic()
        rows, columns = bases[weight], bases[-weight]
        size = len(rows)
        entries = []
        for left in rows:
            for right in columns:
                if left & right:
                    entries.append(0)
                else:
                    union = left | right
                    complement = ALL ^ union
                    entries.append(sign(left, right) * sign(union, complement) * by_mask[complement] % PRIME)
        if weight == 0:
            assert all(entries[i * size + i] == 0 for i in range(size))
            assert all((entries[i * size + j] + entries[j * size + i]) % PRIME == 0
                       for i in range(size) for j in range(i))
        matrix = nmod_mat(size, size, entries, PRIME)
        determinant = int(matrix.det())
        packed = array("H", entries)
        assert packed.itemsize == 2
        if sys.byteorder != "little":
            packed.byteswap()
        blocks.append({
            "weight": weight,
            "dimension": size,
            "row_masks": rows,
            "column_masks": columns,
            "entries_row_major_mod_prime": entries,
            "entries_uint16_little_endian_sha256": sha256(packed.tobytes()).hexdigest(),
            "determinant_mod_prime": determinant,
            "elapsed_seconds": round(time.monotonic() - block_started, 6),
        })
        print(json.dumps({"weight": weight, "dimension": size, "determinant": determinant}), flush=True)
        del matrix

    peak_native = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak_native if sys.platform == "darwin" else peak_native * 1024
    result = {
        "status": "pass" if all(block["determinant_mod_prime"] for block in blocks) else "candidate_failure",
        "dimension": N,
        "interaction_degree": 7,
        "critical_source_degree": 5,
        "critical_dimension": 6188,
        "torus_weights": list(range(-8, 9)),
        "prime": PRIME,
        "generator_sha256": sha256(source.read_bytes()).hexdigest(),
        "pretrial_reduction_source_sha256": sha256(source.with_suffix(".md").read_bytes()).hexdigest(),
        "coefficient_rule": "sha256(septic17-torus-v1:1707:<mask>), first8 big-endian mod200, mapped to -100..-1,1..100",
        "coefficients": coefficients,
        "blocks": blocks,
        "total_recorded_matrix_entries": sum(block["dimension"] ** 2 for block in blocks),
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "peak_process_memory_bytes": peak_bytes,
        "python_version": sys.version,
    }
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in
                      ("status", "elapsed_seconds", "peak_process_memory_bytes", "generator_sha256")}), flush=True)
    print(json.dumps({"output_sha256": sha256(output.read_bytes()).hexdigest(), "output_bytes": output.stat().st_size}), flush=True)


if __name__ == "__main__":
    main()
