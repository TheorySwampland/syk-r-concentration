"""Exact character counts for invariant quintics on Sym^24(C^2).

This fixed-scope script constructs no exterior differential and computes no
physical rank. Run with ``uv run <this file>``; the adjacent JSON is overwritten.
Integer spin j denotes the irreducible Sym^(2j)(C^2).
"""

from collections import defaultdict
import json
from math import comb
from pathlib import Path


DIMENSION = 25
FORM_DEGREE = 5
HALF_DIMENSION = 12
MAX_SPIN = 78


def exterior_character():
    """Expand product_(w=-12)^12 (1 + t z^w) through t^12."""
    weight = [defaultdict(int) for _ in range(HALF_DIMENSION + 1)]
    weight[0][0] = 1
    for single_weight in range(-HALF_DIMENSION, HALF_DIMENSION + 1):
        for degree in range(HALF_DIMENSION, 0, -1):
            for old_weight, count in weight[degree - 1].items():
                weight[degree][old_weight + single_weight] += count

    multiplicity = []
    for degree, degree_weight in enumerate(weight):
        assert sum(degree_weight.values()) == comb(DIMENSION, degree)
        assert all(
            count == degree_weight.get(-spin, 0)
            for spin, count in degree_weight.items()
        )
        row = [
            degree_weight.get(spin, 0) - degree_weight.get(spin + 1, 0)
            for spin in range(MAX_SPIN + 1)
        ]
        assert all(count >= 0 for count in row)
        assert sum((2 * spin + 1) * count for spin, count in enumerate(row)) == comb(
            DIMENSION, degree
        )
        multiplicity.append(row)

    # SL2 has trivial determinant character; exterior duality and self-duality
    # identify the representations in degrees p and 25-p.
    multiplicity += [multiplicity[DIMENSION - p][:] for p in range(13, 26)]
    return weight, multiplicity


def virtual_character(name, terms, multiplicity):
    row = [
        sum(sign * multiplicity[degree][spin] for degree, sign in terms)
        for spin in range(MAX_SPIN + 1)
    ]
    full = [
        {"spin": spin, "highest_weight": 2 * spin, "multiplicity": count}
        for spin, count in enumerate(row)
    ]
    return {
        "name": name,
        "terms": [
            {"exterior_degree": degree, "coefficient": sign}
            for degree, sign in terms
        ],
        "dimension": sum((2 * spin + 1) * count for spin, count in enumerate(row)),
        "singlet_multiplicity": row[0],
        "negative_multiplicity": [item for item in full if item["multiplicity"] < 0],
        "multiplicity": full,
    }


