"""Compare the independent reconstruction with the frozen author arrays.

This performs no new determinant calculation and does not execute the generator.
"""

from hashlib import sha256
from pathlib import Path
import json
import struct


directory = Path(__file__).resolve().parent
expected = {
    'septic-strong17-torus.md': '05555622cbe3fb1a327da2eedf630874b1cc26ce070d99581be91e6d23ae9d52',
    'septic-strong17-torus.py': '2760b927ef783083214734e15676030442a6d3abe8a81ac2ade771ae9519f171',
    'septic-strong17-torus.json': '60536081129fb0da634d38a5e7fe9b191910c6e42de1e996e984e5cdd1ebedae',
}
for filename, digest in expected.items():
    assert sha256((directory / filename).read_bytes()).hexdigest() == digest
author = json.loads((directory / 'septic-strong17-torus.json').read_text())
independent = json.loads((directory / 'septic-strong17-review.json').read_text())
assert author['prime'] == independent['prime'] == 65521
assert author['generator_sha256'] == expected['septic-strong17-torus.py']
assert len(author['coefficients']) == len(independent['coefficients']) == 734
for left, right in zip(author['coefficients'], independent['coefficients']):
    assert left['indices_zero_based'] == right['support']
    assert left['mask'] == right['mask']
    assert left['coefficient'] == right['value']
assert len(author['blocks']) == len(independent['blocks']) == 31
entries_checked = 0
for left, right in zip(author['blocks'], independent['blocks']):
    assert left['weight'] == right['weight']
    assert left['dimension'] == right['dimension']
    assert left['row_masks'] == [sum(1 << i for i in row) for row in right['rows']]
    assert left['column_masks'] == [sum(1 << i for i in row) for row in right['columns']]
    flat = [value for row in right['entries'] for value in row]
    assert left['entries_row_major_mod_prime'] == flat
    packed_hash = sha256(struct.pack('<' + 'H' * len(flat), *flat)).hexdigest()
    assert left['entries_uint16_little_endian_sha256'] == packed_hash
    assert right['matrix_sha256_u16le'] == packed_hash
    assert left['determinant_mod_prime'] == right['determinant_mod_prime'] != 0
    entries_checked += len(flat)
assert entries_checked == 591268
for key, filename in [('independent_python_sha256', 'septic-strong17-review.py'),
                      ('independent_cpp_sha256', 'septic-strong17-review.cpp')]:
    assert independent[key] == sha256((directory / filename).read_bytes()).hexdigest()
summary = {
    'status': 'PASS', 'coefficients_compared': 734, 'blocks_compared': 31,
    'ordered_row_and_column_bases_match': True,
    'entries_compared': entries_checked, 'all_array_hashes_match': True,
    'all_nonzero_determinants_match': True,
    'source_bindings': expected,
    'independent_output_sha256': sha256((directory / 'septic-strong17-review.json').read_bytes()).hexdigest(),
    'comparison_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
}
(directory / 'septic-strong17-array-comparison.json').write_text(
    json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
