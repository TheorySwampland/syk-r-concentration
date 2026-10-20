"""One bounded whole-block degree-flow census for the two H3 survivors.

Only small integer polynomials and at most 13-by-13 capacity graphs are used.
The degree edges are a safe superset of physical nonzero entries, so the
result is a universal rank upper bound, never a physical rank witness.
"""

from __future__ import annotations

import hashlib
import json
import math
import resource
import signal
import sys
import time
from collections import deque
from functools import lru_cache
from pathlib import Path


SCRIPT = Path(__file__).resolve()
OUTPUT = SCRIPT.with_suffix(".json")
DEGREE = 12
ARTIFACT_CAP = 10 << 20
MEMORY_CAP = 256 << 20
A = (1, 0, 0, 7, 7, 0, 0, 1)
M = (0, 1, 3, 4, 4, 3, 1)
PARTIAL = {
    0: (1, 0, 0, 2, 1),
    3: (0, 1, 2, 0, 0, 1),
    1: (0, 0, 2, 2),
    4: (0, 1, 1, 1, 1),
}
BLOCK_SIZE = (7, 7, 7, 7, 5)
REGION_TYPE = {
    1: ((0, 1, 0), (0, 0, 1)),
    2: ((0, 2, 0), (1, 1, 0), (0, 1, 1), (0, 0, 2)),
    3: (
        (0, 3, 0), (1, 2, 0), (0, 2, 1),
        (1, 1, 1), (0, 1, 2), (0, 0, 3),
    ),
}


def resident_bytes() -> int:
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == "darwin" else value * 1024


def guard(start: float) -> None:
    if time.perf_counter() - start >= 28:
        raise RuntimeError("The 28-second elapsed guard was reached")
    if resident_bytes() >= 240 << 20:
        raise MemoryError("The 240-MiB resident-memory guard was reached")


def deadline(_signum: int, _frame: object) -> None:
    raise TimeoutError("The 29-second wall-time limit was reached")


