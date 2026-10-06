"""Compare successful X15 arrays; inspect failed X13 metadata without replay.

Finite subset counts for both dimensions contain no coefficient reconstruction,
matrix construction, or determinant evaluation for the failed candidate.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import struct


directory = Path(__file__).resolve().parent
bindings = {
    'septic-thirteen-fifteen-auxiliary-extension.md': '5a8cf02b66b378af6c4a365ac52fe7dadfb42f4e4b1bf10ae858d2f51fc70358',
    'septic-odd-auxiliary-torus.py': '933309b3a9cb0dc8c69f365896868b143df76dc323b1e65d6a692bb7db9f2017',
    'septic-auxiliary15-torus.json': 'f48ae6192fc38ff4902f4132ca34564b2fb5e7f48226c13754d9124c43edc530',
    'septic-auxiliary13-torus.json': '20077b2f6eb38770a5ff540fe50a1ff0171fba026c8f7c1a44b847c238beb0f6',
}
for filename, digest in bindings.items():
    assert sha256((directory / filename).read_bytes()).hexdigest() == digest
author = json.loads((directory / 'septic-auxiliary15-torus.json').read_text())
own = json.loads((directory / 'septic-fifteen-auxiliary-review.json').read_text())
assert author['prime'] == own['prime'] == 65521
assert author['generator_sha256'] == bindings['septic-odd-auxiliary-torus.py']
own_coefficients = {(int(degree), row['mask']): row
                    for degree, values in own['coefficients'].items() for row in values}
assert len(own_coefficients) == len(author['coefficients']) == 455
for row in author['coefficients']:
    reconstructed = own_coefficients[(row['degree'], row['mask'])]
    assert row['indices_zero_based'] == reconstructed['support']
    assert row['coefficient'] == reconstructed['value']
entries_checked = 0
assert len(author['blocks']) == len(own['blocks']) == 77
for left, right in zip(author['blocks'], own['blocks']):
    assert (left['string_length'], left['weighted_source_degree'], left['source_weight'], left['dimension']) == (
        right['length'], right['source_degree'], right['weight'], right['dimension'])
    for field, reconstructed_field in [('ordered_row_basis', 'rows'), ('ordered_column_basis', 'columns')]:
        assert len(left[field]) == len(right[reconstructed_field])
        for actual, (t_power, support) in zip(left[field], right[reconstructed_field]):
            assert actual['t_power'] == t_power
            assert actual['indices_zero_based'] == support
            assert actual['mask'] == sum(1 << i for i in support)
    flat = [value for row in right['entries'] for value in row]
    assert left['entries_row_major_mod_prime'] == flat
    digest = sha256(struct.pack('<' + 'H' * len(flat), *flat)).hexdigest()
    assert digest == left['entries_uint16_little_endian_sha256'] == right['matrix_sha256_u16le']
    assert left['determinant_mod_prime'] == right['determinant_mod_prime'] != 0
    entries_checked += len(flat)
assert entries_checked == 1005680

# Inspect only recorded determinants for X13. No arithmetic replay is performed.
failed = json.loads((directory / 'septic-auxiliary13-torus.json').read_text())
assert failed['status'] == 'candidate_failure'
assert failed['generator_sha256'] == bindings['septic-odd-auxiliary-torus.py']
recorded_zero = [(b['string_length'], b['source_weight'], b['dimension'])
                 for b in failed['blocks'] if b['determinant_mod_prime'] == 0]
assert recorded_zero == [(3, 0, 92)] and len(failed['blocks']) == 56

counts = []
for dimension in [13, 15]:
    midpoint = (dimension - 1) // 2
    coefficient_counts = {degree: sum(sum(s) == midpoint * degree
                                      for s in combinations(range(dimension), degree))
                          for degree in [7, 5, 3]}
    length_counts = []
    for length in [1, 2, 3]:
        degree = length + (dimension - 9) // 2
        weights = Counter()
        for power in range(length):
            exterior_degree = degree - 2 * power
            weights.update(sum(s) - midpoint * exterior_degree
                           for s in combinations(range(dimension), exterior_degree))
        assert all(count == weights[-weight] for weight, count in weights.items())
        retained_sizes = [weights[w] for w in range(max(weights) + 1)]
        length_counts.append({'length': length, 'source_degree': degree,
                              'source_dimension': sum(weights.values()),
                              'retained_dimensions': retained_sizes})
    sizes = [size for row in length_counts for size in row['retained_dimensions']]
    counts.append({'auxiliary_dimension': dimension, 'coefficient_counts': coefficient_counts,
                   'length_counts': length_counts, 'retained_block_count': len(sizes),
                   'largest_block': max(sizes), 'retained_entry_count': sum(s * s for s in sizes),
                   'sum_of_cubes': sum(s ** 3 for s in sizes)})
assert [(r['retained_block_count'], r['largest_block'], r['retained_entry_count'], r['sum_of_cubes'])
        for r in counts] == [(56, 92, 73536, 4958930), (77, 303, 1005680, 220901048)]

summary = {'status': 'PASS', 'bindings': bindings,
           'coefficients_compared': 455, 'blocks_compared': 77, 'entries_compared': entries_checked,
           'all_ordered_bases_and_array_hashes_match': True, 'all_77_determinants_match': True,
           'X13_recorded_zero_blocks': recorded_zero, 'X13_replayed': False,
           'subset_counts_only': counts,
           'independent_output_sha256': sha256((directory / 'septic-fifteen-auxiliary-review.json').read_bytes()).hexdigest(),
           'comparison_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}
(directory / 'septic-fifteen-auxiliary-array-comparison.json').write_text(
    json.dumps(summary, indent=2) + '\n')
print(json.dumps({k: v for k, v in summary.items() if k != 'subset_counts_only'}, indent=2))
