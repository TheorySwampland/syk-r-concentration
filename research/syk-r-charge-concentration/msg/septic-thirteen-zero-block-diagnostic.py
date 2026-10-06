"""One exact diagnostic of the already retained X13 length-three zero block.

Run with: uv run --with python-flint python <this-file>
No coefficient change and no arithmetic on any other block.
"""

from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import resource
import sys
import time


EXPECTED_INPUT = "20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6"


def bareiss_determinant(original):
    matrix = [row[:] for row in original]
    size = len(matrix)
    previous = 1
    orientation = 1
    history = []
    for step in range(size - 1):
        chosen = next((row for row in range(step, size) if matrix[row][step]), None)
        if chosen is None:
            return 0, history, {"zero_pivot_column": step}
        if chosen != step:
            matrix[chosen], matrix[step] = matrix[step], matrix[chosen]
            orientation = -orientation
        pivot = matrix[step][step]
        history.append({"step": step, "chosen_row": chosen, "pivot": str(pivot),
                        "previous_pivot": str(previous)})
        for row in range(step + 1, size):
            leading = matrix[row][step]
            for column in range(step + 1, size):
                numerator = pivot * matrix[row][column] - leading * matrix[step][column]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                matrix[row][column] = quotient
            matrix[row][step] = 0
        previous = pivot
    return orientation * matrix[-1][-1], history, {"final_entry": str(matrix[-1][-1]),
                                                  "row_swap_sign": orientation}


def main():
    started = time.monotonic()
    source = Path(__file__).resolve()
    output = source.with_suffix(".json")
    if output.exists():
        raise RuntimeError("Exact diagnostic retained already; refusing repeat")
    original_path = source.with_name("septic-auxiliary13-torus.json")
    raw = original_path.read_bytes()
    assert sha256(raw).hexdigest() == EXPECTED_INPUT
    data = json.loads(raw)
    selected = [block for block in data["blocks"]
                if block["string_length"] == 3 and block["source_weight"] == 0]
    assert len(selected) == 1
    block = selected[0]
    assert block["dimension"] == 92 and block["determinant_mod_prime"] == 0
    assert block["ordered_row_basis"] == block["ordered_column_basis"]
    prime = data["prime"]
    signed = [entry if entry <= prime // 2 else entry - prime
              for entry in block["entries_row_major_mod_prime"]]
    assert all(abs(entry) <= 100 for entry in signed)
    coefficients = {(item["degree"], tuple(item["indices_zero_based"])): item["coefficient"]
                    for item in data["coefficients"]}
    basis = block["ordered_row_basis"]
    reconstructed = []
    for row in basis:
        left = row["indices_zero_based"]
        for column in basis:
            right = column["indices_zero_based"]
            power = 2 - row["t_power"] - column["t_power"]
            if set(left).intersection(right) or power < 0:
                reconstructed.append(0)
                continue
            complement = tuple(index for index in range(13) if index not in left and index not in right)
            ordered = tuple(left) + complement + tuple(right)
            inversions = sum(ordered[a] > ordered[b] for a in range(13) for b in range(a + 1, 13))
            reconstructed.append((-1) ** inversions * coefficients[7 - 2 * power, complement])
    assert reconstructed == signed
    matrix = [signed[row * 92:(row + 1) * 92] for row in range(92)]
    assert all(matrix[row][column] == -matrix[column][row]
               for row in range(92) for column in range(92))
    determinant, history, terminal = bareiss_determinant(matrix)
    kernel = []
    nullity = 0
    if determinant == 0:
        from flint import fmpz_mat
        columns, nullity = fmpz_mat(matrix).nullspace()
        for column in range(nullity):
            vector = [int(columns[row, column]) for row in range(92)]
            divisor = 0
            for value in vector:
                divisor = gcd(divisor, value)
            assert divisor
            vector = [value // divisor for value in vector]
            if next(value for value in vector if value) < 0:
                vector = [-value for value in vector]
            assert all(sum(matrix[row][column] * vector[column] for column in range(92)) == 0
                       for row in range(92))
            kernel.append([str(value) for value in vector])
    peak_native = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak_native if sys.platform == "darwin" else peak_native * 1024
    result = {
        "input_candidate_sha256": EXPECTED_INPUT,
        "diagnostic_script_sha256": sha256(source.read_bytes()).hexdigest(),
        "pre_execution_note_sha256": sha256(source.with_suffix(".md").read_bytes()).hexdigest(),
        "block": {"string_length": 3, "source_weight": 0, "dimension": 92},
        "ordered_basis": basis,
        "integer_entries_row_major": signed,
        "algorithm": "fraction-free Bareiss with row pivoting and checked exact division; FLINT integer nullspace only if determinant is zero",
        "bareiss_pivot_history": history,
        "bareiss_terminal": terminal,
        "determinant_integer": str(determinant),
        "rational_nullity": nullity,
        "primitive_integer_kernel_columns": kernel,
        "kernel_product_checked_over_integers": determinant == 0,
        "no_coefficient_change": True,
        "other_blocks_replayed": 0,
        "elapsed_seconds": round(time.monotonic() - started, 6),
        "peak_process_memory_bytes": peak_bytes,
    }
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in
                      ("determinant_integer", "rational_nullity", "elapsed_seconds", "peak_process_memory_bytes")}), flush=True)
    print(json.dumps({"output_sha256": sha256(output.read_bytes()).hexdigest(),
                      "output_bytes": output.stat().st_size}), flush=True)


if __name__ == "__main__":
    main()