def main():
    weight, multiplicity = exterior_character()
    parameter_dimension = multiplicity[FORM_DEGREE][0]
    virtual = {
        "H11": virtual_character(
            "Necessary strong degree-eleven cohomology",
            [(11, 1), (9, -1), (6, -1), (4, 1), (1, 1)],
            multiplicity,
        ),
        "H12": virtual_character(
            "Necessary strong degree-twelve cohomology",
            [(12, 1), (8, -1), (7, -1), (3, 1), (2, 1)],
            multiplicity,
        ),
        "Q10": virtual_character(
            "Degree-ten quotient assuming lower exactness",
            [(10, 1), (5, -1), (0, 1)],
            multiplicity,
        ),
    }
    assert virtual["H11"]["dimension"] == 2250000
    assert virtual["H12"]["dimension"] == 3640625
    assert virtual["Q10"]["dimension"] == 3215631

    block = []
    for degree in range(11):
        for spin in range(MAX_SPIN + 1):
            source = multiplicity[degree][spin]
            target = multiplicity[degree + FORM_DEGREE][spin]
            required = sum(
                (-1) ** step * multiplicity[degree - FORM_DEGREE * step][spin]
                for step in range(degree // FORM_DEGREE + 1)
            )
            block.append(
                {
                    "source_degree": degree,
                    "target_degree": degree + FORM_DEGREE,
                    "spin": spin,
                    "highest_weight": 2 * spin,
                    "source_multiplicity": source,
                    "target_multiplicity": target,
                    "required_rank": required,
                    "negative_required_rank": required < 0,
                    "required_rank_exceeds_source": required > source,
                    "required_rank_exceeds_target": required > target,
                    "raw_matrix_entries": source * target,
                    "five_coefficient_pencil_entries": parameter_dimension * source * target,
                }
            )

    by_degree = []
    for degree in range(11):
        degree_block = [item for item in block if item["source_degree"] == degree]
        raw_entries = sum(item["raw_matrix_entries"] for item in degree_block)
        by_degree.append(
            {
                "source_degree": degree,
                "source_dimension": comb(DIMENSION, degree),
                "target_dimension": comb(DIMENSION, degree + FORM_DEGREE),
                "required_total_rank": sum(
                    (2 * item["spin"] + 1) * item["required_rank"]
                    for item in degree_block
                ),
                "nonzero_source_and_target_block_count": sum(
                    item["raw_matrix_entries"] > 0 for item in degree_block
                ),
                "raw_matrix_entries": raw_entries,
                "five_coefficient_pencil_entries": parameter_dimension * raw_entries,
                "largest_block_by_entries": max(
                    degree_block, key=lambda item: item["raw_matrix_entries"]
                ),
            }
        )

    raw_entries = sum(item["raw_matrix_entries"] for item in block)
    quotient_multiplicity = [
        item["multiplicity"] for item in virtual["Q10"]["multiplicity"]
    ]
    highest_weight_basis_block = []
    for degree in range(16):
        degree_weight = weight[min(degree, DIMENSION - degree)]
        for spin in range(MAX_SPIN + 1):
            columns = degree_weight.get(spin, 0)
            rows = degree_weight.get(spin + 1, 0)
            highest_dimension = multiplicity[degree][spin]
            highest_weight_basis_block.append(
                {
                    "degree": degree,
                    "spin": spin,
                    "highest_weight": 2 * spin,
                    "weight_space_dimension": columns,
                    "next_weight_space_dimension": rows,
                    "highest_weight_multiplicity": highest_dimension,
                    "dense_highest_basis_slots": columns * highest_dimension,
                    "raising_chart_rows": rows,
                    "raising_chart_columns": columns,
                    "raising_nonzeros_upper": degree * columns,
                }
            )
    result = {
        "scope": {
            "representation": "V = Sym^24(C^2)",
            "dimension": DIMENSION,
            "form_degree": FORM_DEGREE,
            "desired_cohomology_support": [11, 14],
            "integer_spin_convention": "spin j means highest weight 2j",
            "parameter_dimension": parameter_dimension,
            "exterior_degree_computed_directly": list(range(13)),
            "exterior_degree_supplied_by_duality": list(range(13, 26)),
            "block_spin_range_inclusive": [0, MAX_SPIN],
            "block_list_includes_zero_blocks": True,
            "arithmetic": "exact Python integers",
            "differential_constructed": False,
            "physical_rank_computed": False,
            "pencil_entry_count_meaning": (
                "Dense coefficient slots, five times the raw multiplicity-block "
                "entry count; no independent-entry or nonzero-entry claim."
            ),
            "criterion_scope": (
                "Negative virtual multiplicities or impossible required ranks "
                "exclude this invariant family. Passing counts alone proves "
                "neither the required minor nonvanishing nor strongness."
            ),
        },
        "weight_count_check": [
            {
                "degree": degree,
                "weight_zero": weight[degree].get(0, 0),
                "weight_one": weight[degree].get(1, 0),
                "singlet_multiplicity": multiplicity[degree][0],
                "dimension": sum(weight[degree].values()),
            }
            for degree in range(13)
        ],
        "exterior_irreducible_multiplicity": [
            {
                "degree": degree,
                "dimension": comb(DIMENSION, degree),
                "multiplicity_by_spin_0_through_78": row,
            }
            for degree, row in enumerate(multiplicity)
        ],
        "necessary_virtual_character": virtual,
        "negative_required_rank": [item for item in block if item["negative_required_rank"]],
        "required_rank_exceeds_source": [
            item for item in block if item["required_rank_exceeds_source"]
        ],
        "required_rank_exceeds_target": [
            item for item in block if item["required_rank_exceeds_target"]
        ],
        "cost": {
            "by_source_degree": by_degree,
            "peak_weight_space_by_degree_0_through_15": [
                {
                    "degree": degree,
                    "peak_weight_space_dimension": max(
                        weight[min(degree, DIMENSION - degree)].values()
                    ),
                }
                for degree in range(16)
            ],
            "total_raw_matrix_entries": raw_entries,
            "total_five_coefficient_pencil_entries": parameter_dimension * raw_entries,
            "required_square_minor_entry_sum": sum(
                item["required_rank"] ** 2 for item in block
            ),
            "degree_ten_symmetric_quotient_entry_count": (
                sum(count * (count + 1) // 2 for count in quotient_multiplicity)
                if all(count >= 0 for count in quotient_multiplicity)
                else None
            ),
            "largest_source_multiplicity": max(
                item["source_multiplicity"] for item in block
            ),
            "largest_target_multiplicity": max(
                item["target_multiplicity"] for item in block
            ),
            "ten_largest_blocks_by_entries": sorted(
                block, key=lambda item: item["raw_matrix_entries"], reverse=True
            )[:10],
        },
        "highest_weight_basis_cost": {
            "meaning": (
                "For each exterior degree p and nonnegative integer spin j, "
                "the raising map has weight-(j+1) rows and weight-j columns. "
                "Over characteristic zero it is surjective, so its kernel "
                "dimension is m_(p,j). Dense kernel-basis slots equal "
                "w_(p,j) * m_(p,j). Each exterior monomial has at most p "
                "raising terms, giving the indicated nonzero upper bound. "
                "These are arithmetic storage estimates for dense bases, "
                "not constructed bases, necessary storage, or running times."
            ),
            "modular_chart_lift_requirement": (
                "For a chosen prime, a highest-weight chart with the expected "
                "dimension must be certified by a nonzero full-row-rank pivot "
                "minor of the integer raising matrix. Its determinant is "
                "nonzero over Q. Together with the characteristic-zero DP "
                "dimension, this gives a rational kernel chart of exactly "
                "m_(p,j) columns. Inverting that pivot minor gives a chart "
                "over the localization at its determinant, compatible with "
                "reduction modulo the chosen prime. Subsequent physical "
                "rank certificates require their own nonzero minors and "
                "denominators nonzero modulo that prime. No such pivot or "
                "physical minor was computed by this script."
            ),
            "sum_dense_highest_basis_slots_degree_0_through_15": sum(
                item["dense_highest_basis_slots"]
                for item in highest_weight_basis_block
            ),
            "duality_reduced_sum_dense_highest_basis_slots_degree_0_through_12": sum(
                item["dense_highest_basis_slots"]
                for item in highest_weight_basis_block
                if item["degree"] <= HALF_DIMENSION
            ),
            "largest_dense_highest_basis_block": max(
                highest_weight_basis_block,
                key=lambda item: item["dense_highest_basis_slots"],
            ),
            "by_degree": [
                {
                    "degree": degree,
                    "dense_highest_basis_slot_sum": sum(
                        item["dense_highest_basis_slots"]
                        for item in highest_weight_basis_block
                        if item["degree"] == degree
                    ),
                }
                for degree in range(16)
            ],
            "block": highest_weight_basis_block,
        },
        "block": block,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(output),
                "parameter_dimension": parameter_dimension,
                "negative_virtual_multiplicity": {
                    name: value["negative_multiplicity"] for name, value in virtual.items()
                },
                "negative_required_rank": result["negative_required_rank"],
                "required_rank_exceeds_source": result["required_rank_exceeds_source"],
                "required_rank_exceeds_target": result["required_rank_exceeds_target"],
                "cost": result["cost"],
                "highest_weight_basis_cost_summary": {
                    key: value
                    for key, value in result["highest_weight_basis_cost"].items()
                    if key != "block"
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
