#!/usr/bin/env python3
"""Read-only comparison after independent reconstruction; no rank is rerun."""

import hashlib
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
PREFIX = "strong-quintic25-sl2-product"
EXPECTED = {
    "-plan.json": "990c33848cfd967e7e587c9f13a8f85ed77329dc4d456d7ab80e55cb63831b72",
    ".cpp": "26183f7a22c2b1ed2beda0b0237ae4d68da4c6e83f1fa7ac3aab57a2072663c0",
    "-certificate.json": "9ef5f8f0220365960e264abd7cf58ba6c46133a2c021ed412bfcfd777e5bb4f9",
    "-degree-nine.bin": "81d87f31b01a9229becdbe2f735a9dbbc8f77e4cdf0159cce8f3273b8672f1e2",
    "-degree-ten.bin": "8a48b48996c1cefbf6a8aa48000d5fe3ef3712b86f3fa1677f3ab33f4ad256ea",
    "-independent.py": "d7f87daf110b3f690222a6808430d08c8766e4f5f755fe8093caa0071567c84c",
    "-independent.json": "71cf22a3e060db018a6df98c0c2e494a5f5e2bf12f8b85c8b614fb8cfda9b3ff",
    "-independent.npz": "9918685793809112736a58d739176e7cdd820a28a760a897ae860f22eaf1f558",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tuple_masks(tuples):
    return [sum(1 << int(i) for i in row) for row in tuples]


def main():
    for suffix, expected in EXPECTED.items():
        assert digest(HERE / (PREFIX + suffix)) == expected, suffix
    author = json.loads((HERE / (PREFIX + "-certificate.json")).read_text())
    independent = json.loads((HERE / (PREFIX + "-independent.json")).read_text())
    arrays = np.load(HERE / (PREFIX + "-independent.npz"), allow_pickle=False)
    assert author["prime"] == independent["prime"] == 65521
    assert author["generator_sha256"] == EXPECTED[".cpp"]
    assert author["plan_sha256"] == independent["plan_sha256"] == EXPECTED["-plan.json"]
    assert len(author["source_charts"]) == len(author["products"]) == 2
    assert author["status"] == "both_product_maps_injective"
    basis_slots = 0
    product_slots = 0
    details = []
    for chart in author["source_charts"]:
        degree = chart["degree"]
        own = independent["source_charts"][str(degree)]
        coefficients = arrays[f"degree{degree}_kernel"]
        assert np.array_equal(np.asarray(chart["normalized_kernel_columns"]).T, coefficients)
        assert chart["source_masks_in_lex_tuple_order"] == tuple_masks(arrays[f"degree{degree}_weight_zero_tuples"])
        assert chart["raising_rows"] == chart["raising_rank"] == own["rank"]
        assert chart["source_weight_zero_dimension"] == coefficients.shape[0]
        assert chart["pivot_columns"] == own["pivot_columns"]
        assert chart["free_columns"] == own["free_columns"]
        assert chart["row_swaps"] == own["row_swaps"]
        assert chart["pivot_minor_determinant"] == own["source_pivot_determinant_mod_prime"]
        assert chart["raising_check"] and chart["lowering_check"] and chart["complete"]
        assert own["raising_and_lowering_kill_entire_kernel"]
        basis_slots += coefficients.size
        details.append({"source_degree": degree, "basis_slots_matched": int(coefficients.size),
                        "source_rows_and_all_pivots_and_determinants_matched": True})
    for product, word in zip(author["products"], ("nine", "ten")):
        degree = product["degree"]
        own = independent[f"degree{degree}_product"]
        matrix = arrays[f"degree{degree}_product"]
        assert [product["rows"], product["columns"]] == own["shape"] == list(matrix.shape)
        raw = np.fromfile(HERE / (PREFIX + f"-degree-{word}.bin"), dtype="<u2")
        assert raw.size == matrix.size
        assert np.array_equal(raw.reshape(matrix.shape), matrix)
        assert product["rank"] == own["rank_mod_prime"] == matrix.shape[1]
        assert product["pivot_row_indices"] == own["earliest_independent_row_indices"]
        selected = product["pivot_row_indices"]
        assert product["pivot_row_masks"] == tuple_masks(arrays[f"degree{degree}_weight_zero_tuples"][selected])
        assert matrix[selected].tolist() == own["selected_minor_entries"]
        assert product["minor_determinant"] == own["selected_minor_determinant_mod_prime"]
        assert hashlib.sha256(matrix.astype("<u2").tobytes()).hexdigest() == EXPECTED[f"-degree-{word}.bin"]
        quintic_counts = np.count_nonzero(arrays["degree5_kernel"], axis=0)
        if degree == 9:
            expected_pairs = int(np.sum(quintic_counts) * np.count_nonzero(arrays["degree4_kernel"]))
        else:
            expected_pairs = sum(int(quintic_counts[a] * quintic_counts[b]) for a in range(5) for b in range(a + 1, 5))
        assert product["monomial_pairs_checked"] == expected_pairs
        product_slots += matrix.size
        details.append({"product_degree": degree, "every_entry_matched": int(matrix.size),
                        "all_selected_rows_minor_entries_and_determinant_matched": True,
                        "reported_monomial_pair_checks_matched": expected_pairs})
    report = {
        "verdict": "PASS: all source coefficients and all product entries agree",
        "comparison_source_sha256": digest(Path(__file__)),
        "input_sha256": {PREFIX + suffix: value for suffix, value in EXPECTED.items()},
        "invariant_basis_coefficients_compared": int(basis_slots),
        "product_entries_compared": int(product_slots),
        "details": details,
        "no_arithmetic_recomputation": "Only already-retained arrays, pivots, minors, and counts were compared; no rank rerun.",
        "inactive_generator_branch_caveat": "Generator skips the second map after a first-map deficiency, contrary to the plan. Both maps actually succeeded and were executed, so the observed certificate does not use that branch.",
    }
    (HERE / (PREFIX + "-comparison.json")).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ("verdict", "invariant_basis_coefficients_compared", "product_entries_compared")}))


if __name__ == "__main__":
    main()
