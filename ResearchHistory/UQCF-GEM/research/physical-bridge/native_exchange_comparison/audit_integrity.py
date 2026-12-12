"""Publication integrity for the bounded paired native exchange replay."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

ROOT = Path(__file__).resolve().parent
REL = 'ResearchHistory/UQCF-GEM/research/physical-bridge/native_exchange_comparison'
REPOSITORY = 'proteinfoldingengine/WetLabEngine'
BRANCH = 'research/native-exchange-comparison-20261212'
WORKFLOW = '.github/workflows/uqcf-native-exchange-comparison.yml'
SOURCE_COMMIT = '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8'
SCOPE_COMMIT = '7a388f289061d52cad07387a333d549d65161fd9'
SOURCE_BASE = 'ResearchHistory/UQCF-GEM/'
HELPERS = {
    '.github/scripts/uqcf_preparability_review.py': {
        'bytes': 9903,
        'sha256': '5df876c5f878f069b4b1bcc31b0d7d0d651ab07feb8ef9b30f4613f06543e6a1',
        'git_blob': '4c8029da503ed57f404e4424ecc243eb3c609347'},
    '.github/scripts/uqcf_preparability_integrity.py': {
        'bytes': 8570,
        'sha256': '4698601ef060de2bca10331f3f05fd35d01d4b7bee0336d309985195e306f18b',
        'git_blob': '50b1043cda14b18b962f7930cf6a4391067a2a96'},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def identity(raw):
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def parse_json(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, 'Duplicate JSON key')
            result[key] = value
        return result
    return json.loads(raw, object_pairs_hook=unique)


def safe_path(value):
    require(isinstance(value, str) and value and '\\' not in value and '\0' not in value,
            'Invalid path')
    path = PurePosixPath(value)
    require(not path.is_absolute() and all(part not in ('', '.', '..') for part in value.split('/'))
            and str(path) == value, 'Unsafe or noncanonical path')
    return value


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n', encoding='utf-8')


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], stderr=subprocess.PIPE)


def repository_root(root):
    root = root.resolve()
    for candidate in root.parents:
        if all((candidate / name).is_file() for name in HELPERS):
            require(candidate / REL == root, 'Packet must occupy its declared repository path')
            return candidate
    raise ValueError('Cannot locate unchanged review helpers')


def run_identity(repo):
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        return {'mode': 'local', 'github_execution': False, 'repository': REPOSITORY,
                'source_sha': None, 'workflow_sha': None, 'run_id': None, 'run_attempt': None}
    head = os.environ.get('GITHUB_SHA', '')
    workflow = os.environ.get('UQCF_WORKFLOW_SHA', '')
    require(re.fullmatch(r'[a-f0-9]{40}', head) is not None and workflow == head,
            'Invalid or inconsistent source/workflow SHA')
    require(git(repo, 'rev-parse', 'HEAD').decode().strip() == head, 'Checkout SHA mismatch')
    require(os.environ.get('GITHUB_REPOSITORY') == REPOSITORY, 'Unexpected repository')
    require(os.environ.get('GITHUB_EVENT_NAME') == 'push', 'Review must be a branch push run')
    require(os.environ.get('GITHUB_REF') == 'refs/heads/' + BRANCH, 'Unexpected branch')
    require(os.environ.get('GITHUB_WORKFLOW_REF') == REPOSITORY + '/' + WORKFLOW + '@refs/heads/' + BRANCH,
            'Unexpected workflow reference')
    run, attempt = os.environ.get('GITHUB_RUN_ID', ''), os.environ.get('GITHUB_RUN_ATTEMPT', '')
    require(run.isdigit() and int(run) > 0 and attempt.isdigit() and int(attempt) > 0,
            'Invalid run identity')
    return {'mode': 'github_actions', 'github_execution': True, 'repository': REPOSITORY,
            'source_sha': head, 'workflow_sha': workflow, 'run_id': run, 'run_attempt': attempt}


def inspect_packet(root=ROOT):
    root = root.resolve()
    repo = repository_root(root)
    run = run_identity(repo)
    require(not (root / 'manifest.json').is_symlink(), 'Manifest symlink is forbidden')
    manifest_raw = (root / 'manifest.json').read_bytes()
    manifest = parse_json(manifest_raw)
    require(isinstance(manifest, dict) and type(manifest.get('schema_version')) is int
            and manifest['schema_version'] == 1, 'Unsupported packet manifest')
    require(manifest.get('source_commit') == SOURCE_COMMIT, 'Wrong source snapshot')
    require(manifest.get('scope_commit') == SCOPE_COMMIT, 'Wrong frozen scope commit')
    expected = manifest.get('files')
    require(isinstance(expected, dict) and expected, 'Empty or invalid packet inventory')
    require('manifest.json' not in expected, 'Manifest must exclude itself')
    documents = {}
    for path in sorted(root.rglob('*')):
        require(not path.is_symlink(), 'Packet symlink is forbidden')
        if path.is_file():
            name = safe_path(path.relative_to(root).as_posix())
            documents[name] = path.read_bytes()
        else:
            require(path.is_dir(), 'Unexpected packet file type')
    require(set(documents) == set(expected) | {'manifest.json'}, 'Packet file membership mismatch')
    required = {'README.md', 'SCOPE.md', 'SOURCE_MANIFEST.json', 'REVIEW_PROMPT.txt',
                'audit_integrity.py', 'review_driver.py', 'primary.py', 'independent_verify.py',
                'rejecting_controls.py', 'execution_driver.py', 'CONSTRUCTION.md', 'SCHEMA.md',
                'PRIOR_KNOWLEDGE.md'}
    require(required <= set(expected), 'Required packet file missing')
    for name, record in expected.items():
        safe_path(name)
        require(isinstance(record, dict) and set(record) == {'bytes', 'sha256', 'git_blob'}
                and type(record.get('bytes')) is int, 'Invalid manifest file identity')
        require(identity(documents[name]) == record, 'Packet file bytes differ from manifest: ' + name)
    source_manifest = parse_json(documents['SOURCE_MANIFEST.json'])
    require(isinstance(source_manifest, dict) and source_manifest.get('source_commit') == SOURCE_COMMIT
            and source_manifest.get('repository') == REPOSITORY and source_manifest.get('schema') == 1,
            'Invalid source manifest snapshot')
    records = source_manifest.get('files')
    require(isinstance(records, list) and records, 'Invalid source inventory')
    sources, originals = {}, {}
    for record in records:
        require(isinstance(record, dict), 'Invalid source record')
        name, original = safe_path(record['path']), safe_path(record['original_path'])
        require(original.startswith(SOURCE_BASE), 'Source outside approved original tree')
        require(name == 'source/' + original, 'Source copy path mismatch')
        require(name not in sources and original not in originals, 'Duplicate source identity')
        require(record.get('original_url') == 'https://github.com/' + REPOSITORY + '/blob/' + SOURCE_COMMIT + '/' + original,
                'Original source URL identity mismatch')
        require(name in documents, 'Missing original source copy')
        expected_identity = {'bytes': record['bytes'], 'sha256': record['sha256'],
                             'git_blob': record['git_blob_sha1']}
        require(type(record.get('bytes')) is int and identity(documents[name]) == expected_identity,
                'Original source identity mismatch: ' + name)
        sources[name] = {'original_path': original, **expected_identity}
        originals[original] = record['git_blob_sha1']
    require(set(sources) == {name for name in documents if name.startswith('source/')},
            'Source directory membership mismatch')
    infrastructure = {}
    for name, expected_identity in HELPERS.items():
        require(not (repo / name).is_symlink(), 'Helper symlink is forbidden')
        raw = (repo / name).read_bytes()
        require(identity(raw) == expected_identity, 'Unchanged client/helper identity mismatch')
        infrastructure[name] = raw
    require(not (repo / WORKFLOW).is_symlink(), 'Workflow symlink is forbidden')
    infrastructure[WORKFLOW] = (repo / WORKFLOW).read_bytes()
    if run['github_execution']:
        for name, raw in documents.items():
            require(git(repo, 'show', run['source_sha'] + ':' + REL + '/' + name) == raw,
                    'Packet differs from executing commit: ' + name)
        for name, raw in infrastructure.items():
            require(git(repo, 'show', run['source_sha'] + ':' + name) == raw,
                    'Infrastructure differs from executing commit: ' + name)
        require(git(repo, 'rev-parse', SOURCE_COMMIT + '^{commit}').decode().strip() == SOURCE_COMMIT,
                'Original source commit unavailable')
        tree_raw = git(repo, 'ls-tree', '-r', '-z', SOURCE_COMMIT, '--', *sorted(originals))
        tree = {}
        for row in tree_raw.split(b'\0'):
            if not row:
                continue
            metadata, name = row.split(b'\t', 1)
            mode, kind, blob = metadata.decode('ascii').split()
            require(kind == 'blob' and mode in ('100644', '100755'), 'Invalid original source type')
            name = name.decode('utf-8')
            require(name not in tree, 'Duplicate source Git tree entry')
            tree[name] = blob
        require(tree == originals, 'Original source identities differ from pinned Git tree')
        for name in sorted({'SCOPE.md', 'SOURCE_MANIFEST.json', 'PRIOR_KNOWLEDGE.md',
                            'CONSTRUCTION.md', 'SCHEMA.md'} | {n for n in documents if n.startswith('reports/')}):
            require(git(repo, 'show', SCOPE_COMMIT + ':' + REL + '/' + name) == documents[name],
                    'Frozen scope or source inventory changed: ' + name)
    report = {
        'status': 'PASS', 'kind': 'publication and original-source integrity',
        'scientific_execution': False, 'full_stack_validation': False,
        'automatic_physical_promotion': False, **run,
        'original_source_commit': SOURCE_COMMIT, 'scope_commit': SCOPE_COMMIT,
        'original_source_tree_verified': run['github_execution'],
        'committed_packet_verified': run['github_execution'],
        'frozen_scope_verified': run['github_execution'],
        'frozen_source_inventory_verified': run['github_execution'],
        'packet_file_count': len(documents), 'source_file_count': len(sources),
        'packet_manifest': identity(manifest_raw),
        'source_manifest': identity(documents['SOURCE_MANIFEST.json']),
        'scope': identity(documents['SCOPE.md']),
        'files': {name: identity(raw) for name, raw in sorted(documents.items())},
        'source_files': sources,
        'infrastructure': {name: identity(raw) for name, raw in sorted(infrastructure.items())},
    }
    return report, documents, infrastructure, repo


def outside_packet(out, root=ROOT):
    out = out.resolve()
    require(not out.is_relative_to(root.resolve()), 'Evidence must be outside the frozen packet')
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    out = outside_packet(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    require(not any(out.iterdir()), 'Evidence directory must be empty')
    try:
        report, _, _, _ = inspect_packet()
        write_json(out / 'integrity.json', report)
        print('Static integrity PASS; %s source files; no scientific execution.' % report['source_file_count'])
    except Exception as exc:
        write_json(out / 'failure.json', {'status': 'FAIL', 'scientific_execution': False,
                                        'error_type': type(exc).__name__})
        raise SystemExit('Static integrity failed; sanitized evidence retained.')


if __name__ == '__main__':
    main()

