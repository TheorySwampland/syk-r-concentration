"""Construct the actual zero-weight four-free-factor quotient algebra.

Run the allocation-free gate:
    uv run --no-project python <this file> --output <record.json>

The algebra is (E_7 / Ann(phi))^tensor4 tensor Lambda(C^3), at torus weight
zero. Its basis lifts are literal exterior monomials in 31 variables.
This file supplies a sparse Koszul-entry iterator but performs no rank test.
"""

import argparse
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path


LOCAL_NAME = ("1", "z", "p1", "p2", "p3", "u", "tau")
LOCAL_DEGREE = (0, 1, 2, 2, 2, 3, 4)
# Coordinates: z, x1, y1, x2, y2, x3, y3.
LOCAL_LIFT = (0, 1, 6, 24, 96, 84, 30)
LOCAL_PHI = ((7, 1), (25, 1), (97, 1), (42, 1), (84, 1))


def wedge_sign(left, right):
    if left & right:
        return 0
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left -= bit
    return -1 if parity else 1


def local_product(left, right):
    """Return (state, coefficient), or None."""
    if left == 0:
        return right, 1
    if right == 0:
        return left, 1
    if left in (2, 3, 4) and right in (2, 3, 4) and left != right:
        return 6, 1
    if (left, right) == (1, 5):
        return 6, 1
    if (left, right) == (5, 1):
        return 6, -1
    return None


def multiply_form(left, right):
    result = Counter()
    for left_mask, left_value in left:
        for right_mask, right_value in right:
            sign = wedge_sign(left_mask, right_mask)
            if sign:
                result[left_mask | right_mask] += (
                    sign * left_value * right_value
                )
    return {mask: value for mask, value in result.items() if value}


def verify_local_quotient():
    """Check products after multiplication by the literal physical phi."""
    for left in range(7):
        for right in range(7):
            raw = multiply_form(
                [(LOCAL_LIFT[left], 1)], [(LOCAL_LIFT[right], 1)]
            )
            physical = multiply_form(LOCAL_PHI, raw.items())
            product = local_product(left, right)
            representative = (
                [(LOCAL_LIFT[product[0]], product[1])] if product else []
            )
            reduced = multiply_form(LOCAL_PHI, representative)
            if physical != reduced:
                raise AssertionError((left, right, physical, reduced))


def degree(state):
    return sum(LOCAL_DEGREE[value] for value in state[:4]) + state[4].bit_count()


def basis(degree_value, spectator_pair_invariant=False):
    spectator_basis = (0, 3, 4, 7) if spectator_pair_invariant else range(8)
    return [
        (*local, spectator)
        for local in itertools.product(range(7), repeat=4)
        for spectator in spectator_basis
        if sum(LOCAL_DEGREE[value] for value in local)
        + spectator.bit_count()
        == degree_value
    ]


def lift(state):
    return sum(
        LOCAL_LIFT[value] << (7 * index)
        for index, value in enumerate(state[:4])
    ) | (state[4] << 28)


def product(left, right):
    """Multiply in the actual graded tensor quotient."""
    spectator_sign = wedge_sign(left[4], right[4])
    if not spectator_sign:
        return None
    left_degree = [LOCAL_DEGREE[value] for value in left[:4]]
    right_degree = [LOCAL_DEGREE[value] for value in right[:4]]
    left_degree.append(left[4].bit_count())
    right_degree.append(right[4].bit_count())
    parity = sum(
        left_degree[i] * right_degree[j]
        for i in range(5)
        for j in range(i)
    ) % 2
    coefficient = spectator_sign * (-1 if parity else 1)
    result = []
    for left_value, right_value in zip(left[:4], right[:4]):
        local = local_product(left_value, right_value)
        if local is None:
            return None
        result.append(local[0])
        coefficient *= local[1]
    return (*result, left[4] | right[4]), coefficient


def multiplier_entry(coefficient, source, target_index, prime):
    """Yield nonzero entries of multiplication by one actual lifted six-form.

    coefficient is an iterable of (degree-six state, integer coefficient).
    Rows and columns refer to the degree-eleven and degree-five quotient bases.
    """
    coefficient = tuple(coefficient)
    for column, source_state in enumerate(source):
        accumulator = Counter()
        for coefficient_state, coefficient_value in coefficient:
            result = product(coefficient_state, source_state)
            if result is not None:
                target_state, value = result
                accumulator[target_index[target_state]] += (
                    coefficient_value * value
                )
        for row, value in accumulator.items():
            value %= prime
            if value:
                yield row, column, value


def koszul_entry(coefficient_tuple, prime, spectator_pair_invariant=False):
    """Stream the four-active-factor Koszul matrix.

    Each of the four multiplier coefficient lists is reused in all its three
    Koszul blocks. No independent matrix entries are substituted.
    """
    source = basis(5, spectator_pair_invariant)
    target = basis(11, spectator_pair_invariant)
    target_index = {state: index for index, state in enumerate(target)}
    pair = list(itertools.combinations(range(4), 2))
    triple = list(itertools.combinations(range(4), 3))
    triple_index = {subset: index for index, subset in enumerate(triple)}
    for generator, coefficient in enumerate(coefficient_tuple):
        placement = []
        for pair_index, subset in enumerate(pair):
            if generator in subset:
                continue
            row_block = triple_index[tuple(sorted((*subset, generator)))]
            sign = -1 if sum(value < generator for value in subset) % 2 else 1
            placement.append((row_block, pair_index, sign))
        for row, column, value in multiplier_entry(
            coefficient, source, target_index, prime
        ):
            for row_block, column_block, sign in placement:
                yield (
                    row_block * len(target) + row,
                    column_block * len(source) + column,
                    sign * value % prime,
                )


def support_count():
    """Count generic support one source column at a time."""
    source = basis(5)
    coefficient = basis(6)
    count = 0
    maximum_column = 0
    for source_state in source:
        occupied = set()
        for coefficient_state in coefficient:
            result = product(coefficient_state, source_state)
            if result is not None:
                occupied.add(result[0])
        count += len(occupied)
        maximum_column = max(maximum_column, len(occupied))
    return count, maximum_column


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    verify_local_quotient()
    hilbert = [
        len(basis(degree_value))
        for degree_value in range(20)
    ]
    support, maximum_column = support_count()
    result = {
        "status": "actual quotient constructor; no physical rank test",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "local_basis": list(LOCAL_NAME),
        "local_degree": list(LOCAL_DEGREE),
        "local_lift_bit_mask": list(LOCAL_LIFT),
        "local_phi": list(LOCAL_PHI),
        "all_49_local_products_verified_after_physical_phi_multiplication": True,
        "four_factor_plus_three_spectator_hilbert": hilbert,
        "degree_six_actual_multiplier_quotient_dimension": hilbert[6],
        "koszul_row_count": 4 * hilbert[11],
        "koszul_column_count": 6 * hilbert[5],
        "one_multiplier_generic_support_count": support,
        "one_multiplier_maximum_column_support": maximum_column,
        "koszul_generic_support_count": 12 * support,
        "matrix_allocated": False,
        "rank_tested": False,
    }
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
