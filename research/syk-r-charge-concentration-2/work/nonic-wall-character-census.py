"""Exact 70-case T^9 character census for the actual nonic wall family.

This is a character computation, not a physical rank certificate. The optional
reduced dimensions use the already certified J^2 and incoming injections.
"""

from itertools import product
from math import comb, factorial
from pathlib import Path
import json


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def coefficient(a, degree):
    return a[degree] if 0 <= degree < len(a) else 0


LOCAL = {
    "zero": {
        "weight": [0, 0],
        "orbit_size": 1,
        "F": [1, 1, 3, 1, 1],
        "H": [0, 0, 0, 3, 3],
    },
    "short": {
        "weight": [1, 0],
        "orbit_size": 6,
        "F": [0, 1, 2, 1],
        "H": [0, 0, 0, 2, 2],
    },
    "long": {
        "weight": [1, -1],
        "orbit_size": 6,
        "F": [0, 0, 1],
        "H": [0, 0, 0, 1, 1],
    },
    "double_short": {
        "weight": [2, 0],
        "orbit_size": 6,
        "F": [0],
        "H": [0, 0, 0, 1, 1],
    },
}
SPECTATOR = {
    "zero": {"weight": 0, "orbit_size": 1, "E": [1, 1, 1, 1]},
    "nonzero": {"weight": 1, "orbit_size": 2, "E": [0, 1, 1]},
}

for data in LOCAL.values():
    data["E"] = [
        coefficient(data["F"], degree)
        + coefficient(data["F"], degree - 3)
        + coefficient(data["H"], degree)
        for degree in range(8)
    ]


def layer_polynomial(row, spectator, order):
    """Hilbert polynomial of gr_J^order for one specified character."""
    result = [0] * 32
    for active in product((False, True), repeat=4):
        active_count = sum(active)
        if active_count < order:
            continue
        polynomial = SPECTATOR[spectator]["E"]
        for name, is_active in zip(row, active):
            polynomial = multiply(polynomial, LOCAL[name]["F" if is_active else "H"])
        multiplicity = comb(active_count, order)
        for degree, dimension in enumerate(polynomial):
            target_degree = degree + 3 * order
            if target_degree < 32:
                result[target_degree] += multiplicity * dimension
    return result


records = []
names = list(LOCAL)
for counts in product(range(5), repeat=4):
    if sum(counts) != 4:
        continue
    row = [name for name, count in zip(names, counts) for _ in range(count)]
    block_orbit = factorial(4)
    for count in counts:
        block_orbit //= factorial(count)
    for name, count in zip(names, counts):
        block_orbit *= LOCAL[name]["orbit_size"] ** count
    for spectator, spectator_data in SPECTATOR.items():
        layers = [layer_polynomial(row, spectator, order) for order in range(5)]
        full = [sum(layer[degree] for layer in layers) for degree in range(32)]
        j2 = sum(layer[11] for layer in layers[2:])
        incoming = full[2]
        reduced = full[11] - 2 * j2 - incoming
        effective_alternating = (
            counts[0] == 0
            and counts[1] == 0
            and (
                (counts[2] == 2 and spectator == "zero")
                or (counts[2] == 3 and spectator == "nonzero")
                or (counts[2] == 4 and spectator == "zero")
            )
        )
        cyclic_source_degree = (
            11 - 2 * counts[2] - 3 * counts[3]
            - int(spectator == "nonzero")
        )
        cyclic_frobenius_obstruction = (
            counts[1] == 0
            and cyclic_source_degree >= 0
            and cyclic_source_degree % 2 == 1
            and full[11] % 2 == 1
            and incoming == 0
        )
        assert full[11] == full[20]
        assert reduced >= 0
        records.append({
            "type_count": dict(zip(names, counts)),
            "block_type": row,
            "spectator_type": spectator,
            "canonical_weight": sum((LOCAL[name]["weight"] for name in row), [])
            + [spectator_data["weight"]],
            "orbit_weight_count": block_orbit * spectator_data["orbit_size"],
            "opposite_pair_count": (
                0 if not any(counts[1:]) and spectator == "zero"
                else block_orbit * spectator_data["orbit_size"] // 2
            ),
            "E11": full[11],
            "E6": full[6],
            "incoming_E2": incoming,
            "J2_11": j2,
            "grJ_11": [layer[11] for layer in layers],
            "grJ_20": [layer[20] for layer in layers],
            "reduced_dimension": reduced,
            "zero_weight_alternating": not any(counts[1:]) and spectator == "zero",
            "forced_reduced_nullity_parity": (
                reduced % 2 if not any(counts[1:]) and spectator == "zero" else 0
            ),
            "effective_pairing_alternating_odd": effective_alternating,
            "forced_h11_effective_pairing": int(effective_alternating),
            "forced_h11_cyclic_frobenius": int(cyclic_frobenius_obstruction),
        })

keys = ("E11", "incoming_E2", "J2_11", "reduced_dimension",
        "forced_reduced_nullity_parity", "forced_h11_effective_pairing",
        "forced_h11_cyclic_frobenius")
totals = {
    key: sum(record["orbit_weight_count"] * record[key] for record in records)
    for key in keys
}
assert totals["E11"] == comb(31, 11)
assert totals["incoming_E2"] == comb(31, 2)
assert totals["J2_11"] == 912966
assert len(records) == 70
assert sum(record["orbit_weight_count"] for record in records) == 3 * 19**4
result = {
    "status": "exact character census, not a physical rank certificate",
    "local_type": LOCAL,
    "spectator_type": SPECTATOR,
    "canonical_case_count": len(records),
    "nonzero_source_case_count": sum(record["E11"] != 0 for record in records),
    "weight_count": sum(record["orbit_weight_count"] for record in records),
    "occupied_E11_weight_count": sum(
        record["orbit_weight_count"] for record in records if record["E11"]
    ),
    "total": totals,
    "full_torus_invariant_multiplier_dimension": next(
        record["E6"] for record in records if record["zero_weight_alternating"]
    ),
    "generic_raw_nullity_lower_bound": (
        totals["incoming_E2"] + totals["forced_h11_cyclic_frobenius"]
    ),
    "maximum_per_weight": {
        key: max(record[key] for record in records) for key in keys
    },
    "record": sorted(records, key=lambda record: (record["E11"], record["canonical_weight"])),
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items()
                  if key not in ("record", "local_type", "spectator_type")}, indent=2))
