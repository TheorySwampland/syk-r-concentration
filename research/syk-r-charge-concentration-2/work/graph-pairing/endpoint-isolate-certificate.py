"""Exact small certificate for six orbits of universal z-annihilators.

Run with uv run <file>. Coefficient support is the complete H-invariant
space, H=ker(nu_5) intersect ker(nu_6), including its order-seven part.
This verifies 180 literal common annihilators for arbitrary invariant
beta in degree 11 and theta in degree 9. It uses no multiplication rank.
"""
from collections import Counter
from itertools import product
import json

EDGES = ([(i, (i + 1) % 5) for i in range(5)]
         + [(a, i) for i in range(5) for a in (5, 6)] + [(5, 6)])
ARCS = [arc for edge in EDGES for arc in (edge, edge[::-1])]
INDEX = {arc: i for i, arc in enumerate(ARCS)}
REPS = [4316026265, 5440432645, 5440449029,
        5442282006, 5442284052, 5442808336]


def weight(mask):
    w = [0] * 7
    for i, (a, b) in enumerate(ARCS):
        if (mask >> i) & 1:
            w[a] += 1
            w[b] -= 1
    return w


def character(w):
    return tuple(w[i] - w[0] for i in range(1, 5)) + ((w[5] - w[0]) % 7,)


def orbit(mask):
    result = set()
    for rotation, sign, swap, reverse in product(range(5), (1, -1), (0, 1), (0, 1)):
        p = {i: (sign * i + rotation) % 5 for i in range(5)}
        p[5], p[6] = (6, 5) if swap else (5, 6)
        out = mask & (1 << 32)
        for i, (a, b) in enumerate(ARCS):
            if (mask >> i) & 1:
                a, b = p[a], p[b]
                if reverse:
                    a, b = b, a
                out |= 1 << INDEX[a, b]
        result.add(out)
    return result


def invariant_complement_polynomial(mask):
    available = [arc for i, arc in enumerate(ARCS) if not (mask >> i) & 1]
    assert len(available) == 21
    w = [0] * 7
    coefficient = [0] * 22
    coefficient[0] = 1
    degree = 0
    previous = 0
    for index in range(1, 1 << len(available)):
        gray = index ^ (index >> 1)
        changed = gray ^ previous
        bit = changed.bit_length() - 1
        delta = 1 if gray & changed else -1
        a, b = available[bit]
        w[a] += delta
        w[b] -= delta
        degree += delta
        if (w[1] == w[0] == w[2] == w[3] == w[4]
                and (w[5] - w[0]) % 7 == 0):
            coefficient[degree] += 1
        previous = gray
    return coefficient


all_masks = set()
all_characters = set()
incoming_characters = {character([0] * 7)} | {
    character(weight(1 << i)) for i in range(32)
}
record = []
for mask in REPS:
    assert mask >> 32 == 1 and (mask & ((1 << 32) - 1)).bit_count() == 11
    polynomial = invariant_complement_polynomial(mask)
    assert polynomial[9] == polynomial[11] == 0
    images = orbit(mask)
    assert not images & all_masks
    all_masks |= images
    character_count = Counter(character(weight(value)) for value in images)
    assert not set(character_count) & incoming_characters
    assert not set(character_count) & all_characters
    all_characters |= set(character_count)
    record.append({"mask_z_alpha": mask,
                   "mask_alpha": mask & ((1 << 32) - 1),
                   "weight_alpha": weight(mask),
                   "H_character": character(weight(mask)),
                   "orbit_size": len(images),
                   "distinct_characters": len(character_count),
                   "classes_per_character": dict(Counter(character_count.values())),
                   "invariant_complement_polynomial": polynomial})
assert len(all_masks) == 180 and len(all_characters) == 160
print(json.dumps({"orbit": record, "total_classes": len(all_masks),
                  "total_characters": len(all_characters)}, indent=2))
