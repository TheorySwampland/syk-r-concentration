"""Exact five-region support gate for v=(1,1,0,0,1), with resource caps.

This constructs only a capacitated degree-cell graph, never a wall matrix.
All five local adjacencies come from literal disjoint exterior subsets.
"""

import json
import os
from pathlib import Path
import resource
import signal
import sys
import threading
import time
from collections import deque
from itertools import product

STARTED = time.monotonic()
MEMORY_LIMIT = 1 << 30
TIME_LIMIT = 60
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
try:
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT, MEMORY_LIMIT))
    MEMORY_MODE = "OS address-space limit"
except (ValueError, OSError):
    # Some macOS runtimes reject lowering this limit.  All explicit graph
    # allocations are bounded below, and resident usage is watched as well.
    MEMORY_MODE = "resident-memory watchdog and conservative allocation guard"


def timed_out(signum, frame):
    raise TimeoutError("The 60-second wall-clock limit was reached.")


signal.signal(signal.SIGALRM, timed_out)
signal.alarm(TIME_LIMIT)


def peak_bytes():
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(value if sys.platform == "darwin" else value * 1024)


def memory_exceeded(signum, frame):
    raise MemoryError("The 1-GiB resident-memory limit was reached.")


signal.signal(signal.SIGUSR1, memory_exceeded)
STOP_WATCHDOG = threading.Event()


def watch_memory():
    while not STOP_WATCHDOG.wait(0.05):
        if peak_bytes() > MEMORY_LIMIT:
            os.kill(os.getpid(), signal.SIGUSR1)
            return


threading.Thread(target=watch_memory, daemon=True).start()

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow


RELATION = (1, 1, 0, 0, 1)
LOCAL_CHARGES = (
    tuple(range(1, 8)),
    tuple(range(1, 8)),
    tuple(value & 3 for value in range(1, 8)),
    tuple(value & 3 for value in range(1, 8)),
    (1, 1, 0),
)


def local_data(charges):
    degree_count = len(charges) + 1
    character_count = max(charges) + 1
    count = np.zeros((character_count, degree_count), dtype=np.int64)
    adjacency = np.zeros(
        (character_count, character_count, degree_count, degree_count),
        dtype=np.bool_,
    )
    size = 1 << len(charges)
    character = [0] * size
    degree = [mask.bit_count() for mask in range(size)]
    for mask in range(size):
        for bit, value in enumerate(charges):
            if mask & (1 << bit):
                character[mask] ^= value
        count[character[mask], degree[mask]] += 1
    for first in range(size):
        rest = (size - 1) ^ first
        second = rest
        while True:
            adjacency[
                character[first], character[second], degree[first], degree[second]
            ] = True
            if second == 0:
                break
            second = (second - 1) & rest
    return count, adjacency


LOCAL = {charges: local_data(charges) for charges in set(LOCAL_CHARGES)}


