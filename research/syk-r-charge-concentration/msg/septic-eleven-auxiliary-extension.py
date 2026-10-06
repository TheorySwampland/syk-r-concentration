"""One deterministic actual triple for the septic28 eleven-variable auxiliary criterion.

Run with: uv run --with python-flint python <this-file>
Every block uses the same 957 integer exterior coefficients.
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


N = 11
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


def coefficient(degree, mask):
    digest = sha256(f"septic28-aux11-v1:2807:{degree}:{mask}".encode("ascii")).digest()
    residue = int.from_bytes(digest[:8], "big") % 200
    return residue - 100 if residue < 100 else residue - 99


def main():
    started = time.monotonic()
    source = Path(__file__).resolve()
    output = source.with_suffix(".json")
    if output.exists():
        raise RuntimeError("Retained result already exists; refusing a repeat trial")

    coefficients = []
    by_degree_mask = {}
    for degree in (7, 5, 3):
        for indices in combinations(range(N), degree):
            mask = mask_of(indices)
            value = coefficient(degree, mask)
            assert value
            coefficients.append({"degree": degree, "indices_zero_based": indices,
                                 "mask": mask, "coefficient": value})
            by_degree_mask[degree, mask] = value
    assert len(coefficients) == 957

    blocks = []
    for length, degree, expected_size in ((1, 2, 55), (2, 3, 176), (3, 4, 386)):
        block_started = time.monotonic()
        basis = []
        for power in range(length):
            exterior_degree = degree - 2 * power
            if exterior_degree < 0:
                continue
            for indices in combinations(range(N), exterior_degree):
                basis.append({"t_power": power, "indices_zero_based": indices,
                              "mask": mask_of(indices)})
        size = len(basis)
        assert size == expected_size
        entries = []
        for left in basis:
            for right in basis:
                left_mask, right_mask = left["mask"], right["mask"]
                coefficient_power = length - 1 - left["t_power"] - right["t_power"]
                if left_mask & right_mask or coefficient_power < 0:
                    entries.append(0)
                    continue
                complement = ALL ^ (left_mask | right_mask)
                coefficient_degree = 7 - 2 * coefficient_power
                assert complement.bit_count() == coefficient_degree
                orientation = sign(left_mask, complement) * sign(left_mask | complement, right_mask)
                entries.append(orientation * by_degree_mask[coefficient_degree, complement] % PRIME)
        symmetry = (-1) ** degree
        assert all((entries[i * size + j] - symmetry * entries[j * size + i]) % PRIME == 0
                   for i in range(size) for j in range(i))
        if symmetry == -1:
            assert all(entries[i * size + i] == 0 for i in range(size))
        if length == 3:
            repeated = [entries[(330 + i) * size + 330 + j] for i in range(55) for j in range(55)]
            assert repeated == blocks[0]["entries_row_major_mod_prime"]
        matrix = nmod_mat(size, size, entries, PRIME)
        determinant = int(matrix.det())
        packed = array("H", entries)
        assert packed.itemsize == 2
        if sys.byteorder != "little":
            packed.byteswap()
        blocks.append({
            "string_length": length,
            "weighted_source_degree": degree,
            "dimension": size,
            "symmetry": "symmetric" if symmetry == 1 else "alternating",
            "ordered_basis": basis,
            "entries_row_major_mod_prime": entries,
            "entries_uint16_little_endian_sha256": sha256(packed.tobytes()).hexdigest(),
            "determinant_mod_prime": determinant,
            "elapsed_seconds": round(time.monotonic() - block_started, 6),
        })
        print(json.dumps({"length": length, "dimension": size, "determinant": determinant}), flush=True)
        del matrix

    peak_native = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak_native if sys.platform == "darwin" else peak_native * 1024
    result = {
        "status": "pass" if all(block["determinant_mod_prime"] for block in blocks) else "candidate_failure",
        "auxiliary_dimension": N,
        "physical_dimension": 28,
        "interaction_degree": 7,
        "prime": PRIME,
        "generator_sha256": sha256(source.read_bytes()).hexdigest(),
        "pretrial_reduction_source_sha256": sha256(source.with_suffix(".md").read_bytes()).hexdigest(),
        "coefficient_rule": "sha256(septic28-aux11-v1:2807:<degree>:<mask>), first8 big-endian mod200, mapped to -100..-1,1..100",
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
    print(json.dumps({"output_sha256": sha256(output.read_bytes()).hexdigest(),
                      "output_bytes": output.stat().st_size}), flush=True)


if __name__ == "__main__":
    main()
