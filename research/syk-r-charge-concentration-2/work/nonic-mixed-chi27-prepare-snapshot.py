"""Prepare only the authorized literal character-27 star."""

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve()
HELPER = HERE.with_name("nonic-mixed-literal-prepare-helper.py")
SPEC = importlib.util.spec_from_file_location("literal_27_prepare", HELPER)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


if __name__ == "__main__":
    MODULE.prepare({
        "prefix": "nonic-mixed-chi27",
        "literal_character": 27,
        "literal_character_components": [3, 3, 0, 0, 0],
        "orbit_type": "200",
        "canonical_orbit_character_for_comparison_only": 9,
        "coordinate": 14,
        "source_dimension": 42555,
        "row_count": 15580,
        "column_count": 26975,
        "incoming_degree_two_dimension": 1,
        "star_incoming_partner_degree_one_dimension": 0,
        "star_selection": "canonical old200 preferred coordinate14 stays fixed when T is applied to both full Fano regions",
    }, HERE)
