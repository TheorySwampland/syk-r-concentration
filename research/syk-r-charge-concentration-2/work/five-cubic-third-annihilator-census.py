"""Small exact count for the third-annihilator continuation.

Run:
    uv run --no-project python <this file> --output <record.json>

Reuses the existing five-cubic Hilbert census. No multiplication matrix is built.
"""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    argument = parser.parse_args()
    directory = Path(__file__).resolve().parent
    census_path = directory / "five-cubic-layer-census.py"
    specification = importlib.util.spec_from_file_location("layer", census_path)
    layer = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(layer)

    dimension = layer.subspace_dimension
    s2 = dimension(12, annihilator_power=2)
    s3 = dimension(12, annihilator_power=3)
    r2 = dimension(12, minimum_ideal=1, annihilator_power=2)
    r3 = dimension(12, minimum_ideal=2, annihilator_power=3)
    intersection = dimension(12, minimum_ideal=2, annihilator_power=2)
    j2 = dimension(12, minimum_ideal=2)
    bridge_space = r2 + r3 - intersection
    injected_space = s2 + r3 - intersection
    kernel_reduction_space = s2 + j2 - intersection
    koszul_path = directory / "five-cubic-quadratic-koszul.json"
    koszul = json.loads(koszul_path.read_text())

    result = {
        "status": "exact layer count; analytic bridge uses the prior local certificate",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_census_sha256": hashlib.sha256(census_path.read_bytes()).hexdigest(),
        "S3_dimension": s3,
        "S3_layer": [
            {
                "ideal_degree": p,
                "homology_count": h,
                "dimension": layer.layer(12, p, h),
            }
            for p in range(6)
            for h in range(6 - p)
            if 5 - p - h < 3 and layer.layer(12, p, h)
        ],
        "S3_intersection_with_ideal_power": {
            str(p): dimension(12, minimum_ideal=p, annihilator_power=3)
            for p in range(6)
        },
        "C_S3_target": {
            "space": "(J intersect Ann(J^2))^23",
            "dimension": dimension(23, minimum_ideal=1, annihilator_power=2),
            "dimension_deficit": max(
                0, s3 - dimension(23, minimum_ideal=1, annihilator_power=2)
            ),
        },
        "S2_dimension": s2,
        "R2_equals_S2_intersect_J_dimension": r2,
        "R3_equals_S3_intersect_J2_dimension": r3,
        "S2_intersect_J2_dimension": intersection,
        "R2_plus_R3_dimension": bridge_space,
        "p1_h3_bridge_source_dimension": r2 - intersection,
        "p1_h3_active_pair_count": 10,
        "p1_h3_source_per_pair": 2 * 27**3,
        "U_equals_S2_plus_R3_dimension": injected_space,
        "W_equals_S2_plus_J2_dimension": kernel_reduction_space,
        "W_over_U_dimension": kernel_reduction_space - injected_space,
        "S3_over_U_dimension": s3 - injected_space,
        "S3_over_U_associated_piece": [
            {"ideal_degree": 0, "homology_count": 3, "dimension": layer.layer(12, 0, 3)},
            {"ideal_degree": 1, "homology_count": 2, "dimension": layer.layer(12, 1, 2)},
        ],
        "incoming_intersection_generic_dimension": {
            "Ann(J^2)^12": 0,
            "Ann(J^3)^12": 0,
            "Ann(J^4)^12": 0,
            "Ann(J^5)^12": 35,
        },
        "incoming_separation_quotient_coefficient": [
            "beta_1 = tau_1 tau_2",
            "beta_2 = tau_3 tau_4",
            "beta_3 = beta_4 = beta_5 = 0",
        ],
        "reused_free_quotient_certificate": {
            "path": koszul_path.name,
            "sha256": hashlib.sha256(koszul_path.read_bytes()).hexdigest(),
            "kernel_upper_bound_on_generic_W": koszul["kernel_dimension"],
            "rank_lower_bound_on_generic_W": (
                kernel_reduction_space - koszul["kernel_dimension"]
            ),
            "full_wall_rank_bound_claimed": False,
        },
        "new_rank_computation_performed": False,
    }
    assert s3 == 165722960
    assert r3 == 2955485
    assert r2 - intersection == 10 * 2 * 27**3 == 393660
    assert bridge_space == 3349145
    assert injected_space == 6006350
    assert kernel_reduction_space == 17057600
    assert kernel_reduction_space - injected_space == 11051250
    assert s3 - injected_space == sum(
        row["dimension"] for row in result["S3_over_U_associated_piece"]
    )
    argument.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "S3_dimension": s3,
        "generic_injection_U_dimension": injected_space,
        "generic_kernel_reduction_W_dimension": kernel_reduction_space,
        "W_kernel_upper_bound": koszul["kernel_dimension"],
        "new_matrix_allocated": False,
    }))


if __name__ == "__main__":
    main()
