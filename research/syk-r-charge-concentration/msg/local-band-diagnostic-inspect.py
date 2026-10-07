#!/usr/bin/env python3
"""Inspect two retained shortest relations; no new coefficient or rank run."""

from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import json
from time import perf_counter


OUT = Path(__file__).resolve().parent
CASES = (
    (3, 10, ((1, 3, 7), (1, 5, 7))),
    (5, 16, ((6, 7, 8, 11, 13), (6, 7, 8, 12, 13))),
)


def main():
    started = perf_counter()
    results = []
    for q, n, domain_terms in CASES:
        source = OUT / f"local-band-diagnostic-q{q}-N{n}-p{q}.json"
        data = json.loads(source.read_text())
        active = [tuple(entry["sites"]) for entry in data["coefficients"] if entry["coefficient"]]
        # Compute C wedge each term, using literal signed integer arithmetic.
        contributions = []
        images = []
        for term in domain_terms:
            target = {}
            terms = []
            for edge in active:
                if not set(term).isdisjoint(edge):
                    continue
                output = tuple(sorted(edge + term))
                inversions = sum(i > j for i in edge for j in term)
                sign = (-1) ** inversions
                assert output not in target
                target[output] = sign
                terms.append({"coefficient_support": edge, "coefficient": 1,
                              "target_support": output, "exterior_sign": sign})
            contributions.append({"domain_support": term, "active_disjoint_coefficient": terms})
            images.append(target)
        lifts = []
        for relative_sign in (1, -1):
            signed_image = defaultdict(int)
            for output, value in images[0].items():
                signed_image[output] += value
            for output, value in images[1].items():
                signed_image[output] += relative_sign * value
            nonzero = [{"target_support": output, "integer_coefficient": value}
                       for output, value in sorted(signed_image.items()) if value]
            lifts.append({"domain_coefficient": [1, relative_sign],
                          "integer_wedge_is_zero": not nonzero,
                          "nonzero_integer_wedge": nonzero})
        # Incoming image is the line spanned by C. It has active coordinates
        # outside these two terms, so a nonzero such relation is nonboundary.
        incoming_has_other_support = any(edge not in domain_terms for edge in active)
        assert incoming_has_other_support
        results.append({"q": q, "N": n, "p": q,
                        "coefficient_artifact_sha256": sha256(source.read_bytes()).hexdigest(),
                        "domain_term": domain_terms,
                        "domain_term_coefficient_in_C": [int(term in active) for term in domain_terms],
                        "incoming_has_support_outside_these_two_terms": incoming_has_other_support,
                        "wedge_contribution": contributions,
                        "literal_integer_sign_check": lifts})
    record = {"source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "command": "uv run --no-project python research/syk-r-charge-concentration/msg/local-band-diagnostic-inspect.py",
              "scope": "Two previously retained shortest relations, same coefficient artifacts; no rank computation or new sample",
              "timing_seconds": perf_counter() - started,
              "result": results}
    (OUT / "local-band-diagnostic-inspection.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
