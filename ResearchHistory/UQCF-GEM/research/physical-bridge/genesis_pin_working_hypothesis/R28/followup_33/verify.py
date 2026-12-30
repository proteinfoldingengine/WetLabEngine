"""Replay 34 pinned R27 programs in a clean directory and check their exact stdout."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


def checked(directory, name, blob):
    data = (directory / name).read_bytes()
    if hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() != blob:
        raise ValueError(f"Git blob mismatch for {name}")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r27", type=Path, help="R27 source directory")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    with Path(__file__).with_name("runs.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 34 or any(len({r[k] for r in rows}) != 34 for k in ("program", "log")):
        raise ValueError("Expected 34 distinct programs and logs")
    env = {**os.environ, "PYTHONHASHSEED": "0"}
    for name in ("PYTHONPATH", "PYTHONOPTIMIZE", "PYTHONSAFEPATH"):
        env.pop(name, None)
    with TemporaryDirectory() as tmp:
        todo = []
        for r in rows:
            name, log = r["program"], r["log"]
            if not re.fullmatch(r"[a-z_]+\.py", name) or not re.fullmatch(r"[A-Z_]+_REPLAY\.txt", log):
                raise ValueError("Unexpected file name")
            src = checked(args.r27, name, r["program_blob"])
            expected = checked(args.r27, log, r["log_blob"])
            Path(tmp, name).write_bytes(src)
            todo.append((r, expected))

        def run(item):
            r, expected = item
            p = subprocess.run([sys.executable, "-B", r["program"]], cwd=tmp, env=env,
                               capture_output=True, timeout=600)
            actual = hashlib.sha256(p.stdout).hexdigest()
            ok = (p.returncode == 0 and not p.stderr and p.stdout == expected and
                  len(p.stdout) == int(r["bytes"]) and actual == r["stdout_sha256"])
            if not ok:
                print(r["program"], "FAIL", p.returncode, actual, p.stderr.decode(errors="replace"))
            return ok

        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            count = sum(pool.map(run, todo))
    print(f"{count}/{len(rows)} exact stdout matches")
    if count != len(rows):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
