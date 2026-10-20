from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import signal
import subprocess
import sys
import time

UNIT = Path(__file__).resolve().parent.parent
REPO = UNIT.parent.parent
WORK = UNIT / "work"
NAME = "nonic-five-fano-33-old-wall-pilot"
stage = sys.argv[1]
assert stage in ("construct", "factor", "check-factor")

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def utc():
    return datetime.now(timezone.utc).isoformat()

def describe(path):
    path = Path(path)
    raw = path.read_bytes()
    return {"path": str(path), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

def publish(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())

plan_path = WORK / f"{NAME}-run-plan.json"
plan_ref = describe(plan_path)
require(plan_ref["sha256"] == "9eb8cadea47ac9adc175104f5da619c0eb8c26a6963ad1dba4d1a71bca2f812a", "plan pin mismatch")
plan = json.loads(plan_path.read_bytes())
for item in plan["source"].values():
    require(describe(item["path"]) == item, "source pin mismatch: " + item["path"])
prep_ref = describe(UNIT / "tmp" / f"{NAME}-manifest.json")
require(prep_ref["sha256"] == "b76a91a5c9b7f81e272e61c469d024f0986abf98b4821e4cf397bbe96289f0b1", "preparation pin mismatch")
retire_ref = describe(WORK / "undecic-retained-archive/catalog/retire-122-131-eight-01.verified.json")
require(retire_ref["sha256"] == "d62be13787f76f37f001f46e6b02dbcdee73fca90af79016acc7ad73ac1e439e", "retirement receipt pin mismatch")
retirement = json.loads(Path(retire_ref["path"]).read_bytes())
require(retirement["status"] == "exact_verified_raw_set_retired" and retirement["unlinked_member_count"] == 8, "retirement not complete")
predecessor = {"construct": "prepare", "factor": "construct", "check-factor": "factor"}[stage]
prior_path = WORK / f"{NAME}-{predecessor}-stage.json"
prior = json.loads(prior_path.read_bytes())
require(prior["accepted"] is True and prior["status"] == "completed" and prior["failure"] is None, "predecessor not PASS")
if predecessor != "prepare":
    outer_prior = json.loads((WORK / f"{NAME}-runtime-{predecessor}-terminal.json").read_bytes())
    require(outer_prior["accepted"] is True, "outer predecessor not PASS")

launch = WORK / f"{NAME}-runtime-{stage}-launch.json"
terminal = WORK / f"{NAME}-runtime-{stage}-terminal.json"
stdout = UNIT / "tmp" / f"{NAME}-runtime-{stage}.stdout"
stderr = UNIT / "tmp" / f"{NAME}-runtime-{stage}.stderr"
for path in (launch, terminal, stdout, stderr, WORK / f"{NAME}-{stage}-launch.json", WORK / f"{NAME}-{stage}-stage.json"):
    require(not os.path.lexists(path), "retained output prohibits retry: " + str(path))
df = subprocess.run(["/bin/df", "-Pk", str(UNIT)], capture_output=True, text=True, check=True)
available = int(df.stdout.strip().splitlines()[-1].split()[3]) * 1024
require(available >= 18848881984, "fresh disk guard failed")
argv = ["uv", "run", "--no-project", "python", "-B", "research/syk-r-charge-concentration-2/work/nonic-five-fano-33-old-wall-run.py", "--stage", stage]
publish(launch, {
    "stage": stage, "started_utc": utc(), "argv": argv, "cwd": str(REPO),
    "plan": plan_ref, "preparation": prep_ref, "predecessor": describe(prior_path),
    "retirement": retire_ref, "df_stdout": df.stdout, "available_bytes": available,
    "seconds_limit": 300, "aggregate_rss_limit_bytes": 8589934592,
    "single_array_limit_bytes": 3221225472, "sole_heavy_launcher": True,
    "no_retry": True,
})
started = time.monotonic()
peak = 0
seen = set()
process = None
code = None
failure = None
report = None
try:
    with stdout.open("xb") as out, stderr.open("xb") as err:
        process = subprocess.Popen(argv, cwd=REPO, stdout=out, stderr=err, start_new_session=True,
                                   env={**os.environ, "TMPDIR": "/tmp", "PYTHONDONTWRITEBYTECODE": "1",
                                        "OMP_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "4"})
        seen.add(process.pid)
        while process.poll() is None:
            sample = subprocess.run(["/bin/ps", "-axo", "pid=,ppid=,rss="], capture_output=True, text=True, check=True)
            table = {}
            for line in sample.stdout.splitlines():
                value = line.split()
                if len(value) == 3:
                    table[int(value[0])] = (int(value[1]), int(value[2]) * 1024)
            while True:
                added = {pid for pid, (parent, _) in table.items() if parent in seen and pid not in seen}
                if not added:
                    break
                seen.update(added)
            rss = sum(table.get(pid, (0, 0))[1] for pid in seen)
            peak = max(peak, rss)
            require(time.monotonic() - started <= 300, "outer time limit exceeded")
            require(rss <= 8589934592, "aggregate RSS limit exceeded")
            time.sleep(0.1)
        code = process.wait()
        out.flush()
        err.flush()
        os.fsync(out.fileno())
        os.fsync(err.fileno())
    require(code == 0, "stage returned nonzero: " + str(code))
    inner = WORK / f"{NAME}-{stage}-stage.json"
    report = json.loads(inner.read_bytes())
    require(report["accepted"] is True and report["status"] == "completed" and report["failure"] is None, "native stage did not PASS")
    if stage == "check-factor":
        require(Path(plan["path"]["residual"]).stat().st_size == 0, "nonempty complete residual stream")
except BaseException as error:
    failure = type(error).__name__ + ": " + str(error)
    if process is not None and process.poll() is None:
        for pid in sorted(seen, reverse=True):
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        code = process.wait()
result = {
    "stage": stage, "accepted": failure is None, "failure": failure, "exit_code": code,
    "elapsed_seconds": time.monotonic() - started, "peak_aggregate_rss_bytes": peak,
    "sample_interval_seconds": 0.1, "descendant_pid": sorted(seen),
    "launch": describe(launch), "stdout": describe(stdout), "stderr": describe(stderr),
    "completion": report, "finished_utc": utc(), "no_retry": True,
}
publish(terminal, result)
print(json.dumps({
    "stage": stage, "accepted": result["accepted"], "failure": failure,
    "terminal": describe(terminal), "elapsed_seconds": result["elapsed_seconds"],
    "peak_aggregate_rss_bytes": peak, "data": report["data"] if report else None,
}, indent=2))
raise SystemExit(0 if failure is None else 1)
