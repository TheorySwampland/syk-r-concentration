"""Count direct symmetric-star storage without constructing a physical matrix."""

from __future__ import annotations

from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
GIB = 1 << 30
SAFE_OVERRIDE = {
    (1, 4, 0): (1, 17314, 33221),
    (0, 4, 1): (1, 17685, 33999),
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def charge(mask: int) -> int:
    result = 0
    for index in range(7):
        if mask & (1 << index):
            result ^= index + 1
    return result


LOCAL_CHARGE = tuple(charge(mask) for mask in range(128))


@lru_cache(None)
def local_pair(
    first_charge: int, second_charge: int, coordinate: int, mode: str
) -> tuple[tuple[int, int, int], ...]:
    result = Counter()
    bit = 0 if coordinate < 0 else 1 << coordinate
    for first in range(128):
        if LOCAL_CHARGE[first] != first_charge:
            continue
        if bit and bool(first & bit) != (mode == "B"):
            continue
        available = 127 ^ first
        second = available
        while True:
            if (
                LOCAL_CHARGE[second] == second_charge
                and not second & bit
            ):
                result[first.bit_count(), second.bit_count()] += 1
            if second == 0:
                break
            second = (second - 1) & available
    return tuple((a, b, count) for (a, b), count in result.items())


def support_count(character: list[int], coordinate: int, mode: str) -> int:
    result = 0
    for first_half in range(2):
        for second_half in range(2):
            polynomial = {(0, 0): 1}
            for block, value in enumerate(character):
                local = local_pair(
                    value ^ first_half,
                    value ^ second_half,
                    coordinate % 7 if coordinate // 7 == block else -1,
                    mode,
                )
                following = Counter()
                for (a, b), weight in polynomial.items():
                    for c, d, count in local:
                        if a + c <= 12 and b + d <= 12:
                            following[a + c, b + d] += weight * count
                polynomial = following
            result += polynomial.get((12, 12), 0)
    return result


def main() -> None:
    census_path = DIRECTORY / "undecic-five-fano-census.json"
    census = json.loads(census_path.read_bytes())
    orbit = []
    for entry in census["orbit"]:
        kind = tuple(entry["type"])
        star = entry["minimum_coordinate_star"]
        coordinate, row, column = SAFE_OVERRIDE.get(
            kind,
            (
                star["coordinate_index_zero_based"],
                star["row_dimension"],
                star["column_dimension"],
            ),
        )
        dimension = entry["merged_source_dimension"]
        assert row + column == dimension and row <= column
        free = column - row
        b_count = support_count(entry["representative_old_character"], coordinate, "B")
        d_count = support_count(entry["representative_old_character"], coordinate, "D")
        b_bytes = 4 * row * column
        x_bytes = 4 * row * free
        s_bytes = 4 * free * free
        schur_base = 2 * x_bytes + s_bytes
        assert schur_base == 4 * free * dimension
        sparse_storage = 12 * d_count
        # This is an explicit planning reserve, not a theorem about BLAS memory.
        planned_peak = schur_base + sparse_storage + 64 * (1 << 20) + 3 * GIB
        retained_bytes = (
            b_bytes + x_bytes + s_bytes + 10 * (b_count + d_count)
            + 16 * dimension + 23320 * 10
        )
        orbit.append({
            "type": list(kind),
            "old_character": entry["representative_old_character"],
            "representative_encoded": entry["representative_encoded"],
            "partner_encoded": entry["partner_encoded"],
            "multiplicity": entry["multiplicity"],
            "incoming_dimension": int(kind in SAFE_OVERRIDE),
            "coordinate_zero_based": coordinate,
            "row_dimension": row,
            "column_dimension": column,
            "wall_dimension": dimension,
            "residual_dimension_if_B_full_row_rank": free,
            "B_float32_bytes": b_bytes,
            "X_float32_bytes": x_bytes,
            "S_float32_bytes": s_bytes,
            "schur_base_array_bytes": schur_base,
            "B_full_support_record_count": b_count,
            "D_full_support_record_count_both_halves": d_count,
            "B_triplet_max_bytes": 10 * b_count,
            "D_triplet_max_bytes": 10 * d_count,
            "D_native_entry_max_bytes": sparse_storage,
            "planned_peak_with_3GiB_workspace_and_64MiB_misc": planned_peak,
            "retained_binary_bytes_excluding_residual_factor": retained_bytes,
        })
    source_names = (
        "nonic-wall-rank-engine.cpp", "nonic-wall-rank-engine.py",
        "nonic-wall-schur-engine.cpp", "nonic-wall-schur-engine.py",
        "nonic-wall-star-stream.cpp", "nonic-wall-D-stream.cpp",
        "nonic-finite-star-prepare.py",
    )
    result = {
        "status": "exact storage and support-count plan; no physical matrix or rank computed",
        "prime": 251,
        "native_entry_bytes": 4,
        "array_cap_proposed_bytes": 3 * GIB,
        "process_peak_budget_proposed_bytes": 8 * GIB,
        "stage_time_limit_proposed_seconds": 300,
        "workspace_reserve_bytes": 3 * GIB,
        "miscellaneous_reserve_bytes": 64 * (1 << 20),
        "peak_budget_is_runtime_stop_not_proved_library_allocation_bound": True,
        "census_sha256": digest(census_path),
        "script_sha256": digest(Path(__file__).resolve()),
        "support_count_method": (
            "Convolve local ordered disjoint-subset degree pairs for each of "
            "four old-character half pairs. B requires the star in the row; "
            "D requires it in the complementary coefficient. Take degree (12,12)."
        ),
        "support_counts_are_maxima_before_zero_coefficients": True,
        "safe_override_source": "undecic-five-fano structural-route exact coordinate category count",
        "closed_q9_source_sha256": {
            name: digest(DIRECTORY / name) for name in source_names
        },
        "orbit": orbit,
        "maximum": {
            key: max(entry[key] for entry in orbit)
            for key in (
                "B_float32_bytes", "X_float32_bytes", "S_float32_bytes",
                "schur_base_array_bytes", "B_triplet_max_bytes",
                "D_triplet_max_bytes", "D_native_entry_max_bytes",
                "planned_peak_with_3GiB_workspace_and_64MiB_misc",
                "retained_binary_bytes_excluding_residual_factor",
                "residual_dimension_if_B_full_row_rank",
            )
        },
        "all_orbit_retained_binary_bytes_excluding_residual_factor": sum(
            entry["retained_binary_bytes_excluding_residual_factor"] for entry in orbit
        ),
    }
    output = DIRECTORY / "undecic-star-resource-plan.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["maximum"], indent=2))


if __name__ == "__main__":
    main()
