"""Independent bounded replay of the sixteen-dimensional product certificate.

This verifier does not import or execute the author's generator.  It reconstructs
each coefficient of the exterior product by partitions of its ten-element
support and evaluates the specified principal minor by Pfaffian elimination.
Run with: uv run python <this-file>
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path
import time


DIRECTORY = Path(__file__).resolve().parent
FROZEN = {
    "cubic-septic-product-sixteen.md":
        "78779b9a61d4c732d5f9814d0af4f81ab53c552328a6fd7a59412a167bc6bb53",
    "cubic-septic-product-sixteen.py":
        "9c4ccea6197e23850714083c388c57f59a6fef2ec4c1588119df931739d2161b",
    "cubic-septic-product-sixteen.json":
        "07d1b4d93a1ff9d0f6e0972d5ce86e4cfaa4fd3600941926aa08ee7223304bb3",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mask_of(support: tuple[int, ...]) -> int:
    return sum(1 << i for i in support)


def inversion_sign(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Sign of merging two disjoint, internally increasing supports."""
    return -1 if sum(a > b for a in left for b in right) % 2 else 1


def literal_permutation_sign(sequence: tuple[int, ...]) -> int:
    return -1 if sum(a > b for i, a in enumerate(sequence)
                     for b in sequence[i + 1:]) % 2 else 1


def coefficient(degree: int, mask: int) -> int:
    word = f"cubic-septic-product-sixteen:1:{degree}:{mask}".encode("ascii")
    return int.from_bytes(hashlib.sha256(word).digest()[:4], "big") % 7 - 3


def canonical_digest(entries: dict[int, int]) -> str:
    content = "".join(f"{mask}:{value}\n" for mask, value in sorted(entries.items()))
    return hashlib.sha256(content.encode("ascii")).hexdigest()


def pfaffian_mod(matrix: list[list[int]], prime: int) -> tuple[int, int]:
    """Block elimination on an alternating matrix, keeping upper entries only."""
    n = len(matrix)
    assert n % 2 == 0 and all(len(row) == n for row in matrix)
    a = [[entry % prime for entry in row] for row in matrix]
    result = 1
    pivot_count = 0
    for k in range(0, n, 2):
        pivot = next((j for j in range(k + 1, n) if a[k][j]), None)
        if pivot is None:
            return 0, pivot_count
        if pivot != k + 1:
            # A simultaneous row and column transposition changes Pfaffian sign.
            # Restore the lower triangle of the current Schur block first.
            for i in range(k, n):
                for j in range(k, i):
                    a[i][j] = -a[j][i] % prime
            a[k + 1], a[pivot] = a[pivot], a[k + 1]
            for row in a:
                row[k + 1], row[pivot] = row[pivot], row[k + 1]
            result = -result % prime
        value = a[k][k + 1]
        result = result * value % prime
        inverse = pow(value, -1, prime)
        first = a[k]
        second = a[k + 1]
        for i in range(k + 2, n):
            row = a[i]
            first_scaled = first[i] * inverse % prime
            second_scaled = second[i] * inverse % prime
            for j in range(i + 1, n):
                row[j] = (row[j] + second_scaled * first[j]
                          - first_scaled * second[j]) % prime
        pivot_count += 1
    return result, pivot_count


def small_pfaffian_check() -> None:
    p = 101
    assert pfaffian_mod([], p) == (1, 0)
    for values in ((2, 3, 5, 7, 11, 13), (0, 2, 3, 5, 7, 11),
                   (0, 0, 3, 5, 7, 11), (0, 0, 0, 5, 7, 11)):
        a, b, c, d, e, f = values
        matrix = [[0, a, b, c], [-a, 0, d, e],
                  [-b, -d, 0, f], [-c, -e, -f, 0]]
        assert pfaffian_mod(matrix, p)[0] == (a * f - b * e + c * d) % p
    block = [[0] * 6 for _ in range(6)]
    for i, value in zip((0, 2, 4), (2, 3, 5)):
        block[i][i + 1], block[i + 1][i] = value, -value
    assert pfaffian_mod(block, p) == (30, 3)


