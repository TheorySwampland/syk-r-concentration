"""Independent integer reconstruction and bounded native determinant replay.

No author generator is read, imported, or executed. Product coefficients are
computed by partitions of ten-element supports. Pairing entries are assembled
by partitions of eight-element supports. Native elimination uses only exact
integer modular arithmetic and checks B(Psi X) = 0 over the integers.

Run with: uv run python <this-file>
"""

from __future__ import annotations

from array import array
import hashlib
import itertools
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import time


DIRECTORY = Path(__file__).resolve().parent
PRIME = 65521
FROZEN = {
    "cubic-septic-product-eighteen.md":
        "767760e88a0684fbe704f2f253df7eae798d23e2dc71a7b70f750ee02cd88785",
    "cubic-septic-product-eighteen.py":
        "a296c8beb8c649e8c5e9b7be6bbbe9bdc07d20b05bbd4bf6c18d8acf7755a841",
    "cubic-septic-product-eighteen.json":
        "de71de51d92dab2d0d6858c0b6b29d7e466ff5b403706722e8d61cb7ca8055d6",
}


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mask_of(support: tuple[int, ...]) -> int:
    return sum(1 << i for i in support)


def literal_sign(sequence: tuple[int, ...]) -> int:
    return -1 if sum(a > b for i, a in enumerate(sequence)
                     for b in sequence[i + 1:]) % 2 else 1


def coefficient(degree: int, mask: int) -> int:
    text = f"cubic-septic-product-eighteen:1:{degree}:{mask}".encode("ascii")
    return int.from_bytes(hashlib.sha256(text).digest()[:4], "big") % 7 - 3


