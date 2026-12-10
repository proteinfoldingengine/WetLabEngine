"""Verify the exact published file universe, byte lengths and SHA-256."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / "MANIFEST.json").read_text())
expected = {entry["path"]: entry for entry in manifest["files"]}
assert len(expected) == len(manifest["files"]), "Duplicate manifest identities"
actual = {
    path.relative_to(ROOT).as_posix(): path
    for path in ROOT.rglob("*")
    if path.is_file() and "__pycache__" not in path.parts
    and path.name != "MANIFEST.json"
}
assert set(actual) == set(expected), {
    "missing": sorted(set(expected) - set(actual)),
    "extra": sorted(set(actual) - set(expected)),
}
for name, path in actual.items():
    content = path.read_bytes()
    entry = expected[name]
    assert len(content) == entry["bytes"], ("length", name)
    assert hashlib.sha256(content).hexdigest() == entry["sha256"], ("digest", name)
print(f"PASS {len(actual)} exact file identities, lengths and SHA-256 digests")
