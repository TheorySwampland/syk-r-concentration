"""Validate complete prime-251 native identities using explicit case data.

These functions neither import case wrappers nor launch work. Malformed native
contracts raise RuntimeError; completed failed identities return False. The
caller must separately authenticate the native build, parent chain and bounded
launch. Large input hashes are bound to native before/after checks; ``verify``
checks retained sizes and independently hashes permutations and residuals.
"""

import math
from pathlib import Path

PRIME = 251
ARRAY_CAP, RSS_CAP, TIME_CAP = 3 << 30, 8 << 30, 300
PANEL, TILE, EXACT_LIMIT = 256, 1024, 1 << 53


def _require(condition, message):
    if not condition:
        raise RuntimeError(message)


def _integer(value, label, minimum=0):
    _require(type(value) is int and value >= minimum, f"invalid {label}")
    return value


def _fields(document, expected, label):
    for key, value in expected.items():
        actual = document.get(key)
        _require(key in document and type(actual) is type(value) and actual == value,
                 f"{label} differs: {key}")


def _size(item):
    count = _integer(item.get("byte_count", item.get("bytes")), "artifact byte count")
    if "byte_count" in item and "bytes" in item:
        _require(item["bytes"] == count, "artifact byte counts disagree")
    digest = item["sha256"]
    _require(isinstance(digest, str) and len(digest) == 64
             and all(value in "0123456789abcdef" for value in digest),
             "invalid artifact SHA256")
    return count


def _path_equal(actual, expected):
    return Path(actual).resolve() == Path(expected).resolve()


def _artifact(actual, expected, verify, *, hash_contents=False):
    _require(_path_equal(actual["path"], expected["path"])
             and actual["sha256"] == expected["sha256"]
             and _size(actual) == _size(expected), "native artifact binding differs")
    verify(expected, expected["path"], hash_contents=hash_contents)


def _binding(result, path_key, hash_key, expected, verify, *, hash_contents=False):
    _size(expected)
    _require(_path_equal(result[path_key], expected["path"])
             and result[hash_key] == expected["sha256"],
             f"native input binding differs: {path_key}")
    verify(expected, expected["path"], hash_contents=hash_contents)


def _complete(result, entries, panel, tile):
    _fields(result, {
        "prime": PRIME, "all_entries_checked": True,
        "checked_entries": entries, "entries_checked": entries,
        "rank_recomputed": False, "randomized": False,
        "fflas_used": False, "ffpack_used": False, "permutation_bijective": True,
        "row_panel": panel, "column_tile": tile,
        "single_array_byte_cap": ARRAY_CAP, "resident_byte_cap": RSS_CAP,
        "actual_peak_below_cap": True, "numeric_time_limit_enforcement": "parent launcher",
    }, "complete native comparison")
    _require(_integer(result["peak_resident_bytes"], "native peak RSS") < RSS_CAP,
             "native RSS reaches its cap")
    elapsed = result["total_seconds"]
    _require(type(elapsed) in (int, float) and math.isfinite(elapsed)
             and 0 <= elapsed <= TIME_CAP, "native elapsed time exceeds its cap")
    _require(_integer(result["nonzero_residual_count"], "residual count") <= entries,
             "residual count exceeds complete entry count")


def _residual(result, residual_path, rows, cols, verify, *, dense_dimensions=True,
              star=False):
    item = result["residual"]
    expected = {
        "records": result["nonzero_residual_count"],
        "format": "triplet-u32-u32-u16-le" if star else "triplet-u32-u32-u16",
    }
    if dense_dimensions:
        expected.update({"rows": rows, "cols": cols})
    _fields(item, expected, "complete residual")
    _require(_size(item) == 10 * item["records"], "residual size/count differs")
    verify(item, residual_path)


