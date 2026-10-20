"""Count newly permitted disjoint coefficients after discarding mu_7."""
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("certificate", HERE / "quotient-certificate.py")
certificate = module_from_spec(spec)
with redirect_stdout(StringIO()):
    spec.loader.exec_module(certificate)

# Retain the four free character coordinates, discard the order-seven one.
certificate.character = lambda w: tuple(w[i] - w[0] for i in range(1, 5)) + (0,)
record = {}
for name, representatives in (
    ("critical", certificate.CRITICAL_REPS),
    ("endpoint", certificate.A_REPS),
):
    rows = []
    for mask in representatives:
        polynomial = certificate.invariant_complement_polynomial(mask)
        assert polynomial[11] > 0
        if name == "endpoint":
            assert polynomial[9] > 0
        rows.append({
            "mask": mask | (1 << 32),
            "orbit_size": len(certificate.orbit(mask)),
            "degree9": polynomial[9],
            "degree11": polynomial[11],
        })
    record[name] = rows
print(json.dumps(record, indent=2))
