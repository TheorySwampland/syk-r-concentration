"""Filtered exact certificate for a quotient-compression obstruction.

Adapted from stabilizer-compression-rank.py. Every selected generator also
annihilates Q_phi psi; the final octad completion supplies a simple zero.

Run with:
    uv run --with numpy --with python-flint python <script> [--code golay]

The reduction Z[i] -> F_257 sends i to 16. A nonzero reduced minor proves
that the corresponding complex minor is nonzero.
"""

import argparse
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import random
import time

import numpy as np
from flint import nmod_mat


N = 26
QUBITS = N // 2
MODULUS = 257
IMAGINARY = 16
MASK = (1 << QUBITS) - 1


def binary_basis(words):
    pivot = {}
    selected = []
    for original in words:
        word = original
        while word:
            top = word.bit_length() - 1
            if top in pivot:
                word ^= pivot[top]
            else:
                pivot[top] = word
                selected.append(original)
                break
    return selected


def symplectic(left, right):
    return (
        ((left & MASK) & (right >> QUBITS)).bit_count()
        + ((left >> QUBITS) & (right & MASK)).bit_count()
    ) & 1


def multiply(left, right):
    x, z, phase = left
    xx, zz, pp = right
    return x ^ xx, z ^ zz, (phase + pp + 2 * (z & xx).bit_count()) % 4


def majorana_word(support, initial_phase=0):
    result = (0, 0, initial_phase)
    for index in range(N):
        if (support >> index) & 1:
            site, even = divmod(index, 2)
            result = multiply(
                result,
                (1 << site, ((1 << site) - 1) | (even << site), even),
            )
    return result


def binary_label(pauli):
    return pauli[0] | (pauli[1] << QUBITS)


def canonical_pauli(label):
    x, z = label & MASK, label >> QUBITS
    return x, z, (x & z).bit_count() % 4


def dual_frame(stabilizer):
    rows = [
        [(word >> QUBITS) | ((word & MASK) << QUBITS), 1 << index]
        for index, word in enumerate(stabilizer)
    ]
    pivots = []
    cursor = 0
    for column in range(2 * QUBITS):
        found = next(
            (row for row in range(cursor, QUBITS) if (rows[row][0] >> column) & 1),
            None,
        )
        if found is None:
            continue
        rows[cursor], rows[found] = rows[found], rows[cursor]
        for row in range(QUBITS):
            if row != cursor and ((rows[row][0] >> column) & 1):
                rows[row][0] ^= rows[cursor][0]
                rows[row][1] ^= rows[cursor][1]
        pivots.append(column)
        cursor += 1
        if cursor == QUBITS:
            break
    assert cursor == QUBITS
    dual = []
    for index in range(QUBITS):
        word = sum(
            1 << column
            for row, column in enumerate(pivots)
            if (rows[row][1] >> index) & 1
        )
        for previous, vector in enumerate(dual):
            if symplectic(word, vector):
                word ^= stabilizer[previous]
        dual.append(word)
    assert all(
        symplectic(x, z) == (i == j)
        for i, x in enumerate(dual)
        for j, z in enumerate(stabilizer)
    )
    assert all(symplectic(x, y) == 0 for x in dual for y in dual)
    return dual


