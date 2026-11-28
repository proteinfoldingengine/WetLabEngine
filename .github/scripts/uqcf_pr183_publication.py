"""Immutable GitHub readback of the pinned PR #183 packet and review artifacts."""
import base64
import hashlib
import json
import os
import urllib.request
from pathlib import Path

REPOSITORY = 'proteinfoldingengine/WetLabEngine'
PACKET_SHA = 'b09808acf6aac33e6385c4956253b130420a3059'
AUDIT_PREFIX = 'ResearchHistory/UQCF-GEM/research/physical-bridge/harper-coherence-audit/'
ARCHIVE_FILE = 'ResearchHistory/UQCF-GEM/demos/v15.23-sufficient-channel-family/retention_family.py'
AUDIT_FILES = ['PROTOCOL.md', 'README.md', 'replay.py', 'results.json', 'comparison.png']


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def insist(ok, message):
    if not ok:
        raise ValueError(message)


def api(path):
    request = urllib.request.Request(
        'https://api.github.com/repos/' + REPOSITORY + path,
        headers={
            'Authorization': 'Bearer ' + os.environ['GH_READ_TOKEN'],
            'Accept': 'application/vnd.github+json',
            'X-GitHub-Api-Version': '2022-11-28',
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read())


def blob(sha):
    body = api('/git/blobs/' + sha)
    insist(body.get('sha') == sha and body.get('encoding') == 'base64', 'Invalid remote blob')
    raw = base64.b64decode(''.join(body['content'].split()), validate=True)
    git_blob = hashlib.sha1(b'blob ' + str(len(raw)).encode('ascii') + b'\x00' + raw).hexdigest()
    insist(git_blob == sha, 'Remote blob digest mismatch')
    return raw


def main():
    out = Path('pr183_publication')
    out.mkdir(exist_ok=True)
    try:
        sha = os.environ.get('PACKET_SHA', PACKET_SHA).strip()
        insist(sha == PACKET_SHA, 'Publication audit is pinned to the PR #183 review SHA')
        commit = api('/commits/' + sha)
        insist(commit.get('sha') == sha, 'Commit SHA mismatch')
        packet = Path(os.environ.get('PACKET_ROOT', 'packet')).resolve()
        files = {AUDIT_PREFIX + name: packet / AUDIT_PREFIX / name for name in AUDIT_FILES}
        files[ARCHIVE_FILE] = packet / ARCHIVE_FILE
        readback = {}
        for path, local in files.items():
            meta = api('/contents/' + path + '?ref=' + sha)
            raw = blob(meta['sha'])
            insist(local.is_file() and local.read_bytes() == raw, 'Local checkout differs from immutable readback: ' + path)
            readback[path] = {'sha256': digest(raw), 'git_blob': meta['sha'], 'bytes': len(raw)}
        integrity = json.loads((Path('pr183_integrity') / 'integrity.json').read_text(encoding='utf-8'))
        insist(integrity.get('status') == 'PASS' and integrity.get('packet_sha') == sha, 'Integrity artifact does not match pinned SHA')
        review_manifest = json.loads((Path('pr183_review') / 'manifest.json').read_text(encoding='utf-8'))
        insist(review_manifest.get('status') == 'ACCEPTED', 'Review was not ACCEPTED')
        verdict = json.loads((Path('pr183_review') / 'verdict.json').read_text(encoding='utf-8'))
        insist(verdict.get('native_bridge_status') == 'NOT_DERIVED', 'Publication audit refuses a claim-status upgrade')
        report = {
            'status': 'PASS',
            'packet_sha': sha,
            'commit_url': commit.get('html_url'),
            'readback': readback,
            'review_status': review_manifest.get('status'),
            'model_returned': review_manifest.get('model_returned'),
        }
        (out / 'publication.json').write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
        print('PR183 publication and immutable GitHub readback PASS.')
    except Exception as exc:
        (out / 'failure.json').write_text(json.dumps({
            'status': 'PUBLICATION_AUDIT_FAILED',
            'error_type': type(exc).__name__,
        }, indent=2) + '\n')
        raise SystemExit('Publication audit failed; sanitized evidence retained, no secrets printed.')


if __name__ == '__main__':
    main()
