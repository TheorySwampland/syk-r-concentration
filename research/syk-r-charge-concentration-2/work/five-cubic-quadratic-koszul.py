"""Exact small-block rank for the five-cubic quadratic-polynomial family.

The coefficient algebra is F = tensor_i F_i.  Each F_i, as a module over
t_i = omega_i of degree two, has the chain types specified in CHAIN_TYPE.
The map is sum_i e_i wedge (-) times product_{j != i} t_j from
Lambda^2(C^5) tensor F_6 to Lambda^3(C^5) tensor F_14.

Only matrices with at most ten rows and ten columns are constructed.
Every matrix entry is an actual Koszul coefficient, not an independent
support variable.  Integer row operations compute ranks over Q.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import factorial, gcd, prod
from pathlib import Path
import json


CHAIN_TYPE = (
    (3, 0, 1),
    (2, 1, 6),
    (1, 2, 20),
    (1, 1, 1),
    (1, 3, 1),
)
MASK = {
    degree: tuple(sum(1 << i for i in indices)
                  for indices in combinations(range(5), degree))
    for degree in (2, 3)
}


@lru_cache(None)
def block_rank(source_masks, target_masks):
    matrix = []
    for target in target_masks:
        row = []
        for source in source_masks:
            difference = target ^ source
            if source & target == source and difference.bit_count() == 1:
                added = difference.bit_length() - 1
                row.append((-1) ** (source & ((1 << added) - 1)).bit_count())
            else:
                row.append(0)
        matrix.append(row)
    rank = 0
    for column in range(len(source_masks)):
        pivot = next((i for i in range(rank, len(matrix))
                      if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for i in range(rank + 1, len(matrix)):
            if matrix[i][column] == 0:
                continue
            left, right = matrix[rank][column], matrix[i][column]
            divisor = gcd(abs(left), abs(right))
            left //= divisor
            right //= divisor
            matrix[i] = [left * x - right * y
                         for x, y in zip(matrix[i], matrix[rank])]
            divisor = 0
            for value in matrix[i]:
                divisor = gcd(divisor, abs(value))
            if divisor > 1:
                matrix[i] = [value // divisor for value in matrix[i]]
        rank += 1
    return rank


def chain_blocks(type_indices):
    chains = [CHAIN_TYPE[i] for i in type_indices]
    start = sum(chain[1] for chain in chains)
    block = defaultdict(lambda: {2: [], 3: []})
    for exponent in product(*(range(chain[0]) for chain in chains)):
        degree = start + 2 * sum(exponent)
        if degree not in (6, 14):
            continue
        exterior_degree = 2 if degree == 6 else 3
        for mask in MASK[exterior_degree]:
            # This grade is unchanged when e_i and all t_j, j != i,
            # are added: exponent - |I| * (1,...,1) + indicator(I).
            grade = tuple(exponent[i] - exterior_degree + ((mask >> i) & 1)
                          for i in range(5))
            block[grade][exterior_degree].append(mask)
    return block


def main():
    dimension_source = dimension_target = rank = uniform_kernel = 0
    socle_chain_multiplicity = 0
    histogram = Counter()
    record = []
    for type_indices in combinations_with_replacement(range(5), 5):
        count = tuple(type_indices.count(i) for i in range(5))
        start = sum(CHAIN_TYPE[i][1] for i in type_indices)
        capacity = sum(CHAIN_TYPE[i][0] - 1 for i in type_indices)
        weight = factorial(5) // prod(factorial(value) for value in count)
        weight *= prod(CHAIN_TYPE[i][2] ** count[i] for i in range(5))
        source = target = chain_rank = 0
        for block in chain_blocks(type_indices).values():
            columns = tuple(sorted(block[2]))
            rows = tuple(sorted(block[3]))
            local_rank = block_rank(columns, rows)
            source += len(columns)
            target += len(rows)
            chain_rank += local_rank
            histogram[len(columns), len(rows), local_rank] += weight
        dimension_source += weight * source
        dimension_target += weight * target
        rank += weight * chain_rank
        uniform_kernel += weight * max(source - target, 0)
        socle_extra = 0
        if start == 6 and capacity == 4:
            assert source == target == 10
            # All five quartics are scalar multiples of the unique socle.
            # Wedge with one vector on Lambda^2(C^5) has rank at most six.
            socle_chain_multiplicity += weight
            socle_extra = 4
        record.append({
            "chain_type_count": count,
            "start_degree": start,
            "total_capacity": capacity,
            "multiplicity_including_factor_permutation": weight,
            "source_dimension": source,
            "target_dimension": target,
            "rank": chain_rank,
            "kernel_dimension": source - chain_rank,
            "cokernel_dimension": target - chain_rank,
            "uniform_kernel_from_dimension_mismatch": max(source - target, 0),
            "additional_uniform_kernel_from_socle": socle_extra,
        })
    result = {
        "status": "exact rational rank of an actual coefficient tuple",
        "scope": "free coefficient quotient only; not the full exterior wall",
        "chain_type_length_start_multiplicity": CHAIN_TYPE,
        "coefficient": "b_i = product_{j != i} omega_j",
        "source_dimension": dimension_source,
        "target_dimension": dimension_target,
        "rank": rank,
        "kernel_dimension": dimension_source - rank,
        "cokernel_dimension": dimension_target - rank,
        "uniform_kernel_from_chain_dimension_mismatch": uniform_kernel,
        "socle_chain_multiplicity": socle_chain_multiplicity,
        "uniform_kernel_for_every_homogeneous_quartic_tuple":
            uniform_kernel + 4 * socle_chain_multiplicity,
        "maximum_matrix_rows": max(key[1] for key in histogram),
        "maximum_matrix_columns": max(key[0] for key in histogram),
        "distinct_matrix_rank_calculations": block_rank.cache_info().misses,
        "weighted_block_histogram": [
            {"source_dimension": source, "target_dimension": target,
             "rank": local_rank, "multiplicity": multiplicity}
            for (source, target, local_rank), multiplicity
            in sorted(histogram.items())
        ],
        "chain_record": record,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("chain_record", "weighted_block_histogram")},
                     indent=2))


if __name__ == "__main__":
    main()
