"""Replay a frozen bounded source audit; retain byte and run identity evidence.

Local runs never claim GitHub execution. Generated evidence must be outside the
frozen packet. The manifest includes every packet file except itself.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
MANIFEST_NAME = 'manifest.json'
REPOSITORY = 'proteinfoldingengine/WetLabEngine'
BRANCH = 'research/native-example-admission-20261211'
WORKFLOW = '.github/workflows/uqcf-native-example-admission.yml'
EXPECTED_COMMANDS = [
    {'script': 'quantum/static_check.py', 'args': [], 'stdout_path': None,
     'generated_outputs': ['quantum/ADMISSION.json', 'quantum/STATIC_CALLS.json']},
    {'script': 'structural/primary_receipt.py',
     'args': ['--output-dir', 'structural/receipt_results'], 'stdout_path': None,
     'generated_outputs': ['structural/receipt_results/PRIMARY.json',
                           'structural/receipt_results/FACTOR_TRACE.json']},
    {'script': 'independent/check_receipts.py',
     'args': ['--primary', 'structural/receipt_results/PRIMARY.json',
              '--output', 'independent/INDEPENDENT.json'], 'stdout_path': None,
     'generated_outputs': ['independent/INDEPENDENT.json']},
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def byte_identity(raw):
    return {'bytes': len(raw), 'sha256': sha256(raw)}


def file_identity(raw):
    return {**byte_identity(raw), 'git_blob': hashlib.sha1(
        b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n', encoding='utf-8')


def parse_json(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, 'Duplicate JSON key')
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=unique)


def safe_relative(name):
    require(isinstance(name, str) and bool(name) and '\\' not in name, 'Invalid path')
    path = PurePosixPath(name)
    require(not path.is_absolute() and str(path) == name, 'Noncanonical relative path')
    require(all(part not in ('', '.', '..', '__pycache__') for part in name.split('/')),
            'Unsafe manifest path')
    require(name != MANIFEST_NAME, 'Manifest cannot list itself')
    return name


def file_inventory(root):
    result = {}
    for path in sorted(root.rglob('*')):
        relative = path.relative_to(root)
        if '__pycache__' in relative.parts:
            continue
        require(not path.is_symlink(), 'Symlinks are outside this packet contract')
        if path.is_file() and relative.as_posix() != MANIFEST_NAME:
            result[relative.as_posix()] = file_identity(path.read_bytes())
    return result


def command_contract(manifest, files):
    commands = manifest.get('commands')
    require(isinstance(commands, list) and bool(commands), 'Replay commands are missing')
    normalized, outputs, scripts = [], [], []
    for item in commands:
        require(isinstance(item, dict) and set(item) <=
                {'script', 'args', 'stdout_path', 'generated_outputs'}, 'Unexpected command fields')
        script = safe_relative(item.get('script'))
        require(script in files and script.endswith('.py'), 'Unfrozen replay script')
        args = item.get('args', [])
        require(isinstance(args, list) and all(isinstance(a, str) and '\0' not in a for a in args),
                'Replay args must be literal strings')
        generated = item.get('generated_outputs', [])
        require(isinstance(generated, list), 'Generated outputs must be a list')
        generated = [safe_relative(name) for name in generated]
        stdout = item.get('stdout_path')
        if stdout is not None:
            stdout = safe_relative(stdout)
        targets = generated + ([stdout] if stdout else [])
        require(bool(targets), 'Each command needs a frozen deterministic result')
        require(all(name in files for name in targets), 'Unfrozen deterministic output')
        outputs.extend(targets)
        scripts.append(script)
        normalized.append({'script': script, 'args': args, 'stdout_path': stdout,
                           'generated_outputs': generated})
    require(len(outputs) == len(set(outputs)), 'Duplicate output ownership')
    require(not set(outputs).intersection(scripts), 'An output overwrites a replay script')
    require(normalized == EXPECTED_COMMANDS, 'Commands differ from the scoped three-command replay')
    return normalized, outputs


def verify_source_archives(root, files):
    counts = {}
    for prefix, path_key, expected_count in (('quantum', 'local_path', 34), ('structural', 'file', 29)):
        metadata = prefix + '/SOURCE_MANIFEST.json'
        require(metadata in files, 'Source manifest is outside the frozen packet')
        archive = parse_json((root / metadata).read_bytes())
        entries = archive.get('files')
        require(isinstance(entries, list) and len(entries) == expected_count,
                'Unexpected declared original-source inventory size')
        declared = set()
        for entry in entries:
            local = safe_relative(entry.get(path_key))
            require(local.startswith('source/'), 'Original source lies outside its declared archive')
            name = prefix + '/' + local
            require(name not in declared and name in files, 'Duplicate or unfrozen original source')
            declared.add(name)
            raw = (root / name).read_bytes()
            actual = file_identity(raw)
            require(entry.get('git_blob') == actual['git_blob'] and entry.get('sha256') == actual['sha256'],
                    'Original source differs from its provenance manifest')
            if 'bytes' in entry:
                require(entry['bytes'] == actual['bytes'], 'Original source size differs')
            require(isinstance(entry.get('source_commit'), str)
                    and re.fullmatch('[0-9a-f]{40}', entry['source_commit']),
                    'Original source commit is not pinned')
        observed = {name for name in files if name.startswith(prefix + '/source/')}
        require(observed == declared, 'Original-source manifest coverage is incomplete')
        counts[prefix] = len(declared)
    return counts


def verify_manifest(root=ROOT, expected_manifest_sha=None):
    raw = (root / MANIFEST_NAME).read_bytes()
    require(expected_manifest_sha is None or sha256(raw) == expected_manifest_sha,
            'Frozen manifest changed')
    manifest = parse_json(raw)
    files = manifest.get('files')
    require(isinstance(files, dict) and bool(files), 'Manifest files must be a nonempty mapping')
    for name, expected in files.items():
        safe_relative(name)
        require(isinstance(expected, dict) and set(expected) == {'bytes', 'sha256', 'git_blob'},
                'Unexpected manifest file identity')
        require(type(expected['bytes']) is int and expected['bytes'] >= 0, 'Invalid file size')
        require(isinstance(expected['sha256'], str) and re.fullmatch('[0-9a-f]{64}', expected['sha256']),
                'Invalid SHA256')
        require(isinstance(expected['git_blob'], str) and re.fullmatch('[0-9a-f]{40}', expected['git_blob']),
                'Invalid Git blob')
    actual = file_inventory(root)
    require(actual == files, 'Missing, extra, or changed packet file')
    commands, outputs = command_contract(manifest, files)
    sources = verify_source_archives(root, actual)
    return {'raw': raw, 'manifest': manifest, 'files': actual,
            'commands': commands, 'outputs': outputs,
            'source_archives': sources,
            'identity': {**file_identity(raw), 'file_count': len(actual)}}


def outside_packet(path):
    path = path.resolve()
    require(path != ROOT and ROOT not in path.parents, 'Evidence must be outside the frozen packet')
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
        return {'mode': 'local', 'checkout_sha': checkout, 'repository': None,
                'run_id': None, 'run_attempt': None, 'workflow_sha': None,
                'source_sha': checkout, 'local_run_is_not_github_execution': True}
    head = os.environ.get('GITHUB_SHA', '')
    workflow_sha = os.environ.get('UQCF_WORKFLOW_SHA') or os.environ.get('GITHUB_WORKFLOW_SHA', '')
    require(re.fullmatch('[0-9a-f]{40}', head), 'Invalid Actions source SHA')
    require(checkout == head == workflow_sha, 'Checkout/source/workflow SHA mismatch')
    if os.environ.get('GITHUB_WORKFLOW_SHA'):
        require(os.environ['GITHUB_WORKFLOW_SHA'] == head, 'Native workflow SHA mismatch')
    require(os.environ.get('GITHUB_REPOSITORY') == REPOSITORY, 'Unexpected repository')
    require(os.environ.get('GITHUB_EVENT_NAME') == 'push', 'Expected research-branch push')
    require(os.environ.get('GITHUB_REF') == 'refs/heads/' + BRANCH, 'Unexpected research branch')
    run, attempt = os.environ.get('GITHUB_RUN_ID', ''), os.environ.get('GITHUB_RUN_ATTEMPT', '')
    require(run.isdigit() and attempt.isdigit() and int(attempt) > 0, 'Invalid run identity')
    workflow_ref = os.environ.get('GITHUB_WORKFLOW_REF', '')
    require(workflow_ref == REPOSITORY + '/' + WORKFLOW + '@refs/heads/' + BRANCH,
            'Unexpected workflow ref')
    workflow_raw = (repo / WORKFLOW).read_bytes()
    require(git_output(repo, 'show', head + ':' + WORKFLOW) == workflow_raw,
            'Workflow bytes differ from checked-out source')
    return {'mode': 'github_actions', 'checkout_sha': checkout, 'source_sha': head,
            'workflow_sha': workflow_sha, 'workflow_ref': workflow_ref,
            'workflow_path': WORKFLOW, 'workflow_file': file_identity(workflow_raw),
            'repository': REPOSITORY, 'run_id': run, 'run_attempt': attempt,
            'event_name': 'push', 'ref': 'refs/heads/' + BRANCH}


def verify_committed_bytes(root, verified, identity):
    if identity['mode'] != 'github_actions':
        return
    repo = Path(git_output(root, 'rev-parse', '--show-toplevel').decode().strip()).resolve()
    relative = root.resolve().relative_to(repo).as_posix()
    for name in [MANIFEST_NAME, *sorted(verified['files'])]:
        require(git_output(repo, 'show', identity['source_sha'] + ':' + relative + '/' + name)
                == (root / name).read_bytes(), 'Uncommitted or substituted packet file')


def artifact_hashes(directory, receipt_name='verification.json'):
    result = {}
    for path in sorted(directory.rglob('*')):
        require(not path.is_symlink(), 'Artifact symlink is outside the evidence contract')
        if path.is_file() and path.relative_to(directory).as_posix() != receipt_name:
            result[path.relative_to(directory).as_posix()] = byte_identity(path.read_bytes())
    return result


def reproduce(out):
    require(sys.flags.optimize == 0, 'Assertions must remain enabled')
    out = outside_packet(out)
    require(not out.exists() or not any(out.iterdir()), 'Output directory must be empty')
    out.mkdir(parents=True, exist_ok=True)
    receipt = {'schema_version': 1, 'status': 'INCOMPLETE', 'commands': [], 'outputs': [],
        'scope': 'bounded native-example source admission and two-arm receipt diagnostic; not foundational-stack certification',
        'native_bridge_status': 'NOT_DERIVED'}
    try:
        verified = verify_manifest()
        identity = run_identity()
        verify_committed_bytes(ROOT, verified, identity)
        receipt.update({'run_identity': identity, 'science_manifest': verified['identity'],
                        'original_source_files_verified': verified['source_archives']})
        (out / 'science_manifest.json').write_bytes(verified['raw'])
        write_json(out / 'input_manifest.json', verified['files'])
        receipt['runtime'] = {'python': sys.version, 'dependencies': 'Python standard library only'}
        with tempfile.TemporaryDirectory(prefix='native-example-replay-') as temporary:
            work = Path(temporary) / 'packet'
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns('__pycache__'))
            for name in verified['outputs']:
                (work / name).unlink()
            for index, item in enumerate(verified['commands'], 1):
                stem = f'{index:02d}_' + item['script'].replace('/', '_').removesuffix('.py')
                env = dict(os.environ)
                env.pop('PYTHONOPTIMIZE', None)
                env['PYTHONDONTWRITEBYTECODE'] = '1'
                env['PYTHONHASHSEED'] = '0'
                timed_out = False
                try:
                    completed = subprocess.run([sys.executable, '-B', str(work / item['script']), *item['args']],
                        cwd=work, env=env, capture_output=True, timeout=120)
                    raw_stdout, raw_stderr, returncode = completed.stdout, completed.stderr, completed.returncode
                except subprocess.TimeoutExpired as exc:
                    timed_out = True
                    raw_stdout, raw_stderr, returncode = exc.stdout or b'', exc.stderr or b'', None
                stdout, stderr = 'logs/' + stem + '.stdout', 'logs/' + stem + '.stderr'
                for name, raw in ((stdout, raw_stdout), (stderr, raw_stderr)):
                    (out / name).parent.mkdir(parents=True, exist_ok=True)
                    (out / name).write_bytes(raw)
                receipt['commands'].append({**item, 'returncode': returncode,
                                            'timed_out': timed_out,
                                            'stdout': stdout, 'stderr': stderr})
                if item['stdout_path']:
                    target = work / item['stdout_path']
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(raw_stdout)
                # Preserve every declared output this command actually produced,
                # even on failure; stale committed outputs were deleted first.
                targets = item['generated_outputs'] + ([item['stdout_path']] if item['stdout_path'] else [])
                missing, changed = [], []
                for name in targets:
                    target = work / name
                    if not target.is_file():
                        missing.append(name)
                        continue
                    require(not target.is_symlink(), 'Generated output is a symlink')
                    actual = target.read_bytes()
                    expected = (ROOT / name).read_bytes()
                    destination = out / 'reproduced_outputs' / name
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(actual)
                    same = actual == expected
                    receipt['outputs'].append({'path': name, **byte_identity(actual),
                                               'byte_identical': same, 'freshly_generated': True})
                    if not same:
                        changed.append(name)
                receipt['commands'][-1]['missing_outputs'] = missing
                receipt['commands'][-1]['changed_outputs'] = changed
                require(not timed_out and returncode == 0, 'Replay command failed; see raw logs')
                require(not missing, 'Replay command did not regenerate every declared output')
                require(not changed, 'Deterministic result differs from frozen output')
            verify_manifest(work, verified['identity']['sha256'])
        after = verify_manifest(ROOT, verified['identity']['sha256'])
        require(after['files'] == verified['files'], 'Frozen packet changed during replay')
        require(run_identity() == identity, 'Execution identity changed during replay')
        receipt.update({'status': 'PASS', 'source_unchanged': True,
                        'all_declared_outputs_byte_identical': True})
        print('Native example admission verification PASS: ' + str(len(verified['commands'])) +
              ' commands; ' + str(len(verified['outputs'])) + ' outputs reproduced byte for byte.')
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
                         '); available raw evidence was retained.')


if __name__ == '__main__':
    main()
