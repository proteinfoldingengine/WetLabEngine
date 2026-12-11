#!/usr/bin/env python3
"""Verify downloaded Git bytes and repeat a lexical census. No scientific module executes."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
inventory = json.loads((ROOT / "EXTERNAL_SOURCE_INVENTORY.json").read_text())
inspected = json.loads((ROOT / "INSPECTED_SOURCE_MANIFEST.json").read_text())
pattern = re.compile("|".join(re.escape(x) for x in inventory["patterns"]))


def git_blob(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


by_sha = {}
for batch in sorted((ROOT / "static_fetch").glob("batch_*.json")):
    for entry in json.loads(batch.read_text()):
        if entry["sha"] in by_sha:
            raise AssertionError("duplicate downloaded blob " + entry["sha"])
        by_sha[entry["sha"]] = entry

expected = {entry["sha"]: entry for entry in inventory["files"]}
assert set(by_sha) == set(expected)
hits = []
downloaded_bytes = 0
paths = []
for sha, entry in sorted(by_sha.items()):
    data = entry["content"].encode("utf-8")
    assert git_blob(data) == sha, sha
    assert len(data) == expected[sha]["size"], sha
    assert sorted(entry["paths"]) == sorted(expected[sha]["paths"]), sha
    downloaded_bytes += len(data)
    paths.extend(entry["paths"])
    for number, line in enumerate(entry["content"].splitlines(), 1):
        if pattern.search(line):
            hits.append({"sha": sha, "paths": entry["paths"], "line": number, "text": line})
assert len(paths) == len(set(paths)) == inventory["selected_paths"]
assert len(by_sha) == inventory["unique_blobs"]
assert not hits

inspected_results = []
for entry in inspected["files"]:
    local = ROOT / "source" / Path(entry["path"]).name
    data = local.read_bytes()
    assert git_blob(data) == entry["sha"], str(local)
    assert len(data) == entry["size"], str(local)
    inspected_results.append({"path": entry["path"], "sha": entry["sha"],
                              "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})

result = {
    "status": "PASS_STATIC_SOURCE_BYTES_AND_LEXICAL_CENSUS",
    "source_commit": inventory["source_commit"],
    "tree_sha": inventory["tree_sha"],
    "external_python_paths": len(paths),
    "external_unique_blobs": len(by_sha),
    "external_exact_bytes": downloaded_bytes,
    "fetch_failures": 0,
    "lexical_hits": hits,
    "inspected_original_files": inspected_results,
    "scientific_modules_executed": [],
    "limitations": inventory["limits"],
    "native_binding": "NOT_DERIVED",
}
(ROOT / "STATIC_VERIFICATION.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": result["status"], "external_paths": len(paths),
                  "unique_blobs": len(by_sha), "inspected_originals": len(inspected_results),
                  "lexical_hits": len(hits), "scientific_modules_executed": []}, indent=2))
