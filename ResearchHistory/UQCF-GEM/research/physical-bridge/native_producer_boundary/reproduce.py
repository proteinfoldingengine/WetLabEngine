"""Reproduce this frozen, unnumbered packet without modifying its science bytes.

This is a bounded replay/integrity gate, not foundational-stack certification.
All generated evidence belongs in --output-dir, outside this packet.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
MANIFEST_NAME = 'MANIFEST.json'
OUTPUTS = (
    'quantum_audit/RESULT.json',
    'producer_audit/results.json',
    'producer_audit/arity4_results.json',
    'producer_audit/current15_scan.json',
    'binding_theory/separable_review_results.json',
    'binding_theory/structural_review_results.json',
)
COMMANDS = (
    'quantum_audit/check.py',
    'producer_audit/check_upstream.py',
    'producer_audit/scan_current15.py',
    'binding_theory/check_separable_review.py',
    'binding_theory/check_structural_review.py',
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def byte_identity(raw):
    return {'bytes': len(raw), 'sha256': sha256(raw)}


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n', encoding='utf-8')


def parse_json(raw):
    def unique(items):
        result = {}
        for key, value in items:
            require(key not in result, 'Duplicate JSON key')
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=unique)


def safe_relative(name):
    require(isinstance(name, str) and name and '\\' not in name, 'Invalid relative path')
    path = PurePosixPath(name)
    require(not path.is_absolute() and str(path) == name, 'Noncanonical relative path')
    require(all(part not in ('', '.', '..', '__pycache__') for part in name.split('/')),
            'Unsafe or ignored manifest path')
    require(name != MANIFEST_NAME, 'Manifest cannot include itself')
    return name


def file_inventory(root):
    files = {}
    for path in sorted(root.rglob('*')):
        relative = path.relative_to(root)
        if '__pycache__' in relative.parts:
            continue
        require(not path.is_symlink(), 'Symlinks are outside the packet contract')
        if path.is_file() and relative.as_posix() != MANIFEST_NAME:
            files[relative.as_posix()] = byte_identity(path.read_bytes())
    return files


def verify_manifest(root=ROOT, expected_manifest_sha=None):
    raw = (root / MANIFEST_NAME).read_bytes()
    if expected_manifest_sha is not None:
        require(sha256(raw) == expected_manifest_sha, 'Frozen manifest changed')
    manifest = parse_json(raw)
    records = manifest.get('files')
    require(isinstance(records, list), 'Manifest files must be a list')
    expected = {}
    for item in records:
        require(isinstance(item, dict), 'Invalid manifest entry')
        name = safe_relative(item.get('path'))
        require(name not in expected, 'Duplicate manifest member')
        require(type(item.get('bytes')) is int and item['bytes'] >= 0, 'Invalid byte count')
        require(isinstance(item.get('sha256'), str) and
                re.fullmatch(r'[0-9a-f]{64}', item['sha256']) is not None, 'Invalid SHA256')
        expected[name] = {'bytes': item['bytes'], 'sha256': item['sha256']}
        if 'git_blob' in item:
            data = (root / name).read_bytes()
            blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
            require(blob == item['git_blob'], 'Git blob mismatch')
    actual = file_inventory(root)
    require(set(actual) == set(expected), 'Missing, extra, or substituted packet membership')
    require(actual == expected, 'Packet bytes differ from manifest')
    require(set(OUTPUTS).issubset(actual), 'Scientific output missing from manifest')
    require(set(COMMANDS).issubset(actual), 'Replay command missing from manifest')
    return {'raw': raw, 'manifest': manifest, 'files': actual,
            'identity': {**byte_identity(raw), 'file_count': len(actual)}}


def outside_packet(path):
    path = path.resolve()
    require(path != ROOT and ROOT not in path.parents, 'Output must be outside the frozen packet')
    return path


def git_output(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE)


def run_identity(root=ROOT):
    actions = os.environ.get('GITHUB_ACTIONS') == 'true'
    try:
        repo = Path(git_output(root, 'rev-parse', '--show-toplevel').decode().strip()).resolve()
        checkout = git_output(repo, 'rev-parse', 'HEAD').decode().strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        require(not actions, 'Actions checkout is not a Git repository')
        repo, checkout = None, None
    if not actions:
        return {'mode': 'local', 'checkout_sha': checkout,
                'repository': None, 'run_id': None, 'run_attempt': None,
                'workflow_sha': None, 'source_sha': checkout,
                'local_run_is_not_github_execution': True}
    head = os.environ.get('GITHUB_SHA', '')
    workflow_sha = os.environ.get('UQCF_WORKFLOW_SHA') or os.environ.get('GITHUB_WORKFLOW_SHA', '')
    require(re.fullmatch(r'[0-9a-f]{40}', head) is not None, 'Invalid Actions source SHA')
    require(checkout == head == workflow_sha, 'Checkout/source/workflow SHA mismatch')
    if os.environ.get('GITHUB_WORKFLOW_SHA'):
        require(os.environ['GITHUB_WORKFLOW_SHA'] == head, 'Native workflow SHA mismatch')
    repository = os.environ.get('GITHUB_REPOSITORY')
    require(repository == 'proteinfoldingengine/WetLabEngine', 'Unexpected repository')
    run, attempt = os.environ.get('GITHUB_RUN_ID', ''), os.environ.get('GITHUB_RUN_ATTEMPT', '')
    require(run.isdigit() and attempt.isdigit() and int(attempt) > 0, 'Invalid run identity')
    workflow_ref = os.environ.get('GITHUB_WORKFLOW_REF', '')
    prefix = repository + '/'
    require(workflow_ref.startswith(prefix) and '@' in workflow_ref, 'Invalid workflow ref')
    workflow_path = workflow_ref[len(prefix):].rsplit('@', 1)[0]
    require(workflow_path.startswith('.github/workflows/') and
            workflow_path.endswith(('.yml', '.yaml')) and '..' not in workflow_path.split('/'),
            'Invalid workflow path')
    workflow_raw = (repo / workflow_path).read_bytes()
    require(git_output(repo, 'show', head + ':' + workflow_path) == workflow_raw,
            'Workflow bytes differ from checked-out source')
    return {'mode': 'github_actions', 'checkout_sha': checkout, 'source_sha': head,
            'workflow_sha': workflow_sha, 'workflow_ref': workflow_ref,
            'workflow_path': workflow_path, 'workflow_file': {**byte_identity(workflow_raw),
                'git_blob': hashlib.sha1(b'blob ' + str(len(workflow_raw)).encode() + b'\0' + workflow_raw).hexdigest()},
            'repository': repository, 'run_id': run, 'run_attempt': attempt,
            'event_name': os.environ.get('GITHUB_EVENT_NAME'), 'ref': os.environ.get('GITHUB_REF')}


def verify_committed_bytes(root, verified, identity):
    if identity['mode'] != 'github_actions':
        return
    repo = Path(git_output(root, 'rev-parse', '--show-toplevel').decode().strip())
    relative = root.resolve().relative_to(repo.resolve()).as_posix()
    for name in [MANIFEST_NAME, *sorted(verified['files'])]:
        require(git_output(repo, 'show', identity['source_sha'] + ':' + relative + '/' + name)
                == (root / name).read_bytes(), 'Uncommitted or substituted science file')


def artifact_hashes(out):
    result = {}
    for path in sorted(out.rglob('*')):
        if path.is_file() and path.name != 'verification.json':
            result[path.relative_to(out).as_posix()] = byte_identity(path.read_bytes())
    return result


def reproduce(out):
    require(sys.flags.optimize == 0, 'Assertions must remain enabled for scientific replay')
    out = outside_packet(out)
    require(not out.exists() or not any(out.iterdir()), 'Output directory must be empty')
    out.mkdir(parents=True, exist_ok=True)
    receipt = {'schema_version': 1, 'status': 'INCOMPLETE',
        'scope': 'unnumbered retrospective source/math replay; no full foundational-stack certification',
        'native_bridge_status': 'NOT_DERIVED', 'commands': [], 'outputs': []}
    try:
        verified = verify_manifest()
        identity = run_identity()
        verify_committed_bytes(ROOT, verified, identity)
        receipt.update({'run_identity': identity, 'science_manifest': verified['identity']})
        (out / 'science_manifest.json').write_bytes(verified['raw'])
        write_json(out / 'input_manifest.json', verified['files'])
        receipt['runtime'] = {'python': sys.version,
            'numpy': importlib.metadata.version('numpy'),
            'sympy': importlib.metadata.version('sympy')}
        expected_outputs = {name: (ROOT / name).read_bytes() for name in OUTPUTS}
        with tempfile.TemporaryDirectory(prefix='native-producer-replay-') as temporary:
            work = Path(temporary) / 'packet'
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns('__pycache__'))
            for name in OUTPUTS:
                (work / name).unlink()
            for index, name in enumerate(COMMANDS, 1):
                stem = f'{index:02d}_' + name.replace('/', '_').removesuffix('.py')
                command = [sys.executable, '-B', str(work / name)]
                environment = dict(os.environ)
                environment.pop('PYTHONOPTIMIZE', None)
                environment['PYTHONDONTWRITEBYTECODE'] = '1'
                environment['PYTHONHASHSEED'] = '0'
                completed = subprocess.run(command, cwd=work, env=environment,
                                           capture_output=True, timeout=240)
                stdout_name, stderr_name = 'logs/' + stem + '.stdout', 'logs/' + stem + '.stderr'
                for target, data in ((stdout_name, completed.stdout), (stderr_name, completed.stderr)):
                    path = out / target
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
                receipt['commands'].append({'script': name, 'returncode': completed.returncode,
                    'stdout': stdout_name, 'stderr': stderr_name})
                require(completed.returncode == 0, 'A scientific replay failed; see retained raw logs')
            for name, expected in expected_outputs.items():
                actual = (work / name).read_bytes()
                destination = out / 'reproduced_outputs' / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(actual)
                require(actual == expected, 'Scientific output byte mismatch')
                receipt['outputs'].append({'path': name, **byte_identity(actual),
                                           'byte_identical': True, 'freshly_generated': True})
            # Verifies both unchanged scientific inputs and exact regenerated outputs.
            verify_manifest(work, verified['identity']['sha256'])
        after = verify_manifest(ROOT, verified['identity']['sha256'])
        require(after['files'] == verified['files'], 'Frozen science changed during replay')
        require(run_identity() == identity, 'Execution identity changed during replay')
        receipt.update({'status': 'PASS', 'source_unchanged': True,
                        'all_six_outputs_byte_identical': True})
        print('Native producer boundary replay PASS: six outputs reproduced byte for byte; source unchanged.')
        return receipt
    except Exception as exc:
        receipt['status'] = 'FAIL'
        write_json(out / 'failure.json', {'status': 'REPLAY_OR_INTEGRITY_FAILURE',
                   'error_type': type(exc).__name__})
        raise
    finally:
        receipt['artifact_hashes'] = artifact_hashes(out)
        write_json(out / 'verification.json', receipt)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args()
    try:
        reproduce(args.output_dir)
    except Exception as exc:
        raise SystemExit('Replay or integrity gate failed (' + type(exc).__name__ +
                         '); retained evidence contains available scientific logs.')


if __name__ == '__main__':
    main()
