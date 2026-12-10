#!/usr/bin/env python3
"""Verify frozen bytes and rerun both exact support-correction implementations."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise SystemExit('Optimized Python is not permitted for this exact check.')
ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / 'MANIFEST.json').read_text())
expected = {row['path']: row['sha256'] for row in manifest['files']}
actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*')
          if p.is_file() and p.name != 'MANIFEST.json' and '__pycache__' not in p.parts}
if actual != set(expected):
    raise SystemExit('Manifest membership mismatch')
for name, digest in expected.items():
    if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
        raise SystemExit('Digest mismatch: ' + name)
results = []
with tempfile.TemporaryDirectory(prefix='writer-support-replay-') as tmp:
    work = Path(tmp) / 'packet'
    shutil.copytree(ROOT, work)
    for folder in [Path('.'), Path('independent')]:
        out = work / folder / 'RESULT.json'
        frozen = out.read_bytes()
        run = subprocess.run([sys.executable, str(work / folder / 'check_program_support.py')],
                             cwd=work / folder, text=True, capture_output=True)
        if run.returncode != 0:
            sys.stderr.write(run.stdout + run.stderr)
            raise SystemExit(run.returncode)
        if out.read_bytes() != frozen:
            raise SystemExit('Nonidentical scientific result: ' + str(folder))
        results.append({'implementation': str(folder), 'byte_identical': True,
                        'result_sha256': hashlib.sha256(frozen).hexdigest()})
print(json.dumps({'manifest_files': len(expected), 'reproductions': results,
                  'native_binding': 'NOT_DERIVED', 'status': 'PASS'}, indent=2))
