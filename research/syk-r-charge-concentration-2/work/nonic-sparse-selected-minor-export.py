"""Exact sparse ordered-minor export; no dense array, factorization or rank search.

CLI: --request REQUEST.json --result FRESH.json
Request fields: prime=251, original_rows, original_columns,
original_B={path,bytes,sha256}, row_selector/column_selector={path,bytes,sha256},
minor_output, and optional source_binding (carried unchanged for caller checks).
The ordered selector files contain uint32 little-endian original indices.
The caller must bind them to its physical basis/producer and enforce the same
300-second / 8-GiB limits externally; this worker also checks its own limits.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import struct
import time


UNIT = Path(__file__).resolve().parent.parent
TRIPLET = struct.Struct("<IIH")
CHUNK_RECORDS = 65536
TIME_CAP, RSS_CAP, ARRAY_CAP = 300, 8 << 30, 3 << 30


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def unit_path(value):
    path = Path(value)
    path = (UNIT / path).resolve() if not path.is_absolute() else path.resolve()
    require(path.is_relative_to(UNIT), f"path leaves research unit: {path}")
    return path


def fresh(path):
    require(not path.exists() and not path.is_symlink()
            and not list(path.parent.glob(path.name + ".partial.*")), f"refusing overwrite: {path}")


def record_small(path):
    require(path.stat().st_size < 64 << 20, "metadata exceeds 64 MiB")
    data = path.read_bytes()
    return {"path": str(path), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def selector(node, bound):
    path = unit_path(node["path"])
    size = node["bytes"]
    require(type(size) is int and size > 0 and size % 4 == 0
            and size <= 4 * bound and size < ARRAY_CAP
            and path.stat().st_size == size, "wrong selector byte length")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == node["sha256"], "selector hash mismatch")
    values = [x[0] for x in struct.iter_unpack("<I", raw)]
    inverse = [-1] * bound
    for i, original in enumerate(values):
        require(original < bound and inverse[original] == -1, "selector duplicate or index out of range")
        inverse[original] = i
    require(sum(i >= 0 for i in inverse) == len(values), "selector inverse is not a bijection")
    return inverse, len(values), {"path": str(path), "bytes": size, "sha256": node["sha256"]}


def export_selected_minor(request):
    started = time.monotonic()
    require(request["prime"] == 251, "only the bound prime 251 is supported")
    m, n = request["original_rows"], request["original_columns"]
    require(type(m) is int and type(n) is int and 0 < m <= 1_000_000 and 0 < n <= 1_000_000,
            "original dimensions exceed this small-index adapter contract")
    source = dict(request["original_B"])
    source["path"] = str(unit_path(source["path"]))
    require(type(source["bytes"]) is int and source["bytes"] >= 0
            and source["bytes"] % 10 == 0 and Path(source["path"]).stat().st_size == source["bytes"],
            "wrong original sparse byte length")
    ri, rows, rd = selector(request["row_selector"], m)
    ci, columns, cd = selector(request["column_selector"], n)
    output = unit_path(request["minor_output"])
    require(len({source["path"], rd["path"], cd["path"], str(output)}) == 4,
            "input, selector and output paths must be distinct")
    fresh(output)
    partial = output.with_name(output.name + f".partial.{os.getpid()}")
    fresh(partial)
    original_hash, selected_hash = hashlib.sha256(), hashlib.sha256()
    count = selected = 0
    with Path(source["path"]).open("rb") as stream, partial.open("xb") as target:
        while data := stream.read(10 * CHUNK_RECORDS):
            require(len(data) % 10 == 0, "truncated original sparse triplet")
            original_hash.update(data)
            chunk = bytearray(len(data))
            used = 0
            for row, column, value in TRIPLET.iter_unpack(data):
                require(row < m and column < n and value < 251, "invalid original B coordinate or residue")
                count += 1
                i, j = ri[row], ci[column]
                if i >= 0 and j >= 0:
                    TRIPLET.pack_into(chunk, used, i, j, value)
                    used += 10
                    selected += 1
            view = memoryview(chunk)[:used]
            target.write(view)
            selected_hash.update(view)
            require(time.monotonic() - started < TIME_CAP, "export exceeds 300 seconds")
            require(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < RSS_CAP,
                    "export measured RSS reaches 8 GiB")
        require(count * 10 == source["bytes"] and original_hash.hexdigest() == source["sha256"],
                "original B content mismatch")
        target.flush()
        os.fsync(target.fileno())
    os.link(partial, output)
    partial.unlink()
    return {
        "status": "ordered_sparse_minor_export_verified", "prime": 251,
        "original_B": source, "original_rows": m, "original_columns": n,
        "original_record_count": count, "original_sha256_verified": True,
        "all_original_coordinates_and_residues_checked": True,
        "selector": {"selector_row": rd, "selector_column": cd}, "selector_bijection_verified": True,
        "rows": rows, "cols": columns,
        "minor": {"path": str(output), "bytes": selected * 10, "sha256": selected_hash.hexdigest()},
        "selected_record_count": selected, "duplicate_triplet_rule": "addition_mod_prime",
        "record_order": "original stream restricted to R x C; indices remapped by ordered selector inverses",
        "meaning": "M[i,j]=B[R[i],C[j]]", "dense_matrix_allocated": False,
        "source_binding": request.get("source_binding"),
        "peak_resident_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "time_limit_seconds": TIME_CAP, "resident_byte_cap": RSS_CAP, "single_array_byte_cap": ARRAY_CAP,
        "elapsed_seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", required=True)
    parser.add_argument("--result", required=True)
    args = parser.parse_args()
    request_path, result_path = unit_path(args.request), unit_path(args.result)
    require(request_path.suffix == ".json" and result_path.suffix == ".json", "JSON metadata required")
    request_record = record_small(request_path)
    request = json.loads(request_path.read_text())
    require(str(result_path) not in {str(request_path), str(unit_path(request["minor_output"])),
            str(unit_path(request["original_B"]["path"])),
            str(unit_path(request["row_selector"]["path"])),
            str(unit_path(request["column_selector"]["path"]))}, "result path aliases an input/output")
    fresh(result_path)
    result = export_selected_minor(request)
    require(record_small(request_path) == request_record, "request metadata changed during export")
    result["input_request"] = request_record
    result["exporter_source"] = record_small(Path(__file__).resolve())
    partial = result_path.with_name(result_path.name + f".partial.{os.getpid()}")
    fresh(partial)
    with partial.open("x") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.link(partial, result_path)
    partial.unlink()


if __name__ == "__main__":
    main()
