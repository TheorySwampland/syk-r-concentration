"""Record the current single-command policy without scheduling any retries.

For a short, necessary delivery check, use one named Lake target from output.
The main session handles checks. No batch or full replay is scheduled.
"""
import fcntl
import os
import re
import sys
from pathlib import Path

if os.environ.get("LEAN63_REVIEW") != "short":
    raise SystemExit("Owner deferred heavy compilation. Record any pending checks.")
if not (Path("lakefile.toml").is_file() and Path(".lake").is_dir()):
    raise SystemExit("Run from this unit's output directory.")
if len(sys.argv) != 4 or sys.argv[1:3] != ["lake", "build"] or not re.fullmatch(
    r"\+SYK\.[a-zA-Z0-9_]+", sys.argv[3]
):
    raise SystemExit("Specify a single short incremental target.")
gate = open(".lake/lean63.gate", "a+")
try:
    fcntl.flock(gate, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    raise SystemExit("Another check is active. No request retained.")
os.set_inheritable(gate.fileno(), True)
lock = Path.home() / "Project/Research/research-task/.state/lock/lean.lock"
cmd = ["/usr/bin/lockf", "-k", str(lock)] + "/usr/bin/nice -n 12 /usr/bin/env LEAN_NUM_THREADS=1".split() + sys.argv[1:]
print(" ".join(cmd), flush=True)
os.execv(cmd[0], cmd)