def code_generators(kind):
    if kind == "golay":
        polynomial = sum(1 << exponent for exponent in (11, 9, 7, 6, 5, 1, 0))
        result = []
        for shift in range(12):
            word = polynomial << shift
            result.append(word | ((word.bit_count() & 1) << 23))
        result.append((1 << 24) | (1 << 25))
        return result
    row = int("0010111110111", 2)
    return [
        (1 << index)
        | ((((row << index) | (row >> (QUBITS - index))) & MASK) << QUBITS)
        for index in range(QUBITS)
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", choices=["golay"], default="golay")
    parser.add_argument("--count", type=int, default=256)
    parser.add_argument("--phi", type=lambda value: int(value, 0), default=0x27)
    parser.add_argument("--seed", type=int, default=20261115)
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    stored = None
    if args.certificate:
        stored = json.loads(args.certificate.read_text())
        args.code = stored["code"]
        args.phi = int(stored["target_tetrad"], 16)
        args.count = len(stored["annihilator_generators"])
        args.seed = stored["seed"]
        args.full = stored["sector"] == "positive_parity"
    if args.full:
        parser.error("This bounded probe only forms the 2048-dimensional octad sector.")
    started = time.monotonic()
    original = code_generators(args.code)
    assert len(binary_basis(original)) == QUBITS
    assert all((a & b).bit_count() % 2 == 0 for a in original for b in original)
    words = [0]
    for generator in original:
        words += [word ^ generator for word in words]
    assert len(set(words)) == 1 << QUBITS
    assert not any(word.bit_count() == 4 for word in words)
    octads = sorted(word for word in words if word.bit_count() == 8)
    parity = (1 << N) - 1
    octad = octads[0]
    assert args.phi.bit_count() == 4
    assert args.phi >> 24 == 0
    assert (args.phi & octad).bit_count() % 2 == 1
    completion_tetrad = 0x125
    assert completion_tetrad & octad == completion_tetrad
    assert (completion_tetrad & args.phi).bit_count() == 3
    allowed_octad_rank = len(binary_basis(
        word for word in octads if (word & args.phi).bit_count() % 2 == 0
    ))
    basis = binary_basis([parity, octad, *original])
    assert len(basis) == QUBITS and basis[:2] == [parity, octad]
    if stored:
        assert [hex(word) for word in basis] == stored["stabilizer_basis_majorana"]
        assert hex(octad) == stored["selected_octad"]
    stabilizer = [binary_label(majorana_word(word)) for word in basis]
    assert stabilizer[0] == MASK << QUBITS
    dual = dual_frame(stabilizer)
    stabilizer_pauli = list(map(canonical_pauli, stabilizer))
    dual_pauli = list(map(canonical_pauli, dual))
    drop = 1 if args.full else 2
    dimension = 1 << (QUBITS - drop)
    assert dimension <= 2048
    parity_table = np.array([word.bit_count() & 1 for word in range(dimension)])
    column = np.arange(dimension, dtype=np.int64)
    matrix = np.zeros((dimension, dimension), dtype=np.int64)
    rng = random.Random(args.seed)
    choices = []
    coefficient = defaultdict(int)
    attempts = 0
    while len(choices) < args.count:
        attempts += 1
        selected_choice = stored["annihilator_generators"][len(choices)] if stored else None
        if selected_choice:
            codeword = int(selected_choice["octad"], 16)
            support = int(selected_choice["tetrad"], 16)
            assert codeword in octads
            assert support.bit_count() == 4 and support & codeword == support
        else:
            codeword = rng.choice(octads)
            support = sum(1 << index for index in rng.sample(
                [index for index in range(N) if (codeword >> index) & 1], 4
            ))
        if (codeword & args.phi).bit_count() % 2:
            assert selected_choice is None
            continue
        if not args.full and (support & octad).bit_count() % 2:
            assert selected_choice is None
            continue
        pauli = majorana_word(support, initial_phase=2)
        label = binary_label(pauli)
        alpha = sum(symplectic(label, word) << i for i, word in enumerate(stabilizer))
        beta = sum(symplectic(word, label) << i for i, word in enumerate(dual))
        code_label = binary_label(majorana_word(codeword))
        control = sum(symplectic(word, code_label) << i for i, word in enumerate(dual))
        if (control >> drop) == 0:
            assert selected_choice is None
            continue
        assert (alpha & ((1 << drop) - 1)) == 0
        assert (alpha & control).bit_count() % 2 == 0
        product = (0, 0, 0)
        for index in range(QUBITS):
            if (alpha >> index) & 1:
                product = multiply(product, dual_pauli[index])
        for index in range(QUBITS):
            if (beta >> index) & 1:
                product = multiply(product, stabilizer_pauli[index])
        assert binary_label(product) == label
        phase = (pauli[2] - product[2]) % 4
        assert phase % 2 == (alpha & beta).bit_count() % 2
        weight = selected_choice["weight"] if selected_choice else rng.choice(
            [value for value in range(-7, 8) if value]
        )
        active = parity_table[column & (control >> drop)].astype(bool)
        selected = column[active]
        sign = 1 - 2 * parity_table[selected & (beta >> drop)]
        row = selected ^ (alpha >> drop)
        entry = 2 * weight * pow(IMAGINARY, phase, MODULUS) * sign
        matrix[row, selected] = (matrix[row, selected] + entry) % MODULUS
        stabilizer_product = (0, 0, 0)
        for index in range(QUBITS):
            if (control >> index) & 1:
                stabilizer_product = multiply(stabilizer_product, stabilizer_pauli[index])
        partner = codeword ^ support
        product_pauli = multiply(pauli, stabilizer_product)
        partner_pauli = majorana_word(partner, initial_phase=2)
        assert binary_label(product_pauli) == binary_label(partner_pauli)
        phase_difference = (product_pauli[2] - partner_pauli[2]) % 4
        assert phase_difference in (0, 2)
        partner_sign = 1 if phase_difference == 0 else -1
        coefficient[support] += weight
        coefficient[partner] -= partner_sign * weight
        choices.append({"octad": hex(codeword), "tetrad": hex(support), "weight": weight})
    assert np.all(matrix[:, 0] == 0) and np.all(matrix[0, :] == 0)
    if stored:
        assert {hex(word): value for word, value in sorted(coefficient.items()) if value} == (
            stored["quartic_coefficients"]
        )
    print(
        f"Built {args.code} matrix: dimension={dimension}, "
        f"generators={args.count}, distinct_quartics={sum(bool(x) for x in coefficient.values())}",
        flush=True,
    )
    rank_started = time.monotonic()
    reduced = nmod_mat(dimension, dimension, matrix.ravel().tolist(), MODULUS)
    rank = reduced.rank()
    result = {
        "code": args.code,
        "N": N,
        "sector": "positive_parity" if args.full else "positive_parity_and_octad",
        "dimension": dimension,
        "rank_mod_257": rank,
        "corank_mod_257": dimension - rank,
        "imaginary_image": IMAGINARY,
        "seed": args.seed,
        "selected_generator_count": args.count,
        "stabilizer_basis_majorana": [hex(word) for word in basis],
        "selected_octad": hex(octad),
        "target_tetrad": hex(args.phi),
        "completion_tetrad": hex(completion_tetrad),
        "allowed_octad_span_rank": allowed_octad_rank,
        "all_base_generators_annihilate_target": all(
            (int(item["octad"], 16) & args.phi).bit_count() % 2 == 0
            for item in choices
        ),
        "quartic_coefficients": {
            hex(word): value for word, value in sorted(coefficient.items()) if value
        },
        "annihilator_generators": choices,
        "rank_seconds": time.monotonic() - rank_started,
        "total_seconds": time.monotonic() - started,
    }
    if rank == dimension - 1 and not args.full:
        coefficient_l1 = sum(abs(value) for value in coefficient.values())
        completion_weight = coefficient_l1 + 1
        qa = majorana_word(completion_tetrad, initial_phase=2)
        qb_support = octad ^ completion_tetrad
        qb = majorana_word(qb_support, initial_phase=2)
        qa_s = multiply(qa, stabilizer_pauli[1])
        assert binary_label(qa_s) == binary_label(qb)
        difference = (qa_s[2] - qb[2]) % 4
        assert difference in (0, 2)
        partner_sign = 1 if difference == 0 else -1
        completed = dict(coefficient)
        completed[completion_tetrad] = completed.get(completion_tetrad, 0) + completion_weight
        completed[qb_support] = completed.get(qb_support, 0) - partner_sign * completion_weight
        result["completion"] = {
            "base_coefficient_l1_norm": coefficient_l1,
            "weight": completion_weight,
            "partner_tetrad": hex(qb_support),
            "Q_A_S_equals_signed_Q_B": partner_sign,
            "minus_sector_singular_value_lower_bound": coefficient_l1 + 2,
            "full_positive_parity_corank": 1,
            "quartic_coefficients": {
                hex(word): value for word, value in sorted(completed.items()) if value
            },
        }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("quartic_coefficients", "annihilator_generators", "completion")}, indent=2))


if __name__ == "__main__":
    main()
