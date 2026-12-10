#!/usr/bin/env python3
"""Replay four frozen suites in a temporary copy and preserve outside evidence."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
TASKS = (
    ("source_dispatch", "source_dispatch/check_dispatch.py",
     ("source_dispatch/results.json", "source_dispatch/full_original_run.json")),
    ("clearance_constraints", "clearance_constraints/check_constraints.py",
     ("clearance_constraints/results.json", "clearance_constraints/universes.json")),
    ("intervention", "intervention/check_intervention.py",
     ("intervention/results.json",)),
    ("response_quotient", "theory/check_response_quotient.py",
     ("theory/results.json",)),
)

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")

def verify_manifest(root):
    path = root / "MANIFEST.json"
    if not path.exists():
        return {"status": "ABSENT", "checked": False}
    raw = path.read_bytes()
    document = json.loads(raw)
    if not isinstance(document, dict) or not isinstance(document.get("files"), list):
        raise ValueError("Manifest must contain a files list")
    expected = {}
    for item in document["files"]:
        name = item.get("path")
        if not isinstance(name, str):
            raise ValueError("Manifest path is not a string")
        relative = PurePosixPath(name)
        if (relative.is_absolute() or ".." in relative.parts
                or name in ("", ".", "MANIFEST.json") or name != relative.as_posix()
                or name in expected):
            raise ValueError("Invalid or duplicate manifest path: " + name)
        if type(item.get("bytes")) is not int or item["bytes"] < 0:
            raise ValueError("Invalid manifest byte length: " + name)
        if not isinstance(item.get("sha256"), str) or len(item["sha256"]) != 64:
            raise ValueError("Invalid manifest digest: " + name)
        expected[name] = item
    actual = {p.relative_to(root).as_posix(): p for p in root.rglob("*")
              if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
              and p.relative_to(root).as_posix() != "MANIFEST.json"}
    if set(actual) != set(expected):
        raise ValueError(json.dumps({
            "missing": sorted(set(expected) - set(actual)),
            "extra": sorted(set(actual) - set(expected))}, sort_keys=True))
    for name, p in actual.items():
        if not p.resolve().is_relative_to(root.resolve()):
            raise ValueError("Manifest file resolves outside packet: " + name)
        data = p.read_bytes()
        if len(data) != expected[name]["bytes"] or digest(data) != expected[name]["sha256"]:
            raise ValueError("Manifest content mismatch: " + name)
    return {"status": "PASS", "checked": True, "file_count": len(actual),
            "manifest_sha256": digest(raw)}

def validate(name, outputs):
    documents = {p: json.loads(raw) for p, raw in outputs.items()}
    primary_path = next(p for p in documents if p.endswith("/results.json"))
    primary = documents[primary_path]
    if not isinstance(primary, dict) or primary.get("status") != "PASS":
        raise ValueError(name + ": primary result status is not PASS")
    if name == "source_dispatch":
        original = documents["source_dispatch/full_original_run.json"]
        if original.get("original_verifier_errors") != []:
            raise ValueError("Original M9 verifier errors are not an empty list")
        if original.get("result", {}).get("status") != "PASS":
            raise ValueError("Original M9 producer result is not PASS")
        if primary["full_original_M9"]["record_sha256"] != digest(
                outputs["source_dispatch/full_original_run.json"]):
            raise ValueError("Original M9 certificate digest mismatch")
    if name == "clearance_constraints":
        universes = documents["clearance_constraints/universes.json"]
        graphs = primary["graphs"]
        if set(universes) != set(graphs):
            raise ValueError("Clearance universe identity mismatch")
        for key, universe in universes.items():
            raw = json.dumps(universe, sort_keys=True, separators=(",", ":")).encode()
            if digest(raw) != graphs[key]["universe_sha256"]:
                raise ValueError("Clearance universe digest mismatch: " + key)
            if (len(universe["states"]) != graphs[key]["states"]
                    or len(universe["directed_edges"]) != graphs[key]["directed_edges"]):
                raise ValueError("Clearance universe count mismatch: " + key)
    return {"primary_result": primary_path, "primary_status": "PASS",
            "linked_output_checks": "PASS"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        help="Empty directory outside the packet; default: new persistent temporary directory.")
    parser.add_argument("--timeout-seconds", type=int, default=300)
    args = parser.parse_args()
    if args.timeout_seconds <= 0:
        parser.error("--timeout-seconds must be positive")
    if args.output_dir is None:
        output = Path(tempfile.mkdtemp(prefix="native-event-binding-replay-")).resolve()
    else:
        output = args.output_dir.expanduser().resolve()
        if output.is_relative_to(ROOT):
            parser.error("--output-dir must be outside this packet")
        if output.exists() and (not output.is_dir() or any(output.iterdir())):
            parser.error("--output-dir must be empty or nonexistent")
        output.mkdir(parents=True, exist_ok=True)
    if output.is_relative_to(ROOT):
        parser.error("Temporary evidence directory resolved inside the packet")

    receipts, errors, manifests, expected = [], [], {}, {}
    original_unchanged = False
    git_version = None
    try:
        manifests["original_before"] = verify_manifest(ROOT)
        git_version = subprocess.check_output(["git", "--version"], text=True).strip()
        for name, script, paths in TASKS:
            if not (ROOT / script).is_file():
                raise ValueError("Missing suite script: " + script)
            expected[name] = {p: (ROOT / p).read_bytes() for p in paths}
            validate(name, expected[name])
        with tempfile.TemporaryDirectory(prefix="native-event-binding-work-") as work:
            replica = Path(work) / "packet"
            shutil.copytree(ROOT, replica,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            manifests["copy_before"] = verify_manifest(replica)
            env = dict(os.environ)
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            env["PYTHONHASHSEED"] = "0"
            env.pop("PYTHONOPTIMIZE", None)
            for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR",
                        "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
                env.pop(key, None)
            for name, script, paths in TASKS:
                receipt = {"suite": name, "script": script, "pass": False,
                           "errors": [], "outputs": []}
                # Stale copied output cannot be mistaken for regenerated evidence.
                for p in paths:
                    (replica / p).unlink()
                stdout = stderr = b""
                try:
                    run = subprocess.run(
                        [sys.executable, "-B", str(replica / script)],
                        cwd=(replica / script).parent, env=env,
                        capture_output=True, check=False, timeout=args.timeout_seconds)
                    stdout, stderr = run.stdout, run.stderr
                    receipt["returncode"] = run.returncode
                    if run.returncode != 0:
                        receipt["errors"].append("Nonzero subprocess return code")
                except subprocess.TimeoutExpired as exc:
                    stdout, stderr = exc.stdout or b"", exc.stderr or b""
                    receipt["returncode"] = None
                    receipt["errors"].append("Suite exceeded configured timeout")
                except Exception as exc:
                    receipt["returncode"] = None
                    receipt["errors"].append(type(exc).__name__ + ": " + str(exc))
                (output / (name + ".stdout")).write_bytes(stdout)
                (output / (name + ".stderr")).write_bytes(stderr)
                receipt["stdout_sha256"] = digest(stdout)
                receipt["stderr_sha256"] = digest(stderr)
                actual = {}
                for p in paths:
                    generated = replica / p
                    if not generated.is_file():
                        receipt["errors"].append("Missing regenerated output: " + p)
                        continue
                    raw = generated.read_bytes()
                    actual[p] = raw
                    destination = output / "results" / p
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(raw)
                    equal = raw == expected[name][p]
                    receipt["outputs"].append({
                        "path": p, "bytes": len(raw), "sha256": digest(raw),
                        "expected_bytes": len(expected[name][p]),
                        "expected_sha256": digest(expected[name][p]),
                        "exact_bytes_equal": equal})
                    if not equal:
                        receipt["errors"].append("Frozen output bytes differ: " + p)
                if set(actual) == set(paths):
                    try:
                        receipt["validation"] = validate(name, actual)
                    except Exception as exc:
                        receipt["errors"].append(type(exc).__name__ + ": " + str(exc))
                receipt["pass"] = (receipt.get("returncode") == 0
                                   and not receipt["errors"]
                                   and len(receipt["outputs"]) == len(paths))
                receipts.append(receipt)
                write_json(output / (name + ".receipt.json"), receipt)
                print(name + (" PASS" if receipt["pass"] else " FAIL"), flush=True)
            manifests["copy_after"] = verify_manifest(replica)
        manifests["original_after"] = verify_manifest(ROOT)
        original_unchanged = all((ROOT / p).read_bytes() == expected[name][p]
                                 for name, _, paths in TASKS for p in paths)
        if not original_unchanged:
            raise ValueError("Original frozen outputs changed during replay")
    except Exception as exc:
        errors.append(type(exc).__name__ + ": " + str(exc))
    overall = len(receipts) == len(TASKS) and all(r["pass"] for r in receipts) and not errors
    write_json(output / "manifest_verification.json", manifests)
    write_json(output / "run_results.json", {
        "status": "PASS" if overall else "FAIL", "all_passed": overall,
        "scope": "Four scoped retrospective suites; no physical binding or complete foundational-stack certification",
        "comparison": "Exact bytes, no numerical tolerances",
        "suite_count": len(receipts), "expected_suite_count": len(TASKS),
        "expected_output_files": sum(len(t[2]) for t in TASKS),
        "all_result_files_reproduced_exactly": overall,
        "original_packet_outputs_unchanged": original_unchanged,
        "manifest_present": (ROOT / "MANIFEST.json").exists(),
        "packet_manifest_sha256": manifests.get("original_before", {}).get("manifest_sha256"),
        "errors": errors, "checks": receipts})
    write_json(output / "runtime.json", {
        "python": platform.python_version(), "implementation": platform.python_implementation(),
        "git": git_version, "scientific_sources_modified": False,
        "execution_location": "Temporary copy, deleted after execution"})
    print("OVERALL " + ("PASS" if overall else "FAIL"), flush=True)
    print("Evidence directory: " + str(output), flush=True)
    return 0 if overall else 1

if __name__ == "__main__":
    raise SystemExit(main())
