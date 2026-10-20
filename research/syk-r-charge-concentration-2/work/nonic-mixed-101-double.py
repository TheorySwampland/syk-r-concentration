"""One same-B, same-prime full PLUQ capture with forced double storage."""

import importlib.util
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("bounded", WORK / "nonic-mixed-second-order.py")
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
PREFIX = "nonic-mixed-101-double"
SOURCE_HASH = "17703b0eaad6801e011f815c1825551eb903be81a0c9570e5e3e323770b0c9dc"


def main():
    p.preflight()
    source = WORK / "nonic-spectator-full-factor-double-engine.cpp"
    assert p.sha(source) == SOURCE_HASH
    old_path = WORK / "nonic-finite-case-101-rank.json"
    old_record = p.record(old_path)
    old = p.read_json(old_path)
    n = old["rows"]
    assert n == old["cols"] == 17802 and old["prime"] == 251
    matrix = p.resolve(old["input_path"])
    assert p.sha(matrix) == old["input_sha256"]
    output = WORK / f"{PREFIX}-rank.json"
    factor = p.TMP / f"{PREFIX}-factor.f64"
    assert not output.exists() and not factor.exists()
    command = [
        p.build(source.name), "--rows", n, "--cols", n, "--prime", 251,
        "--input", matrix, "--format", "triplet-u32-u32-u16",
        "--output", output, "--factor-output", factor,
        "--max-matrix-bytes", 3 << 30,
    ]
    flags = {
        "coefficient_seed": "--seed", "constructor_sha256": "--source-sha256",
        "coefficient_sha256": "--coefficient-sha256",
        "row_basis_sha256": "--row-basis-sha256",
        "column_basis_sha256": "--column-basis-sha256",
    }
    for name, flag in flags.items():
        command.extend((flag, old["metadata"][name]))
    stdout, stderr, elapsed = p.run(command, 300)
    result = p.read_json(output)
    f = result["factorization"]
    assert result["rows"] == result["cols"] == n and result["prime"] == 251
    assert result["input_sha256"] == old["input_sha256"]
    assert result["double_to_float_crossover"] == 0 and result["automatic_float_conversion_disabled"]
    assert f["format"] == "float64-le-row-major" and f["byte_count"] == 8*n*n
    assert p.sha(factor) == f["sha256"]
    assert all(len(f[key]) == n for key in
               ("row_lapack", "column_lapack", "row_order", "column_order"))
    assert result["peak_resident_bytes"] < 8 << 30
    assert p.sha(old_path) == old_record["sha256"] and p.sha(source) == SOURCE_HASH
    result.update({
        "same_physical_B_as_historical_certificate": True,
        "same_prime_and_coefficient_as_float_capture": True,
        "historical_rank_certificate": old_record,
        "float_capture_certificate": p.record(WORK / "nonic-mixed-101-repair-rank.json"),
        "historical_rank_report": old["rank"],
        "new_rank_matches_historical_report": result["rank"] == old["rank"],
        "decoded_minor_rows_match_historical": result["minor"]["row_index"] == old["minor"]["row_index"],
        "decoded_minor_columns_match_historical": result["minor"]["column_index"] == old["minor"]["column_index"],
        "factor_consistency_pending": True,
        "scope": "single same-B same-prime forced-double capture; separate physical residual required",
        "command": list(map(str, command)), "wall_seconds": elapsed,
        "process_limit_seconds": 300, "array_byte_cap": 3 << 30,
        "measured_resident_byte_cap": 8 << 30, "wrapper_sha256": p.sha(Path(__file__)),
        "native_source_sha256": SOURCE_HASH, "stdout": stdout.strip(), "stderr": stderr.strip(),
    })
    p.publish(output, result)
    print(json.dumps({key: result[key] for key in (
        "status", "rank", "new_rank_matches_historical_report",
        "decoded_minor_rows_match_historical", "decoded_minor_columns_match_historical",
        "peak_resident_bytes", "wall_seconds",
    )}, indent=2))


if __name__ == "__main__":
    main()
