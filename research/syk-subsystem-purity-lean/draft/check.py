"""Use from output via uv run --no-project ../draft/check.py lake build +SYK.Name.

A single invocation may absorb further small targets while waiting for the
shared lock. The closed list goes into exactly one Lake invocation. No daemon,
retry loop, or second job survives. A rejected request exits 75.
"""
import fcntl
import os
from pathlib import Path
import re
import subprocess
import sys
import time

prefix = "/usr/bin/lockf -k /Users/Reiko/Project/Research/research-discussion/zoo/resource/proof.lock /usr/bin/env LEAN_NUM_THREADS=1".split()
lake = Path(".lake")
record = lake / "lean63.batch"
if not (Path("lakefile.toml").is_file() and lake.is_dir()):
    raise SystemExit("Run from this unit's output directory.")
if len(sys.argv) < 2:
    raise SystemExit("Specify one incremental command.")


def interlock(path, flags=fcntl.LOCK_EX):
    file = path.open("a+")
    fcntl.flock(file, flags)
    file.seek(0)
    return file


def overwrite(file, value):
    file.seek(0)
    file.truncate()
    file.write(value + "\n")
    file.flush()


def build(identifier):
    with interlock(record) as batch:
        name, *targets = batch.read().split()
        if name != identifier:
            raise SystemExit("Build registration changed unexpectedly.")
        overwrite(batch, "running " + name + " " + " ".join(targets))
    command = ["lake", "build", *targets]
    log = lake / ("build-" + name + ".log")
    with log.open("w") as out:
        print(" ".join(command), file=out, flush=True)
        print(" ".join(command), flush=True)
        with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True) as task:
            for line in task.stdout:
                out.write(line)
                out.flush()
                print(line, end="", flush=True)
            code = task.wait()
        print("Exit", code, file=out)
    raise SystemExit(code)


if sys.argv[1] == "--locked-build":
    build(sys.argv[2])

args = sys.argv[1:]
small = (args[:2] == ["lake", "build"] and len(args) > 2 and
         all(re.fullmatch(r"\+(?:SYK|PaperLib|TauCeti)\.[a-zA-Z0-9_.]+", a)
             for a in args[2:]))
with interlock(record) as batch:
    try:
        gate = interlock(lake / "lean63.gate", fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        state = batch.read().split()
        if small and state and state[0].isdigit():
            combined = list(dict.fromkeys(state[1:] + args[2:]))
            if len(combined) <= 6:
                overwrite(batch, " ".join([state[0], *combined]))
                print("Joined single incremental build. Read output/.lake/build-" +
                      state[0] + ".log after completion. No separate command submitted.")
                raise SystemExit(75)
        print("lean-63 busy. No request retained.", (lake / "lean63.gate").read_text())
        raise SystemExit(75)
    overwrite(gate, " ".join(args))
    os.set_inheritable(gate.fileno(), True)
    if small:
        ident = str(time.time_ns())
        overwrite(batch, " ".join([ident, *args[2:]]))
        print("Build log output/.lake/build-" + ident + ".log", flush=True)
        args = [sys.executable, __file__, "--locked-build", ident]
    else:
        overwrite(batch, "standalone")
cmd = prefix + args
print(" ".join(cmd), flush=True)
os.execv(cmd[0], cmd)
