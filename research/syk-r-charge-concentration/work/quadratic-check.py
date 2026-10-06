"""Exact finite-field ranks of quadratic universal cubic-cycle weight strands.

Run with `uv run work/quadratic-check.py --output work/quadratic-check.json`.
The 15 reduced weight types cover N=p+5 for all exterior degrees p>=6;
p=4,5 use the subset for which a=p-6+b+2*c is nonnegative.
"""

import argparse
import itertools
import json
import math
import time
from pathlib import Path


def wedge_sign(left, right):
    if left & right:
        return 0
    parity = 0
    bits = left
    while bits:
        bit = bits & -bits
        parity ^= (right & (bit - 1)).bit_count() & 1
        bits -= bit
    return -1 if parity else 1


def rank_sparse(vectors, prime):
    pivots = {}
    max_support = 0
    for vector in vectors:
        vector = {key: value % prime for key, value in vector.items() if value % prime}
        while vector:
            pivot = min(vector)
            if pivot not in pivots:
                inverse = pow(vector[pivot], -1, prime)
                vector = {key: value * inverse % prime for key, value in vector.items()}
                pivots[pivot] = vector
                max_support = max(max_support, len(vector))
                break
            factor = vector[pivot]
            for key, value in pivots[pivot].items():
                new = (vector.get(key, 0) - factor * value) % prime
                if new:
                    vector[key] = new
                else:
                    vector.pop(key, None)
    return len(pivots), max_support


def check_type(b, c, prime):
    started = time.monotonic()
    z = 11 - 2 * b - 3 * c
    n = b + c + z
    weight = [-2] * c + [-1] * b + [0] * z
    edges = [sum(1 << i for i in triple) for triple in itertools.combinations(range(n), 3)]
    edge_index = {mask: i for i, mask in enumerate(edges)}
    full = (1 << n) - 1

    def exterior(monomial):
        counts = weight.copy()
        for index in monomial:
            edge = edges[index]
            for vertex in range(n):
                counts[vertex] += (edge >> vertex) & 1
        if any(count not in (0, 1) for count in counts):
            return None
        return sum(count << vertex for vertex, count in enumerate(counts))

    middle = []
    for pair in itertools.combinations_with_replacement(range(len(edges)), 2):
        mask = exterior(pair)
        if mask is not None:
            middle.append((pair, mask))
    middle_index = {pair: i for i, (pair, _) in enumerate(middle)}
    outgoing_rows = {}
    for column, (pair, mask) in enumerate(middle):
        available = [vertex for vertex in range(n) if (full ^ mask) >> vertex & 1]
        assert len(available) == 5
        for triple in itertools.combinations(available, 3):
            edge = sum(1 << i for i in triple)
            index = edge_index[edge]
            monomial = tuple(sorted((*pair, index)))
            assert exterior(monomial) == mask | edge
            row = outgoing_rows.setdefault(monomial, {})
            assert column not in row
            row[column] = wedge_sign(edge, mask)

    incoming_columns = []
    for index, edge in enumerate(edges):
        mask = exterior((index,))
        if mask is None:
            continue
        column = {}
        for added, added_edge in enumerate(edges):
            sign = wedge_sign(added_edge, mask)
            if sign:
                pair = tuple(sorted((index, added)))
                column[middle_index[pair]] = sign
        incoming_columns.append(column)

    # Integer check of d^2=0; this also exercises repeated coefficient monomials.
    for row in outgoing_rows.values():
        for column in incoming_columns:
            assert sum(value * column.get(key, 0) for key, value in row.items()) == 0
    print(json.dumps({"event": "built", "b": b, "c": c, "middle": len(middle),
                      "target_rows": len(outgoing_rows), "source": len(incoming_columns)}), flush=True)
    incoming_rank, incoming_fill = rank_sparse(incoming_columns, prime)
    outgoing_rank, outgoing_fill = rank_sparse(outgoing_rows.values(), prime)
    result = {
        "b": b, "c": c, "z": z, "reduced_N": n,
        "minimum_p": max(0, 6 - b - 2 * c),
        "source_dimension": len(incoming_columns), "middle_dimension": len(middle),
        "target_nonzero_row_count": len(outgoing_rows),
        "rank_in": incoming_rank, "rank_out": outgoing_rank,
        "homology_dimension_mod_prime": len(middle) - incoming_rank - outgoing_rank,
        "integer_d_squared_zero": True,
        "maximum_pivot_support_in": incoming_fill,
        "maximum_pivot_support_out": outgoing_fill,
        "seconds": round(time.monotonic() - started, 3),
    }
    print(json.dumps(result), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=1000003)
    parser.add_argument("--type", nargs=2, type=int, metavar=("B", "C"))
    parser.add_argument("--skip-zero", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.prime < 3 or any(args.prime % divisor == 0 for divisor in range(2, math.isqrt(args.prime) + 1)):
        parser.error("--prime must be an odd prime")
    types = [tuple(args.type)] if args.type else [
        (b, c) for c in range(4) for b in range(7)
        if b + 2 * c <= 6 and 2 * b + 3 * c <= 11
    ]
    if args.skip_zero:
        types = [pair for pair in types if pair != (0, 0)]
    output = {"q": 3, "coefficient_degree": 2, "N_minus_p": 5,
              "prime": args.prime, "rank_method": "sparse modular Gaussian elimination",
              "type": []}
    for b, c in types:
        output["type"].append(check_type(b, c, args.prime))
        if args.output:
            args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
