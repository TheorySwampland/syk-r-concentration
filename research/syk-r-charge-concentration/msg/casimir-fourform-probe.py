"""Bounded modular weight-zero probe for powers of the sl2 Casimir four-form.

Run with: uv run --with python-flint python <this-file> --case 21 6
The finite-field rank is evidence about this candidate, not a generic RC result.
"""

import argparse
import itertools
import json
import math
import time

from flint import nmod_mat


def wedge_sign(left, right):
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left ^= bit
    return -1 if parity else 1


def wedge(left, right, prime):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if not a & b:
                key = a | b
                result[key] = (result.get(key, 0) + wedge_sign(a, b) * ca * cb) % prime
    return {a: c for a, c in result.items() if c}


def coefficient_form(n, kind, prime):
    # V=Sym^n, h e_i=(n-2i)e_i, e e_i=i e_(i-1), f e_i=(n-i)e_(i+1).
    # The invariant symmetric form is g(e_i,e_j)=delta_(i+j,n)(-1)^i/binom(n,i).
    g = [((-1) ** i * pow(math.comb(n, i), -1, prime)) % prime for i in range(n + 1)]
    result = {}
    for i in range(n + 1):
        if kind == "h":
            target, coefficient = i, n - 2 * i
        elif kind == "e":
            target, coefficient = i - 1, i
        else:
            target, coefficient = i + 1, n - i
        j = n - target
        if 0 <= target <= n and i < j <= n and coefficient:
            result[(1 << i) | (1 << j)] = coefficient * g[target] % prime
    return result


def generator_action(form, n, kind, prime):
    result = {}
    for mask, coefficient in form.items():
        for i in range(n + 1):
            if not mask & (1 << i):
                continue
            # Dual representation: e e_i^*=-(i+1)e_(i+1)^*; f e_i^*=-(n-i+1)e_(i-1)^*.
            j, factor = (i + 1, -(i + 1)) if kind == "e" else (i - 1, -(n - i + 1))
            if not 0 <= j <= n or mask & (1 << j):
                continue
            # i and j are adjacent, so ordered replacement contributes no extra sign.
            key = mask ^ (1 << i) ^ (1 << j)
            result[key] = (result.get(key, 0) + coefficient * factor) % prime
    return {a: c for a, c in result.items() if c}


def primal_raising(form, n, prime):
    result = {}
    for mask, coefficient in form.items():
        for i in range(1, n + 1):
            if mask & (1 << i) and not mask & (1 << (i - 1)):
                key = mask ^ (1 << i) ^ (1 << (i - 1))
                result[key] = (result.get(key, 0) + coefficient * i) % prime
    return {a: c for a, c in result.items() if c}


def invariant_projection(form, n, prime):
    # Weight-zero extremal projector: sum_j (-1)^j f^j e^j/(j!(j+1)!).
    result = dict(form)
    raised = dict(form)
    coefficient = 1
    for j in range(1, n * 2 + 1):
        raised = generator_action(raised, n, "e", prime)
        if not raised:
            break
        returned = raised
        for _ in range(j):
            returned = generator_action(returned, n, "f", prime)
        coefficient = -coefficient * pow(j * (j + 1), -1, prime) % prime
        for mask, value in returned.items():
            result[mask] = (result.get(mask, 0) + coefficient * value) % prime
    result = {a: c for a, c in result.items() if c}
    assert not generator_action(result, n, "e", prime)
    assert not generator_action(result, n, "f", prime)
    return result


def middle_matrix(form, basis, prime):
    size = len(basis)
    entries = [0] * (size * size)
    for i, left in enumerate(basis):
        for j in range(i + 1, size):
            right = basis[j]
            if not left & right:
                coefficient = form.get(left | right, 0)
                value = wedge_sign(left, right) * coefficient % prime
                entries[i * size + j] = value
                entries[j * size + i] = value
    return nmod_mat(size, size, entries, prime)


def probe(dimension, p, prime, inspect=False, repair=False):
    started = time.monotonic()
    n = dimension - 1
    if dimension % 2 != 1 or p % 2 or not 0 < 2 * p <= dimension:
        raise ValueError("Require odd N and positive even p with 2p<=N")
    if prime <= n * p + 1:
        raise ValueError("Use a prime larger than np+1")
    h, e, f = [coefficient_form(n, kind, prime) for kind in ("h", "e", "f")]
    # Twice the form built from Casimir h*h/2+e*f+f*e.
    phi = wedge(h, h, prime)
    for mask, coefficient in wedge(e, f, prime).items():
        phi[mask] = (phi.get(mask, 0) + 4 * coefficient) % prime
    phi = {a: c for a, c in phi.items() if c}
    assert not generator_action(phi, n, "e", prime)
    assert not generator_action(phi, n, "f", prime)
    form = {0: 1}
    for _ in range(p // 2):
        form = wedge(form, phi, prime)
    weight_sum = p * n // 2
    basis = [sum(1 << i for i in subset) for subset in itertools.combinations(range(dimension), p) if sum(subset) == weight_sum]
    size = len(basis)
    matrix = middle_matrix(form, basis, prime)
    rank = int(matrix.rank())
    result = {
        "N": dimension,
        "p": p,
        "q": dimension - 2 * p,
        "prime": prime,
        "phi_support": len(phi),
        "power_support": len(form),
        "weight_zero_dimension": size,
        "weight_zero_rank": rank,
        "weight_zero_corank": size - rank,
    }
    if inspect and size - rank == 1:
        nullspace, nullity = matrix.nullspace()
        assert nullity == 1
        alpha = {mask: int(nullspace[i, 0]) for i, mask in enumerate(basis) if int(nullspace[i, 0])}
        raised = alpha
        height = 0
        while True:
            next_raised = primal_raising(raised, n, prime)
            if not next_raised:
                break
            height += 1
            raised = next_raised
        result["kernel_highest_weight"] = 2 * height
        result["weight_zero_kernel_support"] = len(alpha)
        result["weight_zero_kernel_square_support"] = len(wedge(alpha, alpha, prime))
    if repair:
        repairs = []
        candidates = [subset for subset in itertools.combinations(range(dimension), 4) if sum(subset) == 2 * n]
        for subset in candidates[:4]:
            mask = sum(1 << i for i in subset)
            correction = invariant_projection({mask: 1}, n, prime)
            changed_phi = dict(phi)
            for key, value in correction.items():
                changed_phi[key] = (changed_phi.get(key, 0) + value) % prime
            changed_form = {0: 1}
            for _ in range(p // 2):
                changed_form = wedge(changed_form, changed_phi, prime)
            changed_matrix = middle_matrix(changed_form, basis, prime)
            changed_rank = int(changed_matrix.rank())
            repairs.append({
                "projected_monomial": subset,
                "correction_support": len(correction),
                "fourform_support": sum(bool(value) for value in changed_phi.values()),
                "power_support": len(changed_form),
                "rank": changed_rank,
                "corank": size - changed_rank,
                "determinant": int(changed_matrix.det()),
            })
            if changed_rank == size:
                break
        result["invariant_fourform_repair"] = repairs
    result["elapsed_seconds"] = round(time.monotonic() - started, 3)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", type=int, nargs=2, action="append", required=True, metavar=("N", "P"))
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument("--inspect", action="store_true")
    parser.add_argument("--repair-invariant4", action="store_true")
    args = parser.parse_args()
    for dimension, p in args.case:
        print(json.dumps(probe(dimension, p, args.prime, args.inspect, args.repair_invariant4)), flush=True)


if __name__ == "__main__":
    main()
