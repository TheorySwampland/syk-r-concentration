"""Exact coefficient ranks at the nilpotent cubic leaf counterexample.

Run: uv run --with sympy python <this-file>
Uses the already certified degree-two rank of C, which is 36.
"""

from itertools import combinations
import json

from sympy import Matrix

from kernel_leaf_regularity_certificate import B, C, product


A7 = {
    (1, 2, 6): -3, (1, 3, 7): 1, (1, 4, 5): 1,
    (2, 3, 5): -2, (4, 7, 9): -1, (5, 6, 9): -1,
    (5, 7, 8): 1,
}
A13 = {
    (1, 5, 9): -2, (1, 6, 7): 1, (2, 4, 7): -1,
    (2, 5, 6): 1, (3, 5, 7): 1,
}
WEIGHT = (10, 19, -26, -17, 28, -8, 37, -44, 1)


def main():
    source = list(combinations(range(1, 10), 2))
    target = list(combinations(range(1, 10), 5))
    position = {label: i for i, label in enumerate(target)}

    def matrix(form):
        result = Matrix.zeros(len(target), len(source))
        for j, label in enumerate(source):
            for image_label, value in product(form, {label: 1}).items():
                result[position[image_label], j] = value
        return result

    def weight_set(form):
        return {sum(WEIGHT[i - 1] for i in label) for label in form}

    assert weight_set(C) == {3}
    c_matrix = matrix(C)
    output = {}
    for name, form, weight, expected in [
        ("A7", A7, 21, 27),
        ("A13", A13, 39, 26),
        ("A19", B, 57, 21),
    ]:
        assert weight_set(form) == {weight}
        assert product(C, form) == {}
        joint_rank = c_matrix.row_join(matrix(form)).rank()
        coefficient_rank = joint_rank - 36
        assert coefficient_rank == expected
        output[name] = {
            "weight": weight,
            "joint_rank_with_C": joint_rank,
            "coefficient_rank": coefficient_rank,
        }
    print(json.dumps({
        "C_weight": 3,
        "C_degree_two_rank_previously_certified": 36,
        "endpoint_basis": output,
        "minimum_rank_by_weight_specialization": 21,
    }, indent=2))


if __name__ == "__main__":
    main()
