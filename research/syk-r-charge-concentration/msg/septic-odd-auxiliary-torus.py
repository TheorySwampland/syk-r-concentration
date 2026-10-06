"""One authorized actual torus triple in auxiliary dimension 13 or 15.

Run with: uv run --with python-flint python <this-file> <13-or-15>
Retains every coefficient, ordered basis, matrix entry, and determinant.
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


PRIME = 65521
SEEDS = {13: 3213, 15: 3815}
EXPECTED = {13: (185, 56, 92, 73536), 15: (455, 77, 303, 1005680)}


def mask_of(indices):
    return sum(1 << i for i in indices)


def sign(left, right):
    inversions = 0
    while left:
        bit = left & -left
        inversions ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if inversions else 1


def coefficient(dimension, degree, mask):
    text = f"septic-auxiliary-torus-v1:{dimension}:{SEEDS[dimension]}:{degree}:{mask}"
    residue = int.from_bytes(sha256(text.encode("ascii")).digest()[:8], "big") % 200
    return residue - 100 if residue < 100 else residue - 99


def main():
    started = time.monotonic()
    if len(sys.argv) != 2 or sys.argv[1] not in ("13", "15"):
        raise SystemExit("Specify exactly one auxiliary dimension: 13 or 15")
    dimension = int(sys.argv[1])
    midpoint = dimension // 2
    all_mask = (1 << dimension) - 1
    source = Path(__file__).resolve()
    proof = source.with_name("septic-thirteen-fifteen-auxiliary-extension.md")
    output = source.with_name(f"septic-auxiliary{dimension}-torus.json")
    if output.exists():
        raise RuntimeError("Retained result already exists; refusing a repeat trial")

    coefficients = []
    by_degree_mask = {}
    for degree in (7, 5, 3):
        for indices in combinations(range(dimension), degree):
            if sum(indices) != midpoint * degree:
                continue
            mask = mask_of(indices)
            value = coefficient(dimension, degree, mask)
            assert value
            coefficients.append({"degree": degree, "indices_zero_based": indices,
                                 "mask": mask, "coefficient": value})
            by_degree_mask[degree, mask] = value
    assert len(coefficients) == EXPECTED[dimension][0]

    blocks = []
    source_dimensions = []
    for length in (1, 2, 3):
        weighted_degree = length + (dimension - 9) // 2
        by_weight = {}
        for power in range(length):
            degree = weighted_degree - 2 * power
            if degree < 0:
                continue
            for indices in combinations(range(dimension), degree):
                weight = sum(indices) - midpoint * degree
                by_weight.setdefault(weight, []).append({
                    "t_power": power, "indices_zero_based": indices,
                    "mask": mask_of(indices)})
        assert all(len(basis) == len(by_weight[-weight]) for weight, basis in by_weight.items())
        full_dimension = sum(map(len, by_weight.values()))
        source_dimensions.append(full_dimension)
        symmetry = (-1) ** weighted_degree
        for weight in range(max(by_weight) + 1):
            block_started = time.monotonic()
            rows, columns = by_weight[weight], by_weight[-weight]
            size = len(rows)
            entries = []
            for left in rows:
                for right in columns:
                    left_mask, right_mask = left["mask"], right["mask"]
                    coefficient_power = length - 1 - left["t_power"] - right["t_power"]
                    if left_mask & right_mask or coefficient_power < 0:
                        entries.append(0)
                        continue
                    complement = all_mask ^ (left_mask | right_mask)
                    coefficient_degree = 7 - 2 * coefficient_power
                    assert complement.bit_count() == coefficient_degree
                    orientation = sign(left_mask, complement) * sign(left_mask | complement, right_mask)
                    entries.append(orientation * by_degree_mask[coefficient_degree, complement] % PRIME)
            if weight == 0:
                assert rows == columns
                assert all((entries[i * size + j] - symmetry * entries[j * size + i]) % PRIME == 0
                           for i in range(size) for j in range(i))
                if symmetry == -1:
                    assert size % 2 == 0
                    assert all(entries[i * size + i] == 0 for i in range(size))
            matrix = nmod_mat(size, size, entries, PRIME)
            determinant = int(matrix.det())
            packed = array("H", entries)
            assert packed.itemsize == 2
            if sys.byteorder != "little":
                packed.byteswap()
            blocks.append({
                "string_length": length,
                "weighted_source_degree": weighted_degree,
                "source_weight": weight,
                "dimension": size,
                "full_pairing_symmetry": "symmetric" if symmetry == 1 else "alternating",
                "ordered_row_basis": rows,
                "ordered_column_basis": columns,
                "entries_row_major_mod_prime": entries,
                "entries_uint16_little_endian_sha256": sha256(packed.tobytes()).hexdigest(),
                "determinant_mod_prime": determinant,
                "elapsed_seconds": round(time.monotonic() - block_started, 6),
            })
            print(json.dumps({"auxiliary_dimension": dimension, "length": length,
                              "weight": weight, "dimension": size, "determinant": determinant}), flush=True)
            del matrix
    assert len(blocks) == EXPECTED[dimension][1]
    assert max(block["dimension"] for block in blocks) == EXPECTED[dimension][2]
    assert sum(block["dimension"] ** 2 for block in blocks) == EXPECTED[dimension][3]

    peak_native = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak_native if sys.platform == "darwin" else peak_native * 1024
    result = {
        "status": "pass" if all(block["determinant_mod_prime"] for block in blocks) else "candidate_failure",
        "auxiliary_dimension": dimension,
        "interaction_degree": 7,
        "prime": PRIME,
        "torus_weights": list(range(-midpoint, midpoint + 1)),
        "t_weight": 0,
        "generator_sha256": sha256(source.read_bytes()).hexdigest(),
        "pretrial_reduction_source_sha256": sha256(proof.read_bytes()).hexdigest(),
        "coefficient_rule": f"sha256(septic-auxiliary-torus-v1:{dimension}:{SEEDS[dimension]}:<degree>:<mask>), first8 big-endian mod200, mapped to -100..-1,1..100",
        "coefficients": coefficients,
        "source_dimensions_by_length": source_dimensions,
        "blocks": blocks,
        "total_recorded_matrix_entries": sum(block["dimension"] ** 2 for block in blocks),
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "peak_process_memory_bytes": peak_bytes,
        "python_version": sys.version,
    }
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in
                      ("status", "auxiliary_dimension", "elapsed_seconds", "peak_process_memory_bytes", "generator_sha256")}), flush=True)
    print(json.dumps({"output_sha256": sha256(output.read_bytes()).hexdigest(),
                      "output_bytes": output.stat().st_size}), flush=True)


if __name__ == "__main__":
    main()