def signed_positions(size: int, degree: int, first_required: bool = False):
    result = []
    for selected in itertools.combinations(range(size), degree):
        if first_required and selected[0] != 0:
            continue
        remaining = tuple(i for i in range(size) if i not in selected)
        sign = -1 if (sum(selected) - degree * (degree - 1) // 2) % 2 else 1
        assert sign == literal_sign(selected + remaining)
        result.append((selected, sign))
    return result


def product_digest(product: dict[int, int]) -> str:
    lines = "".join(f"{mask}:{value}\n" for mask, value in sorted(product.items()))
    return hashlib.sha256(lines.encode("ascii")).hexdigest()


def little_endian_bytes(values: array) -> bytes:
    assert values.typecode == "i" and values.itemsize == 4
    if sys.byteorder == "little":
        return values.tobytes()
    copied = array("i", values)
    copied.byteswap()
    return copied.tobytes()


def write_input(path: Path, n: int, m: int, blocks: tuple[array, ...]) -> str:
    expected_size = (n * n, n * m, m * m, n * m, m * m)
    assert tuple(map(len, blocks)) == expected_size
    digest = hashlib.sha256()
    with path.open("wb") as stream:
        header = struct.pack("<4i", 180043, n, m, PRIME)
        stream.write(header)
        digest.update(header)
        for block in blocks:
            content = little_endian_bytes(block)
            stream.write(content)
            digest.update(content)
    return digest.hexdigest()


def execute_native(binary: Path, input_path: Path) -> dict:
    with input_path.open("rb") as stream:
        completed = subprocess.run([str(binary)], stdin=stream, check=True,
                                   capture_output=True, text=True)
    return json.loads(completed.stdout)


def leibniz_determinant(matrix: list[list[int]]) -> int:
    n = len(matrix)
    return sum(literal_sign(permutation)
               * math.prod(matrix[i][j] for i, j in enumerate(permutation))
               for permutation in itertools.permutations(range(n)))


def small_native_check(binary: Path, directory: Path) -> int:
    examples = [[], [[5]], [[0, 2], [2, 4]], [[1, 1], [1, 1]],
                [[0, 0, 3], [0, 5, 7], [3, 7, 11]],
                [[((min(i, j) + 2) * (max(i, j) + 3) + (i == j)) % 11 - 5
                  for j in range(6)] for i in range(6)]]
    path = directory / "small.bin"
    for matrix in examples:
        expected = leibniz_determinant(matrix) % PRIME
        empty = array("i")
        write_input(path, len(matrix), 0,
                    (array("i", (x for row in matrix for x in row)),
                     empty, empty, empty, empty))
        actual = execute_native(binary, path)
        assert actual["determinant"] == expected
        assert actual["integer_kernel_equations"] == 0
    return len(examples)


def incoming_determinant(matrix: list[list[int]]) -> int:
    """Independent small Python elimination; the large replay is native."""
    a = [[value % PRIME for value in row] for row in matrix]
    result = 1
    for column in range(len(a)):
        pivot = next((row for row in range(column, len(a)) if a[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            a[pivot], a[column] = a[column], a[pivot]
            result = -result
        value = a[column][column]
        result = result * value % PRIME
        inverse = pow(value, -1, PRIME)
        for row in range(column + 1, len(a)):
            factor = a[row][column] * inverse % PRIME
            for j in range(column, len(a)):
                a[row][j] = (a[row][j] - factor * a[column][j]) % PRIME
    return result


def main() -> None:
    started = time.monotonic()
    for name, digest in FROZEN.items():
        assert file_digest(DIRECTORY / name) == digest, name
    certificate = json.loads((DIRECTORY / "cubic-septic-product-eighteen.json").read_text())
    assert certificate["dimension"] == 18 and certificate["prime"] == PRIME
    assert certificate["seed"] == 1
    assert all(PRIME % divisor for divisor in range(2, math.isqrt(PRIME) + 1))
    native_source = DIRECTORY / "cubic-septic-product-eighteen-independent.cpp"
    point = tuple(range(18))
    form = {}
    for degree, key in ((3, "psi"), (7, "sigma")):
        coefficients = {mask_of(support): coefficient(degree, mask_of(support))
                        for support in itertools.combinations(point, degree)}
        form[degree] = coefficients
        expected = sorted([mask, value] for mask, value in coefficients.items() if value)
        assert certificate[key] == expected, key
    partitions_ten = signed_positions(10, 3)
    assert len(partitions_ten) == 120
    product = {}
    partition_count = 0
    for support in itertools.combinations(point, 10):
        bits = [1 << i for i in support]
        whole = sum(bits)
        value = 0
        for (i, j, k), sign in partitions_ten:
            cubic_mask = bits[i] | bits[j] | bits[k]
            value += sign * form[3][cubic_mask] * form[7][whole ^ cubic_mask]
            partition_count += 1
        if value:
            product[whole] = value
    assert len(product) == certificate["product_support"] == 43368
    assert partition_count == math.comb(18, 10) * 120
    print("Independent integer product reconstructed.", flush=True)

    basis = list(itertools.combinations(point, 4))
    masks = [mask_of(support) for support in basis]
    assert len(basis) == certificate["full_pairing_dimension"] == 3060
    global_index = {mask: i for i, mask in enumerate(masks)}
    omitted_indices = list(range(17)) + [120]
    assert certificate["omitted_incoming_pivot_indices"] == omitted_indices
    assert certificate["omitted_incoming_pivot_masks"] == [masks[i] for i in omitted_indices]
    omitted_index = {index: j for j, index in enumerate(omitted_indices)}
    retained_indices = [i for i in range(len(basis)) if i not in omitted_index]
    retained_index = {index: j for j, index in enumerate(retained_indices)}
    n, m = len(retained_indices), len(omitted_indices)
    assert (n, m) == (3042, 18)
    matrix = array("i", [0]) * (n * n)
    border = array("i", [0]) * (n * m)
    omitted = array("i", [0]) * (m * m)
    partitions_eight = signed_positions(8, 4, first_required=True)
    assert len(partitions_eight) == 35
    full_mask = (1 << 18) - 1
    complement_sign_checks = 0
    paired_nonzero_entries = 0
    for support in itertools.combinations(point, 8):
        bits = [1 << i for i in support]
        whole = sum(bits)
        complement = tuple(i for i in point if not ((whole >> i) & 1))
        sign = -1 if (sum(support) - 28) % 2 else 1
        assert sign == literal_sign(complement + support)
        complement_sign_checks += 1
        value = sign * product.get(full_mask ^ whole, 0)
        if value == 0:
            continue
        for (i, j, k, ell), split_sign in partitions_eight:
            left_mask = bits[i] | bits[j] | bits[k] | bits[ell]
            right_mask = whole ^ left_mask
            left = global_index[left_mask]
            right = global_index[right_mask]
            entry = split_sign * value
            if left in retained_index and right in retained_index:
                a, b = retained_index[left], retained_index[right]
                matrix[a * n + b] = entry
                matrix[b * n + a] = entry
            elif left in omitted_index and right in omitted_index:
                a, b = omitted_index[left], omitted_index[right]
                omitted[a * m + b] = entry
                omitted[b * m + a] = entry
            else:
                if left in omitted_index:
                    left, right = right, left
                border[retained_index[left] * m + omitted_index[right]] = entry
            paired_nonzero_entries += 1
    assert complement_sign_checks == math.comb(18, 8)
    assert paired_nonzero_entries == 35 * len(product)

    incoming = []
    for support, mask in zip(basis, masks):
        row = [0] * 18
        for position, variable in enumerate(support):
            cubic_mask = mask ^ (1 << variable)
            sign = -1 if (3 - position) % 2 else 1
            cubic_support = tuple(i for i in support if i != variable)
            assert sign == literal_sign(cubic_support + (variable,))
            row[variable] = sign * form[3][cubic_mask]
        incoming.append(row)
    incoming_omitted_matrix = [incoming[i] for i in omitted_indices]
    incoming_det = incoming_determinant(incoming_omitted_matrix)
    assert incoming_det == certificate["incoming_pivot_determinant"] == 270
    incoming_kept = array("i", (value for i in retained_indices for value in incoming[i]))
    incoming_omitted = array("i", (value for row in incoming_omitted_matrix for value in row))
    assert certificate["incoming_rank"] == 18
    print("Specified principal minor and all incoming blocks reconstructed.", flush=True)

    with tempfile.TemporaryDirectory(prefix="nonic-x18-independent-") as temporary:
        temporary_path = Path(temporary)
        binary = temporary_path / "verify"
        subprocess.run(["c++", "-O3", "-std=c++17", str(native_source), "-o", str(binary)], check=True)
        small_checks = small_native_check(binary, temporary_path)
        input_path = temporary_path / "actual.bin"
        input_digest = write_input(input_path, n, m,
                                   (matrix, border, omitted, incoming_kept, incoming_omitted))
        print("Starting one native exact determinant replay.", flush=True)
        native = execute_native(binary, input_path)
    assert native["determinant"] == certificate["principal_minor_determinant"] == 13064
    assert native["pivots"] == 3042
    assert native["integer_kernel_equations"] == 3060 * 18
    assert native["integer_symmetric_checked"] is True
    assert certificate["principal_minor_dimension"] == certificate["certified_rank"] == 3042
    report = {
        "status": "PASS",
        "method": "independent integer wedge reconstruction and native modular Gaussian elimination",
        "author_generator_read_before_reconstruction": False,
        "author_generator_imported_or_executed": False,
        "source_sha256": FROZEN,
        "python_verifier_sha256": file_digest(Path(__file__)),
        "native_verifier_sha256": file_digest(native_source),
        "prime": PRIME,
        "prime_trial_division_checked": True,
        "coefficient_array_equality": True,
        "nonzero_psi": sum(bool(value) for value in form[3].values()),
        "nonzero_sigma": sum(bool(value) for value in form[7].values()),
        "product_support": len(product),
        "product_partition_summands": partition_count,
        "product_coefficient_sha256": product_digest(product),
        "local_partition_sign_checks": len(partitions_ten) + len(partitions_eight),
        "global_complement_sign_checks": complement_sign_checks,
        "incoming_sign_checks": len(basis) * 4,
        "nonzero_unordered_pairing_entries": paired_nonzero_entries,
        "full_pairing_dimension": len(basis),
        "principal_minor_dimension": n,
        "principal_minor_integer_binary_sha256": hashlib.sha256(little_endian_bytes(matrix)).hexdigest(),
        "native_input_binary_sha256": input_digest,
        "incoming_pivot_indices": omitted_indices,
        "incoming_pivot_determinant_mod_prime": incoming_det,
        "incoming_rational_rank": 18,
        "native_leibniz_small_checks": small_checks,
        "native_result": native,
        "rational_rank_lower_bound": 3042,
        "incoming_kernel_rational_rank_upper_bound": 3042,
        "rational_rank": 3042,
        "rational_kernel_equals_incoming": True,
        "elapsed_seconds": round(time.monotonic() - started, 3),
    }
    output_path = DIRECTORY / "cubic-septic-product-eighteen-independent.json"
    output_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
