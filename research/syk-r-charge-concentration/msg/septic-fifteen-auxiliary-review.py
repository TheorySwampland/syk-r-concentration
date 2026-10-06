"""Independent reconstruction and one replay of the successful X15 tuple.

Written from the frozen declarative recipe before reading the author generator.
The failed X13 tuple is neither reconstructed nor evaluated here.
"""

from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from math import comb, isqrt
from pathlib import Path
import json
import struct
import subprocess
import tempfile
import time


def bitmask(indices):
    return sum(1 << i for i in indices)


def volume_sign(left, coefficient, right):
    word = left + coefficient + right
    assert len(word) == 15 and len(set(word)) == 15
    count = sum(word[i] > word[j] for i in range(15) for j in range(i + 1, 15))
    return -1 if count % 2 else 1


def main():
    started = time.perf_counter()
    directory = Path(__file__).resolve().parent
    prime = 65521
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    universe = tuple(range(15))
    coefficients = {}
    for degree, expected_count in [(7, 289), (5, 141), (3, 25)]:
        values = []
        for support in combinations(universe, degree):
            if sum(support) != 7 * degree:
                continue
            mask = bitmask(support)
            text = f'septic-auxiliary-torus-v1:15:3815:{degree}:{mask}'
            residue = int.from_bytes(sha256(text.encode('ascii')).digest()[:8], 'big') % 200
            value = residue - (100 if residue < 100 else 99)
            assert value and -100 <= value <= 100
            values.append({'support': support, 'mask': mask, 'value': value})
        assert len(values) == expected_count
        coefficients[degree] = values

    blocks = []
    summary = []
    for length, maximum_weight, full_size in [(1, 22, 1365), (2, 25, 3458), (3, 27, 6475)]:
        degree = length + 3
        basis = defaultdict(list)
        for t_power in range(length):
            exterior_degree = degree - 2 * t_power
            for support in combinations(universe, exterior_degree):
                basis[sum(support) - 7 * exterior_degree].append((t_power, support))
        assert sorted(basis) == list(range(-maximum_weight, maximum_weight + 1))
        assert sum(map(len, basis.values())) == full_size
        assert full_size == sum(comb(15, degree - 2 * i) for i in range(length))
        positions = {w: {label: i for i, label in enumerate(labels)}
                     for w, labels in basis.items()}
        current = []
        for weight in range(maximum_weight + 1):
            rows, columns = basis[weight], basis[-weight]
            assert len(rows) == len(columns)
            current.append({'length': length, 'source_degree': degree,
                            'weight': weight, 'dimension': len(rows),
                            'rows': rows, 'columns': columns,
                            'entries': [[0] * len(columns) for _ in rows]})

        # Each coefficient is expanded into all complementary exterior splits,
        # separately for every allowed pair of t exponents. No row-pair
        # complement lookup or author matrix routine is used.
        for row_power in range(length):
            left_degree = degree - 2 * row_power
            for column_power in range(length):
                coefficient_power = length - 1 - row_power - column_power
                if coefficient_power < 0:
                    continue
                coefficient_degree = 7 - 2 * coefficient_power
                for coefficient in coefficients[coefficient_degree]:
                    support = coefficient['support']
                    support_set = set(support)
                    complement = tuple(i for i in universe if i not in support_set)
                    for left in combinations(complement, left_degree):
                        weight = sum(left) - 7 * left_degree
                        if weight < 0:
                            continue
                        left_set = set(left)
                        right = tuple(i for i in complement if i not in left_set)
                        assert len(right) == degree - 2 * column_power
                        assert sum(right) - 7 * len(right) == -weight
                        row = positions[weight][(row_power, left)]
                        column = positions[-weight][(column_power, right)]
                        matrix = current[weight]['entries']
                        assert matrix[row][column] == 0
                        signed_value = coefficient['value'] * volume_sign(left, support, right)
                        matrix[row][column] = signed_value % prime

        zero = current[0]['entries']
        symmetry = -1 if degree % 2 else 1
        assert all((zero[i][j] - symmetry * zero[j][i]) % prime == 0
                   for i in range(len(zero)) for j in range(len(zero)))
        if symmetry == -1:
            assert len(zero) % 2 == 0 and all(zero[i][i] == 0 for i in range(len(zero)))
        assert current[0]['dimension'] + 2 * sum(b['dimension'] for b in current[1:]) == full_size
        summary.append({'length': length, 'source_degree': degree, 'full_dimension': full_size,
                        'block_dimensions': [b['dimension'] for b in current],
                        'symmetry_sign': symmetry})
        blocks.extend(current)

    assert len(blocks) == 77
    total_entries = sum(block['dimension'] ** 2 for block in blocks)
    assert total_entries == 1005680
    assert max(block['dimension'] for block in blocks) == 303
    for block in blocks:
        flat = [entry for row in block['entries'] for entry in row]
        block['matrix_sha256_u16le'] = sha256(
            struct.pack('<' + 'H' * len(flat), *flat)).hexdigest()
        block['nonzero_entries'] = sum(value != 0 for value in flat)
    reconstruction_seconds = time.perf_counter() - started
    print(f'Independently reconstructed all 77 X15 blocks and {total_entries} entries '
          f'in {reconstruction_seconds:.3f} seconds', flush=True)

    packet = [f'{prime} {len(blocks)}']
    for block in blocks:
        packet.append(f"{block['length']} {block['weight']} {block['dimension']}")
        packet.extend(' '.join(map(str, row)) for row in block['entries'])
    with tempfile.TemporaryDirectory(prefix='septic-auxiliary15-review-') as temporary:
        executable = Path(temporary) / 'determinant'
        subprocess.run(['c++', '-std=c++17', '-O2', str(directory / 'septic-fifteen-auxiliary-review.cpp'),
                        '-o', str(executable)], check=True)
        result = subprocess.run([str(executable)], input='\n'.join(packet) + '\n',
                                text=True, capture_output=True, check=True)
    records = [list(map(int, line.split())) for line in result.stdout.splitlines()]
    assert len(records) == len(blocks)
    for block, (length, weight, size, determinant, pivots) in zip(blocks, records):
        assert (length, weight, size) == (block['length'], block['weight'], block['dimension'])
        assert determinant != 0 and pivots == size
        block['determinant_mod_prime'] = determinant
        block['pivots'] = pivots
    for row in summary:
        row['determinants'] = [b['determinant_mod_prime'] for b in blocks if b['length'] == row['length']]
        print(json.dumps(row), flush=True)

    output = {'status': 'PASS', 'auxiliary_dimension': 15, 'prime': prime,
              'prime_trial_division_verified': True,
              'author_generator_read_or_executed': False,
              'failed_X13_reconstructed_or_replayed': False,
              'method': 'shared coefficients; complementary partitions; literal I,K,J inversion signs',
              'coefficients': coefficients, 'summary': summary, 'blocks': blocks,
              'total_coefficients': sum(map(len, coefficients.values())),
              'total_entries': total_entries,
              'total_nonzero_entries': sum(b['nonzero_entries'] for b in blocks),
              'reconstruction_seconds': reconstruction_seconds,
              'elapsed_seconds': time.perf_counter() - started,
              'independent_python_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'independent_cpp_sha256': sha256((directory / 'septic-fifteen-auxiliary-review.cpp').read_bytes()).hexdigest()}
    (directory / 'septic-fifteen-auxiliary-review.json').write_text(
        json.dumps(output, separators=(',', ':')) + '\n')
    print('PASS: all 77 independently reconstructed X15 determinants are nonzero', flush=True)


if __name__ == '__main__':
    main()
