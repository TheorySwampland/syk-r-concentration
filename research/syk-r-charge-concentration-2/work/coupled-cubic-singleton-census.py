"""Count the fixed source spaces in the four-cubic singleton-stratum proof."""

import argparse
import itertools
import json
import math
from functools import reduce
from pathlib import Path


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return result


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
    image = [[0] * 3 + polynomial for polynomial in free]
    cohomology = []
    for n, source, target in zip(dimension, free, image):
        cohomology.append(
            [
                math.comb(n, degree)
                - (source[degree] if degree < len(source) else 0)
                - (target[degree] if degree < len(target) else 0)
                for degree in range(n + 1)
            ]
        )

    def state_count(active):
        total = 0
        for state in itertools.product("FIH", repeat=4):
            if state.count("I") < 2:
                continue
            if any(state[i] == "F" for i in range(4) if i not in active):
                continue
            polynomial = reduce(
                multiply,
                [
                    {"F": free, "I": image, "H": cohomology}[state[i]][i]
                    for i in range(4)
                ],
                [1],
            )
            total += polynomial[12] if len(polynomial) > 12 else 0
        return total

    radical = state_count(set())
    local = [state_count({i}) for i in range(4)]
    reduced = [value - radical for value in local]
    rank_bound = math.comb(20, 8) + 2 * math.comb(18, 7)
    assert radical == 205
    assert local == [107414, 169694, 169694, 177398]
    assert all(value - 1 < rank_bound for value in reduced)
    record = {
        "status": "exact integer coefficient count; no wall rank computation",
        "block_dimension": dimension,
        "local_free_string_polynomial": free,
        "local_cohomology_polynomial": cohomology,
        "second_ideal_layer_dimension": state_count(set(range(4))),
        "fixed_common_kernel_in_second_layer": radical,
        "singleton_active_source_dimension": local,
        "singleton_active_reduced_dimension": reduced,
        "nonsimple_degree_15_action_rank_bound": rank_bound,
        "additional_local_geometric_open_required": True,
        "rational_local_sample_tested_for_geometric_open": False,
    }
    argument.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, sort_keys=True))


if __name__ == "__main__":
    main()
