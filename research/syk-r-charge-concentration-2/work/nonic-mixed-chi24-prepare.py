"""Prepare only the authorized literal character-24 star."""

import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve()
HELPER = HERE.with_name("nonic-mixed-literal-prepare-helper.py")
SPEC = importlib.util.spec_from_file_location("literal_24_prepare", HELPER)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


if __name__ == "__main__":
    MODULE.prepare({
        "prefix": "nonic-mixed-chi24",
        "literal_character": 24,
        "literal_character_components": [0, 3, 0, 0, 0],
        "orbit_type": "100",
        "canonical_orbit_character_for_comparison_only": 1,
        "coordinate": 0,
        "source_dimension": 40365,
        "row_count": 14712,
        "column_count": 25653,
        "incoming_degree_two_dimension": 6,
        "star_incoming_partner_degree_one_dimension": 0,
        "star_selection": "canonical old100 preferred coordinate7 maps to literal coordinate0 under T on the first full region followed by full-region exchange",
    }, HERE)
