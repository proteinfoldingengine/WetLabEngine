#!/usr/bin/env python3
"""Reconstruct the bounded pinned-source AST inventory without importing science.

All 34 source-file Git blobs are checked before parsing. The complete 27-module
production universe is compared with the pinned index. The recorded inventory is
used only for a final equality comparison, not as input to reconstruction.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import sys


SOURCE_SHA = "33710b92f7d89e6bdc73c31d49f0fe50c6010c38"
INDEX_SHA256 = "5ce98496f81d7f6406a15dcf0d53b5cfd7da4f91cea72eb5f69ba95e6eb43c9d"
SCOPE = (
    "27 Python modules directly in pinned directory, excluding test_* and verify*; "
    "direct AST imports/calls only, not an exhaustive dynamic or repository-wide "
    "call graph. No scientific source executed."
)
TARGETS = {
    "isometry_from_kraus", "dephase_pointer", "pointer_state", "record_projectors",
    "handoff_isometry", "handoff_unitary", "common_transport_complement",
    "julia_unitary", "finite_cyclic_power_dilation", "global_writer",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def production_module(name: str) -> bool:
    return name.endswith(".py") and not name.startswith(("test_", "verify"))


def reconstruct(source_dir: Path, index: dict) -> dict:
    require(index["source_sha"] == SOURCE_SHA, "wrong pinned scientific source SHA")
    entries = index["files"]
    names = [item["name"] for item in entries]
    require(len(names) == 34 and len(set(names)) == 34, "expected 34 distinct source files")
    require(all(Path(name).name == name for name in names), "index contains a nonlocal filename")
    expected_modules = sorted(name for name in names if production_module(name))
    require(len(expected_modules) == 27, "expected 27 canonical production modules")
    observed_modules = sorted(
        path.name for path in source_dir.glob("*.py") if production_module(path.name)
    )
    require(observed_modules == expected_modules, "canonical production module universe differs")

    source_text = {}
    verified = []
    for entry in entries:
        name = entry["name"]
        data = (source_dir / name).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(blob == entry["git_blob"], "source Git blob differs: " + name)
        source_text[name] = data.decode("utf-8")
        verified.append({
            "name": name,
            "git_blob": blob,
            "sha256": hashlib.sha256(data).hexdigest(),
        })

    modules = []
    for name in expected_modules:
        tree = ast.parse(source_text[name], filename=name)
        imports = []
        calls = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                spelling = ast.unparse(node)
                if "record_dilation" in spelling:
                    imports.append({"line": node.lineno, "text": spelling})
        for function in tree.body:
            if isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for node in ast.walk(function):
                    if isinstance(node, ast.Call):
                        target = ast.unparse(node.func).split(".")[-1]
                        if target in TARGETS:
                            calls.append({
                                "function": function.name,
                                "line": node.lineno,
                                "call": ast.unparse(node),
                            })
        modules.append({
            "name": name,
            "record_dilation_imports": imports,
            "direct_target_calls": calls,
        })
    return {
        "source_sha": SOURCE_SHA,
        "scope": SCOPE,
        "modules": modules,
        "verified_cached_files": verified,
    }


def main() -> int:
    here = Path(__file__).resolve().parent
    local_cache = here / "source_cache"
    default_source = local_cache if local_cache.is_dir() else here.parent / "genesis_covariant_actualization"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=default_source)
    parser.add_argument("--index", type=Path, default=here / "source_cache_index.json")
    parser.add_argument("--expected", type=Path, default=here / "source_inventory.json")
    parser.add_argument("--output", type=Path, default=here / "source_inventory_reproduced.json")
    args = parser.parse_args()
    require(args.output.resolve() != args.expected.resolve(), "output must not overwrite the prior inventory")
    index_bytes = args.index.read_bytes()
    require(hashlib.sha256(index_bytes).hexdigest() == INDEX_SHA256, "pinned source index bytes differ")
    index = json.loads(index_bytes)
    result = reconstruct(args.source_dir, index)
    serialized = (json.dumps(result, indent=2) + "\n").encode("utf-8")
    args.output.write_bytes(serialized)
    expected_bytes = args.expected.read_bytes()
    require(result == json.loads(expected_bytes), "reconstructed structural inventory differs; output retained")
    require(serialized == expected_bytes, "structure agrees but serialized bytes differ; output retained")
    print("Static source replay PASS: 34 exact Git blobs; 27 canonical production modules.")
    print("AST inventory reconstructed from pinned source, without importing or executing scientific modules.")
    print("Structural and byte equality with the existing inventory: PASS.")
    print("Inventory SHA256: " + hashlib.sha256(serialized).hexdigest())
    print("Scientific source SHA: " + SOURCE_SHA)
    print("Python: " + sys.version.split()[0])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
