"""Independent coefficient-first reconstruction of every strong-17 block.

Written from the declarative mathematical recipe before reading or executing
the author's generator. No author module or recorded matrix is imported.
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


def literal_volume_sign(coefficient, left, right):
    word = coefficient + left + right
    assert len(word) == 17 and len(set(word)) == 17
    inversions = sum(word[i] > word[j]
                     for i in range(17) for j in range(i + 1, 17))
    return -1 if inversions % 2 else 1


def mask(indices):
    return sum(1 << i for i in indices)


def main():
    started = time.perf_counter()
    prime = 65521
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    directory = Path(__file__).resolve().parent
    universe = tuple(range(17))

    coefficients = []
    for support in combinations(universe, 7):
        if sum(support) != 56:
            continue
        bitmask = mask(support)
        digest = sha256(f'septic17-torus-v1:1707:{bitmask}'.encode('ascii')).digest()
        residue = int.from_bytes(digest[:8], 'big') % 200
        value = residue - (100 if residue < 100 else 99)
        assert value != 0 and -100 <= value <= 100
        coefficients.append({'support': support, 'mask': bitmask, 'value': value})
    assert len(coefficients) == 734

    by_weight = defaultdict(list)
    for support in combinations(universe, 5):
        by_weight[sum(support) - 40].append(support)
    assert sorted(by_weight) == list(range(-30, 31))
    assert sum(map(len, by_weight.values())) == comb(17, 5) == 6188
    positions = {weight: {support: index for index, support in enumerate(basis)}
                 for weight, basis in by_weight.items()}

    blocks = []
    for weight in range(31):
        rows, columns = by_weight[weight], by_weight[-weight]
        assert len(rows) == len(columns)
        blocks.append({'weight': weight, 'dimension': len(rows),
                       'rows': rows, 'columns': columns,
                       'entries': [[0] * len(columns) for _ in rows]})

    # Enumerate each coefficient's ten-variable complement and split it into
    # two five-sets. This preserves the actual shared coefficient throughout.
    filled = 0
    for coefficient in coefficients:
        support = coefficient['support']
        support_set = set(support)
        complement = tuple(i for i in universe if i not in support_set)
        for left in combinations(complement, 5):
            weight = sum(left) - 40
            if weight < 0:
                continue
            left_set = set(left)
            right = tuple(i for i in complement if i not in left_set)
            assert sum(right) - 40 == -weight
            row = positions[weight][left]
            column = positions[-weight][right]
            matrix = blocks[weight]['entries']
            assert matrix[row][column] == 0
            value = coefficient['value'] * literal_volume_sign(support, left, right)
            matrix[row][column] = value % prime
            filled += 1

    zero = blocks[0]['entries']
    assert all(zero[i][i] == 0 for i in range(len(zero)))
    assert all((zero[i][j] + zero[j][i]) % prime == 0
               for i in range(len(zero)) for j in range(len(zero)))
    assert blocks[0]['dimension'] + 2 * sum(b['dimension'] for b in blocks[1:]) == 6188
    entry_count = sum(b['dimension'] ** 2 for b in blocks)
    assert entry_count == 591268

    # All 31 arrays now exist independently, before compilation or elimination.
    for block in blocks:
        flat = [value for row in block['entries'] for value in row]
        block['matrix_sha256_u16le'] = sha256(
            struct.pack('<' + 'H' * len(flat), *flat)).hexdigest()
        block['nonzero_entries'] = sum(value != 0 for value in flat)
    reconstruction_seconds = time.perf_counter() - started
    print(f'Reconstructed all 31 blocks: {entry_count} entries, '
          f'{filled} nonzero entries, {reconstruction_seconds:.3f} seconds', flush=True)

    packet = [f'{prime} {len(blocks)}']
    for block in blocks:
        packet.append(f"{block['weight']} {block['dimension']}")
        packet.extend(' '.join(map(str, row)) for row in block['entries'])
    with tempfile.TemporaryDirectory(prefix='septic-strong17-review-') as temporary:
        executable = Path(temporary) / 'determinant'
        subprocess.run(['c++', '-std=c++17', '-O2', str(directory / 'septic-strong17-review.cpp'),
                        '-o', str(executable)], check=True)
        result = subprocess.run([str(executable)], input='\n'.join(packet) + '\n',
                                text=True, capture_output=True, check=True)
    determinant_rows = [list(map(int, line.split())) for line in result.stdout.splitlines()]
    assert len(determinant_rows) == 31
    for block, (weight, dimension, determinant, pivots) in zip(blocks, determinant_rows):
        assert weight == block['weight'] and dimension == block['dimension']
        assert determinant != 0 and pivots == dimension
        block['determinant_mod_prime'] = determinant
        block['pivots'] = pivots
        print(f'weight {weight:2d}: size {dimension:3d}, determinant {determinant}', flush=True)

    output = {'prime': prime, 'prime_trial_division_verified': True,
              'independent_recipe': 'coefficient-complement partitions; literal 17-tuple inversions',
              'generator_read_or_executed': False,
              'coefficients': coefficients, 'blocks': blocks,
              'coefficient_count': len(coefficients), 'full_dimension': 6188,
              'entry_count': entry_count, 'nonzero_entry_count': filled,
              'reconstruction_seconds': reconstruction_seconds,
              'elapsed_seconds': time.perf_counter() - started,
              'independent_python_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'independent_cpp_sha256': sha256((directory / 'septic-strong17-review.cpp').read_bytes()).hexdigest()}
    destination = directory / 'septic-strong17-review.json'
    destination.write_text(json.dumps(output, separators=(',', ':')) + '\n')
    print('PASS: independent reconstruction and all 31 determinants', flush=True)


if __name__ == '__main__':
    main()
