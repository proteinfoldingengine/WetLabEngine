"""Recheck the archived programs from a local checkout. Usage: python3 check_stock44.py /path/to/physical-bridge"""
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()
manifest = json.loads((here / "manifest.json").read_text())
receipt = json.loads((here / "replay.json").read_text())
for key in ("repository", "commit", "prefix"):
    if receipt[key] != manifest[key]:
        raise ValueError(key)


def checked(path, blob, size, sha):
    data = (root / path).read_bytes()
    git = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    if (len(data), git, hashlib.sha256(data).hexdigest()) != (size, blob, sha):
        raise ValueError(path)
    return data


def distance(a, b):
    if type(a) is not type(b):
        raise TypeError((type(a), type(b)))
    if type(a) == float and math.isfinite(a) and math.isfinite(b):
        return abs(a - b)
    if isinstance(a, dict) and a.keys() == b.keys():
        return max((distance(a[k], b[k]) for k in a), default=0.0)
    if isinstance(a, list) and len(a) == len(b):
        return max((distance(u, v) for u, v in zip(a, b)), default=0.0)
    if a != b:
        raise ValueError((a, b))
    return 0.0


with tempfile.TemporaryDirectory() as directory:
    base = Path(directory)
    for src in manifest["files"]:
        data = checked(src["path"], src["blob"], src["bytes"], src["sha256"])
        dst = base / src["path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
    for item in receipt["scripts"]:
        expected = checked(item["frozen_result"], item["frozen_blob"],
                           item["frozen_bytes"], item["frozen_sha256"])
        cmd = [sys.executable, "-EB", item["script"]]
        runs = [subprocess.check_output(cmd, cwd=base,
                env=dict(os.environ, OPENBLAS_NUM_THREADS="1")) for _ in range(2)]
        errors = [distance(json.loads(run), json.loads(expected)) for run in runs]
        if max(errors) > 1e-12:
            raise ValueError((cmd, errors))
        print(item["script"], "identical repeats", runs[0] == runs[1],
              "both byte-identical to frozen output", all(r == expected for r in runs),
              "maximum absolute difference", max(errors))
