"""Exact small-block census for a coupled nonic ideal in 31 variables.

Run with:
    uv run --no-project python <this file>

No global multiplication matrix is constructed. Rank profiles through
dimension ten are exact generic profiles attained by the local witnesses
described in nonic-coupled-census.md.
"""

import json
from math import comb
from pathlib import Path


DIMENSION = 31
SOURCE_DEGREE = 11
RAW_CORANK_TARGET = 920
FREE_RANK = {
    3: [1],
    4: [1, 1],
    5: [1, 4, 1],
    6: [1, 6, 6, 1],
    7: [1, 7, 21, 7, 1],
    8: [1, 8, 28, 28, 8, 1],
    9: [1, 9, 36, 80, 36, 9, 1],
    10: [1, 10, 45, 119, 119, 45, 10, 1],
}


def binomial(n, degree):
    return comb(n, degree) if 0 <= degree <= n else 0


def padded(poly):
    return (poly + [0] * (SOURCE_DEGREE + 1))[:SOURCE_DEGREE + 1]


def multiply(left, right):
    return [
        sum(left[i] * right[degree - i] for i in range(degree + 1))
        for degree in range(SOURCE_DEGREE + 1)
    ]


def add(left, right):
    return [a + b for a, b in zip(left, right)]


def partition(total, length, minimum=3):
    if length == 0:
        if total == 0:
            yield ()
        return
    for first in range(minimum, total // length + 1):
        for rest in partition(total - first, length - 1, first):
            yield (first,) + rest


def local_states(n):
    free = padded(FREE_RANK[n])
    image = padded([0, 0, 0] + FREE_RANK[n])
    homology = [
        binomial(n, degree) - free[degree] - image[degree]
        for degree in range(SOURCE_DEGREE + 1)
    ]
    assert min(homology) >= 0
    return {"F": free, "I": image, "H": homology}


def kernel_lower_bound(n, degree):
    if n in FREE_RANK:
        return binomial(n, degree) - padded(FREE_RANK[n])[degree]
    source = binomial(n, degree)
    target = binomial(n, degree + 3)
    answer = max(
        0,
        source - target,
        binomial(n - 3, degree - 3),
        source - target + binomial(n - 3, degree + 3),
    )
    if n == 2 * degree + 3 and degree % 2:
        answer += (source - answer) % 2
    return answer


def common_kernel_bound(block):
    product = padded([1])
    for n in block:
        product = multiply(
            product,
            [kernel_lower_bound(n, d) for d in range(SOURCE_DEGREE + 1)],
        )
    return product[SOURCE_DEGREE]


def state_count(block, minimum_images, free_allowed):
    """Count actual string states, restricting which factors may be free."""
    current = {0: padded([1])}
    for position, n in enumerate(block):
        local = local_states(n)
        updated = {}
        for image_count, prefix in current.items():
            for state in ("F", "I", "H"):
                if state == "F" and position not in free_allowed:
                    continue
                count = image_count + (state == "I")
                contribution = multiply(prefix, local[state])
                updated[count] = add(
                    updated.get(count, padded([])), contribution
                )
        current = updated
    return sum(
        value[SOURCE_DEGREE]
        for count, value in current.items()
        if count >= minimum_images
    )


def incidence_record(source_dimension, evaluation_rank):
    return {
        "source_dimension": source_dimension,
        "projective_source_dimension": source_dimension - 1,
        "evaluation_rank_lower_bound": evaluation_rank,
        "strict_incidence_inequality": source_dimension <= evaluation_rank,
    }


def architecture_record(block):
    count = len(block)
    all_positions = set(range(count))
    evaluation_rank = binomial(DIMENSION - SOURCE_DEGREE - 3, 6)
    layer = {
        str(power): state_count(block, power, all_positions)
        for power in range(4)
    }
    common_kernel = state_count(block, 0, set())
    assert common_kernel == 0
    singleton = [
        state_count(block, 2, {active}) for active in range(count)
    ]
    pair = [
        {
            "active_position": [i, j],
            **incidence_record(
                state_count(block, 2, {i, j}), evaluation_rank
            ),
        }
        for i in range(count)
        for j in range(i + 1, count)
    ]
    return {
        "block": list(block),
        "exact_common_annihilator": common_kernel,
        "ideal_power_dimension_in_degree_11": layer,
        "third_power_incidence": incidence_record(layer["3"], evaluation_rank),
        "one_active_second_power": [
            {"active_position": i, "block_dimension": block[i],
             **incidence_record(value, evaluation_rank)}
            for i, value in enumerate(singleton)
        ],
        "two_active_second_power": pair,
    }


def main():
    census = []
    compatible = []
    for count in range(1, DIMENSION // 3 + 1):
        rows = [
            {"block": list(block),
             "forced_common_kernel": common_kernel_bound(block)}
            for block in partition(DIMENSION, count)
        ]
        rows.sort(key=lambda row: (row["forced_common_kernel"], row["block"]))
        selected = [
            row for row in rows
            if row["forced_common_kernel"] <= RAW_CORANK_TARGET
        ]
        compatible.extend(row["block"] for row in selected)
        census.append({
            "block_count": count,
            "partition_count": len(rows),
            "minimum": rows[0],
            "compatible_with_920": selected,
        })
    architecture = [architecture_record(block) for block in compatible]
    result = {
        "status": "exact dimension census; no wall-rank witness",
        "parameters": {
            "dimension": DIMENSION,
            "coefficient_degree": 9,
            "source_degree": SOURCE_DEGREE,
            "raw_corank_target": RAW_CORANK_TARGET,
        },
        "census_method": (
            "Exact local generic kernel profiles for n<=10; elementary "
            "monomial minor, square-zero and parity lower bounds for n>10"
        ),
        "local_generic_free_rank_polynomial": FREE_RANK,
        "all_partition_count": sum(row["partition_count"] for row in census),
        "census": census,
        "compatible_architecture": architecture,
        "uniform_simple_evaluation_rank": binomial(17, 6),
        "uniform_nonsimple_evaluation_rank": binomial(17, 6) + 2 * binomial(15, 5),
        "incoming_map_incidence": incidence_record(
            binomial(31, 2), binomial(26, 6)
        ),
        "minimum_second_power_architecture": min(
            architecture, key=lambda row: row["ideal_power_dimension_in_degree_11"]["2"]
        )["block"],
        "minimum_maximum_singleton_architecture": min(
            architecture,
            key=lambda row: max(
                entry["source_dimension"] for entry in row["one_active_second_power"]
            ),
        )["block"],
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    for row in architecture:
        print(
            row["block"],
            "J2 =", row["ideal_power_dimension_in_degree_11"]["2"],
            "J3 =", row["ideal_power_dimension_in_degree_11"]["3"],
            "singleton =", [
                entry["source_dimension"] for entry in row["one_active_second_power"]
            ],
        )


if __name__ == "__main__":
    main()
