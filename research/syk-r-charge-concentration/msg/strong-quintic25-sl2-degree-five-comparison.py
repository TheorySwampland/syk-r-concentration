#!/usr/bin/env python3
"""Compare retained p5 proof entries after independent reconstruction.

No source chart, physical image, rank, or determinant is recomputed here.
"""

import hashlib
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
PREFIX = "strong-quintic25-sl2-degree-five"
EXPECTED = {
    "-plan.md": "8988c242e5d7b60407511b8a252ba998fb956c4a906e5466e0e7b6567bc03dbc",
    "-plan.json": "9f1fde7752afb95c28f762610cb61ac385e3745cebf4ef6ca654e59c504307b2",
    ".cpp": "0eeb0485eadc117d357ad16d889c598e4cc3512cb0207a9d0810d8d80daa6417",
    ".py": "662a161911aeee5886a7415973eb92d033ee3060d22356fe688f6d0f6e1dec8e",
    "-input.txt": "df908dbbdb6ca3d39f197d3b50985c032332632ac4b411d4fee0e675e317ce59",
    "-certificate.json": "1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c",
    "-run.json": "bf2a5aa2a35ec93635d0c0e1713401adf3516f5cdc0806fdae6df8979d18d63c",
    "-row-selection.json": "1da4507b10c7a57035f1a729ec90dda76fa86d5980a70227c0a3a1e698972b61",
    "-row-adapter.py": "2a500147ac3522e91b8685f38d7d32dad9525516a844c6827c4870d7c4c7b98a",
    "-independent-row-input.json": "3d0e4bb6196d80c01cad982d4bdc29e9402118f3f4399b17b9d8114ff5cee0e2",
    "-independent.py": "badcaab1b7ccad8c3f797905ed294d14018ed395138a43928312533417fe00ab",
    "-independent.json": "80f4f5d789a141dc45062e85b819e0c6fcdeb2b847bea3bb58521295816befe3",
    "-independent.npz": "17a370dacd52f966063696f304661f6a00feb7f9cdeed6e40a6f051175fec645",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def masks(tuples):
    return [sum(1 << int(i) for i in row) for row in tuples]


def main():
    for suffix, value in EXPECTED.items():
        assert digest(HERE / (PREFIX + suffix)) == value, suffix
    author = json.loads((HERE / (PREFIX + "-certificate.json")).read_text())
    own = json.loads((HERE / (PREFIX + "-independent.json")).read_text())
    plan = json.loads((HERE / (PREFIX + "-plan.json")).read_text())
    data = np.load(HERE / (PREFIX + "-independent.npz"), allow_pickle=False)
    previous = json.loads((HERE / "strong-quintic25-sl2-product-independent.json").read_text())
    previous_arrays = np.load(HERE / "strong-quintic25-sl2-product-independent.npz", allow_pickle=False)
    for field, suffix in (("generator_sha256", ".cpp"), ("runner_sha256", ".py"),
                          ("input_sha256", "-input.txt"), ("plan_json_sha256", "-plan.json"),
                          ("plan_note_sha256", "-plan.md")):
        assert author[field] == EXPECTED[suffix]
    assert own["author_certificate_sha256_for_later_comparison"] == EXPECTED["-certificate.json"]
    assert author["prime"] == own["prime"] == 65521
    assert author["fixed_tuple"] == own["fixed_tuple"] == [1] * 5
    assert author["status"] == "all_degree_five_targets_passed" and author["error"] == ""
    fixed = data["fixed_invariant_coefficient"]
    assert author["coefficient_values_mod_prime"] == fixed.tolist()
    source_masks = masks(previous_arrays["degree5_weight_zero_tuples"])
    assert author["coefficient_masks_in_lex_tuple_order"] == source_masks

    # Compare the whole imported 10-by-4 singlet restriction without a rank call.
    previous_rows = previous["degree10_product"]["earliest_independent_row_indices"]
    t_matrix = previous_arrays["degree10_product"][previous_rows].astype(np.int64)
    pairs = [(a, b) for a in range(5) for b in range(a + 1, 5)]
    q_matrix = np.array([[int(b == i) - int(a == i) for i in range(4)] for a, b in pairs])
    restriction = t_matrix @ q_matrix % 65521
    singlet = author["singlet"]
    assert singlet["complete"]
    assert singlet["coefficient_basis_columns"] == [0, 1, 2, 3]
    assert singlet["stored_raw_rows"] == previous_rows
    previous_masks = masks(previous_arrays["degree10_weight_zero_tuples"][previous_rows])
    assert singlet["stored_raw_masks"] == previous_masks
    assert singlet["restricted_image_entries_row_major"] == restriction.reshape(-1).tolist()
    sm = singlet["minor"]
    assert sm["rank"] == 4
    assert sm["selected_rows"] == own["singlet_import"]["selected_within_imported_ten_rows"]
    assert sm["determinant"] == own["singlet_import"]["determinant_mod_prime"] == 30596
    assert sm["square_entries_row_major"] == data["singlet_minor"].reshape(-1).tolist()

    # Reproduce the entire textual fixed input from independently retained data.
    lines = ["QUINTIC25_FIXED_DEGREE_FIVE_V1", "65521", "1394"]
    lines += [f"{mask} {int(value)}" for mask, value in zip(source_masks, fixed)]
    lines.append("10 4")
    lines += [" ".join(map(str, [row, mask] + values.tolist()))
              for row, mask, values in zip(previous_rows, previous_masks, restriction)]
    lines.append("49")
    lines += [" ".join(map(str, [b["spin"], b["source_weight_dimension"], b["raising_rows"],
                                b["source_multiplicity"], b["target_raw_weight_dimension"]]))
              for b in plan["block"] if b["spin"]]
    expected_input = "\n".join(lines) + "\n"
    assert (HERE / (PREFIX + "-input.txt")).read_text() == expected_input

    expected_spins = list(range(1, 49)) + [50]
    assert [b["spin"] for b in author["nonsinglet_blocks"]] == expected_spins
    assert [b["spin"] for b in own["block"]] == expected_spins
    details = []
    chart_slots = 0
    minor_slots = 16
    rank = 4
    for a, b, spec in zip(author["nonsinglet_blocks"], own["block"], plan["block"][1:]):
        spin = a["spin"]
        assert spin == b["spin"] == spec["spin"]
        size = b["multiplicity_rank_certified"]
        assert size == a["required_rank"] == spec["required_multiplicity_rank"]
        assert a["complete"]
        chart, own_chart = a["chart"], b["source_chart"]
        assert chart["complete"] and chart["raising_check"] and chart["free_identity_check"]
        assert chart["rank"] == own_chart["rank"] == spec["raising_rows"]
        assert chart["pivot_columns"] == own_chart["pivot_columns"]
        assert chart["free_columns"] == own_chart["free_columns"]
        assert chart["row_swaps"] == own_chart["row_swaps"]
        assert chart["pivot_minor_determinant"] == own_chart["source_pivot_determinant_mod_prime"]
        kernel = data[f"spin{spin}_source_chart"]
        assert chart["highest_basis_row_major"] == kernel.reshape(-1).tolist()
        assert chart["source_masks_in_lex_tuple_order"] == masks(data[f"spin{spin}_source_tuples"])
        minor = a["minor"]
        assert minor["rank"] == size
        assert minor["selected_rows"] == b["selected_row_indices"]
        assert a["selected_target_masks"] == masks(b["selected_row_tuples"])
        assert minor["square_entries_row_major"] == data[f"spin{spin}_minor"].reshape(-1).tolist()
        assert minor["square_entries_row_major"] == [x for row in b["minor_entries"] for x in row]
        assert minor["determinant"] == b["minor_determinant_mod_prime"]
        chart_slots += kernel.size
        minor_slots += size * size
        rank += (2 * spin + 1) * size
        details.append({"spin": spin, "source_chart_coefficients_matched": int(kernel.size),
                        "minor_entries_matched": size * size,
                        "source_pivot_determinant": chart["pivot_minor_determinant"],
                        "physical_minor_determinant": minor["determinant"],
                        "multiplicity_rank": size})
    assert chart_slots == 993492
    assert minor_slots == 57679
    assert rank == author["certified_weighted_rank_sum"] == own["certified_physical_degree_five_rank"] == 53129
    report = {
        "verdict": "PASS: all new source charts and every physical witness-minor entry match",
        "comparison_source_sha256": digest(Path(__file__)),
        "input_sha256": {PREFIX + suffix: value for suffix, value in EXPECTED.items()},
        "fixed_coefficient_entries_matched": 1394,
        "new_source_chart_entries_matched": int(chart_slots),
        "physical_minor_entries_matched_including_singlet": int(minor_slots),
        "full_fixed_input_byte_equivalence": True,
        "certified_weighted_rank": rank,
        "singlet_determinant": 30596,
        "detail": details,
        "scope": "Full source charts and selected proof minors, not full raw image matrices or earliest-row discovery. No chart, rank, or determinant rerun in comparison.",
    }
    (HERE / (PREFIX + "-comparison.json")).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: report[key] for key in ("verdict", "new_source_chart_entries_matched", "physical_minor_entries_matched_including_singlet", "certified_weighted_rank")}))


if __name__ == "__main__":
    main()
