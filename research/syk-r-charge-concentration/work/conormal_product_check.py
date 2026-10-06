"""Independent rational check of two actual cubic conormal counterexamples.

Run: uv run --with sympy python research/syk-r-charge-concentration/work/conormal_product_check.py
"""

from itertools import combinations
import json

import sympy as sp


N = 9
BASIS = {
    degree: [sum(1 << i for i in indices) for indices in combinations(range(N), degree)]
    for degree in range(N + 1)
}
INDEX = {degree: {mask: i for i, mask in enumerate(masks)} for degree, masks in BASIS.items()}


def wedge(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if a & b:
                continue
            inversions = sum((b & ((1 << i) - 1)).bit_count() for i in range(N) if a & (1 << i))
            mask = a | b
            result[mask] = result.get(mask, 0) + ca * cb * (-1) ** inversions
    return {mask: coefficient for mask, coefficient in result.items() if coefficient}


def column(form, degree):
    return sp.Matrix([form.get(mask, 0) for mask in BASIS[degree]])


def form(vector, degree):
    return {mask: vector[i] for i, mask in enumerate(BASIS[degree]) if vector[i]}


def multiplication(alpha, degree):
    alpha_degree = next(iter(alpha)).bit_count()
    matrix = sp.zeros(len(BASIS[degree + alpha_degree]), len(BASIS[degree]))
    for j, mask in enumerate(BASIS[degree]):
        for output, coefficient in wedge(alpha, {mask: 1}).items():
            matrix[INDEX[degree + alpha_degree][output], j] = coefficient
    return matrix


def check(terms):
    alpha = {sum(1 << (int(i) - 1) for i in indices): coefficient for indices, coefficient in terms}
    annihilator = {
        degree: [form(vector, degree) for vector in multiplication(alpha, degree).nullspace()]
        for degree in (2, 3, 4)
    }
    products = [
        column(wedge(a, b), 6)
        for i, a in enumerate(annihilator[3])
        for b in annihilator[3][i + 1:]
    ]
    products.extend(column(wedge(a, b), 6) for a in annihilator[2] for b in annihilator[4])
    lower_products = [column(wedge(a, b), 5) for a in annihilator[2] for b in annihilator[3]]
    return {
        "alpha": dict(terms),
        "annihilator_dimension": {str(degree): len(vectors) for degree, vectors in annihilator.items()},
        "combined_product_dimension": sp.Matrix.hstack(*products).to_DM().rank(),
        "R_times_L_dimension": sp.Matrix.hstack(*lower_products).to_DM().rank(),
        "R_basis": [
            {"".join(str(i + 1) for i in range(N) if mask & (1 << i)): str(coefficient)
             for mask, coefficient in vector.items()}
            for vector in annihilator[2]
        ],
    }


def lower_regular_witness(alpha_terms):
    """Verify membership and a fixed full-column-rank minor, over the rationals."""
    terms = [("123", 2), ("125", -2), ("145", 2), ("157", -2),
             ("236", 1), ("247", 1), ("456", 1), ("478", 2)]
    target_rows = [
        "12345", "12346", "12347", "12348", "12349", "12356", "12357", "12358", "12359",
        "12367", "12368", "12369", "12378", "12379", "12389", "12456", "12457", "12458",
        "12459", "12467", "12478", "12479", "12567", "12568", "13456", "13457", "13458",
        "13459", "13478", "14567", "14578", "23456", "23457", "23478", "24567", "24578",
    ]
    alpha = {sum(1 << (int(i) - 1) for i in indices): coefficient for indices, coefficient in alpha_terms}
    beta = {sum(1 << (int(i) - 1) for i in indices): coefficient for indices, coefficient in terms}
    if wedge(alpha, beta):
        raise ValueError("The proposed witness is not in Ann^3(alpha).")
    row_indices = [INDEX[5][sum(1 << (int(i) - 1) for i in indices)] for indices in target_rows]
    matrix = multiplication(beta, 2)
    determinant = int(matrix[row_indices, :].to_DM().det())
    if determinant != 2 ** 28:
        raise ValueError("The stated rank certificate did not reproduce.")
    return {
        "B": dict(terms),
        "alpha_wedge_B": {},
        "source_column_order": "All 36 increasing pairs in lexicographic order",
        "minor_target_row_order": target_rows,
        "minor_determinant": determinant,
        "lower_multiplication_rank": 36,
    }


if __name__ == "__main__":
    candidate = {
        "six_term": [("478", 2), ("167", -2), ("157", -2), ("125", -2), ("123", 2), ("236", 1)],
        "canonical_five_term": [("123", 1), ("145", 1), ("267", 1), ("189", 1), ("289", 1)],
    }
    result = {name: check(terms) for name, terms in candidate.items()}
    result["six_term"]["lower_regular_witness"] = lower_regular_witness(candidate["six_term"])
    print(json.dumps(result, indent=2))