def multiply(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * min(len(left) + len(right) - 1, DEGREE + 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right[:len(result) - i]):
                result[i + j] += x * y
    return tuple(result)


@lru_cache(None)
def polynomial(zeros: int, nonzeros: int, partial: int = -1) -> tuple[int, ...]:
    """At most 15 full-block signatures times five partial choices = 75."""
    if not (0 <= zeros + nonzeros <= 4 and zeros >= 0 and nonzeros >= 0):
        raise ValueError("Unexpected full-block polynomial signature")
    result = (1,)
    for _ in range(zeros):
        result = multiply(result, A)
    for _ in range(nonzeros):
        result = multiply(result, M)
    if partial != -1:
        result = multiply(result, PARTIAL[partial])
    return result + (0,) * (DEGREE + 1 - len(result))


def partial_kind(value: int) -> int:
    return value if value in (0, 3) else 1 if value in (1, 2) else 4


def subset_polynomial(character: tuple[int, ...], mask: int) -> tuple[int, ...]:
    zeros = sum(character[i] == 0 for i in range(4) if mask >> i & 1)
    full_count = (mask & 15).bit_count()
    part = partial_kind(character[4]) if mask & 16 else -1
    return polynomial(zeros, full_count - zeros, part)


def neutral_shift(extra: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    result = tuple(
        tuple(
            (epsilon if i < 4 else 3 * zeta) ^ (delta * extra[i])
            for i in range(5)
        )
        for epsilon in range(2)
        for zeta in range(2)
        for delta in range(2)
    )
    if len(set(result)) != 8:
        raise RuntimeError("The coefficient subgroup is not eight-element H3")
    return result


def region_multiplicity(kind: tuple[int, int, int]) -> int:
    zero, one, other = kind
    size = sum(kind)
    value = math.factorial(size) * 6**other
    value //= math.factorial(zero) * math.factorial(one) * math.factorial(other)
    return value // 2 if zero == one else value


def region_representative(kind: tuple[int, int, int]) -> tuple[int, ...]:
    zero, one, other = kind
    return (0,) * zero + (1,) * one + (2,) * other


def orbit(cut: int) -> list[dict]:
    result = []
    left_type = REGION_TYPE[cut]
    right_type = REGION_TYPE[4 - cut]
    for left_index, left in enumerate(left_type):
        for right_index, right in enumerate(right_type):
            if cut == 2 and left_index > right_index:
                continue
            multiplicity = region_multiplicity(left) * region_multiplicity(right)
            if cut == 2 and left_index != right_index:
                multiplicity *= 2
            for partial, partial_multiplicity in ((0, 1), (1, 1), (4, 2)):
                result.append({
                    "region_type": [list(left), list(right)],
                    "partial_type": partial,
                    "representative": (
                        region_representative(left)
                        + region_representative(right)
                        + (partial,)
                    ),
                    "multiplicity": multiplicity * partial_multiplicity,
                })
    return result


def degree_count(
    character: tuple[int, ...],
    shifts: tuple[tuple[int, ...], ...],
    mask: int,
    total_degree: int,
) -> list[int]:
    result = [0] * (total_degree + 1)
    for shift in shifts:
        old = tuple(x ^ y for x, y in zip(character, shift))
        inside = subset_polynomial(old, mask)
        outside = subset_polynomial(old, 31 ^ mask)
        for degree in range(total_degree + 1):
            result[degree] += inside[degree] * outside[total_degree - degree]
    return result


def coefficient_degree_support(
    shifts: tuple[tuple[int, ...], ...], mask: int,
) -> list[int]:
    support = set()
    for shift in shifts:
        inside = subset_polynomial(shift, mask)
        outside = subset_polynomial(shift, 31 ^ mask)
        support.update(
            degree for degree in range(10)
            if inside[degree] and outside[9 - degree]
        )
    return sorted(support)


def accepted_parity(
    character: tuple[int, ...], shifts: tuple[tuple[int, ...], ...],
) -> dict:
    """Evaluate the already proved formula, without an old census call."""
    full_shifts = sorted({shift[:4] for shift in shifts})
    if len(full_shifts) != 4:
        raise RuntimeError("Expected four full-block shifts")
    q = [0] * (DEGREE + 1)
    for shift in full_shifts:
        zeros = sum((character[i] ^ shift[i]) == 0 for i in range(4))
        for degree, count in enumerate(polynomial(zeros, 4 - zeros, -1)):
            q[degree] += count
    d = sum(q[11 - i] for i in (0, 1, 2, 3))
    e = sum(q[2 - i] for i in (0, 1, 2))
    return {
        "source": "accepted analytic parity: K=(1+t)(1+t^2)",
        "reduced_wall_dimension": d,
        "reduced_incoming_dimension": e,
        "reduced_wall_dimension_mod2": d % 2,
        "reduced_incoming_dimension_mod2": e % 2,
        "delta": (d - e) % 2,
    }


def maximum_flow(
    capacity: list[int], block_dimension: int, allowed_degree: list[int],
) -> dict:
    """Exact Dinic flow, with independent capacity/conservation/cut checks."""
    width, source, sink = 13, 26, 27
    adjacency: list[list[list[int]]] = [[] for _ in range(28)]

    def add_edge(start: int, end: int, cap: int) -> list[int]:
        forward = [end, len(adjacency[end]), cap, cap]
        reverse = [start, len(adjacency[start]), 0, 0]
        adjacency[start].append(forward)
        adjacency[end].append(reverse)
        return forward

    total = sum(capacity)
    infinity = total + 1
    row_edge = [add_edge(source, a, capacity[a]) for a in range(width)]
    column_edge = [add_edge(width + b, sink, capacity[b]) for b in range(width)]
    internal = []
    degree_set = set(allowed_degree)
    for a in range(width):
        if not capacity[a]:
            continue
        for b in range(width):
            if capacity[b] and block_dimension - a - b in degree_set:
                internal.append((a, b, add_edge(a, width + b, infinity)))
    value = 0
    while True:
        level = [-1] * 28
        level[source] = 0
        queue = deque([source])
        while queue:
            start = queue.popleft()
            for end, _reverse, residual, _initial in adjacency[start]:
                if residual > 0 and level[end] < 0:
                    level[end] = level[start] + 1
                    queue.append(end)
        if level[sink] < 0:
            break
        index = [0] * 28

        def push(start: int, available: int) -> int:
            if start == sink:
                return available
            while index[start] < len(adjacency[start]):
                edge = adjacency[start][index[start]]
                end, reverse, residual, _initial = edge
                if residual > 0 and level[end] == level[start] + 1:
                    amount = push(end, min(available, residual))
                    if amount:
                        edge[2] -= amount
                        adjacency[end][reverse][2] += amount
                        return amount
                index[start] += 1
            return 0

        while amount := push(source, infinity):
            value += amount

    row_flow = [edge[3] - edge[2] for edge in row_edge]
    column_flow = [edge[3] - edge[2] for edge in column_edge]
    row_internal = [0] * width
    column_internal = [0] * width
    positive_flow = []
    for a, b, edge in internal:
        amount = edge[3] - edge[2]
        if not 0 <= amount <= edge[3]:
            raise RuntimeError("An internal edge violates its capacity")
        row_internal[a] += amount
        column_internal[b] += amount
        if amount:
            positive_flow.append([a, b, amount])
    if row_flow != row_internal or column_flow != column_internal:
        raise RuntimeError("Integral-flow conservation failed")
    if sum(row_flow) != value or sum(column_flow) != value:
        raise RuntimeError("Integral-flow value failed")
    if any(not 0 <= x <= c for x, c in zip(row_flow, capacity)):
        raise RuntimeError("A source capacity failed")
    if any(not 0 <= x <= c for x, c in zip(column_flow, capacity)):
        raise RuntimeError("A sink capacity failed")

    reachable = {source}
    queue = deque([source])
    while queue:
        start = queue.popleft()
        for end, _reverse, residual, _initial in adjacency[start]:
            if residual > 0 and end not in reachable:
                reachable.add(end)
                queue.append(end)
    if sink in reachable:
        raise RuntimeError("The purported maximum flow has an augmenting path")
    left = [a for a in range(width) if a in reachable]
    right = [b for b in range(width) if width + b in reachable]
    if any(a in left and b not in right for a, b, _edge in internal):
        raise RuntimeError("The minimum cut crosses an infinite-capacity edge")
    cut_capacity = total - sum(capacity[a] for a in left)
    cut_capacity += sum(capacity[b] for b in right)
    if cut_capacity != value:
        raise RuntimeError("The feasible flow and minimum-cut capacity differ")
    result = {
        "flow": value,
        "source_capacity": total,
        "deficiency": total - value,
        "feasible_integral_flow_verified": True,
        "equal_capacity_minimum_cut_verified": True,
        "edge_count": len(internal),
    }
    if value < total:
        result["minimum_cut"] = {
            "source_side_row_degree": left,
            "source_side_column_degree": right,
            "capacity": cut_capacity,
            "row_weight": sum(capacity[a] for a in left),
            "column_weight": sum(capacity[b] for b in right),
            "deficiency": total - cut_capacity,
            "positive_integral_flow": positive_flow,
        }
    return result


def round_congruence(value: int, residue: int, modulus: int) -> int:
    return value + (residue - value) % modulus


def family(cut: int, start: float) -> dict:
    extra = (0,) * cut + (1,) * (4 - cut) + (0,)
    encoded = sum(value << (3 * i) for i, value in enumerate(extra))
    shifts = neutral_shift(extra)
    source_coefficient = [
        {
            "old_character": shift,
            "degree9_dimension": subset_polynomial(shift, 31)[9],
        }
        for shift in shifts
    ]
    coefficient_support = [
        {
            "block_mask": mask,
            "block_dimension": sum(
                size for i, size in enumerate(BLOCK_SIZE) if mask >> i & 1
            ),
            "coefficient_degree": coefficient_degree_support(shifts, mask),
        }
        for mask in range(1, 32)
    ]
    record = []
    for orbit_index, row in enumerate(orbit(cut)):
        guard(start)
        representative = row["representative"]
        parity = accepted_parity(representative, shifts)
        by_union = []
        wall_dimension = incoming_dimension = None
        for support in coefficient_support:
            mask = support["block_mask"]
            d = degree_count(representative, shifts, mask, 12)
            e = degree_count(representative, shifts, mask, 3)
            if wall_dimension is None:
                wall_dimension, incoming_dimension = sum(d), sum(e)
            elif (sum(d), sum(e)) != (wall_dimension, incoming_dimension):
                raise RuntimeError("The source dimensions depend on the union")
            flow = maximum_flow(
                d, support["block_dimension"], support["coefficient_degree"],
            )
            by_union.append({
                "block_mask": mask,
                "wall_degree_dimension": d,
                "incoming_degree_dimension": e,
                **flow,
            })
        raw_lower = max(item["deficiency"] for item in by_union)
        cohomology_base = max(raw_lower - incoming_dimension, 0)
        partial_type = row["partial_type"]
        if partial_type == 4:
            if (wall_dimension, incoming_dimension) != (
                2 * parity["reduced_wall_dimension"],
                2 * parity["reduced_incoming_dimension"],
            ):
                raise RuntimeError("Odd-one copy dimensions fail")
            rounded = round_congruence(cohomology_base, 2 * parity["delta"], 4)
            rounding = {"modulus": 4, "residue": 2 * parity["delta"]}
        elif partial_type == 1:
            if wall_dimension % 4 or incoming_dimension % 4:
                raise RuntimeError("Oddboth dimensions fail the four-copy test")
            rounded = round_congruence(cohomology_base, 0, 4)
            rounding = {"modulus": 4, "residue": 0}
        else:
            rounded = cohomology_base
            rounding = None
        record.append({
            "orbit_index": orbit_index,
            **row,
            "wall_dimension": wall_dimension,
            "incoming_dimension": incoming_dimension,
            "accepted_analytic_parity": parity,
            "whole_block_union": by_union,
            "maximum_degree_flow_deficiency": raw_lower,
            "cohomology_lower_bound_before_parity": cohomology_base,
            "rounding_congruence_on_full_incoming_open": rounding,
            "universal_cohomology_lower_bound": rounded,
            "universal_raw_kernel_lower_bound_with_incoming_density": (
                incoming_dimension + rounded
            ),
        })
    quotient_count = sum(row["multiplicity"] for row in record)
    wall_total = sum(row["multiplicity"] * row["wall_dimension"] for row in record)
    incoming_total = sum(
        row["multiplicity"] * row["incoming_dimension"] for row in record
    )
    if (quotient_count, wall_total, incoming_total) != (
        4096, math.comb(33, 12), math.comb(33, 3),
    ):
        raise RuntimeError("The weighted orbit dimensions do not close")
    if len(record) != (36 if cut == 1 else 30):
        raise RuntimeError("Unexpected quotient-normalizer orbit count")
    h_base = sum(
        row["multiplicity"] * row["cohomology_lower_bound_before_parity"]
        for row in record
    )
    h_final = sum(
        row["multiplicity"] * row["universal_cohomology_lower_bound"]
        for row in record
    )
    return {
        "case_id": f"w{encoded}",
        "extra_charge": extra,
        "region_size": [cut, 4 - cut],
        "coefficient_old_character": source_coefficient,
        "coefficient_dimension": sum(
            item["degree9_dimension"] for item in source_coefficient
        ),
        "coefficient_degree_support_by_whole_block_union": coefficient_support,
        "normalizer_orbit_count": len(record),
        "quotient_character_count": quotient_count,
        "wall_dimension": wall_total,
        "incoming_dimension": incoming_total,
        "degree_network_count": 31 * len(record),
        "network_with_positive_deficiency": sum(
            item["deficiency"] > 0
            for row in record for item in row["whole_block_union"]
        ),
        "weighted_degree_flow_raw_deficiency": sum(
            row["multiplicity"] * row["maximum_degree_flow_deficiency"]
            for row in record
        ),
        "cohomology_lower_bound_before_parity": h_base,
        "universal_cohomology_lower_bound_with_parity": h_final,
        "universal_raw_kernel_lower_bound_with_incoming_density": incoming_total + h_final,
        "excludes_cohomology_target_105": h_final > 105,
        "excludes_raw_kernel_target_5561": incoming_total + h_final > 5561,
        "character_orbit": record,
    }


def main() -> None:
    start = time.perf_counter()
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    signal.signal(signal.SIGALRM, deadline)
    signal.setitimer(signal.ITIMER_REAL, 29)
    source = SCRIPT.read_bytes()
    result = {
        "status": "complete exact bounded whole-block degree-flow census",
        "method": {
            "coefficient_family": "all degree-nine old characters in H3",
            "source": "degree twelve, refined by degree in each whole-block union",
            "incoming": "degree three in the same quotient character",
            "edge_rule": "a -> b iff dim(V_J)-a-b belongs to coefficient J-degree support",
            "edge_scope": "safe superset of physical nonzero entries",
            "rank_consequence": "physical rank is at most the integral maximum flow",
            "cohomology_before_parity": "max(max_J(d-flow_J)-e, 0)",
            "parity": "accepted analytic odd-one two-copy alternating / oddboth four-copy",
            "density": (
                "The previously constructed within-family C* makes all incoming "
                "blocks injective on a common dense open set over an algebraic "
                "closure. Extend each rounded outgoing rank bound to all "
                "coefficients by determinantal closedness."
            ),
            "limitation": "No physical matrix rank, coefficient witness, or generic rank equality.",
        },
        "q": 9,
        "variable_count": 33,
        "wall_degree": 12,
        "incoming_degree": 3,
        "cohomology_target": 105,
        "raw_kernel_target": 5561,
        "base_field": "every field of characteristic different from two",
        "resource_limit": {
            "wall_seconds": 30,
            "wall_guard_seconds": 28,
            "wall_alarm_seconds": 29,
            "cpu_seconds": 25,
            "resident_bytes": MEMORY_CAP,
            "resident_guard_bytes": 240 << 20,
            "artifact_bytes": ARTIFACT_CAP,
        },
        "source": {
            "path": str(SCRIPT),
            "bytes": len(source),
            "sha256": hashlib.sha256(source).hexdigest(),
        },
        "case": [family(1, start), family(2, start)],
    }
    guard(start)
    cache_count = polynomial.cache_info().currsize
    if cache_count > 75:
        raise RuntimeError("The polynomial cache exceeds 75 short polynomials")
    result["polynomial_cache_count"] = cache_count
    result["maximum_cached_polynomial_length"] = DEGREE + 1
    result["elapsed_seconds"] = time.perf_counter() - start
    result["peak_resident_bytes"] = resident_bytes()
    raw = (json.dumps(result, indent=2) + "\n").encode()
    guard(start)
    result["elapsed_seconds"] = time.perf_counter() - start
    result["peak_resident_bytes"] = resident_bytes()
    raw = (json.dumps(result, indent=2) + "\n").encode()
    if len(raw) >= ARTIFACT_CAP:
        raise RuntimeError("The result exceeds the artifact limit")
    OUTPUT.write_bytes(raw)
    signal.setitimer(signal.ITIMER_REAL, 0)
    print(json.dumps({
        "status": result["status"],
        "output": str(OUTPUT),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "elapsed_seconds": result["elapsed_seconds"],
        "peak_resident_bytes": result["peak_resident_bytes"],
        "polynomial_cache_count": cache_count,
        "case": [
            {
                key: row[key]
                for key in (
                    "case_id", "normalizer_orbit_count", "degree_network_count",
                    "network_with_positive_deficiency",
                    "weighted_degree_flow_raw_deficiency",
                    "cohomology_lower_bound_before_parity",
                    "universal_cohomology_lower_bound_with_parity",
                    "universal_raw_kernel_lower_bound_with_incoming_density",
                    "excludes_cohomology_target_105",
                )
            }
            for row in result["case"]
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
