"""Combinatorial torus multiplicities only; no coefficient, matrix, or rank trial.

Run with: uv run python <this-file>
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path


def exterior_weights(dimension, degree):
    midpoint = (dimension - 1) // 2
    counts = Counter(sum(indices) - midpoint * degree
                     for indices in combinations(range(dimension), degree))
    assert sum(counts.values()) == comb(dimension, degree)
    assert all(count == counts[-weight] for weight, count in counts.items())
    return counts


def main():
    source = Path(__file__).resolve()
    output = source.with_suffix(".json")
    if output.exists():
        raise RuntimeError("Counts already retained; refusing overwrite")
    records = []
    for dimension in (13, 15):
        coefficient_counts = {str(degree): exterior_weights(dimension, degree)[0]
                              for degree in (7, 5, 3)}
        blocks = []
        for length in (1, 2, 3):
            source_degree = length + (dimension - 9) // 2
            counts = Counter()
            components = []
            for power in range(length):
                degree = source_degree - 2 * power
                if degree < 0:
                    continue
                component = exterior_weights(dimension, degree)
                counts.update(component)
                components.append({"t_power": power, "exterior_degree": degree,
                                   "total_dimension": comb(dimension, degree),
                                   "zero_weight_dimension": component[0]})
            sizes = [counts[weight] for weight in range(max(counts) + 1)]
            assert sizes[0] + 2 * sum(sizes[1:]) == sum(counts.values())
            alternating = source_degree % 2 == 1
            blocks.append({
                "string_length": length,
                "weighted_source_degree": source_degree,
                "source_components": components,
                "full_matrix_dimension": sum(counts.values()),
                "symmetry": "alternating" if alternating else "symmetric",
                "nonnegative_weight_block_sizes": sizes,
                "largest_block_dimension": max(sizes),
                "zero_weight_parity_obstruction": alternating and sizes[0] % 2 == 1,
                "nonnegative_block_entries": sum(size * size for size in sizes),
                "dense_scalar_elimination_upper_scale": sum(size ** 3 for size in sizes),
            })
        entries = sum(block["nonnegative_block_entries"] for block in blocks)
        records.append({
            "auxiliary_dimension": dimension,
            "torus_weights": list(range(-(dimension // 2), dimension // 2 + 1)),
            "zero_weight_coefficient_support_counts": coefficient_counts,
            "total_coefficient_support_count": sum(coefficient_counts.values()),
            "blocks": blocks,
            "total_nonnegative_matrix_entries": entries,
            "raw_uint16_entry_bytes": entries * 2,
            "decimal_json_entry_bytes_upper_bound": entries * 6,
            "largest_single_block_dimension": max(block["largest_block_dimension"] for block in blocks),
            "any_zero_weight_parity_obstruction": any(block["zero_weight_parity_obstruction"] for block in blocks),
        })
    result = {"kind": "combinatorial_multiplicity_count_only",
              "matrix_or_rank_trial_performed": False,
              "script_sha256": sha256(source.read_bytes()).hexdigest(),
              "records": records}
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
