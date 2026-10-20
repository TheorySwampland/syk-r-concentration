"""Exact small actual coefficient matrix on universal beta-cycle partners."""
import importlib.util
import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("partner", HERE / "connected-partner.py")
partner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(partner)


def sign(a, b):
    inversions = 0
    while a:
        bit = a & -a
        inversions += (b & (bit - 1)).bit_count()
        a ^= bit
    return -1 if inversions & 1 else 1


def rank(matrix, prime=1000003):
    rows = [row[:] for row in matrix]
    position = 0
    pivots = []
    for column in range(len(rows[0])):
        pivot = next((i for i in range(position, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[position], rows[pivot] = rows[pivot], rows[position]
        scale = pow(int(rows[position][column]), -1, prime)
        rows[position] = [(value * scale) % prime for value in rows[position]]
        for i in range(position + 1, len(rows)):
            if rows[i][column]:
                scale = rows[i][column]
                rows[i] = [(x - scale * y) % prime
                           for x, y in zip(rows[i], rows[position])]
        pivots.append(column)
        position += 1
        if position == len(rows):
            break
    return position, pivots


def main():
    record = json.loads((HERE / "connected-partner.json").read_text())
    alpha = sorted({mask & partner.FULL for rep in partner.REPS for mask in partner.orbit(rep)})
    reduced_theta = sorted({mask for item in record for pair in item["valid"]
                            for mask in partner.orbit(pair["theta"])})
    # (omega_C^2 / 2) times the sum of the all-outgoing and all-incoming
    # five-spoke products. Each canonical coefficient is exactly +1.
    theta = []
    for cycle_pair in combinations(range(5), 2):
        cycle_mask = sum(3 << (2 * edge) for edge in cycle_pair)
        for incoming in (0, 1):
            for center_choice in product((0, 1), repeat=5):
                spoke_mask = sum(1 << (10 + 4 * i + 2 * choice + incoming)
                                 for i, choice in enumerate(center_choice))
                theta.append(cycle_mask | spoke_mask)
    theta.sort()
    assert len(theta) == len(set(theta)) == 640
    assert set(reduced_theta) <= set(theta)
    beta_cycle = sorted({mask for item in record for pair in item["valid"]
                         for mask in partner.orbit(pair["partner"])})
    theta_set = set(theta)
    matrix = [[0 if a & b or (partner.FULL ^ a ^ b) not in theta_set
               else sign(partner.FULL ^ a ^ b, a) *
               sign(a | (partner.FULL ^ a ^ b), b)
               for b in beta_cycle] for a in alpha]
    actual_rank, pivots = rank(matrix)
    active_rows = [i for i, row in enumerate(matrix) if any(row)]
    selected_columns = [next(j for j, value in enumerate(matrix[i]) if value)
                        for i in active_rows]
    assert len(active_rows) == len(set(selected_columns)) == actual_rank == 80
    assert all(sum(matrix[i][j] != 0 for i in range(len(alpha))) == 1
               for j in range(len(beta_cycle)))
    diagonal_product = 1
    for i, j in zip(active_rows, selected_columns):
        diagonal_product *= matrix[i][j]
    torsion = Counter(partner.character(partner.weight(t))[4] for t in theta)
    output = {"alpha_count": len(alpha), "theta_count": len(theta),
              "reduced_theta_count": len(reduced_theta),
              "universal_beta_partner_count": len(beta_cycle),
              "theta_coefficient": 1, "theta_torsion_count": dict(torsion),
              "rank_mod_1000003": actual_rank,
              "signed_diagonal_minor_size": len(active_rows),
              "signed_diagonal_minor_determinant": diagonal_product,
              "minor_row_indices": active_rows, "minor_column_indices": selected_columns,
              "row_nonzero_counts": dict(Counter(sum(v != 0 for v in r) for r in matrix)),
              "column_nonzero_counts": dict(Counter(
                  sum(matrix[i][j] != 0 for i in range(len(alpha)))
                  for j in range(len(beta_cycle)))),
              "theta": theta, "reduced_theta": reduced_theta, "beta_partner": beta_cycle,
              "alpha": alpha, "pivot_columns": pivots}
    (HERE / "connected-rank.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: v for k, v in output.items() if k not in (
        "theta", "reduced_theta", "beta_partner", "alpha", "pivot_columns",
        "minor_row_indices", "minor_column_indices")}, indent=2))


if __name__ == "__main__":
    main()
