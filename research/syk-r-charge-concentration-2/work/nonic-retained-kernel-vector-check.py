"""Compare a previously proved exact B-null vector with retained PLUQ U."""

import hashlib
import json
from pathlib import Path
import time

import numpy as np


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
PREFIX = "nonic-mixed-101-repair"


def record(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def main():
    start = time.monotonic()
    rank_path = WORK / f"{PREFIX}-rank.json"
    prior_path = WORK / "nonic-mixed-101-minor-diagnostic-full-column-residual.json"
    manifest_path = WORK / "nonic-mixed-101-minor-diagnostic-manifest.json"
    output = WORK / f"{PREFIX}-known-vector-check.json"
    assert not output.exists()
    rank, prior, manifest = [json.loads(path.read_text())
                             for path in (rank_path, prior_path, manifest_path)]
    assert prior["nonzero_row_count"] == 0 and prior["all_selected_rows_zero"]
    assert prior["source"]["sha256"] == rank["input_sha256"]
    n, r = rank["rows"], rank["rank"]
    factor = rank["factorization"]
    v = np.zeros(n, dtype=np.int64)
    selected_columns = np.fromfile(manifest["pivot_columns"]["path"], dtype="<u4")
    selected_vector = np.fromfile(prior["candidate"]["path"], dtype="<u2")
    v[selected_columns] = selected_vector
    order = np.asarray(factor["column_order"], dtype=np.int64)
    assert sorted(order.tolist()) == list(range(n)) and np.any(v)
    x = v[order]
    f = np.memmap(factor["path"], mode="r", dtype="<f4", shape=(n, n))
    residual = np.empty(r, dtype=np.int64)
    for i in range(r):
        row = np.asarray(f[i, i:n])
        assert np.all(row == np.rint(row)) and np.all(np.abs(row) <= 125)
        residual[i] = np.dot(row.astype(np.int64), x[i:n]) % 251
    bad = np.flatnonzero(residual)
    result = {
        "status": "exact_known_null_vector_consistent_with_retained_U" if not len(bad)
                  else "exact_known_null_vector_inconsistent_with_retained_U",
        "prime": 251, "size": n, "reported_rank": r,
        "input_rank_certificate": record(rank_path),
        "exact_B_null_certificate": record(prior_path),
        "original_selected_minor_manifest": record(manifest_path),
        "factor_sha256": factor["sha256"],
        "column_order_sha256": hashlib.sha256(order.astype("<u4").tobytes()).hexdigest(),
        "candidate_nonzero_count": int(np.count_nonzero(v)),
        "factor_coordinate_rule": "x[i]=v[column_order[i]]",
        "arithmetic": "exact int64 dot of integer canonical float entries and integer residues; mod251 after each row",
        "retained_U_candidate_residual_nonzero_count": int(len(bad)),
        "nonzero_residual_row_index": bad.tolist(),
        "residual_mod_prime": residual.tolist(),
        "factor_compatible_with_this_B_kernel_vector": not bool(len(bad)),
        "wrapper_sha256": record(Path(__file__))["sha256"],
        "wall_seconds": time.monotonic() - start,
    }
    with output.open("x") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    print(json.dumps({key: result[key] for key in (
        "status", "reported_rank", "candidate_nonzero_count",
        "retained_U_candidate_residual_nonzero_count", "wall_seconds",
    )}, indent=2))


if __name__ == "__main__":
    main()
