"""Retain bounded RM32 sectors and certify a quartic-annihilator minor.

Run:
    uv run --with numpy --with python-flint python <script> --peels 10

Only sectors of dimension at most 512 are permitted. The existing finite
Golay certificates are not executed by importing their Pauli utilities.
"""

import argparse
from collections import defaultdict, deque
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import random
import time

import numpy as np
from flint import nmod_mat


ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "pauli_frame", ROOT / "stabilizer-compression-rank.py"
)
frame = importlib.util.module_from_spec(spec)
spec.loader.exec_module(frame)
frame.N = 34
frame.QUBITS = 17
frame.MASK = (1 << 17) - 1


def component_record(graph):
    remaining = set(range(len(graph)))
    result = []
    while remaining:
        initial = min(remaining)
        color = {initial: 0}
        queue = deque([initial])
        bipartite = True
        while queue:
            vertex = queue.popleft()
            for neighbor in graph[vertex]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[vertex]
                    queue.append(neighbor)
                elif color[neighbor] == color[vertex]:
                    bipartite = False
        remaining.difference_update(color)
        sizes = [sum(value == bit for value in color.values()) for bit in (0, 1)]
        result.append({
            "size": len(color),
            "bipartite": bipartite,
            "color_size": sizes if bipartite else None,
            "rank_bound": 2 * min(sizes) if bipartite else len(color),
        })
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--peels", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20261116)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    stored = json.loads(args.certificate.read_text()) if args.certificate else None
    if stored:
        args.peels = stored["peel_count"]
        args.seed = stored["seed"]
    stored_weight = {
        (item["octad"], item["tetrad"]): item["weight"]
        for item in stored["annihilator_generators"]
    } if stored else {}
    started = time.monotonic()
    source = json.loads((ROOT / "rm32-residual-16.json").read_text())
    assert 6 <= args.peels <= 10
    original = [int(word, 16) for word in source["generators"]]
    words = [0]
    for generator in original:
        words += [word ^ generator for word in words]
    assert len(set(words)) == 1 << 16
    octads = sorted(word for word in words if word.bit_count() == 8)
    peel = source["peel"][:args.peels]
    processed = [int(source["initial_octad"], 16)]
    for codeword_hex, tetrad_hex in peel:
        codeword, tetrad = int(codeword_hex, 16), int(tetrad_hex, 16)
        assert codeword in octads and tetrad.bit_count() == 4
        assert tetrad & codeword == tetrad
        assert all((tetrad & word).bit_count() % 2 == 0 for word in processed)
        assert len(frame.binary_basis([*processed, codeword])) == len(processed) + 1
        processed.append(codeword)
    parity = (1 << 34) - 1
    basis = frame.binary_basis([parity, *processed, *original, (1 << 32) | (1 << 33)])
    assert len(basis) == 17 and basis[:len(processed) + 1] == [parity, *processed]
    if stored:
        assert [hex(word) for word in basis] == stored["stabilizer_basis_majorana"]
    stabilizer = [frame.binary_label(frame.majorana_word(word)) for word in basis]
    dual = frame.dual_frame(stabilizer)
    z_pauli = list(map(frame.canonical_pauli, stabilizer))
    x_pauli = list(map(frame.canonical_pauli, dual))
    drop = len(processed) + 1
    dimension = 1 << (17 - drop)
    assert dimension <= 512
    column = np.arange(dimension, dtype=np.int64)
    parity_table = np.array([word.bit_count() & 1 for word in range(dimension)])
    matrix = np.zeros((dimension, dimension), dtype=np.int64)
    graph = [set() for _ in range(dimension)]
    coefficient = defaultdict(int)
    generators = []
    rng = random.Random(args.seed)
    cache = {}
    for codeword in octads:
        code_label = frame.binary_label(frame.majorana_word(codeword))
        control = sum(
            frame.symplectic(word, code_label) << index
            for index, word in enumerate(dual)
        )
        if control >> drop == 0:
            continue
        code_pauli = (0, 0, 0)
        for index in range(17):
            if (control >> index) & 1:
                code_pauli = frame.multiply(code_pauli, z_pauli[index])
        support_indices = [index for index in range(32) if (codeword >> index) & 1]
        for indices in combinations(support_indices, 4):
            support = sum(1 << index for index in indices)
            partner = support ^ codeword
            if support > partner:
                continue
            if any((support & word).bit_count() % 2 for word in processed):
                continue
            if support not in cache:
                pauli = frame.majorana_word(support, initial_phase=2)
                label = frame.binary_label(pauli)
                alpha = sum(
                    frame.symplectic(label, word) << index
                    for index, word in enumerate(stabilizer)
                )
                beta = sum(
                    frame.symplectic(word, label) << index
                    for index, word in enumerate(dual)
                )
                product = (0, 0, 0)
                for index in range(17):
                    if (alpha >> index) & 1:
                        product = frame.multiply(product, x_pauli[index])
                for index in range(17):
                    if (beta >> index) & 1:
                        product = frame.multiply(product, z_pauli[index])
                assert frame.binary_label(product) == label
                phase = (pauli[2] - product[2]) % 4
                cache[support] = pauli, alpha, beta, phase
            pauli, alpha, beta, phase = cache[support]
            assert alpha & ((1 << drop) - 1) == 0
            assert (alpha & control).bit_count() % 2 == 0
            weight = stored_weight[hex(codeword), hex(support)] if stored else rng.choice(
                [value for value in range(-7, 8) if value]
            )
            active = parity_table[column & (control >> drop)].astype(bool)
            selected = column[active]
            row = selected ^ (alpha >> drop)
            sign = 1 - 2 * parity_table[selected & (beta >> drop)]
            entries = 2 * weight * pow(16, phase, 257) * sign
            matrix[row, selected] = (matrix[row, selected] + entries) % 257
            for first, second in zip(row.tolist(), selected.tolist()):
                graph[first].add(second)
            product = frame.multiply(pauli, code_pauli)
            partner_pauli = frame.majorana_word(partner, initial_phase=2)
            assert frame.binary_label(product) == frame.binary_label(partner_pauli)
            phase_difference = (product[2] - partner_pauli[2]) % 4
            assert phase_difference in (0, 2)
            coefficient[support] += weight
            coefficient[partner] -= weight * (1 if phase_difference == 0 else -1)
            generators.append({
                "octad": hex(codeword), "tetrad": hex(support), "weight": weight
            })
    assert np.all(matrix[:, 0] == 0) and np.all(matrix[0, :] == 0)
    if stored:
        assert generators == stored["annihilator_generators"]
        assert {hex(word): value for word, value in sorted(coefficient.items()) if value} == (
            stored["quartic_coefficients"]
        )
    minor = nmod_mat(
        dimension - 1, dimension - 1, matrix[1:, 1:].ravel().tolist(), 257
    )
    determinant = int(minor.det())
    rank = dimension - 1 if determinant else nmod_mat(
        dimension, dimension, matrix.ravel().tolist(), 257
    ).rank()
    result = {
        "N": 34,
        "code": source["code"],
        "peel_count": args.peels,
        "processed_octad_rank": len(processed),
        "dimension": dimension,
        "generator_count": len(generators),
        "seed": args.seed,
        "modulus": 257,
        "imaginary_image": 16,
        "complementary_minor_mod_257": determinant,
        "rank_mod_257": rank,
        "component": component_record(graph),
        "initial_octad": source["initial_octad"],
        "peel": peel,
        "stabilizer_basis_majorana": [hex(word) for word in basis],
        "annihilator_generators": generators,
        "quartic_coefficients": {
            hex(word): value for word, value in sorted(coefficient.items()) if value
        },
        "elapsed_seconds": time.monotonic() - started,
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        key: value for key, value in result.items()
        if key not in ("annihilator_generators", "quartic_coefficients", "peel")
    }, indent=2))


if __name__ == "__main__":
    main()
