"""Reproduce Batch 48 from a local physical-bridge checkout.

Run python -B check_stock48.py /path/to/physical-bridge to print a fresh receipt.
Add --strict-bytes to require exact matches to the archived JSON, including layout.
Each run uses a new source-only directory. No checkout file is modified.
"""
import argparse
from hashlib import sha1, sha256
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np

MANIFEST_SHA256 = "c52503a904b3c664f1572beec771914ffc7cd6980c8524ed05f251ff5668f980"
SOURCES_SHA256 = "7e998a336ddb1037c244bdc5b6d5479dacc34a4fb47e5c3d6f248d6d22a2817f"
TOLERANCE = 1e-12


def checked(data, entry):
    blob = sha1(b"blob %d\0" % len(data) + data).hexdigest()
    if (len(data), blob, sha256(data).hexdigest()) != (
        entry["bytes"], entry["blob"], entry["sha256"]
    ):
        raise ValueError(f"Archive mismatch for {entry['path']}")
    return data


def difference(a, b):
    """Require matching JSON types, structure, keys, counts and order of arrays."""
    if type(a) is not type(b):
        raise ValueError("JSON types differ")
    if isinstance(a, float):
        if not (math.isfinite(a) and math.isfinite(b)):
            raise ValueError("Nonfinite number")
        return abs(a - b)
    if isinstance(a, dict) and a.keys() == b.keys():
        return max((difference(a[k], b[k]) for k in a), default=0.0)
    if isinstance(a, list) and len(a) == len(b):
        return max((difference(x, y) for x, y in zip(a, b)), default=0.0)
    if a != b:
        raise ValueError("JSON content differs")
    return 0.0


def compare(actual, expected):
    error = difference(actual, expected)
    if error > TOLERANCE:
        raise ValueError(f"Maximum absolute difference {error} exceeds {TOLERANCE}")
    return error


def require_rejection(func, *args):
    try:
        func(*args)
    except ValueError:
        return
    raise RuntimeError(f"Negative control incorrectly accepted by {func.__name__}")


def run_once(sources, script):
    with TemporaryDirectory() as directory:
        for path, data in sources.items():
            target = Path(directory) / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        # Ignore PYTHON* overrides, suppress bytecode and disable the user site.
        return subprocess.check_output(
            [sys.executable, "-EBs", script], cwd=directory,
            env=dict(os.environ, OPENBLAS_NUM_THREADS="1"), timeout=120,
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="physical-bridge directory at the pinned revision")
    parser.add_argument("--strict-bytes", action="store_true")
    args = parser.parse_args()
    manifest = Path(__file__).with_name("manifest.json").read_bytes()
    if sha256(manifest).hexdigest() != MANIFEST_SHA256:
        raise ValueError("Unexpected manifest")
    descriptions = Path(__file__).with_name("sources.json").read_bytes()
    if sha256(descriptions).hexdigest() != SOURCES_SHA256:
        raise ValueError("Unexpected source map")
    texts = json.loads(descriptions)
    for entry in texts:
        path = Path(entry["path"]).relative_to("physical-bridge")
        raw = checked((args.root / path).read_bytes(), entry)
        require_rejection(checked, bytes([raw[0] ^ 1]) + raw[1:], entry)
    pins = json.loads(manifest)
    files, programs = pins["files"], pins["programs"]
    references = [item["reference"] for item in programs]
    # Verify every source and reference before running any program.
    data = {e["path"]: checked((args.root / e["path"]).read_bytes(), e)
            for e in files + references}
    sources = {e["path"]: data[e["path"]] for e in files}
    for e in files + references:
        # Flip one bit without changing the length of the private copy.
        raw = data[e["path"]]
        require_rejection(checked, bytes([raw[0] ^ 1]) + raw[1:], e)
    for a, b in [({"n": 1}, {"n": 2}), (1, 1.0), ({"x": 0}, {}), ([0], [0, 0]),
                 (math.nan, 0.0), (math.inf, 0.0), (2 * TOLERANCE, 0.0)]:
        require_rejection(compare, a, b)
    compare(TOLERANCE, 0.0)

    results = []
    for item in programs:
        script, ref = item["script"], item["reference"]
        expected = data[ref["path"]]
        frozen = json.loads(expected)
        runs = [run_once(sources, script) for _ in range(2)]
        if runs[0] != runs[1]:
            raise ValueError(f"Nonidentical repeats for {script}")
        if args.strict_bytes and runs[0] != expected:
            raise ValueError(f"Byte mismatch for {script}")
        computed = json.loads(runs[0])
        error = compare(computed, frozen)
        reported = computed["checks"]
        results.append({
            "script": script,
            "checks": reported,
            "maximum_reported_residual": computed.get("maximum_residual", computed.get("max_residual")),
            "frozen_result": ref["path"],
            "frozen_blob": ref["blob"],
            "frozen_bytes": ref["bytes"],
            "frozen_sha256": ref["sha256"],
            "stdout_sha256": sha256(runs[0]).hexdigest(),
            "stdout_identical_to_frozen": runs[0] == expected,
            "maximum_absolute_numeric_difference_from_frozen": error,
        })
    print(json.dumps({
        **{k: pins[k] for k in ("repository", "commit", "prefix")},
        "manifest_sha256": MANIFEST_SHA256,
        "sources_sha256": SOURCES_SHA256,
        "verified_original_rows": [entry["row"] for entry in texts],
        "python": platform.python_version(),
        "numpy": np.__version__,
        "command": "OPENBLAS_NUM_THREADS=1 python -EBs <script>",
        "runs_per_script": 2,
        "same_host_stdout_identical": True,
        "all_stdout_identical_to_frozen": all(r["stdout_identical_to_frozen"] for r in results),
        "absolute_float_tolerance": TOLERANCE,
        "comparison": "Exact JSON structure, counts and types. Only finite floating-point values allow tolerance.",
        "reported_checks_per_pass": sum(r["checks"] for r in results),
        "counting": "Reported checks from activation_record_test/check.py. Excludes unreported assertions and imported runs.",
        "controls": {
            "one_byte_text_mutations_rejected": len(texts),
            "one_byte_source_mutations_rejected": len(files),
            "one_byte_reference_mutations_rejected": len(references),
            "comparator_rejections": ["changed integer", "changed type", "changed key set",
                                      "array length", "NaN", "infinity", "twice tolerance"],
            "accepted_at_tolerance": True,
        },
        "scripts": results,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
