# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0"]
# ///
"""Verify ordered coefficient-color matchings, or search for better orders.

Vertices are the (q+1)-subsets of a (3q+2)-element set.  A q-subset I is a
color: its edges pair complementary (q+1)-subsets of I's complement.  In
each round all edges of that color with both endpoints still alive are
removed.  This program constructs no physical exterior-multiplication
matrix and makes no independent claim about its rank.

Default:
    uv run colored-matching-experiment.py

Optional search, starting from the recorded order:
    uv run colored-matching-experiment.py --search 5 --steps 1000

Search prints a candidate certificate; it never overwrites the record.
The bounded septic scaling probe is reproduced with --probe-q7.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

import numpy as np


def mask(support):
    return sum(1 << i for i in support)


def color_edges(n, p, color, index):
    complement = [i for i in range(n) if i not in color]
    full = mask(complement)
    root = 1 << complement[0]
    return [
        (index[left], index[full ^ left])
        for tail in itertools.combinations(complement[1:], p - 1)
        for left in [root | mask(tail)]
    ]


def evaluate(edges, size, order):
    alive = np.ones(size, dtype=bool)
    active = []
    inactive = []
    round_count = []
    for c in order:
        e = edges[c]
        good = alive[e[:, 0]] & alive[e[:, 1]]
        count = int(good.sum())
        if count:
            alive[e[good]] = False
            active.append(int(c))
            round_count.append(count)
        else:
            inactive.append(int(c))
    return np.flatnonzero(alive), active, inactive, round_count


def digest(pairs):
    text = json.dumps(pairs, separators=(",", ":")).encode()
    return hashlib.sha256(text).hexdigest()


def verify(case):
    q = case["q"]
    n = 3 * q + 2
    p = q + 1
    vertices = list(itertools.combinations(range(n), p))
    masks = [mask(v) for v in vertices]
    index = {m: i for i, m in enumerate(masks)}
    colors = case["active_color"]
    assert len(colors) == len({tuple(c) for c in colors})
    assert all(len(c) == q and c == sorted(set(c)) for c in colors)
    assert all(0 <= i < n for c in colors for i in c)
    alive = [True] * len(vertices)
    pairs = []
    counts = []
    for color in colors:
        picked = [
            (a, b)
            for a, b in color_edges(n, p, color, index)
            if alive[a] and alive[b]
        ]
        assert picked
        assert len({a for pair in picked for a in pair}) == 2 * len(picked)
        for a, b in picked:
            assert masks[a] & masks[b] == 0
            assert (masks[a] | masks[b] | mask(color)) == (1 << n) - 1
            alive[a] = False
            alive[b] = False
        pairs.extend(picked)
        counts.append(len(picked))
    leftover = [vertices[i] for i, value in enumerate(alive) if value]
    leftover_masks = [mask(v) for v in leftover]
    # This checks termination without constructing every unused color.
    assert all(a & b for a, b in itertools.combinations(leftover_masks, 2))
    assert counts == case["round_pair_count"]
    assert [list(v) for v in leftover] == case["unmatched_vertex"]
    assert len(leftover) == case["unmatched_count"]
    assert len(vertices) == len(leftover) + 2 * len(pairs)
    assert digest(pairs) == case["ordered_pair_sha256"]
    return {
        "q": q,
        "n": n,
        "vertex_count": len(vertices),
        "active_color_count": len(colors),
        "pair_count": len(pairs),
        "unmatched_count": len(leftover),
        "terminal_pairwise_intersecting": True,
        "ordered_pair_sha256": digest(pairs),
    }


def certificate(q, colors, edges, masks, order):
    left, active, _, counts = evaluate(edges, len(masks), order)
    pairs = []
    alive = np.ones(len(masks), dtype=bool)
    for c in active:
        e = edges[c]
        good = alive[e[:, 0]] & alive[e[:, 1]]
        picked = e[good]
        alive[picked] = False
        pairs.extend([int(a), int(b)] for a, b in picked)
    return {
        "q": q,
        "unmatched_count": len(left),
        "active_color": [list(colors[c]) for c in active],
        "round_pair_count": counts,
        "unmatched_vertex": [
            [i for i in range(3 * q + 2) if masks[j] & (1 << i)]
            for j in left
        ],
        "ordered_pair_sha256": digest(pairs),
    }


def search(q, steps, seed, initial):
    if q not in (3, 5):
        raise ValueError("The full-color search is intentionally limited to q=3,5.")
    n = 3 * q + 2
    p = q + 1
    masks = [mask(s) for s in itertools.combinations(range(n), p)]
    index = {m: i for i, m in enumerate(masks)}
    colors = list(itertools.combinations(range(n), q))
    color_index = {c: i for i, c in enumerate(colors)}
    edges = np.array(
        [color_edges(n, p, c, index) for c in colors], dtype=np.int32
    )
    rng = np.random.default_rng(seed)
    active = [color_index[tuple(c)] for c in initial["active_color"]]
    active_set = set(active)
    inactive = [i for i in rng.permutation(len(colors)) if i not in active_set]
    order = np.array(active + inactive)
    left, active, inactive, _ = evaluate(edges, len(masks), order)
    score = len(left)
    best = score
    best_order = order.copy()
    active_count = len(active)
    for iteration in range(steps):
        candidate = order.copy()
        a = int(rng.integers(active_count))
        b = int(
            rng.integers(len(colors) if rng.random() < 0.4 else active_count)
        )
        if rng.random() < 0.8:
            candidate[a], candidate[b] = candidate[b], candidate[a]
        else:
            a, b = sorted((a, b))
            candidate[a : b + 1] = np.roll(candidate[a : b + 1], 1)
        left, active, inactive, _ = evaluate(edges, len(masks), candidate)
        value = len(left)
        reordered = np.array(active + inactive)
        if value <= score or rng.random() < math.exp((score - value) / 1.8):
            order = reordered
            score = value
            active_count = len(active)
        if value < best:
            best = value
            best_order = reordered.copy()
            print(json.dumps({"iteration": iteration, "unmatched": best}), flush=True)
        if iteration % 500 == 499:
            left, active, inactive, _ = evaluate(edges, len(masks), best_order)
            order = np.array(active + inactive)
            score = len(left)
            active_count = len(active)
        if best == n + 1:
            break
    result = certificate(q, colors, edges, masks, best_order)
    verify(result)
    return result


def probe_q7(return_state=False, color_prefix=None):
    """Process 5000 colors lazily, without the 1.58-billion-edge array."""
    q, n, p = 7, 23, 8
    masks = np.array(
        [mask(s) for s in itertools.combinations(range(n), p)], dtype=np.uint32
    )
    lookup = np.full(1 << n, -1, dtype=np.int32)
    lookup[masks] = np.arange(len(masks))
    alive = np.ones(len(masks), dtype=bool)
    ids = np.arange(len(masks), dtype=np.int32)
    rng = np.random.default_rng(20261020)
    seen = set()
    prefix = []
    active_color = []
    checkpoint = []
    active_count = 0
    for step in range(5000):
        if color_prefix is None:
            while True:
                color = tuple(sorted(int(x) for x in rng.choice(n, q, replace=False)))
                if color not in seen:
                    seen.add(color)
                    break
        else:
            color = tuple(i for i in range(n) if color_prefix[step] & (1 << i))
            assert len(color) == q and color not in seen
            seen.add(color)
        color_mask = mask(color)
        prefix.append(color_mask)
        candidates = ids[(masks[ids] & color_mask) == 0]
        partner = lookup[((1 << n) - 1) ^ color_mask ^ masks[candidates]]
        assert np.all(partner >= 0)
        good = (partner > candidates) & alive[partner]
        a, b = candidates[good], partner[good]
        if len(a):
            alive[a] = False
            alive[b] = False
            active_count += 1
            active_color.append([color_mask, len(a)])
        ids = ids[alive[ids]]
        if step + 1 in (1, 10, 100, 500, 1000, 2000, 5000):
            checkpoint.append(
                {
                    "round": step + 1,
                    "unmatched": len(ids),
                    "active_colors": active_count,
                }
            )
    result = {
        "q": q,
        "seed": 20261020,
        "vertex_count": len(masks),
        "processed_color": 5000,
        "unmatched_count": len(ids),
        "active_color_count": active_count,
        "checkpoint": checkpoint,
        "terminal_not_claimed": True,
    }
    if return_state:
        return result, {
            "masks": masks,
            "survivor_id": ids,
            "prefix": prefix,
            "active_color": active_color,
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--search", type=int, choices=(3, 5))
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=19474)
    parser.add_argument("--probe-q7", action="store_true")
    args = parser.parse_args()
    record = json.loads(args.record.read_text())
    if args.probe_q7:
        result = probe_q7()
        assert result == record["scaling_probe"]
        print(json.dumps(result, indent=2))
    elif args.search:
        initial = next(c for c in record["case"] if c["q"] == args.search)
        print(json.dumps(search(args.search, args.steps, args.seed, initial), indent=2))
    else:
        print(json.dumps([verify(c) for c in record["case"]], indent=2))


if __name__ == "__main__":
    main()
