"""Independently reconstruct the rational nonic Casimir witness and replay its determinant.

Run with ``uv run python <path-to-this-file>``. Only Python's standard library
and a C++17 compiler are needed. Author code is neither imported nor executed.
"""

from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import comb, factorial, gcd, isqrt, lcm
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import time


HERE = Path(__file__).resolve().parent
PRIME = 65521
N = 20
DIMENSION = 21
EXPECTED = {
    "casimir-strong-nonic-seed.md": "9b409e559dbc8570267934c74a8bf89217c0797d25cf09e47d381b94ef0be2ba",
    "casimir-fourform-probe.py": "c10d38cd9dc3dda373b0c6c9ee0a8f16873f989a97a777bc3b07137166a6addf",
    "casimir-q9-strong21-certificate.json": "6166dc959d5137c42c174a35ca0c77e62ae5f4d294972ec8f77e60c7b7f05482",
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def report(message):
    print(message, file=sys.stderr, flush=True)


def sign_of_word(word):
    """Sign of sorting a coordinate word with no repeated coordinate."""
    inversions = sum(a > b for i, a in enumerate(word) for b in word[i + 1:])
    return -1 if inversions % 2 else 1


def clean(form):
    return {support: coefficient for support, coefficient in form.items() if coefficient}


def multiply_rational(left, right):
    result = defaultdict(Fraction)
    for a, ca in left.items():
        for b, cb in right.items():
            word = a + b
            if len(set(word)) != len(word):
                continue
            result[tuple(sorted(word))] += sign_of_word(word) * ca * cb
    return clean(result)


def dual_action(form, operator):
    """Apply the actual dual representation, with general sorting signs."""
    result = defaultdict(Fraction)
    for support, coefficient in form.items():
        for position, i in enumerate(support):
            target, scalar = (i + 1, -i - 1) if operator == "e" else (i - 1, i - 21)
            if not 0 <= target <= N or target in support:
                continue
            word = support[:position] + (target,) + support[position + 1:]
            result[tuple(sorted(word))] += scalar * sign_of_word(word) * coefficient
    return clean(result)


def invariant_two_form(operator):
    def value(i, j):
        if operator == "h":
            target, scalar = i, N - 2 * i
        elif operator == "e":
            target, scalar = i - 1, i
        else:
            target, scalar = i + 1, N - i
        if not 0 <= target <= N or target + j != N:
            return Fraction(0)
        return scalar * Fraction((-1) ** target, comb(N, target))

    for i in range(DIMENSION):
        for j in range(DIMENSION):
            assert value(i, j) == -value(j, i)
    return clean({pair: value(*pair) for pair in combinations(range(DIMENSION), 2)})


def rational_correction():
    raised = {(0, 1, 19, 20): Fraction(1)}
    result = defaultdict(Fraction)
    term_sizes = []
    for j in range(35):
        term_sizes.append(len(raised))
        returned = raised
        for _ in range(j):
            returned = dual_action(returned, "f")
        coefficient = Fraction((-1) ** j, factorial(j) * factorial(j + 1))
        for support, value in returned.items():
            result[support] += coefficient * value
        raised = dual_action(raised, "e")
    assert not raised, "the omitted projector tail is not zero"
    return clean(result), term_sizes


def serialize_rational(form):
    return "\n".join(
        f"{','.join(map(str, support))}:{coefficient.numerator}/{coefficient.denominator}"
        for support, coefficient in sorted(form.items())
    ) + "\n"


def reduce_form(form):
    reduced = {}
    for support, coefficient in form.items():
        assert gcd(coefficient.denominator, PRIME) == 1
        value = coefficient.numerator * pow(coefficient.denominator, -1, PRIME) % PRIME
        if value:
            reduced[support] = value
    return reduced


def cube_from_unordered_triples(form):
    """Even four-form factors commute; every disjoint triple occurs six times."""
    items = [(support, sum(1 << i for i in support), value)
             for support, value in sorted(form.items())]
    result = defaultdict(int)
    disjoint_triples = 0
    for i, (a, ma, ca) in enumerate(items):
        for j in range(i + 1, len(items)):
            b, mb, cb = items[j]
            if ma & mb:
                continue
            used = ma | mb
            for c, mc, cc in items[j + 1:]:
                if used & mc:
                    continue
                word = a + b + c
                result[tuple(sorted(word))] += 6 * sign_of_word(word) * ca * cb * cc
                disjoint_triples += 1
    return {support: value % PRIME for support, value in result.items() if value % PRIME}, disjoint_triples


def matrix_by_support_splitting(form):
    basis = [support for support in combinations(range(DIMENSION), 6) if sum(support) == 60]
    index = {support: i for i, support in enumerate(basis)}
    entries = {}
    physical_entries_checked = 0
    nonic = {}
    for support, coefficient in sorted(form.items()):
        assert len(support) == 12 and sum(support) == 120
        complement = tuple(i for i in range(DIMENSION) if i not in support)
        nonic[complement] = coefficient * sign_of_word(complement + support) % PRIME
        for left in combinations(support, 6):
            if sum(left) != 60:
                continue
            right = tuple(i for i in support if i not in left)
            row, column = index[left], index[right]
            if row >= column:
                continue
            assert (row, column) not in entries
            value = coefficient * sign_of_word(left + right) % PRIME
            physical = nonic[complement] * sign_of_word(complement + left + right) % PRIME
            assert value == physical, "covariant/principal-wedge sign disagreement"
            entries[row, column] = value
            physical_entries_checked += 1
    lines = [f"{len(basis)} {PRIME} {len(entries)}"]
    lines.extend(f"{i} {j} {value}" for (i, j), value in sorted(entries.items()))
    return basis, entries, nonic, physical_entries_checked, "\n".join(lines) + "\n"


def main():
    started = time.monotonic()
    assert all(PRIME % d for d in range(2, isqrt(PRIME) + 1)), "modulus is not prime"
    for name, expected in EXPECTED.items():
        assert digest(HERE / name) == expected, f"frozen source mismatch: {name}"

    omega = {name: invariant_two_form(name) for name in ("h", "e", "f")}
    psi = defaultdict(Fraction, multiply_rational(omega["h"], omega["h"]))
    for support, coefficient in multiply_rational(omega["e"], omega["f"]).items():
        psi[support] += 4 * coefficient
    psi = clean(psi)
    correction, term_sizes = rational_correction()
    theta = defaultdict(Fraction, psi)
    for support, coefficient in correction.items():
        theta[support] += coefficient
    theta = clean(theta)
    for label, form in [("Casimir", psi), ("correction", correction), ("corrected form", theta)]:
        assert all(sum(support) == 40 for support in form), label
        assert not dual_action(form, "e"), f"exact raising invariance failed: {label}"
        assert not dual_action(form, "f"), f"exact lowering invariance failed: {label}"

    denominator = lcm(*(coefficient.denominator for coefficient in theta.values()))
    remaining = denominator
    denominator_primes = []
    for candidate in range(2, 36):
        if remaining % candidate == 0:
            denominator_primes.append(candidate)
            while remaining % candidate == 0:
                remaining //= candidate
    assert remaining == 1 and gcd(denominator, PRIME) == 1
    theta_mod = reduce_form(theta)
    report(f"Exact rational reconstruction passed: Theta support={len(theta)}, elapsed={time.monotonic()-started:.2f}s")

    twelve_form, triples = cube_from_unordered_triples(theta_mod)
    report(f"Independent unordered-triple cube: support={len(twelve_form)}, elapsed={time.monotonic()-started:.2f}s")
    basis, entries, nonic, physical_checks, matrix_input = matrix_by_support_splitting(twelve_form)
    report(f"Matrix rebuilt by twelve-support splitting: dimension={len(basis)}, nonzero upper entries={len(entries)}, elapsed={time.monotonic()-started:.2f}s")

    compiler = shutil.which("clang++") or shutil.which("g++")
    if compiler is None:
        raise RuntimeError("C++17 compiler unavailable")
    source = HERE / "nonic-casimir-review.cpp"
    with tempfile.TemporaryDirectory(prefix="nonic-casimir-review-") as temporary:
        executable = Path(temporary) / "determinant"
        subprocess.run([compiler, "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                        str(source), "-o", str(executable)], check=True)
        completed = subprocess.run([str(executable)], input=matrix_input, text=True,
                                   stdout=subprocess.PIPE, check=True)
    determinant_result = json.loads(completed.stdout)
    assert determinant_result["rank"] == len(basis)
    assert determinant_result["determinant"] != 0

    # Compare with the frozen author output only after independent reconstruction.
    author = json.loads((HERE / "casimir-q9-strong21-certificate.json").read_text())
    expected = next(item for item in author["invariant_fourform_repair"]
                    if item["projected_monomial"] == [0, 1, 19, 20])
    assert determinant_result["determinant"] == expected["determinant"]
    assert len(basis) == author["weight_zero_dimension"]
    assert len(theta_mod) == expected["fourform_support"]
    assert len(twelve_form) == expected["power_support"]

    output = {
        "verified": True,
        "method": "exact rational tuple reconstruction; unordered triples for the exterior cube; twelve-support matrix splitting; independent C++ row elimination",
        "source_sha256": digest(Path(__file__)),
        "elimination_source_sha256": digest(source),
        "frozen_inputs": EXPECTED,
        "prime": PRIME,
        "prime_checked_by_trial_division": True,
        "rational_casimir_support": len(psi),
        "rational_correction_support": len(correction),
        "rational_theta_support": len(theta),
        "theta_rational_coefficient_sha256": sha256(serialize_rational(theta).encode()).hexdigest(),
        "projector_raising_support_by_power": term_sizes,
        "projector_raising_power_35_zero": True,
        "exact_e_f_h_invariance": True,
        "theta_denominator_lcm": str(denominator),
        "theta_denominator_prime_factors": denominator_primes,
        "no_pole_at_prime": True,
        "modular_theta_support": len(theta_mod),
        "unordered_disjoint_triples": triples,
        "modular_twelve_form_support": len(twelve_form),
        "modular_nonic_support": len(nonic),
        "full_sixth_exterior_dimension": comb(DIMENSION, 6),
        "weight_zero_dimension": len(basis),
        "basis_order": "lexicographic six-subsets of 0,...,20 whose index sum is 60",
        "nonzero_upper_triangle_entries": len(entries),
        "literal_volume_pairing_entries_checked": physical_checks,
        "symmetric_zero_diagonal_by_construction": True,
        "matrix_sparse_input_sha256": sha256(matrix_input.encode()).hexdigest(),
        "independent_elimination": determinant_result,
        "matches_frozen_author_determinant": True,
        "elapsed_seconds": round(time.monotonic() - started, 3),
    }
    destination = HERE / "nonic-casimir-review.json"
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
