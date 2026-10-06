"""Entry and exact-scalar comparison after independent X13 reconstruction.

No determinant or accepted 92-dimensional rank is recomputed here.
"""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import struct


directory = Path(__file__).resolve().parent
bindings = {
    'septic-thirteen-schur-repair.md': 'c2f8d7c57d4f41ff178c4b51d1e68d9f5faf9206b41bb58345729d382dd80e84',
    'septic-auxiliary13-torus.json': '20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6',
    'septic-thirteen-zero-block-diagnostic.json': 'af8b27385f5d12fdeb8fde661ab4c971692a31d36ba86ba7bb4e9c1b3908224e',
    'septic-thirteen-torus-obstruction-review.md': '39ea34048e9187d15463d1a5f1dc9e644e23f96c783bb3d61bb275d9c2a4875e',
    'septic-thirteen-opposite-weight-schur-diagnostic.py': '7d7151b1128ca344e64b1ef280dfec90dcd76faad01eb59d512f04899248bf10',
    'septic-thirteen-opposite-weight-schur-diagnostic.json': 'cd474c4af615eb36f9727f7e77b84dcca93857baac3cb376e768514bf8b60250',
}
for filename, digest in bindings.items():
    assert sha256((directory / filename).read_bytes()).hexdigest() == digest
original = json.loads((directory / 'septic-auxiliary13-torus.json').read_text())
schur = json.loads((directory / 'septic-thirteen-opposite-weight-schur-diagnostic.json').read_text())
own = json.loads((directory / 'septic-thirteen-schur-repair-review.json').read_text())
prime = own['prime']
assert prime == original['prime'] == 65521
coefficients = {(int(degree), entry['mask']): entry
                for degree, entries in own['coefficients'].items() for entry in entries}
assert len(coefficients) == len(original['coefficients']) == 185
for entry in original['coefficients']:
    independent = coefficients[(entry['degree'], entry['mask'])]
    assert entry['indices_zero_based'] == independent['support']
    assert entry['coefficient'] == independent['value']


def compare_basis(author, reconstructed):
    assert len(author) == len(reconstructed)
    for label, (power, support) in zip(author, reconstructed):
        assert label['t_power'] == power
        assert label['indices_zero_based'] == support
        assert label['mask'] == sum(1 << index for index in support)


author_blocks = {(b['string_length'], b['source_weight']): b for b in original['blocks']}
entries_checked = 0
for block in own['blocks']:
    key = (block['length'], block['weight'])
    assert key != (3, 0)
    author = author_blocks[key]
    assert author['dimension'] == block['dimension']
    compare_basis(author['ordered_row_basis'], block['rows'])
    compare_basis(author['ordered_column_basis'], block['columns'])
    flat = [value % prime for row in block['integer_entries'] for value in row]
    assert flat == author['entries_row_major_mod_prime']
    digest = sha256(struct.pack('<' + 'H' * len(flat), *flat)).hexdigest()
    assert digest == block['matrix_sha256_u16le'] == author['entries_uint16_little_endian_sha256']
    assert author['determinant_mod_prime'] == block['determinant_mod_prime'] != 0
    entries_checked += len(flat)
assert len(own['blocks']) == 55 and entries_checked == 65072

assert schur['old_integer_matrix'] == own['weight15_matrix_integer']
compare_basis(schur['ordered_positive_basis'], own['weight15_row_basis'])
compare_basis(schur['ordered_negative_basis'], own['weight15_column_basis'])
aliases = {'plus_cubic': 'plus3', 'minus_cubic': 'minus3',
           'plus_quintic': 'plus5', 'minus_quintic': 'minus5'}
for name, alias in aliases.items():
    assert schur['kernel_pairing_rows'][alias] == own['pairing_rows'][name]
    power, support = own['directions'][name]
    assert schur['actual_directions'][alias] == {'t_power': power, 'indices_zero_based': support}
assert schur['integer_rhs'] == [list(row) for row in zip(*own['four_right_hand_sides'])]
assert schur['rational_solution'] == [list(row) for row in zip(*own['four_exact_solutions'])]
for scalar in schur['schur_scalar_results']:
    plus = 'plus_cubic' if scalar['plus_degree'] == 3 else 'plus_quintic'
    minus = 'minus_cubic' if scalar['minus_degree'] == 3 else 'minus_quintic'
    key = f'{plus}/{minus}'
    assert scalar['schur_scalar'] == own['schur_scalars'][key]
    assert Fraction(scalar['schur_scalar']) != 0
    offset = 0 if scalar['minus_degree'] == 3 else 2
    first = sum(Fraction(value) * Fraction(solution)
                for value, solution in zip(own['pairing_rows'][plus][0],
                                           own['four_exact_solutions'][offset + 1]))
    second = sum(Fraction(value) * Fraction(solution)
                 for value, solution in zip(own['pairing_rows'][plus][1],
                                            own['four_exact_solutions'][offset]))
    assert str(first) == scalar['first_contraction']
    assert str(second) == scalar['second_contraction']

summary = {'status': 'PASS', 'bindings': bindings,
           'coefficients_compared': 185, 'new_blocks_compared': 55,
           'new_entries_compared': entries_checked,
           'all_ordered_bases_array_hashes_and_determinants_match': True,
           'exact_weight15_matrix_matches': True,
           'all_8_kernel_pairing_rows_match': True,
           'all_4_rhs_and_exact_solutions_match': True,
           'all_4_exact_schur_scalars_match': True,
           'accepted_92_block_replayed': False,
           'new_perturbed_coefficient_trial': False,
           'independent_output_sha256': sha256((directory / 'septic-thirteen-schur-repair-review.json').read_bytes()).hexdigest(),
           'comparison_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}
(directory / 'septic-thirteen-schur-repair-array-comparison.json').write_text(
    json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
