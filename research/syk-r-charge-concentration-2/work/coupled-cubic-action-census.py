"""Exact Grassmann-stratum dimension for the second four-cubic ideal layer.

No exterior multiplication matrix is constructed.  The input consists only of
the local free-string Hilbert polynomials certified in the companion notes.

For L in Gr(ell, A), put r_S = rank(L -> A_S), and
P_S = product_{i in S} f_i * product_{i not in S} h_i.  Then

  dim(T intersect Ann(L)) =
    sum_S sum_{k=max(2,r_S)}^{|S|}
      binom(|S|-r_S, k-r_S) [t^(12-3k)] P_S.

Here T = (J^2)^12, while each abstract generator of A has physical degree 3.
In this degree only S of cardinality 2, 3, 4 contribute.  The cardinality-two
term is independent of r_S; the cardinality-three term depends only on whether
L contains the omitted coordinate axis.  This yields the compressed formula
recorded below.

For fixed exact contained-axis set D, the Grassmann stratum has dimension
(ell-|D|)(4-ell).  Generic alpha in its annihilator fiber has Ann_A(alpha)=L:
in the all-four-free exterior-degree-three summand, use independent vectors
of F^3 for a basis of the allowed wedge-three forms.  Thus the projective
quotient incidence dimensions below are exact, not merely upper bounds.
"""

import argparse
import itertools
import json
import math
from functools import reduce
from pathlib import Path


def binomial(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


def coefficient(polynomial, degree):
    return polynomial[degree] if 0 <= degree < len(polynomial) else 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    dimension = [7, 9, 9, 10]
    free = [
        [1, 7, 21, 7, 1],
        [1, 9, 36, 80, 36, 9, 1],
        [1, 9, 36, 80, 36, 9, 1],
        [1, 10, 45, 119, 119, 45, 10, 1],
    ]
    homology = [
        [
            binomial(n, degree)
            - coefficient(polynomial, degree)
            - coefficient(polynomial, degree - 3)
            for degree in range(n + 1)
        ]
        for n, polynomial in zip(dimension, free)
    ]
    product_free = reduce(multiply, free, [1])
    weight_three = coefficient(product_free, 3)
    weight_two = coefficient(product_free, 6)
    omitted_weight = [
        coefficient(
            reduce(
                multiply,
                [homology[i] if i == j else free[i] for i in range(4)],
                [1],
            ),
            6,
        )
        for j in range(4)
    ]
    fixed_kernel = (
        1
        + sum(coefficient(polynomial, 3) for polynomial in homology)
        + sum(
            coefficient(homology[i], 3) * coefficient(homology[j], 3)
            for i, j in itertools.combinations(range(4), 2)
        )
    )
    assert weight_three == 6508
    assert weight_two == 1397736
    assert omitted_weight == [98415, 36135, 36135, 28431]
    assert fixed_kernel == 205

    def source_dimension(ell, contained):
        projected_rank = [ell - int(j in contained) for j in range(4)]
        return (
            fixed_kernel
            + weight_three * binomial(4 - ell, 3 - ell)
            + weight_two * binomial(4 - ell, 2 - ell)
            + sum(
                omitted_weight[j]
                * binomial(3 - projected_rank[j], 2 - projected_rank[j])
                for j in range(4)
            )
        )

    census = {}
    for ell in (3, 2, 1):
        strata = []
        for count in range(ell + 1):
            for contained in itertools.combinations(range(4), count):
                source = source_dimension(ell, contained)
                base = (ell - count) * (4 - ell)
                strata.append(
                    {
                        "exact_contained_coordinate_axis": [j + 1 for j in contained],
                        "projection_rank_after_omitting_axis": [
                            ell - int(j in contained) for j in range(4)
                        ],
                        "grassmann_stratum_dimension": base,
                        "annihilator_source_dimension": source,
                        "source_quotient_dimension": source - fixed_kernel,
                        "projective_quotient_incidence_dimension": (
                            base + source - fixed_kernel - 1
                        ),
                    }
                )
        maximum = max(
            row["projective_quotient_incidence_dimension"] for row in strata
        )
        census[str(4 - ell)] = {
            "annihilator_dimension": ell,
            "maximum_source_dimension": max(
                row["annihilator_source_dimension"] for row in strata
            ),
            "exact_projective_action_rank_locus_dimension": maximum,
            "uniform_evaluation_rank_sufficient_for_incidence": maximum + 1,
            "maximizing_exact_contained_axis_set": [
                row["exact_contained_coordinate_axis"]
                for row in strata
                if row["projective_quotient_incidence_dimension"] == maximum
            ],
            "stratum": strata,
        }

    total = source_dimension(0, ())
    assert total == 9010001
    assert [
        census[str(rank)]["exact_projective_action_rank_locus_dimension"]
        for rank in (1, 2, 3)
    ] == [177192, 1744417, 4709378]
    record = {
        "status": "exact finite Hilbert-polynomial calculation; no wall-rank witness",
        "block_dimension": dimension,
        "local_free_string_polynomial": free,
        "local_homology_polynomial": homology,
        "full_second_ideal_layer_dimension": total,
        "fixed_common_kernel_dimension": fixed_kernel,
        "all_free_degree_three_weight": weight_three,
        "all_free_degree_six_weight": weight_two,
        "omitted_axis_degree_six_weight": omitted_weight,
        "source_formula": (
            "205 + 6508*C(4-ell,3-ell) + 1397736*C(4-ell,2-ell)"
            " + sum_j w_j*C(3-r_j,2-r_j);"
            " r_j=ell-1 if axis j is contained in L, otherwise ell"
        ),
        "stratum_formula": "(ell-number_of_contained_axes)*(4-ell)",
        "quotient": "T / (T intersect Ann(J)); fixed kernel dimension 205",
        "action_rank_census": census,
        "rank_four_projective_locus_dimension": total - fixed_kernel - 1,
        "nonsimple_form_evaluation_rank_lower_bound": 189618,
        "rank_one_dimension_gap": 189618 - census["1"][
            "exact_projective_action_rank_locus_dimension"
        ],
        "rank_two_three_conclusion": (
            "The available 189618 lower bound does not close these incidences. "
            "The sufficient ranks listed are dimension-count thresholds only."
        ),
    }
    argument.output.write_text(json.dumps(record, indent=2) + "\n")
    print(
        json.dumps(
            {
                "source_dimension": total,
                "fixed_kernel_dimension": fixed_kernel,
                "rank_locus_dimension": {
                    key: value["exact_projective_action_rank_locus_dimension"]
                    for key, value in census.items()
                },
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
