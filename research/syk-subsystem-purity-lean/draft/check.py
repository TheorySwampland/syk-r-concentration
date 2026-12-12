"""From output, run uv run --no-project ../draft/check.py lake build +SYK.Module."""
import fcntl
import os
import sys
from pathlib import Path

if not (Path("lakefile.toml").is_file() and Path(".lake").is_dir()):
    raise SystemExit("Run from this unit's output directory.")
if len(sys.argv) < 2:
    raise SystemExit("Specify one incremental command.")
gate = open(".lake/lean63.gate", "a+")
try:
    fcntl.flock(gate, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    gate.seek(0)
    print("lean-63 is already queued or building", gate.read(), file=sys.stderr)
    raise SystemExit(75)
gate.seek(0)
gate.truncate()
gate.write(" ".join(sys.argv[1:]) + "\n")
gate.flush()
os.set_inheritable(gate.fileno(), True)
cmd = "/usr/bin/lockf -k /Users/Reiko/Project/Research/research-discussion/zoo/resource/proof.lock /usr/bin/env LEAN_NUM_THREADS=1".split() + sys.argv[1:]
print(" ".join(cmd), flush=True)
os.execv(cmd[0], cmd)
