#!/usr/bin/env python3
"""Offline manifest check and fresh-process replay of the bounded science packet."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.metadata
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CONTRACT = "4d51835b3b789c8746f3453617562a76365f9dd5"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    manifest_raw = (ROOT / "MANIFEST.json").read_bytes()
    manifest = json.loads(manifest_raw)
    assert importlib.metadata.version("sympy") == "1.14.0"
    for item in manifest["files"]:
        path = ROOT / item["path"]
        data = path.read_bytes()
        assert len(data) == item["bytes"], item["path"]
        assert sha256(data) == item["sha256"], item["path"]

    contract_bytes = (ROOT / "PROSPECTIVE_CONTRACT.md").read_bytes()
    assert hashlib.sha1(b"blob " + str(len(contract_bytes)).encode() + b"\0" + contract_bytes).hexdigest() == "4705d02da64bcca514d5bd0da26a7ef5af824253"

    expected_results = [
        "quantum/STATIC_VERIFICATION.json",
        "structural/STRUCTURAL_RESULT.json",
        "structural/CASES.json.gz",
        "structural/ARCHIVE_TRACE.json.gz",
        "structural/COVARIANCE.json.gz",
        "structural/PACKED_ARTIFACTS.json",
        "quantum/RECEIVER_CONTROLS_RESULT.json",
        "independent/RESULT.json",
        "independent/COMPARISON.json",
    ]
    expected = {name: (ROOT / name).read_bytes() for name in expected_results}
    logs = []
    with tempfile.TemporaryDirectory(prefix="native_handoff_replay_") as directory:
        work = Path(directory)
        for item in manifest["files"]:
            target = work / item["path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / item["path"], target)
        for packed in work.rglob("*.json.gz"):
            packed.with_suffix("").write_bytes(gzip.decompress(packed.read_bytes()))
        commands = [
            ["quantum/verify_static_inventory.py"],
            ["structural/check_handoff.py", "--authorization-commit", CONTRACT],
            ["quantum/check_receiver_controls.py"],
            ["independent/check_independent.py", "--cases", "structural/CASES.json.gz"],
            ["independent/compare_results.py"],
        ]
        for command in commands:
            run = subprocess.run([sys.executable, *command], cwd=work,
                                 capture_output=True, text=True, timeout=180)
            logs.append({"command": ["python", *command], "returncode": run.returncode,
                         "stdout": run.stdout, "stderr": run.stderr})
            if run.returncode != 0:
                raise RuntimeError(json.dumps(logs[-1], indent=2))
        compared = []
        for name, frozen in expected.items():
            generated = (work / name).read_bytes()
            assert generated == frozen, "non-reproducible result: " + name
            compared.append({"path": name, "sha256": sha256(generated), "byte_exact": True})
        for item in json.loads((work / "structural/PACKED_ARTIFACTS.json").read_text()):
            raw = (work / "structural" / item["raw_name"]).read_bytes()
            assert len(raw) == item["raw_bytes"]
            assert sha256(raw) == item["raw_sha256"]
        source_packed = json.loads((work / "quantum/PACKED_SOURCE_ARTIFACTS.json").read_text())
        for item in source_packed:
            raw = (work / "quantum" / item["raw_path"]).read_bytes()
            assert len(raw) == item["raw_bytes"]
            assert sha256(raw) == item["raw_sha256"]

    result = {
        "status": "PASS_FRESH_PROCESS_REPLAY_AND_BYTE_EXACT_RESULTS",
        "native_binding": "NOT_DERIVED",
        "contract_commit": CONTRACT,
        "manifest_sha256": sha256(manifest_raw),
        "manifest_members_checked": len(manifest["files"]),
        "python_version": sys.version.split()[0],
        "sympy_version": importlib.metadata.version("sympy"),
        "byte_exact_results": compared,
        "executions": logs,
        "scope": "Bounded local reproduction; not full inherited-stack CI, external review or integration.",
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in
                      ("status", "native_binding", "manifest_members_checked",
                       "python_version", "sympy_version")}, sort_keys=True))


if __name__ == "__main__":
    main()
