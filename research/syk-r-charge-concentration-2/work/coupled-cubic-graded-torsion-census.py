"""Small Hilbert-coefficient census for the graded cubic torsion argument."""

import json
from math import comb
from pathlib import Path


def multiply(left, right):
    product = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            product[i + j] += x * y
    return product


def tensor(polynomial_list):
    product = [1]
    for polynomial in polynomial_list:
        product = multiply(product, polynomial)
    return product


size = [7, 9, 9, 10]
free = [
    [1, 7, 21, 7, 1],
    [1, 9, 36, 80, 36, 9, 1],
    [1, 9, 36, 80, 36, 9, 1],
    [1, 10, 45, 119, 119, 45, 10, 1],
]
homology = []
for n, polynomial in zip(size, free):
    homology.append([
        comb(n, d)
        - (polynomial[d] if d < len(polynomial) else 0)
        - (polynomial[d - 3] if 0 <= d - 3 < len(polynomial) else 0)
        for d in range(n + 1)
    ])

whole_free = tensor(free)
one_homology = []
covered_total = 0
one_total = 0
for i in range(4):
    complement = tensor([polynomial for j, polynomial in enumerate(free) if j != i])
    degree_record = []
    covered = 0
    total = 0
    for d, h in enumerate(homology[i]):
        if not h or d > 6:
            continue
        e = 6 - d
        tuple_dimension = 3 * complement[e]
        elementary_rank_bound = comb(35 - size[i] - 9 - e, 8)
        # The 8613 bound is an analytic input proved in the companion note,
        # not certified by this coefficient census.
        evaluation_rank_bound = (
            8613 if size[i] == 9 and e == 3 else elementary_rank_bound
        )
        source_dimension = h * tuple_dimension
        incidence_closes = evaluation_rank_bound >= tuple_dimension
        total += source_dimension
        if incidence_closes:
            covered += source_dimension
        degree_record.append({
            "local_degree": d,
            "homology_dimension": h,
            "complement_degree": e,
            "tuple_dimension": tuple_dimension,
            "elementary_rank_lower_bound": elementary_rank_bound,
            "evaluation_rank_lower_bound": evaluation_rank_bound,
            "source_dimension": source_dimension,
            "incidence_closes": incidence_closes,
        })
    one_total += total
    covered_total += covered
    one_homology.append({
        "block_index": i + 1,
        "block_size": size[i],
        "complement_free_prefix": complement[:4],
        "degree_record": degree_record,
        "total_dimension": total,
        "covered_dimension": covered,
        "uncovered_dimension": total - covered,
    })

two_total = sum(
    homology[i][3] * homology[j][3]
    for i in range(4)
    for j in range(i + 1, 4)
)
free_second = 6 * whole_free[6]
graded_second = free_second + one_total + two_total
third_dimension = 26066
third_kernel = 34
second_dimension = graded_second + third_dimension
rank_lower_bound = covered_total + third_dimension - third_kernel

result = {
    "scope": "Hilbert-coefficient and incidence arithmetic; not a wall-rank certificate.",
    "block_size": size,
    "local_free_hilbert": free,
    "local_homology_hilbert": homology,
    "whole_free_hilbert": whole_free,
    "one_homology": one_homology,
    "one_homology_total": one_total,
    "one_homology_covered": covered_total,
    "one_homology_uncovered": one_total - covered_total,
    "two_homology_fixed_dimension": two_total,
    "free_second_dimension": free_second,
    "graded_second_dimension": graded_second,
    "graded_second_kernel_upper_bound": graded_second - covered_total,
    "actual_second_dimension": second_dimension,
    "actual_second_rank_lower_bound": rank_lower_bound,
    "actual_second_kernel_upper_bound": second_dimension - rank_lower_bound,
    "strong_free_criterion_source": 4 * whole_free[6],
    "strong_free_criterion_target": whole_free[14],
}
output_path = Path(__file__).with_suffix(".json")
output_path.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
