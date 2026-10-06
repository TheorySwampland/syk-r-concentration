"""Four authorized exact Schur scalars for the fixed X13 coefficient candidate.

Run with: uv run python <this-file>
Only the retained length-three weight15 block is solved, with the fixed exact kernel.
"""

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import resource
import sys
import time


CANDIDATE_SHA = "20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6"
KERNEL_SHA = "af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e"
PLAN_SHA = "3e81d6686943d1fb9209ce6d69e9fae6238b742d88c83935da4125b222d53178"


def load_bound(path, expected):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == expected
    return json.loads(raw)


def orientation(left, middle, right):
    ordered = tuple(left) + tuple(middle) + tuple(right)
    if len(ordered) != 13 or len(set(ordered)) != 13:
        return 0
    return (-1) ** sum(ordered[i] > ordered[j] for i in range(13) for j in range(i + 1, 13))


def solve_many(matrix, rhs):
    size = len(matrix)
    width = len(rhs[0])
    augmented = [[Fraction(value) for value in row + extra]
                 for row, extra in zip(matrix, rhs)]
    history = []
    for column in range(size):
        chosen = next(row for row in range(column, size) if augmented[row][column])
        augmented[column], augmented[chosen] = augmented[chosen], augmented[column]
        pivot = augmented[column][column]
        history.append({"column": column, "chosen_row": chosen, "pivot": str(pivot)})
        augmented[column] = [value / pivot for value in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            multiple = augmented[row][column]
            if multiple:
                augmented[row] = [value - multiple * pivot_value
                                  for value, pivot_value in zip(augmented[row], augmented[column])]
    assert all(augmented[i][j] == int(i == j) for i in range(size) for j in range(size))
    solution = [row[size:] for row in augmented]
    assert all(sum(Fraction(matrix[i][j]) * solution[j][column] for j in range(size)) == rhs[i][column]
               for i in range(size) for column in range(width))
    return solution, history


def main():
    started = time.monotonic()
    source = Path(__file__).resolve()
    output = source.with_suffix(".json")
    if output.exists():
        raise RuntimeError("Four-scalar diagnostic already retained; refusing repeat")
    base = source.parent
    assert sha256((base / "septic-thirteen-opposite-weight-schur-plan.md").read_bytes()).hexdigest() == PLAN_SHA
    candidate = load_bound(base / "septic-auxiliary13-torus.json", CANDIDATE_SHA)
    kernel = load_bound(base / "septic-thirteen-zero-block-diagnostic.json", KERNEL_SHA)
    block = next(block for block in candidate["blocks"]
                 if block["string_length"] == 3 and block["source_weight"] == 15)
    assert block["dimension"] == 8 and block["determinant_mod_prime"] == 46224
    rows, columns = block["ordered_row_basis"], block["ordered_column_basis"]
    coefficients = {(item["degree"], tuple(item["indices_zero_based"])): item["coefficient"]
                    for item in candidate["coefficients"]}
    matrix = []
    for row in rows:
        left = row["indices_zero_based"]
        row_entries = []
        for column in columns:
            right = column["indices_zero_based"]
            power = 2 - row["t_power"] - column["t_power"]
            if power < 0 or set(left).intersection(right):
                row_entries.append(0)
                continue
            middle = tuple(index for index in range(13) if index not in left and index not in right)
            row_entries.append(orientation(left, middle, right) * coefficients[7 - 2 * power, middle])
        matrix.append(row_entries)
    assert [value % 65521 for row in matrix for value in row] == block["entries_row_major_mod_prime"]
    basis = kernel["ordered_basis"]
    kernel_columns = [[int(value) for value in vector] for vector in kernel["primitive_integer_kernel_columns"]]
    assert len(kernel_columns) == 2
    assert [(item["t_power"], item["indices_zero_based"], value)
            for item, value in zip(basis, kernel_columns[0]) if value] == [(0, [4, 5, 6, 7, 8], 1)]

    directions = {
        "plus3": {"t_power": 2, "indices_zero_based": [10, 11, 12]},
        "minus3": {"t_power": 2, "indices_zero_based": [0, 1, 2]},
        "plus5": {"t_power": 1, "indices_zero_based": [3, 9, 10, 11, 12]},
        "minus5": {"t_power": 1, "indices_zero_based": [0, 1, 2, 3, 9]},
    }
    pairings = {}
    for name, direction in directions.items():
        target_basis = columns if name.startswith("plus") else rows
        paired = []
        for vector in kernel_columns:
            row_pairing = []
            for target in target_basis:
                value = 0
                for item, coefficient in zip(basis, vector):
                    if coefficient and item["t_power"] + direction["t_power"] + target["t_power"] == 2:
                        value += coefficient * orientation(item["indices_zero_based"],
                                                           direction["indices_zero_based"],
                                                           target["indices_zero_based"])
                row_pairing.append(value)
            paired.append(row_pairing)
        pairings[name] = paired

    rhs = [[pairings["minus3"][0][i], pairings["minus3"][1][i],
            pairings["minus5"][0][i], pairings["minus5"][1][i]] for i in range(8)]
    solution, history = solve_many(matrix, rhs)
    scalars = []
    for plus_degree in (3, 5):
        plus = pairings[f"plus{plus_degree}"]
        for index, minus_degree in enumerate((3, 5)):
            alpha_column, beta_column = 2 * index, 2 * index + 1
            first = sum(Fraction(plus[0][i]) * solution[i][beta_column] for i in range(8))
            second = sum(Fraction(plus[1][i]) * solution[i][alpha_column] for i in range(8))
            value = first - second
            scalars.append({"plus_degree": plus_degree, "minus_degree": minus_degree,
                            "first_contraction": str(first), "second_contraction": str(second),
                            "schur_scalar": str(value), "nonzero": value != 0})
    peak_native = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak_native if sys.platform == "darwin" else peak_native * 1024
    result = {
        "candidate_sha256": CANDIDATE_SHA,
        "kernel_sha256": KERNEL_SHA,
        "plan_sha256": PLAN_SHA,
        "diagnostic_script_sha256": sha256(source.read_bytes()).hexdigest(),
        "old_weight": 15,
        "old_block_dimension": 8,
        "ordered_positive_basis": rows,
        "ordered_negative_basis": columns,
        "old_integer_matrix": matrix,
        "actual_directions": directions,
        "kernel_pairing_rows": {name: [[str(value) for value in row] for row in values]
                                for name, values in pairings.items()},
        "rhs_column_order": ["minus3_alpha", "minus3_beta", "minus5_alpha", "minus5_beta"],
        "integer_rhs": [[str(value) for value in row] for row in rhs],
        "rational_solution": [[str(value) for value in row] for row in solution],
        "exact_solution_checked": True,
        "rational_gaussian_pivots": history,
        "schur_scalar_results": scalars,
        "any_nonzero_scalar": any(item["nonzero"] for item in scalars),
        "new_coefficient_candidate_evaluated": False,
        "other_blocks_replayed": 0,
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "peak_process_memory_bytes": peak_bytes,
    }
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({"scalars": scalars, "elapsed_seconds": result["elapsed_seconds"],
                      "peak_process_memory_bytes": peak_bytes}), flush=True)
    print(json.dumps({"output_sha256": sha256(output.read_bytes()).hexdigest(),
                      "output_bytes": output.stat().st_size}), flush=True)


if __name__ == "__main__":
    main()
