"""New necessary X13 block verification and exact Schur calculation.

The original shared generator was read during the completed X15 audit.
This coefficient-first reconstruction adapts the independently written X15
algorithm, imports no author routines, and was implemented before reading the
new author Schur code. The accepted 92-dimensional rank is not recomputed.
"""

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import isqrt
from pathlib import Path
import json
import struct
import time


def mask(indices):
    return sum(1 << index for index in indices)


def literal_sign(left, coefficient, right):
    word = left + coefficient + right
    assert len(word) == 13 and len(set(word)) == 13
    parity = sum(word[i] > word[j] for i in range(13) for j in range(i + 1, 13)) % 2
    return -1 if parity else 1


def determinant_modulo(integer_matrix, prime):
    matrix = [[value % prime for value in row] for row in integer_matrix]
    size = len(matrix)
    result = 1
    swaps = 0
    pivots = []
    for column in range(size):
        selected = next((row for row in range(column, size) if matrix[row][column]), None)
        assert selected is not None
        if selected != column:
            matrix[column], matrix[selected] = matrix[selected], matrix[column]
            result = -result % prime
            swaps += 1
        pivot = matrix[column][column]
        pivots.append(pivot)
        result = result * pivot % prime
        inverse = pow(pivot, prime - 2, prime)
        for row in range(column + 1, size):
            factor = matrix[row][column] * inverse % prime
            if not factor:
                continue
            matrix[row][column] = 0
            for target in range(column + 1, size):
                matrix[row][target] = (matrix[row][target] - factor * matrix[column][target]) % prime
    return result, pivots, swaps


def solve_four_right_hand_sides(integer_matrix, right_hand_sides):
    """Forward elimination and back substitution on one 8x8 matrix."""
    size = len(integer_matrix)
    assert size == 8 and len(right_hand_sides) == 4
    matrix = [[Fraction(value) for value in row] for row in integer_matrix]
    rhs = [[Fraction(right_hand_sides[column][row]) for column in range(4)]
           for row in range(size)]
    pivot_record = []
    for column in range(size):
        selected = next(row for row in range(column, size) if matrix[row][column])
        if selected != column:
            matrix[column], matrix[selected] = matrix[selected], matrix[column]
            rhs[column], rhs[selected] = rhs[selected], rhs[column]
        pivot = matrix[column][column]
        pivot_record.append({'column': column, 'selected_row': selected, 'pivot': str(pivot)})
        for row in range(column + 1, size):
            factor = matrix[row][column] / pivot
            if not factor:
                continue
            matrix[row][column] = Fraction(0)
            for target in range(column + 1, size):
                matrix[row][target] -= factor * matrix[column][target]
            for target in range(4):
                rhs[row][target] -= factor * rhs[column][target]
    solutions = [[Fraction(0) for _ in range(size)] for _ in range(4)]
    for row in range(size - 1, -1, -1):
        for column in range(4):
            residual = rhs[row][column] - sum(matrix[row][j] * solutions[column][j]
                                               for j in range(row + 1, size))
            solutions[column][row] = residual / matrix[row][row]
    for column in range(4):
        assert [sum(integer_matrix[i][j] * solutions[column][j] for j in range(size))
                for i in range(size)] == list(map(Fraction, right_hand_sides[column]))
    return solutions, pivot_record