def _encoding(item, entries):
    _fields(item, {
        "format": "float32-le-row-major", "finite_integral_verified": True,
        "absolute_integer_lift_limit": EXACT_LIMIT, "entries_checked": entries,
    }, "complete dense encoding")
    _require(_integer(item["noncanonical_count"], "noncanonical entry count") <= entries,
             "encoding count exceeds complete entry count")
    low, high = item["observed_minimum"], item["observed_maximum"]
    _require(all(type(value) in (int, float) and math.isfinite(value)
                 and value == math.trunc(value) for value in (low, high))
             and -EXACT_LIMIT <= low <= high <= EXACT_LIMIT,
             "dense encoding range is not finite integral")


def _star(result, data, plan, residual_path, verify, stage):
    m = _integer(data["rows"], "star rows", 1)
    n = _integer(data["cols"], "star columns", 1)
    h = _integer(data["free_size"], "free size", 1)
    _require(n == m + h and n < 1 << 32 and data["prime"] == PRIME,
             "invalid star dimensions or field")
    schur = stage == "schur"
    entries = (h if schur else m) * h
    panel, tile = min(PANEL, h), min(TILE, h)
    _complete(result, entries, panel, tile)
    _residual(result, residual_path, h if schur else m, h, verify, star=True)
    sparse = data["D" if schur else "B"]
    sparse_bytes = _size(sparse)
    _require(sparse_bytes % 10 == 0 and _size(data["X"]) == 4 * m * h < ARRAY_CAP
             and _size(data["column_order"]) == 4 * n
             and data["column_order"]["sha256"] == data["layout"]["column_order_sha256"],
             "star descriptor dimensions or actual column order differ")
    base = _integer(plan["base_bytes"], "planned base bytes")
    peak = _integer(plan["planned_peak_bytes"], "planned peak bytes")
    _require(base + (1 << 30) == peak < RSS_CAP and m * 250 * 250 < EXACT_LIMIT,
             "star arithmetic or planned memory exceeds its cap")
    _fields(result, {
        "stage": stage, "rows": m, "cols": n, "free_size": h,
        "rank_certified": False, "all_input_hashes_verified": True,
        "all_expected_sha256_verified_before_and_after": True,
        "sparse_input_canonical_verified": True,
        "input_record_count": sparse_bytes // 10,
        "planned_base_array_bytes": base,
        "planned_peak_with_workspace_reserve_bytes": peak,
        "workspace_reserve_bytes": 1 << 30,
        "exact_integer_dot_bound": m * 250 * 250, "exact_integer_limit": EXACT_LIMIT,
        "canonical_operand_interval": [0, 250],
        "dgemm_calls": ((h + panel - 1) // panel) * ((h + tile - 1) // tile) if schur else 0,
        "kernel_completeness_requires_separate_full_row_rank_certificate": True,
        "schur_as_kernel_restriction_requires_separate_x_identity_certificate": schur,
        "full_N_allocated": False, "full_double_X_allocated": False, "full_W_allocated": False,
    }, "star native contract")
    for label, item, path_key, hash_key in (
        ("x_artifact", data["X"], "x_input", "x_sha256"),
        ("column_order_artifact", data["column_order"], "column_order_path", "column_order_sha256"),
        ("d_artifact" if schur else "b_artifact", sparse,
         "d_input_path" if schur else "input_path", "d_sha256" if schur else "input_sha256"),
    ):
        _artifact(result[label], item, verify, hash_contents=label == "column_order_artifact")
        _require(_path_equal(result[path_key], item["path"]) and result[hash_key] == item["sha256"],
                 f"star native path/hash differs: {path_key}")
    degree = _integer(result["maximum_sparse_row_degree"], "maximum sparse row degree")
    bound = _integer(result["sparse_signed_int64_absolute_bound"], "sparse integer bound")
    _require(bound == degree * 250 * 250 < 1 << 63
             and _integer(result["maximum_observed_sparse_absolute_sum"], "sparse absolute sum") <= bound
             and _integer(result["maximum_observed_integer_product"], "integer product") <= m * 250 * 250,
             "star integer arithmetic bound failed")
    _encoding(result["x_encoding"], m * h)
    _require(result["status"] in (f"exact_star_{stage}_identity_verified",
                                  f"exact_star_{stage}_identity_failed"),
             "unknown native star completion status")
    return m, n, h


def validate_x(result, data, plan, residual_path, verify):
    """Return whether the complete saved-X identity passed its native contract."""
    _star(result, data, plan, residual_path, verify, "x")
    _fields(result, {
        "schur_provenance_verified": None, "symmetry": None,
        "d_symmetry_verified": None, "d_closure_verified": None,
        "schur_symmetry_follows_from_full_identity": None,
        "arithmetic": "signed-int64 sparse B_P*X-B_R, then integer modulo 251",
    }, "X native contract")
    return (result["status"] == "exact_star_x_identity_verified"
            and result["identity_verified"] is True and result["x_identity_verified"] is True
            and result["nonzero_residual_count"] == 0)


def validate_schur(result, data, plan, residual_path, verify):
    """Return whether every entry of the saved symmetric physical Schur passed."""
    _, _, h = _star(result, data, plan, residual_path, verify, "schur")
    _require(_size(data["S"]) == 4 * h * h < ARRAY_CAP, "saved S dimensions differ")
    _fields(result, {
        "symmetry": "symmetric", "d_symmetry_verified": True, "d_closure_verified": True,
        "x_identity_verified": None,
        "arithmetic": ("signed-int64 sparse D*N, modulo 251, then direct nonnegative "
                       "binary64 cblas_dgemm for X^T*W_P"),
    }, "physical Schur native contract")
    _artifact(result["schur_artifact"], data["S"], verify)
    _require(_path_equal(result["schur_input"], data["S"]["path"])
             and result["schur_sha256"] == data["S"]["sha256"], "native S binding differs")
    _encoding(result["schur_encoding"], h * h)
    return (result["status"] == "exact_star_schur_identity_verified"
            and result["identity_verified"] is True
            and result["schur_provenance_verified"] is True
            and result["schur_symmetry_follows_from_full_identity"] is True
            and result["nonzero_residual_count"] == 0)


def validate_factor(result, data, residual_path, verify):
    """Return exact rank acceptance for a complete sparse B or dense S identity."""
    m = _integer(data["rows"], "factor rows", 1)
    n = _integer(data["cols"], "factor columns", 1)
    rank = _integer(data["rank"], "candidate rank")
    dense = data["dense_source"]
    _require(type(dense) is bool and rank <= min(m, n) and max(m, n) < 1 << 32,
             "invalid factor dimensions or source type")
    _require(_integer(data["minor_determinant"], "candidate minor determinant") < PRIME,
             "candidate minor determinant is outside the field")
    entries, panel, tile = m * n, min(PANEL, m), min(TILE, n)
    _complete(result, entries, panel, tile)
    _residual(result, residual_path, m, n, verify, dense_dimensions=dense)
    _require(_size(data["factor"]) == 4 * entries < ARRAY_CAP
             and _size(data["row_order"]) == 4 * m
             and _size(data["column_order"]) == 4 * n, "factor descriptor dimensions differ")
    source_bytes = _size(data["matrix"])
    _require(source_bytes == 4 * entries if dense else source_bytes % 10 == 0,
             "matrix descriptor dimensions differ")
    arrays = {
        "factor_mapped_bytes": 4 * entries, "l_panel_bytes": 8 * panel * rank,
        "u_tile_bytes": 8 * rank * tile, "output_panel_bytes": 8 * panel * tile,
    }
    if dense:
        arrays["original_mapped_bytes"] = source_bytes
    else:
        arrays["sparse_csr_entry_bytes"] = 6 * (source_bytes // 10)
    index = 64 * (m + n) + (8 << 20)
    base = sum(arrays.values()) + index
    _require(all(size < ARRAY_CAP for key, size in arrays.items() if key != "sparse_csr_entry_bytes")
             and (dense or 4 * (source_bytes // 10) < ARRAY_CAP)
             and base + (1 << 30) < RSS_CAP and rank * 250 * 250 < EXACT_LIMIT,
             "factor arithmetic or planned memory exceeds its cap")
    _fields(result, {
        "rows": m, "cols": n, "claimed_rank": rank,
        "factor_format": "float32-le-row-major", "normalized_residue_valid": True,
        "factor_finite_integral_balanced_verified": True, "balanced_interval": [-125, 125],
        "canonical_operand_interval": [0, 250], "input_canonical_residue_verified": True,
        "factor_sha256_verified_before_and_after": True, "all_four_expected_sha256_verified": True,
        "product_finite_integer_bound_verified": True,
        "L_unit_lower_trapezoidal_by_construction": True, "U_upper_trapezoidal_by_construction": True,
        "exact_integer_dot_bound": rank * 250 * 250, "exact_integer_limit": EXACT_LIMIT,
        "arithmetic": ("direct cblas_dgemm on nonnegative exact binary64 integers, "
                       "then integer modulo 251"),
        "full_L_allocated": False, "full_U_allocated": False, "dense_original_allocated": False,
        "dgemm_calls": ((m + panel - 1) // panel) * ((n + tile - 1) // tile) if rank else 0,
        **arrays, "index_allowance_bytes": index, "planned_base_array_bytes": base,
        "workspace_reserve_bytes": 1 << 30,
        "planned_peak_with_workspace_reserve_bytes": base + (1 << 30),
    }, "complete factor native contract")
    if dense:
        _fields(result, {
            "working_rows": m, "working_cols": n, "input_rows": m, "input_cols": n,
            "selection_mode": "identity", "source_selectors_present": False,
            "source_selectors_injective": True, "source_selector_order_preserved": True,
            "selected_rows_path": None, "selected_columns_path": None,
            "selected_rows_sha256": None, "selected_columns_sha256": None,
            "selected_rows_count": m, "selected_rows_bound": m,
            "selected_columns_count": n, "selected_columns_bound": n,
            "input_entry_count": entries, "all_source_entries_range_checked": True,
            "input_format": "float32-le-row-major", "input_finite_integral_range_verified": True,
            "input_allowed_interval": [-125, 250], "input_sha256_verified_before_and_after": True,
            "all_expected_input_sha256_verified": True,
            "original_and_factor_mapped_read_only": True, "canonical_full_original_copy": False,
            "dense_to_triplet_conversion": False, "csr_allocated": False,
        }, "complete dense source contract")
    else:
        _fields(result, {
            "input_record_count": source_bytes // 10, "input_sha256_verified_both_csr_passes": True,
            "duplicate_triplet_rule": "addition_mod_prime",
        }, "complete sparse source contract")
    for path_key, hash_key, item, hash_contents in (
        ("input_path", "input_sha256", data["matrix"], False),
        ("factor_input", "factor_sha256", data["factor"], False),
        ("row_order_path", "row_order_sha256", data["row_order"], True),
        ("column_order_path", "column_order_sha256", data["column_order"], True),
    ):
        _binding(result, path_key, hash_key, item, verify, hash_contents=hash_contents)
    pivots = _integer(result["nonzero_u_diagonal_count"], "nonzero pivot count")
    determinant = _integer(result["ordered_pivot_minor_determinant_mod_prime"], "native minor determinant")
    _require(pivots <= rank and determinant < PRIME
             and _integer(result["maximum_observed_integer_product"], "integer product") <= rank * 250 * 250,
             "factor pivot or integer arithmetic bound failed")
    _require(result["status"] in ("exact_factor_identity_verified", "exact_factor_identity_failed"),
             "unknown native factor completion status")
    return (result["status"] == "exact_factor_identity_verified"
            and result["factorization_verified"] is True
            and result["rank_certified_by_full_identity"] is True
            and type(result["certified_rank"]) is int and result["certified_rank"] == rank
            and pivots == rank and result["u_diagonal_nonzero"] is True
            and determinant == data["minor_determinant"]
            and result["nonzero_residual_count"] == 0)
