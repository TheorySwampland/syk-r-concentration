"""Exact universal beta-quotient lift of the 180 double-star endpoint isolates.

Run with uv run <file>.  Let omega=sum_i e_(2i) wedge e_(2i+1), and
v=sum_(i in V_SUPPORT) e_i.  The coefficient tested is delta=omega^4*v/24.
For every full-H-invariant beta of degree 11 on W=U+<z>, the certificate
constructs 180 pure-U beta cycles b and the known 180 z-alpha beta cycles.
Their induced delta pairing is [0 D; D^T 0], where D is diagonal +/-1.
No critical injection or finite-field rank assumption is used.
"""
from collections import Counter
from itertools import product
import json

EDGES = ([(i, (i + 1) % 5) for i in range(5)]
         + [(a, i) for i in range(5) for a in (5, 6)] + [(5, 6)])
ARCS = [arc for edge in EDGES for arc in (edge, edge[::-1])]
INDEX = {arc: i for i, arc in enumerate(ARCS)}
FULL = (1 << 32) - 1
A_REPS = [21058969, 1145465349, 1145481733,
          1147314710, 1147316756, 1147841040]
CRITICAL_REPS = [1398053, 1398054, 1398057, 1403429, 1403433,
                 1479974, 21058968, 21146260, 22369664, 1145448965,
                 1145481732]
B_REPS = [21583257, 21583258, 1145465365, 1145465381, 1145465413,
          1145465477, 1145481749, 1145481750, 1145481765, 1145481766,
          1146513925, 1146529286, 1146530309, 1146530310, 1162226324,
          1162242565, 1162258949, 1163274884, 1163305604, 1164618256]
V_SUPPORT = [10, 11, 12, 13, 16, 17, 18, 19, 22, 23, 24, 25]


def weight(mask):
    w = [0] * 7
    for i, (a, b) in enumerate(ARCS):
        if (mask >> i) & 1:
            w[a] += 1
            w[b] -= 1
    return w


def character(w):
    return tuple(w[i] - w[0] for i in range(1, 5)) + ((w[5] - w[0]) % 7,)


def orbit(mask):
    result = set()
    for rotation, sign, swap, reverse in product(range(5), (1, -1), (0, 1), (0, 1)):
        p = {i: (sign * i + rotation) % 5 for i in range(5)}
        p[5], p[6] = (6, 5) if swap else (5, 6)
        out = 0
        for i, (a, b) in enumerate(ARCS):
            if (mask >> i) & 1:
                a, b = p[a], p[b]
                if reverse:
                    a, b = b, a
                out |= 1 << INDEX[a, b]
        result.add(out)
    return result


def invariant_complement_polynomial(mask):
    available = [arc for i, arc in enumerate(ARCS) if not (mask >> i) & 1]

    def half_polynomial(arcs):
        result = {}
        w = [0] * 7
        degree = 0
        previous = 0
        for index in range(1 << len(arcs)):
            if index:
                gray = index ^ (index >> 1)
                changed = gray ^ previous
                bit = changed.bit_length() - 1
                delta = 1 if gray & changed else -1
                a, b = arcs[bit]
                w[a] += delta
                w[b] -= delta
                degree += delta
                previous = gray
            result.setdefault(character(w), Counter())[degree] += 1
        return result

    middle = len(available) // 2
    left = half_polynomial(available[:middle])
    right = half_polynomial(available[middle:])
    coefficient = [0] * (len(available) + 1)
    for key, polynomial in left.items():
        opposite = tuple(-value for value in key[:4]) + ((-key[4]) % 7,)
        for i, a in polynomial.items():
            for j, b in right.get(opposite, {}).items():
                coefficient[i + j] += a * b
    return coefficient


def wedge_sign(a, b):
    parity = 0
    while a:
        bit = a & -a
        a -= bit
        parity ^= (b & (bit - 1)).bit_count() % 2
    return -1 if parity else 1


def coefficient(a, b):
    """Return (v index, signed coefficient) in top(z*alpha*b*delta)."""
    if a & b:
        return None
    complement = FULL ^ a ^ b
    full = [i for i in range(16) if (complement >> (2 * i)) & 3 == 3]
    single = [i for i in range(16) if (complement >> (2 * i)) & 3 in (1, 2)]
    if len(full) != 4 or len(single) != 1:
        return None
    v = complement & (3 << (2 * single[0]))
    omega_part = complement ^ v
    sign = (wedge_sign(omega_part, v) * wedge_sign(a, b)
            * wedge_sign(a | b, complement))
    return v.bit_length() - 1, sign