def xor(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def nodes_for(representative):
    sectors = (tuple(representative), xor(representative, RELATION))
    nodes = []
    for sector, character in enumerate(sectors):
        polynomials = [
            LOCAL[charges][0][character[i]]
            for i, charges in enumerate(LOCAL_CHARGES)
        ]
        choices = [np.flatnonzero(p).tolist() for p in polynomials]
        for degrees in product(*choices):
            if sum(degrees) != 11:
                continue
            dimension = 1
            for i, degree in enumerate(degrees):
                dimension *= int(polynomials[i][degree])
            nodes.append((sector, degrees, dimension))
    return sectors, nodes


def reachable_positive(residual, source):
    reached = np.zeros(residual.shape[0], dtype=np.bool_)
    reached[source] = True
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for at in range(residual.indptr[u], residual.indptr[u + 1]):
            v = int(residual.indices[at])
            if residual.data[at] > 0 and not reached[v]:
                reached[v] = True
                queue.append(v)
    return reached


def hall_gate(orbit):
    orbit_started = time.monotonic()
    sectors, nodes = nodes_for(orbit["representative"])
    n = len(nodes)
    # This is deliberately much larger than the actual dense-boolean and
    # sparse-flow storage per cell, with 256 MiB reserved for the interpreter.
    allocation_bound = (256 << 20) + 512 * n * n
    if allocation_bound > MEMORY_LIMIT or peak_bytes() > MEMORY_LIMIT:
        raise MemoryError("Conservative graph-allocation guard rejected the case.")
    dimensions = np.array([node[2] for node in nodes], dtype=np.int64)
    total = int(dimensions.sum())
    assert total == orbit["E11"]
    allowed = np.ones((n, n), dtype=np.bool_)
    for region, charges in enumerate(LOCAL_CHARGES):
        characters = np.array(
            [sectors[node[0]][region] for node in nodes], dtype=np.int8
        )
        degrees = np.array([node[1][region] for node in nodes], dtype=np.int8)
        local = LOCAL[charges][1]
        allowed &= local[
            characters[:, None],
            characters[None, :],
            degrees[:, None],
            degrees[None, :],
        ]
    assert np.array_equal(allowed, allowed.T)
    left, right = np.nonzero(allowed)
    edge_count = len(left)
    source, sink = 2 * n, 2 * n + 1
    row = np.concatenate(
        (np.full(n, source), np.arange(n) + n, left)
    )
    column = np.concatenate(
        (np.arange(n), np.full(n, sink), right + n)
    )
    capacities = np.concatenate(
        (dimensions, dimensions, np.full(edge_count, total + 1, dtype=np.int64))
    )
    network = coo_matrix(
        (capacities, (row, column)), shape=(sink + 1, sink + 1), dtype=np.int64
    ).tocsr()
    flow = maximum_flow(network, source, sink)
    matching = int(flow.flow_value)
    deficit = total - matching
    cut = None
    if deficit:
        reached = reachable_positive(network - flow.flow, source)
        source_cells = []
        target_cells = []
        for i, (sector, degrees, dimension) in enumerate(nodes):
            item = {
                "old_sector": sector,
                "degrees": list(degrees),
                "dimension": dimension,
            }
            if reached[i]:
                source_cells.append(item)
            if reached[n + i]:
                target_cells.append(item)
        source_size = sum(cell["dimension"] for cell in source_cells)
        target_size = sum(cell["dimension"] for cell in target_cells)
        assert source_size - target_size == deficit
        cut = {
            "source_dimension": source_size,
            "neighbor_dimension": target_size,
            "source_cell": source_cells,
            "neighbor_cell": target_cells,
            "target_convention": "degree-eleven dual test cells",
        }
    incoming = int(orbit["E2"])
    parity = (total - incoming) % 2
    raw = max(deficit, incoming + parity)
    raw += (total - raw) % 2
    return {
        "representative": orbit["representative"],
        "old_partner": list(sectors[1]),
        "character_count": orbit["character_count"],
        "E2": incoming,
        "E11": total,
        "source_node_count": n,
        "conservative_allocation_bound_bytes": allocation_bound,
        "support_edge_count": edge_count,
        "maximum_supported_matching": matching,
        "hall_raw_nullity_lower_bound": deficit,
        "ordinary_h11_parity": parity,
        "combined_raw_lower_bound_on_incoming_open": raw,
        "cut": cut,
        "elapsed_seconds": time.monotonic() - orbit_started,
    }


def main():
    path = Path(__file__)
    census = json.loads(path.with_name("nonic-mixed-grading-census.json").read_text())
    candidate = next(
        row for row in census["candidate"] if tuple(row["relation"]) == RELATION
    )
    record = {
        "relation": list(RELATION),
        "retained_group_rank": 10,
        "method": "exact disjoint-subset support in all five original regions",
        "wall_matrix_constructed": False,
        "time_limit_seconds": TIME_LIMIT,
        "memory_limit_bytes": MEMORY_LIMIT,
        "memory_limit_mode": MEMORY_MODE,
        "expected_orbit_count": len(candidate["record"]),
        "record": [],
    }
    try:
        for orbit in candidate["record"]:
            result = hall_gate(orbit)
            record["record"].append(result)
            print(
                json.dumps(
                    {
                        "representative": result["representative"],
                        "nodes": result["source_node_count"],
                        "edges": result["support_edge_count"],
                        "hall_deficit": result["hall_raw_nullity_lower_bound"],
                        "seconds": result["elapsed_seconds"],
                    }
                ),
                flush=True,
            )
        record["status"] = "complete exact five-region support gate"
    except (TimeoutError, MemoryError) as error:
        record["status"] = "resource cap reached; partial exact record"
        record["stop_reason"] = str(error)
    finally:
        signal.alarm(0)
        STOP_WATCHDOG.set()
        record["completed_orbit_count"] = len(record["record"])
        record["completed_character_count"] = sum(
            row["character_count"] for row in record["record"]
        )
        record["elapsed_seconds"] = time.monotonic() - STARTED
        record["peak_resident_bytes"] = peak_bytes()
        if len(record["record"]) == len(candidate["record"]):
            record["total_hall_raw_nullity_lower_bound"] = sum(
                row["character_count"] * row["hall_raw_nullity_lower_bound"]
                for row in record["record"]
            )
            raw = sum(
                row["character_count"]
                * row["combined_raw_lower_bound_on_incoming_open"]
                for row in record["record"]
            )
            record["universal_raw_nullity_lower_bound"] = raw
            record["universal_h11_lower_bound"] = raw - 465
        path.with_suffix(".json").write_text(json.dumps(record, indent=2) + "\n")
        print(
            json.dumps(
                {key: value for key, value in record.items() if key != "record"}
            ),
            flush=True,
        )


if __name__ == "__main__":
    main()
