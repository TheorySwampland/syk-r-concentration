"""Connected H0 coefficient search against exact universal beta cycles."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json

EDGES = ([(i, (i + 1) % 5) for i in range(5)]
         + [(a, i) for i in range(5) for a in (5, 6)] + [(5, 6)])
ARCS = [arc for edge in EDGES for arc in (edge, edge[::-1])]
INDEX = {arc: i for i, arc in enumerate(ARCS)}
REPS = [4316026265, 5440432645, 5440449029,
        5442282006, 5442284052, 5442808336]
FULL = (1 << 32) - 1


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


def polynomial(available_mask):
    available = [arc for i, arc in enumerate(ARCS) if (available_mask >> i) & 1]

    def half_polynomial(arcs):
        result = {}
        w = [0] * 7
        degree = 0
        previous = 0
        for index in range(1 << len(arcs)):
            if index:
                gray = index ^ (index >> 1)
                changed = gray ^ previous
                bit = changed.bit_length() - 1
                delta = 1 if gray & changed else -1
                a, b = arcs[bit]
                w[a] += delta
                w[b] -= delta
                degree += delta
                previous = gray
            result.setdefault(character(w), Counter())[degree] += 1
        return result

    middle = len(available) // 2
    left = half_polynomial(available[:middle])
    right = half_polynomial(available[middle:])
    coefficient = [0] * (len(available) + 1)
    for key, poly in left.items():
        opposite = tuple(-value for value in key[:4]) + ((-key[4]) % 7,)
        for i, a in poly.items():
            for j, b in right.get(opposite, {}).items():
                coefficient[i + j] += a * b
    return coefficient


def main():
    record = []
    for rep in REPS:
        alpha = rep & FULL
        unused = [i for i in range(32) if not (alpha >> i) & 1]
        candidates = []
        partners = []
        for support in combinations(unused, 9):
            theta = sum(1 << i for i in support)
            ch = character(weight(theta))
            if any(ch[:4]):
                continue
            assert ch[4] != 0
            partner = FULL ^ alpha ^ theta
            counts = polynomial(FULL ^ partner)
            candidates.append({"theta": theta, "partner": partner, "torsion": ch[4],
                               "beta10": counts[10], "beta11": counts[11]})
            if counts[10] == counts[11] == 0:
                partners.append(candidates[-1])
        item = {"rep": rep, "candidate_count": len(candidates),
                "valid_partner_count": len(partners),
                "candidate_profile": dict(Counter(
                    (v["torsion"], v["beta10"], v["beta11"]) for v in candidates)),
                "valid": partners}
        item["candidate_profile"] = {str(k): v for k, v in item["candidate_profile"].items()}
        print(json.dumps(item), flush=True)
        record.append(item)
    with open(__file__.replace(".py", ".json"), "w") as handle:
        json.dump(record, handle, indent=2)


if __name__ == "__main__":
    main()
