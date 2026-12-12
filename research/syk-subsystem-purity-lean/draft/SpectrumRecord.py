"""Copy just the actual module diagnostics from the shared incremental Lake logs."""
from hashlib import sha256
from pathlib import Path
import re
import sys

unit = Path(__file__).resolve().parent.parent
output = unit / "output"
destination = unit / "draft" / "Spectrum" / "audit.txt"
modules = ("SpectrumAudit", "SimpleAudit")
approved = {"propext", "Classical.choice", "Quot.sound"}


def extract(module):
    source = output / "SYK" / (module + ".lean")
    names = re.findall(r"^#print axioms (\S+)$", source.read_text(), flags=re.M)
    checks = re.findall(r"^#check @(\S+)$", source.read_text(), flags=re.M)
    if names != checks:
        raise ValueError(f"Statement and axiom lists differ in {source}")
    for log in sorted((output / ".lake").glob("build-*.log"), reverse=True):
        lines = log.read_text().splitlines()
        if not any(re.search(rf"(?:Built|Replayed) SYK\.{module}\b", line) for line in lines):
            continue
        start = f"info: SYK/{module}.lean:"
        messages = []
        for i, line in enumerate(lines):
            if line.startswith(start):
                j = i + 1
                while j < len(lines) and lines[j].startswith(" "):
                    j += 1
                messages.append("\n".join(lines[i:j]))
        if len(messages) != 2 * len(names):
            continue
        for index, name in enumerate(names):
            ty, proof = messages[2 * index:2 * index + 2]
            if name not in ty or f"'{name}'" not in proof:
                raise ValueError(f"Unexpected audit record in {log} at {name}")
            m = re.search(r"depends on axioms: \[(.*)\]", proof)
            if m:
                used = {re.sub(r"\.\{[^}]*\}", "", n) for n in m.group(1).split(", ")}
                if not used <= approved:
                    raise ValueError(f"Additional axiom at {name} in {log}: {proof}")
            elif "does not depend on any axioms" not in proof:
                raise ValueError(f"Missing axiom output for {name}: {proof}")
        print(f"SYK.{module}: {len(names)} pairs from {log.name}")
        return "\n".join(messages)
    raise FileNotFoundError(f"No completed build record for SYK.{module}")


if __name__ == "__main__":
    requested = tuple(sys.argv[1:]) or modules
    if not set(requested) <= set(modules):
        raise SystemExit("Use SpectrumAudit, SimpleAudit, or no argument for both.")
    records = [extract(module) for module in requested]
    destination.write_text("\n\n".join(records) + "\n")
    print(sha256(destination.read_bytes()).hexdigest(), destination)