def verify_orbit(representatives, degree, absent):
    monomial = set()
    record = []
    for representative in representatives:
        assert representative.bit_count() == degree
        polynomial = invariant_complement_polynomial(representative)
        assert all(polynomial[i] == 0 for i in absent)
        images = orbit(representative)
        assert not images & monomial
        monomial |= images
        record.append({'representative': representative, 'orbit_size': len(images),
                       'invariant_complement_polynomial': polynomial})
    return sorted(monomial), record


A, a_record = verify_orbit(A_REPS, 11, [9, 11])
B, b_record = verify_orbit(B_REPS, 12, [9, 10, 11])
assert len(A) == 180 and len(B) == 800
eligible = {a: set() for a in A}
selected = {}
row_entries = []
for b in B:
    row = [(a, *entry) for a in A if (entry := coefficient(a, b)) is not None]
    assert len(row) == 1
    a, v, sign = row[0]
    eligible[a].add(v)
    if v in V_SUPPORT and a not in selected:
        selected[a] = {'alpha': a, 'partner': b, 'v_coordinate': v, 'coefficient': sign}
    row_entries.append((a, b, v, sign))
assert len(selected) == 180
assert len({r['partner'] for r in selected.values()}) == 180
# The complete selected-row matrix has a single +/-1 entry in each row,
# in distinct columns, proving its determinant +/-1 over the integers.
assert all(r['coefficient'] in (-1, 1) for r in selected.values())
constraints = {tuple(sorted(v)) for v in eligible.values()}
pairs = {v for v in constraints if len(v) == 2}
# Four disjoint C5 vertex-cover constraints force at least 3+3+3+3=12
# v coordinates in this family of universal monomial partners.
expected_pairs = set()
for offset in range(4):
    cycle = [10 + offset + 4 * i for i in range(5)]
    for i in range(5):
        expected_pairs.add(tuple(sorted((cycle[i], cycle[(i + 1) % 5]))))
assert pairs == expected_pairs
assert len(V_SUPPORT) == 12
assert all(set(v) & set(V_SUPPORT) for v in constraints)
assert not any(set(v) & {30, 31} for v in constraints)

C, critical_record = verify_orbit(CRITICAL_REPS, 10, [11])
assert len(C) == 180
incoming = {character([0] * 7)} | {
    character(weight(1 << i)) for i in range(32)
}
assert all(character(weight(a)) not in incoming for a in A)
assert all(character(weight(b)) not in incoming for b in B)
critical_image_rows = {}
private_pivot = {}
for c in C:
    for i in V_SUPPORT:
        if c & (1 << i):
            continue
        row = c | (1 << i)
        assert character(weight(row)) not in incoming
        # Every nonzero row belongs to just one critical column.
        assert row not in critical_image_rows
        critical_image_rows[row] = c
        private_pivot.setdefault(c, {
            'critical_alpha': c, 'endpoint_alpha': row,
            'coefficient': wedge_sign(1 << i, c)
        })
assert len(private_pivot) == 180
assert len(critical_image_rows) == 1488
# Multiplication by v sends these beta cycles to independent endpoint
# classes.  delta contains v, so every image is annihilated by delta.

print(json.dumps({
    'alpha_orbit': a_record,
    'partner_orbit': b_record,
    'alpha_count': len(A),
    'universal_partner_count': len(B),
    'v_support': V_SUPPORT,
    'v_arc': [ARCS[i] for i in V_SUPPORT],
    'normalized_coefficient': 'delta = omega^4 wedge v / 24',
    'eligible_v_count_histogram': dict(Counter(map(len, eligible.values()))),
    'distinct_v_constraint_count': len(constraints),
    'selected_minor_dimension': len(selected),
    'selected_minor_absolute_determinant': 1,
    'induced_hyperbolic_subspace_dimension': 2 * len(selected),
    'minimum_v_support_for_this_partner_family': 12,
    'neutral_edge_v_support_coverage': 0,
    'no_z_invariant_theta_endpoint_corank_lower_bound': len(A) + len(B),
    'generic_rank_gain_over_no_z_invariant_theta': 2 * len(selected),
    'diagonal_minor': [selected[a] for a in A],
    'critical_orbit': critical_record,
    'critical_v_image_entry_count': len(critical_image_rows),
    'critical_v_image_quotient_rank': len(private_pivot),
    'critical_v_image_vector_character_count': 0,
    'pure_delta_endpoint_corank_lower_bound': len(private_pivot),
    'critical_v_private_minor': [private_pivot[c] for c in C]
}, indent=2))
