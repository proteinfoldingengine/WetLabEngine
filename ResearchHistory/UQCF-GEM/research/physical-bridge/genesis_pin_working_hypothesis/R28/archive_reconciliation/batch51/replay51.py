"""Replay seven historical test suites in isolated copies of their frozen files."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

PIN = "1ea783045c01fe85ab7c8d30012d192b8101648d16ae1b8808783b4eac6a3301"
EXPECTED = dict(zip(range(32, 39), (6, 7, 6, 7, 6, 7, 7)))
WORKER = """
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))
import test_gate
suite = unittest.defaultTestLoader.loadTestsFromModule(test_gate)
classes = [cls for cls in vars(test_gate).values() if isinstance(cls, type) and issubclass(cls, unittest.TestCase)]
result = unittest.TextTestRunner(verbosity=1).run(suite)
if (not result.wasSuccessful() or result.skipped or result.expectedFailures or
    result.testsRun != int(sys.argv[1]) or len(classes) != 1):
    raise SystemExit("Historical test discrepancy")
sys.stdout.buffer.write(test_gate.canonical_json(classes[0].r).encode("utf-8"))
"""


def stage(root, dest):
    raw = Path(__file__).with_name("inputs.json").read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Changed input manifest")
    record = json.loads(raw)
    for row in record['files']:
        key = row['path']
        data = (root / key).read_bytes()
        git_blob = sha1(b'blob %d\0' % len(data) + data).hexdigest()
        if (git_blob != row['blob'] or len(data) != row['bytes']
                or sha256(data).hexdigest() != row['sha256']):
            raise ValueError("Changed input: " + key)
        copy = dest / key
        copy.parent.mkdir(exist_ok=True, parents=True)
        with copy.open("xb") as f:
            f.write(data)
    return record


def run(folder, count):
    completed = subprocess.run(
        [sys.executable, "-I", "-B", "-c", WORKER, str(count)],
        cwd=folder, capture_output=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(folder.name + "\n" + completed.stderr.decode("utf-8", "replace"))
    data = completed.stdout
    if data != (folder / "docs/RESULTS.json").read_bytes():
        raise ValueError("Ledger mismatch: " + folder.name)
    return {"tests_passed": count, "ledger_bytes": len(data),
            "ledger_sha256": sha256(data).hexdigest(), "identical": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Root of the pinned WetLabEngine checkout")
    parser.add_argument("--workers", type=int, choices=range(1, 8), default=3)
    args = parser.parse_args()
    with TemporaryDirectory() as tmp:
        dest = Path(tmp)
        record = stage(args.checkout, dest)
        demos = dest / 'ResearchHistory/UQCF-GEM/demos'
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = {}
            for n in [38, 35, 32, 34, 33, 36, 37]:
                folder, = demos.glob(f"v15.{n}-*")
                jobs[folder.name] = pool.submit(run, folder, EXPECTED[n])
            runs = {k: jobs[k].result() for k in sorted(jobs)}
        result = {
            "commit": record["commit"], "files_verified": len(record["files"]),
            "tests_passed": sum(v["tests_passed"] for v in runs.values()),
            "ledgers_identical": sum(v["identical"] for v in runs.values()),
            "runs": runs,
        }
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
