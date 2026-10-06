"""Exact finite-field diagnostic for C=vol(X)+vol(Y)+vol(Z), dim factors=3.

Run with uv run --with numpy <this-file>.  Uses only the actual H^3=(3,3,3)
coefficient tensor and records ranks of its three pair-wedge blocks and the
linear determinantal conormal.  No generic-characteristic claim is inferred.
"""

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np


def kernel(matrix, prime):
    a = np.array(matrix, dtype=np.int64) % prime
    rows, cols = a.shape
    pivots = []
    for col in range(cols):
        options = np.flatnonzero(a[len(pivots):, col])
        if not len(options):
            continue
        row = len(pivots)
        pivot = row + int(options[0])
        a[[row, pivot]] = a[[pivot, row]]
        a[row] = a[row] * pow(int(a[row, col]), -1, prime) % prime
        multipliers = a[:, col].copy()
        multipliers[row] = 0
        a = (a - multipliers[:, None] * a[row]) % prime
        pivots.append(col)
        if len(pivots) == rows:
            break
    free = [col for col in range(cols) if col not in pivots]
    null = np.zeros((cols, len(free)), dtype=np.int64)
    null[free, np.arange(len(free))] = 1
    if pivots:
        null[pivots] = -a[:len(pivots), free] % prime
    return len(pivots), null


def wedge(i, j):
    if i == j:
        return None
    missing = 3 - i - j
    return missing, 1 if (i, j, missing) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1


def structure():
    blocks = np.zeros((3, 27, 9, 27), dtype=np.int64)
    for block, pair in enumerate(((0, 1), (0, 2), (1, 2))):
        for u, index in enumerate(itertools.product(range(3), repeat=3)):
            for a, coef in enumerate(itertools.product(range(3), repeat=2)):
                first = wedge(index[pair[0]], coef[0])
                second = wedge(index[pair[1]], coef[1])
                if first is None or second is None:
                    continue
                output = list(index)
                output[pair[0]] = first[0]
                output[pair[1]] = second[0]
                row = 9 * output[0] + 3 * output[1] + output[2]
                blocks[block, row, a, u] = first[1] * second[1]
    return blocks


def inspect(alpha, blocks, prime):
    ranks = []
    gradients = []
    for block in blocks:
        matrix = np.einsum('rau,u->ra', block, alpha) % prime
        rank, right = kernel(matrix, prime)
        ranks.append(rank)
        if rank < 9:
            _, left = kernel(matrix.T, prime)
            gradients.append(np.einsum('rk,rau,ad->kdu', left, block, right).reshape(-1, 27) % prime)
    conormal = kernel(np.concatenate(gradients), prime)[0] if gradients else 0
    return ranks, conormal


def candidates(rng, samples):
    def tensor(terms):
        result = np.zeros(27, dtype=np.int64)
        for (i, j, k), coefficient in terms:
            result[9*i+3*j+k] = coefficient
        return result

    yield 'rank-one', tensor([((0, 0, 0), 1)])
    yield 'diagonal-three', tensor([((i, i, i), 1) for i in range(3)])
    yield 'alternating', tensor([(indices, 1 if indices in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1) for indices in itertools.permutations(range(3))])
    yield 'symmetric-determinant-support', tensor([(indices, 1) for indices in itertools.permutations(range(3))])
    for count in range(1, 16):
        for index in range(samples):
            alpha = np.zeros(27, dtype=np.int64)
            alpha[rng.choice(27, count, replace=False)] = rng.choice((-2, -1, 1, 2), count)
            yield f'sparse-{count}-{index}', alpha
    for dims in itertools.product((1, 2, 3), repeat=3):
        for index in range(samples):
            alpha = np.zeros((3, 3, 3), dtype=np.int64)
            alpha[:dims[0], :dims[1], :dims[2]] = rng.integers(-3, 4, size=dims)
            if alpha.any():
                yield f'factor-{dims}-{index}', alpha.reshape(-1)
    for tensor_rank in range(1, 7):
        for index in range(samples):
            alpha = np.zeros((3, 3, 3), dtype=np.int64)
            for _ in range(tensor_rank):
                x, y, z = rng.integers(-2, 3, size=(3, 3))
                alpha += np.einsum('i,j,k->ijk', x, y, z)
            if alpha.any():
                yield f'tensor-rank-at-most-{tensor_rank}-{index}', alpha.reshape(-1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prime', type=int, default=1009)
    parser.add_argument('--samples', type=int, default=40)
    parser.add_argument('--seed', type=int, default=20261006)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    blocks = structure()
    histogram = Counter()
    example = {}
    failures = []
    count = 0
    for name, alpha in candidates(np.random.default_rng(args.seed), args.samples):
        ranks, conormal = inspect(alpha, blocks, args.prime)
        tangent = 27 - conormal
        key = f'{tuple(sorted(ranks))};tangent={tangent}'
        histogram[key] += 1
        row = dict(name=name, rank=ranks, conormal=conormal, tangent=tangent,
                   margin=sum(ranks)-tangent, alpha=alpha.tolist())
        example.setdefault(key, row)
        if tangent > sum(ranks):
            failures.append(row)
            print(json.dumps(row), flush=True)
        count += 1
    result = dict(prime=args.prime, seed=args.seed, samples_per_family=args.samples,
                  count=count, histogram=dict(sorted(histogram.items())),
                  example=example, failure=failures)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key != 'example'}, indent=2))


if __name__ == '__main__':
    main()
