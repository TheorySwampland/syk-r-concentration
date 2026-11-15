"""Exact leading paired-quartet coefficient of Pi6 Q4 on two disjoint paths.

This is a new one-pair Wick calculation. It does not rerun any earlier graph
certificate. Run with uv run --no-project python <this file>.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path

from eighth_current_frame import clifford_sign


SUPPORT = [
    (0, 2, 3, 4), (0, 1, 5, 6), (1, 7, 8, 9),
    (10, 12, 13, 14), (10, 11, 15, 16), (11, 17, 18, 19),
]


def mask_of(support):
    return sum(1 << label for label in support)


def q4_coefficient(quartets):
    """Coefficient with eight labelled slots, divided by duplicate factorials."""
    size = len(quartets)
    assert size == 8
    full = (1 << size) - 1
    xor = [0] * (1 << size)
    for mask in range(1, 1 << size):
        bit = mask & -mask
        xor[mask] = xor[mask ^ bit] ^ quartets[bit.bit_length() - 1]
    middle = [sum(1 << vertex for vertex in row)
              for row in combinations(range(size), 4)]
    occurrence = Counter(label for quartet in quartets
                         for label in range(quartet.bit_length())
                         if quartet & (1 << label))
    result = 0
    root_record = []
    for root, count in sorted(occurrence.items()):
        if count < 2:
            continue

        @lru_cache(None)
        def current(mask):
            if mask == 0:
                return 1
            total = 0
            remaining = mask
            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                vertex = bit.bit_length() - 1
                rest = mask ^ bit
                output = xor[rest] ^ (1 << root)
                if (quartets[vertex] & output).bit_count() % 2:
                    total += 2 * clifford_sign(quartets[vertex], output) * current(rest)
            return total

        value = 0
        for mask in middle:
            rest = full ^ mask
            product = current(mask) * current(rest)
            assert product % 4 == 0
            value += product // 4 * clifford_sign(
                xor[mask] ^ (1 << root), xor[rest] ^ (1 << root))
        result += value
        root_record.append((root, value))
    multiplicity = 1
    for count in Counter(quartets).values():
        for number in range(2, count + 1):
            multiplicity *= number
    assert result % multiplicity == 0
    return result // multiplicity, [[root, value // multiplicity]
                                   for root, value in root_record]


def main():
    quartets = [mask_of(support) for support in SUPPORT]
    output = 0
    product_sign = 1
    for quartet in quartets:
        product_sign *= clifford_sign(output, quartet)
        output ^= quartet
    assert output.bit_count() == 16
    basis_coefficient = 32 * product_sign
    record = []
    for retained in combinations(range(20), 2):
        contracted = mask_of((*retained, 20, 21))
        coefficient, root = q4_coefficient(quartets + [contracted, contracted])
        record.append({"retained_label": retained, "coefficient": coefficient,
                       "root_contribution": root})
    total = sum(case["coefficient"] for case in record)
    assert total % basis_coefficient == 0
    multiplier = total // basis_coefficient
    result = {
        "purpose": "Leading L^2/M coefficient of Pi6 Q4 on the two-path V8-square invariant",
        "residual_support": SUPPORT,
        "fresh_label": [20, 21],
        "case_count": len(record),
        "nonzero_case_count": sum(case["coefficient"] != 0 for case in record),
        "summed_q4_coefficient_before_M_minus_4": total,
        "V8_square_coefficient_before_M_minus_3": basis_coefficient,
        "multiplier_of_binomial_L_minus_20_choose_2_over_M": multiplier,
        "leading_multiplier_of_L_minus_2": 12 * multiplier,
        "old_certificate_rerun": False,
        "case": record,
    }
    output_path = Path(__file__).with_name("eighth-sixth-tree-coefficient.json")
    output_path.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "case"}, indent=2))


if __name__ == "__main__":
    main()
