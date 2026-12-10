"""Verify the published package without modifying its retained evidence."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
manifest = json.loads((HERE/'MANIFEST.json').read_text())
actual_paths = {p.relative_to(HERE).as_posix() for p in HERE.rglob('*')
                if p.is_file() and '__pycache__' not in p.parts and p.name!='MANIFEST.json'}
expected_paths = set(manifest['files'])
assert actual_paths == expected_paths, {'missing': sorted(expected_paths-actual_paths),
                                        'extra': sorted(actual_paths-expected_paths)}
for relative, meta in manifest['files'].items():
    data = (HERE/relative).read_bytes()
    assert len(data) == meta['bytes'], relative
    assert hashlib.sha256(data).hexdigest() == meta['sha256'], relative
print('PASS', len(expected_paths), 'file identities, byte lengths and SHA-256 digests')
