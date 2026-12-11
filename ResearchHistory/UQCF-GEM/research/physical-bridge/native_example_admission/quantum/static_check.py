#!/usr/bin/env python3
"""Check source bytes and record static call sites; never import model modules."""
from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    manifest = json.loads((ROOT / "SOURCE_MANIFEST.json").read_text())
    verified = []
    for item in manifest["files"]:
        path = ROOT / item["local_path"]
        data = path.read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if (len(data) != item["bytes"] or blob != item["git_blob"]
                or hashlib.sha256(data).hexdigest() != item["sha256"]):
            raise ValueError("source integrity failure: " + item["local_path"])
        verified.append(blob)

    selected = {
        "source/closure/closure_descent.py": ["loop_holonomy", "_spectral_projectors", "spectral_pinching"],
        "source/closure/soft_descent.py": ["soft_descent"],
        "source/closure/verify_closure_descent.py": ["main"],
        "source/v15.18-invariant-completion/completion.py": ["complete", "retain"],
        "source/v15.22-event-sufficient-retention/event_sufficiency.py": ["sector", "kraus", "effects", "retain", "preprocess_frame", "integration_control"],
        "source/v15.22-event-sufficient-retention/baseline/adaptive.py": ["instrument", "advance", "run"],
        "source/v15.24-composition-gate/composition_gate.py": ["local_effects", "integration"],
    }
    index = []
    for rel, names in selected.items():
        text = (ROOT / rel).read_text()
        tree = ast.parse(text)
        functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
        for name in names:
            node = functions[name]
            calls = [
                {"line": call.lineno, "expression": ast.unparse(call)}
                for call in ast.walk(node) if isinstance(call, ast.Call)
            ]
            assignments = [
                {"line": statement.lineno, "expression": ast.unparse(statement)}
                for statement in ast.walk(node)
                if isinstance(statement, (ast.Assign, ast.AnnAssign, ast.AugAssign))
            ]
            index.append({"file": rel, "function": name, "first_line": node.lineno,
                          "last_line": node.end_lineno,
                          "calls": sorted(calls, key=lambda x: x["line"]),
                          "assignments": sorted(assignments, key=lambda x: x["line"])})

    result = {
        "status": "STATIC_SOURCE_SCREEN_COMPLETE",
        "source_paths_verified": len(verified),
        "distinct_blobs_verified": len(set(verified)),
        "indexed_functions": len(index),
        "scientific_modules_imported": 0,
        "scientific_executions": 0,
        "fixed_quiet_contract": "All density matrices supported in the existing rank-three coherent writer S on the nine-dimensional record-carrier domain remain fixed.",
        "accepted_input": "The occurrence and its actual outcome are accepted inputs; their origin is not a rejection criterion.",
        "admission": "NO_COMPLETE_CANDIDATE_ADMITTED",
        "candidate_findings": [
            {"candidate": "closure_descent.spectral_pinching", "positive": "Internal spectral relation producer and all-sector action exist in one original function.",
             "missing": "Occurrence-owned normal operator on the actual nine-dimensional domain and original adopting caller are not sourced. Original inspected caller supplies a three-dimensional loop."},
            {"candidate": "v15.22 preprocess_frame and integration_control", "positive": "Existing native frame determines the specified event effects; original caller adopts returned frame and invokes inherited advance.",
             "missing": "The complete route is bound to legacy sixteen-coordinate records and READS/event mappings. No native identification with the fixed nine-dimensional coherent quiet family is sourced."},
            {"candidate": "v15.18 complete and retain", "positive": "Original code computes and adopts a block-partition closure.",
             "missing": "Supplied motion family/label basis; associated retain function explicitly requires sixteen-dimensional input."},
            {"candidate": "v15.24 integration", "positive": "Original batch preprocessing is adopted before inherited continuation.",
             "missing": "Legacy A/B factorization and supplied batch/correlation law; no fixed-nine-dimensional quiet-family identification."},
        ],
        "claim_scope": "These source paths only. No whole-archive absence, universal no-go, numerical theorem verification or external acceptance is claimed.",
        "next_scientific_execution": "Not admitted until an original domain-binding producer and adopting caller meet the fixed quiet contract; do not execute a newly composed positive benchmark.",
    }
    (ROOT / "STATIC_CALLS.json").write_text(json.dumps(index, indent=2, sort_keys=True) + "\n")
    (ROOT / "ADMISSION.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "source_paths_verified", "distinct_blobs_verified", "indexed_functions", "scientific_executions", "admission")}, sort_keys=True))


if __name__ == "__main__":
    main()
