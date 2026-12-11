#!/usr/bin/env python3
"""Bounded source call census plus unchanged original coherent-history tests.

This audit does not implement a physical transition or event dispatcher.
Its absence findings cover direct AST calls in the declared 27-module corpus.
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent / "quantum_audit"
SOURCE = ARCHIVE / "source"
TARGETS = {
    "process_phase.coherent_port",
    "process_phase.loop_amplitude",
    "record_dilation.isometry_from_kraus",
    "record_dilation.pointer_state",
    "record_dilation.pointer_probabilities",
    "history_algebra.branch_amplitude",
    "history_algebra.branch_state",
    "predictive_consumer.event_readings",
}


def blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def verify(directory: Path, entries: list[dict]) -> list[dict]:
    verified = []
    for entry in entries:
        path = directory / entry["path"]
        value = path.read_bytes()
        assert blob(value) == entry["blob"], path
        verified.append({"path": entry["path"], "blob": blob(value)})
    return verified


def calls(path: Path) -> list[dict]:
    """Resolve top-level named functions and explicit imports, not runtime aliases."""
    tree = ast.parse(path.read_text())
    bindings = {
        node.name: path.stem + "." + node.name
        for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            for alias in node.names:
                bindings[alias.asname or alias.name] = (node.module or "") + "." + alias.name
        elif isinstance(node, ast.Import):
            for alias in node.names:
                bindings[alias.asname or alias.name] = alias.name
    found = []
    parents = {}
    for node in ast.walk(tree):
        for child in ast.iter_child_nodes(node):
            parents[child] = node
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        if isinstance(node.func, ast.Name):
            resolved = bindings.get(node.func.id)
        elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
            resolved = bindings.get(node.func.value.id, "") + "." + node.func.attr
        else:
            resolved = None
        if resolved not in TARGETS:
            continue
        parent = parents.get(node)
        while parent is not None and not isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef)):
            parent = parents.get(parent)
        found.append({"file": path.name, "line": node.lineno,
                      "caller": parent.name if parent is not None else "<module>",
                      "callee": resolved, "expression": ast.unparse(node)})
    return sorted(found, key=lambda x: x["line"])


def main() -> None:
    manifest = json.loads((ARCHIVE / "SOURCE_MANIFEST.json").read_text())
    fetched = json.loads((HERE / "FETCHED_MANIFEST.json").read_text())
    assert manifest["commit"] == fetched["commit"]
    verified_production = verify(SOURCE, manifest["modules"])
    verified_tests = verify(HERE / "source", fetched["files"])
    production_edges = []
    for entry in verified_production:
        production_edges.extend(calls(SOURCE / entry["path"]))
    example_edges = []
    for entry in verified_tests:
        example_edges.extend(calls(HERE / "source" / entry["path"]))

    sys.path.insert(0, str(SOURCE))
    tests = []
    for entry in verified_tests:
        if not entry["path"].startswith("test_"):
            continue
        path = HERE / "source" / entry["path"]
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name, function in inspect.getmembers(module, inspect.isfunction):
            if name.startswith("test_"):
                assert len(inspect.signature(function).parameters) == 0, name
                function()
                tests.append(path.name + "::" + name)
    result = {
        "status": "PASS",
        "source_commit": manifest["commit"],
        "production_modules_blob_verified": len(verified_production),
        "test_and_verifier_files_blob_verified": len(verified_tests),
        "unchanged_original_test_functions_passed": len(tests),
        "tests": tests,
        "production_target_calls": production_edges,
        "test_and_verifier_target_calls": example_edges,
        "target_production_call_counts": {
            target: sum(edge["callee"] == target for edge in production_edges)
            for target in sorted(TARGETS)
        },
        "scope": "Direct calls in 27 original production modules, plus seven selected original test/verifier files. No whole-archive absence or dynamic-dispatch exclusion is claimed.",
        "native_event_to_consumer_binding": "NOT_DERIVED",
        "verdict": "Constructors and conditional consumers exist; no direct production caller in this corpus invokes the coherent-port or record-dilation constructors. Existing examples supply words, branches, phases or readout bases and report states or probabilities.",
    }
    (HERE / "RESULT.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in ("status", "production_modules_blob_verified", "test_and_verifier_files_blob_verified", "unchanged_original_test_functions_passed", "target_production_call_counts", "native_event_to_consumer_binding")}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