def main() -> None:
    started = time.monotonic()
    for name, digest in FROZEN.items():
        assert sha256_file(DIRECTORY / name) == digest, name
    stored = json.loads((DIRECTORY / "cubic-septic-product-sixteen.json").read_text())
    small_pfaffian_check()
    prime = 65521
    assert all(prime % divisor for divisor in range(2, math.isqrt(prime) + 1))
    assert stored["dimension"] == 16 and stored["prime"] == prime
    assert stored["seed"] == 1
    point = tuple(range(16))
    form: dict[int, dict[int, int]] = {}
    for degree, label in ((3, "psi"), (7, "sigma")):
        all_coefficient = {mask_of(support): coefficient(degree, mask_of(support))
                           for support in itertools.combinations(point, degree)}
        form[degree] = all_coefficient
        nonzero = sorted([mask, value] for mask, value in all_coefficient.items() if value)
        assert stored[label] == nonzero, label

    product: dict[int, int] = {}
    summand_count = 0
    for support in itertools.combinations(point, 10):
        support_mask = mask_of(support)
        total = 0
        for cubic in itertools.combinations(support, 3):
            cubic_mask = mask_of(cubic)
            septic = tuple(i for i in support if not (cubic_mask >> i) & 1)
            total += (inversion_sign(cubic, septic) * form[3][cubic_mask]
                      * form[7][support_mask ^ cubic_mask])
            summand_count += 1
        if total:
            product[support_mask] = total
    assert len(product) == stored["product_support"] == 7927
    assert summand_count == math.comb(16, 10) * math.comb(10, 3)

    basis = list(itertools.combinations(point, 3))
    masks = [mask_of(support) for support in basis]
    size = len(basis)
    assert size == stored["matrix_dimension"] == 560
    matrix = [[0] * size for _ in range(size)]
    volume = (1 << 16) - 1
    independent_sign_checks = 0
    for i, left in enumerate(basis):
        for j in range(i + 1, size):
            if masks[i] & masks[j]:
                continue
            right = basis[j]
            complement_mask = volume ^ masks[i] ^ masks[j]
            # The sign of (left,right,complement) uses the inversions internal
            # to the six selected labels, followed by those with the complement.
            exponent = sum(left) + sum(right) - 15
            sign = inversion_sign(left, right) * (-1 if exponent % 2 else 1)
            complement = tuple(k for k in point if (complement_mask >> k) & 1)
            assert sign == literal_permutation_sign(complement + left + right)
            independent_sign_checks += 1
            entry = sign * product.get(complement_mask, 0)
            matrix[i][j], matrix[j][i] = entry, -entry
    assert all(matrix[i][j] == -matrix[j][i]
               for i in range(size) for j in range(size))
    psi_vector = [form[3][mask] for mask in masks]
    assert any(psi_vector)
    kernel_residual = [sum(entry * value for entry, value in zip(row, psi_vector))
                       for row in matrix]
    assert not any(kernel_residual), "Integer cubic radical identity failed"
    indices = stored["principal_minor_indices"]
    assert indices == list(range(558))
    assert basis[558:] == [(12, 14, 15), (13, 14, 15)]
    minor = [[matrix[i][j] for j in indices] for i in indices]
    pfaffian, pivot_count = pfaffian_mod(minor, prime)
    determinant = pfaffian * pfaffian % prime
    assert pivot_count == 279 and pfaffian != 0
    assert determinant == stored["principal_minor_determinant"] == 52258
    assert stored["rank"] == 558 and stored["corank"] == 2
    assert stored["cubic_kernel_checked"] is True
    matrix_bytes = "".join(",".join(map(str, row)) + "\n" for row in matrix).encode("ascii")
    report = {
        "status": "PASS",
        "method": "independent integer wedge reconstruction and modular Pfaffian elimination",
        "generator_imported_or_executed": False,
        "source_sha256": FROZEN,
        "verifier_sha256": sha256_file(Path(__file__)),
        "prime": prime,
        "prime_trial_division_checked": True,
        "coefficient_array_equality": True,
        "nonzero_psi": sum(bool(c) for c in form[3].values()),
        "nonzero_sigma": sum(bool(c) for c in form[7].values()),
        "product_support": len(product),
        "product_partition_summands": summand_count,
        "product_coefficient_sha256": canonical_digest(product),
        "matrix_dimension": size,
        "matrix_integer_sha256": hashlib.sha256(matrix_bytes).hexdigest(),
        "independent_literal_sign_checks": independent_sign_checks,
        "alternating_checked": True,
        "integer_cubic_kernel_checked": True,
        "principal_minor_indices": [0, 557],
        "principal_minor_size": len(indices),
        "omitted_basis": basis[558:],
        "pfaffian_mod_prime": pfaffian,
        "pfaffian_pivots": pivot_count,
        "determinant_mod_prime": determinant,
        "rational_rank_lower_bound": 558,
        "universal_alternating_rank_upper_bound": 558,
        "rational_rank": 558,
        "elapsed_seconds": round(time.monotonic() - started, 3),
    }
    destination = DIRECTORY / "cubic-septic-product-sixteen-independent.json"
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
