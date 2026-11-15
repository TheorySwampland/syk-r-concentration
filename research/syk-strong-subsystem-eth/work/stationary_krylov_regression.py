"""New leading one-pair regression of ad_K^2 P6 ad_K^2 B.

No previous certificate is rerun. Use uv run --no-project python <this file>.
"""
from itertools import permutations
import json
from pathlib import Path
from eighth_current_frame import clifford_sign


def mask(support):
    return sum(1 << x for x in support)


def nested(sequence, source, middle_grade=None):
    output = source
    coefficient = 1
    for position, quartet in enumerate(sequence, 1):
        if (quartet & output).bit_count() % 2 == 0:
            return 0, output
        coefficient *= 2 * clifford_sign(quartet, output)
        output ^= quartet
        if position == 2 and middle_grade is not None and output.bit_count() != middle_grade:
            return 0, output
    return coefficient, output


def ordinary_coefficient(quartets, source, middle_grade=None):
    output = source
    for quartet in quartets:
        output ^= quartet
    value = 0
    for sequence in set(permutations(quartets)):
        coefficient, actual = nested(sequence, source, middle_grade)
        if coefficient:
            assert actual == output
            value += coefficient
    return value


def main():
    source_support = [0, 1]
    source = mask(source_support)
    cases = []
    for name, support in [
        ("root_center", [[0, 2, 3, 4], [1, 5, 6, 7]]),
        ("root_endpoint", [[0, 2, 3, 4], [2, 5, 6, 7]]),
    ]:
        quartets = [mask(row) for row in support]
        baseline = ordinary_coefficient(quartets, source, 6)
        assert baseline
        records = []
        for old in range(8):
            paired = mask([old, 8, 9, 10])
            coefficient = ordinary_coefficient(quartets + [paired, paired], source, 6)
            records.append({"retained_label": old, "coefficient": coefficient})
        total = sum(record["coefficient"] for record in records)
        assert (4 * total) % baseline == 0
        cases.append({
            "shape": name, "source_support": source_support,
            "residual_quartet": support, "fresh_label": [8, 9, 10],
            "P6_ad_G_squared_coefficient_before_M_minus_1": baseline,
            "summed_ad_G_squared_P6_ad_G_squared_coefficient_before_M_minus_2": total,
            "leading_regression_ratio": 4 * total // baseline,
            "case": records,
        })
    result = {
        "purpose": "Leading third-fresh-label one-pair Wick regression for the first iterated sextic corrector",
        "source_phase": "The common i multiplying gamma_0 gamma_1 is suppressed in all integer coefficients",
        "coefficient_convention": "Unique multiset permutations; the duplicated paired quartet is counted once, and its Wick contraction weight is one",
        "old_certificate_rerun": False,
        "case": cases,
    }
    output = Path(__file__).with_name("stationary-krylov-regression.json")
    output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
