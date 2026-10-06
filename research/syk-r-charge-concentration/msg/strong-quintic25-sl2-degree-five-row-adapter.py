#!/usr/bin/env python3
"""Schema-only conversion of the minimal selected-row file; no arithmetic."""

import hashlib
import json
from pathlib import Path


here = Path(__file__).resolve().parent
source = here / "strong-quintic25-sl2-degree-five-row-selection.json"
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "1da4507b10c7a57035f1a729ec90dda76fa86d5980a70227c0a3a1e698972b61"
data = json.loads(raw)
assert data["prime"] == 65521
assert data["plan_json_sha256"] == "9f1fde7752afb95c28f762610cb61ac385e3745cebf4ef6ca654e59c504307b2"
assert data["certificate_sha256"] == "1128ed7b7d6ea8f45a8bbc06c90209bf534580b98e75bce55c9c946ec4cc361c"
assert len(data["block"]) == 50
normalized = {
    "author_certificate_sha256": data["certificate_sha256"],
    "description": "Renamed minimal selected-row fields; spin zero is independently derived from the accepted earlier product witness.",
    "blocks": [
        {"spin": item["spin"],
         "row_indices": item["selected_target_lex_indices"],
         "row_tuples": item["selected_target_tuples"]}
        for item in data["block"] if item["spin"] != 0
    ],
}
assert len(normalized["blocks"]) == 49
target = here / "strong-quintic25-sl2-degree-five-independent-row-input.json"
target.write_text(json.dumps(normalized, indent=2) + "\n")
print(hashlib.sha256(target.read_bytes()).hexdigest())
