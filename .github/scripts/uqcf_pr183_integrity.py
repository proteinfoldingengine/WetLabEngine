"""Integrity and replay for the pinned PR #183 Harper audit packet."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

PACKET_SHA = 'b09808acf6aac33e6385c4956253b130420a3059'
AUDIT = Path('ResearchHistory/UQCF-GEM/research/physical-bridge/harper-coherence-audit')
ARCHIVE = Path('ResearchHistory/UQCF-GEM/demos/v15.23-sufficient-channel-family')
AUDIT_FILES = ['PROTOCOL.md', 'README.md', 'replay.py', 'results.json', 'comparison.png']


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def fail(msg):
    raise SystemExit(msg)


def main():
    out = Path('pr183_integrity')
    out.mkdir(exist_ok=True)
    packet = Path(os.environ.get('PACKET_ROOT', 'packet')).resolve()
    expected = os.environ.get('PACKET_SHA', PACKET_SHA).strip()
    if len(expected) != 40 or any(c not in '0123456789abcdef' for c in expected):
        fail('PACKET_SHA is not a full lowercase hex SHA')
    got = subprocess.check_output(['git', '-C', str(packet), 'rev-parse', 'HEAD'], text=True).strip()
    if got != expected:
        fail(f'Packet checkout {got} is not pinned SHA {expected}')
    audit = packet / AUDIT
    archive = packet / ARCHIVE
    missing = [name for name in AUDIT_FILES if not (audit / name).is_file()]
    if missing:
        fail('Missing audit files: ' + ', '.join(missing))
    if not (archive / 'retention_family.py').is_file():
        fail('Missing archived v15.23 retention_family.py on the pinned packet')
    # Claim-status guard on the archived family as checked in.
    results = (archive / 'docs' / 'RESULTS.json').read_text(encoding='utf-8')
    if '"scientific_breakthrough":false' not in results.replace(' ', '') and '"scientific_breakthrough": false' not in results:
        # accept either spacing
        data = json.loads(results)
        if data.get('scientific_breakthrough') is not False or data.get('Pillar_3') != 'OPEN' or data.get('physical_pruning_law_derived') is not False:
            fail('Archived v15.23 RESULTS.json changes claim status')
    replay = subprocess.run(
        [sys.executable, 'replay.py'],
        cwd=audit,
        env={**os.environ, 'OPENBLAS_NUM_THREADS': '1'},
        capture_output=True,
        text=True,
    )
    (out / 'replay.stdout.json').write_text(replay.stdout)
    (out / 'replay.stderr.txt').write_text(replay.stderr)
    if replay.returncode != 0:
        fail(f'replay.py failed with code {replay.returncode}')
    expected_json = json.loads((audit / 'results.json').read_text(encoding='utf-8'))
    reproduced = json.loads(replay.stdout)
    if reproduced != expected_json:
        fail('replay.py output does not match results.json')
    manifest = {
        'status': 'PASS',
        'packet_sha': got,
        'scientific_execution': True,
        'replay_matches_results_json': True,
        'audit_file_sha256': {name: sha256((audit / name).read_bytes()) for name in AUDIT_FILES},
        'retention_family_sha256': sha256((archive / 'retention_family.py').read_bytes()),
        'scientific_breakthrough': False,
    }
    (out / 'integrity.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    print('PR183 integrity PASS: replay reproduced results.json at', got)


if __name__ == '__main__':
    main()
