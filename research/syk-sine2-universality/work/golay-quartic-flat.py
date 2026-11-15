"""Exact finite check for the N=26 quartic-flat stabilizer construction.

Run with: uv run python research/syk-sine2-universality/work/golay-quartic-flat.py
No third-party dependency is needed.
"""

from collections import Counter


def main() -> None:
    generator = sum(1 << i for i in (11, 9, 7, 6, 5, 1, 0))
    basis = []
    for shift in range(12):
        word = generator << shift
        word |= (word.bit_count() % 2) << 23
        basis.append(word)

    code = []
    for coefficients in range(1 << 12):
        word = 0
        for index, basis_word in enumerate(basis):
            if coefficients >> index & 1:
                word ^= basis_word
        code.append(word)

    assert len(set(code)) == 1 << 12
    assert all(
        (left & right).bit_count() % 2 == 0
        for left in basis
        for right in basis
    )
    assert (1 << 24) - 1 in code
    weight_enumerator = dict(sorted(Counter(word.bit_count() for word in code).items()))
    assert weight_enumerator == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}

    extended_code = code + [word ^ (3 << 24) for word in code]
    assert len(set(extended_code)) == 1 << 13
    assert all(word.bit_count() % 2 == 0 for word in extended_code)
    assert all(word.bit_count() != 4 for word in extended_code)
    assert (1 << 26) - 1 in extended_code

    print("Length-24 generator basis:", *(f"{word:06x}" for word in basis))
    print("Length-24 weight enumerator:", weight_enumerator)
    print(
        "Length-26 weight enumerator:",
        dict(sorted(Counter(word.bit_count() for word in extended_code).items())),
    )


if __name__ == "__main__":
    main()