def main():
    started = time.perf_counter()
    directory = Path(__file__).resolve().parent
    prime = 65521
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    universe = tuple(range(13))
    coefficients = {}
    for degree, expected in [(7, 94), (5, 73), (3, 18)]:
        values = []
        for support in combinations(universe, degree):
            if sum(support) != 6 * degree:
                continue
            bitmask = mask(support)
            text = f'septic-auxiliary-torus-v1:13:3213:{degree}:{bitmask}'
            residue = int.from_bytes(sha256(text.encode('ascii')).digest()[:8], 'big') % 200
            value = residue - (100 if residue < 100 else 99)
            values.append({'support': support, 'mask': bitmask, 'value': value})
        assert len(values) == expected
        coefficients[degree] = values

    blocks = []
    length_three_basis = None
    for length, maximum in [(1, 15), (2, 18), (3, 20)]:
        degree = length + 2
        by_weight = defaultdict(list)
        for power in range(length):
            exterior_degree = degree - 2 * power
            for support in combinations(universe, exterior_degree):
                by_weight[sum(support) - 6 * exterior_degree].append((power, support))
        assert sorted(by_weight) == list(range(-maximum, maximum + 1))
        positions = {w: {label: i for i, label in enumerate(basis)}
                     for w, basis in by_weight.items()}
        current = {}
        for weight in range(1 if length == 3 else 0, maximum + 1):
            rows, columns = by_weight[weight], by_weight[-weight]
            assert len(rows) == len(columns)
            current[weight] = {'length': length, 'source_degree': degree,
                               'weight': weight, 'dimension': len(rows),
                               'rows': rows, 'columns': columns,
                               'integer_entries': [[0] * len(columns) for _ in rows]}

        for row_power in range(length):
            row_degree = degree - 2 * row_power
            for column_power in range(length):
                coefficient_power = length - 1 - row_power - column_power
                if coefficient_power < 0:
                    continue
                coefficient_degree = 7 - 2 * coefficient_power
                for coefficient in coefficients[coefficient_degree]:
                    support = coefficient['support']
                    support_set = set(support)
                    complement = tuple(j for j in universe if j not in support_set)
                    for left in combinations(complement, row_degree):
                        weight = sum(left) - 6 * row_degree
                        if weight not in current:
                            continue
                        left_set = set(left)
                        right = tuple(j for j in complement if j not in left_set)
                        row = positions[weight][(row_power, left)]
                        column = positions[-weight][(column_power, right)]
                        matrix = current[weight]['integer_entries']
                        assert matrix[row][column] == 0
                        matrix[row][column] = coefficient['value'] * literal_sign(left, support, right)
        if length < 3:
            zero = current[0]['integer_entries']
            sign = (-1) ** degree
            assert all(zero[i][j] == sign * zero[j][i]
                       for i in range(len(zero)) for j in range(len(zero)))
        if length == 3:
            length_three_basis = by_weight
        blocks.extend(current.values())

    assert len(blocks) == 55
    assert sum(block['dimension'] ** 2 for block in blocks) == 65072
    assert max(block['dimension'] for block in blocks) == 90
    assert not any(block['length'] == 3 and block['weight'] == 0 for block in blocks)
    for block in blocks:
        flat_mod = [value % prime for row in block['integer_entries'] for value in row]
        block['matrix_sha256_u16le'] = sha256(
            struct.pack('<' + 'H' * len(flat_mod), *flat_mod)).hexdigest()
        determinant, pivots, swaps = determinant_modulo(block['integer_entries'], prime)
        assert determinant != 0
        block['determinant_mod_prime'] = determinant
        block['pivots_mod_prime'] = pivots
        block['row_swaps'] = swaps
    print('PASS: all 55 newly reconstructed original X13 blocks are nonzero', flush=True)

    # The accepted 92-dimensional result supplies its kernel only. Its matrix
    # and rank are deliberately not reconstructed or recalculated here.
    kernel_path = directory / 'septic-thirteen-zero-block-diagnostic.json'
    kernel_hash = sha256(kernel_path.read_bytes()).hexdigest()
    assert kernel_hash == 'af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e'
    accepted = json.loads(kernel_path.read_text())
    kernel_basis = length_three_basis[0]
    assert len(kernel_basis) == 92
    for (power, support), declared in zip(kernel_basis, accepted['ordered_basis']):
        assert power == declared['t_power'] and list(support) == declared['indices_zero_based']
        assert mask(support) == declared['mask']
    kernel_columns = [list(map(int, column)) for column in accepted['primitive_integer_kernel_columns']]
    assert len(kernel_columns) == 2 and all(len(column) == 92 for column in kernel_columns)
    assert kernel_columns[0] == [int(i == 72) for i in range(92)]
    assert kernel_basis[72] == (0, (4, 5, 6, 7, 8))
    assert kernel_columns[1][72] == 0 and sum(bool(v) for v in kernel_columns[1]) == 91

    selected = next(block for block in blocks if block['length'] == 3 and block['weight'] == 15)
    matrix_a = selected['integer_entries']  # Reuse the single reconstruction.
    assert selected['dimension'] == 8 and selected['determinant_mod_prime'] == 46224
    directions = {
        'plus_cubic': (2, (10, 11, 12)),
        'minus_cubic': (2, (0, 1, 2)),
        'plus_quintic': (1, (3, 9, 10, 11, 12)),
        'minus_quintic': (1, (0, 1, 2, 3, 9)),
    }
    pairing_rows = {}
    for name, (coefficient_power, support) in directions.items():
        coefficient_weight = sum(support) - 6 * len(support)
        assert coefficient_weight in [-15, 15]
        targets = length_three_basis[-coefficient_weight]
        rows = []
        for kernel in kernel_columns:
            row = []
            for target_power, right in targets:
                value = 0
                for kernel_value, (left_power, left) in zip(kernel, kernel_basis):
                    if not kernel_value or left_power + coefficient_power + target_power != 2:
                        continue
                    if len(set(left + support + right)) != 13:
                        continue
                    value += kernel_value * literal_sign(left, support, right)
                row.append(value)
            rows.append(row)
        pairing_rows[name] = rows

    right_hand_sides = [row for name in ['minus_cubic', 'minus_quintic'] for row in pairing_rows[name]]
    solutions, pivot_record = solve_four_right_hand_sides(matrix_a, right_hand_sides)
    scalars = {}
    for plus in ['plus_cubic', 'plus_quintic']:
        for minus_index, minus in enumerate(['minus_cubic', 'minus_quintic']):
            alpha_row, beta_row = pairing_rows[plus]
            alpha_solution, beta_solution = solutions[2 * minus_index:2 * minus_index + 2]
            value = sum(a * b for a, b in zip(alpha_row, beta_solution)) - sum(
                a * b for a, b in zip(beta_row, alpha_solution))
            assert value != 0
            scalars[f'{plus}/{minus}'] = str(value)
            print(f'{plus}/{minus}: {value}', flush=True)
    assert scalars['plus_cubic/minus_cubic'] == (
        '308164418237076898522769552764689603098290757164703725777654324524255970118523748323326952771016011/268550846059727')

    output = {
        'status': 'PASS', 'prime': prime, 'coefficients': coefficients, 'blocks': blocks,
        'new_blocks_verified': 55, 'new_entries_verified': 65072,
        'accepted_zero_block_replayed': False,
        'author_shared_generator_previously_read_during_X15_audit': True,
        'new_author_Schur_code_read_or_executed': False,
        'kernel_source_sha256': kernel_hash,
        'kernel_ordered_basis': kernel_basis,
        'accepted_kernel_columns': [[str(value) for value in column] for column in kernel_columns],
        'weight15_matrix_reused_from_55_blocks': True,
        'weight15_matrix_integer': matrix_a,
        'weight15_row_basis': selected['rows'], 'weight15_column_basis': selected['columns'],
        'directions': directions,
        'pairing_rows': {name: [[str(value) for value in row] for row in rows]
                         for name, rows in pairing_rows.items()},
        'four_right_hand_sides': [[str(value) for value in row] for row in right_hand_sides],
        'four_exact_solutions': [[str(value) for value in row] for row in solutions],
        'solution_residuals_exactly_zero': True,
        'rational_pivot_record': pivot_record, 'schur_scalars': scalars,
        'independent_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'elapsed_seconds': time.perf_counter() - started,
    }
    (directory / 'septic-thirteen-schur-repair-review.json').write_text(
        json.dumps(output, separators=(',', ':')) + '\n')
    print('PASS: complete new block premise and all four exact Schur scalars', flush=True)


if __name__ == '__main__':
    main()
