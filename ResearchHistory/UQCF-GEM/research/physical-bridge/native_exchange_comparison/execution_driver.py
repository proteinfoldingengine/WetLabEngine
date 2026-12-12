"""Freshly reproduce the entire frozen paired-exchange result set and compare exact bytes."""
import sys
sys.dont_write_bytecode = True
import argparse
import os
from pathlib import Path
import subprocess
import time

from audit_integrity import (ROOT, identity, inspect_packet, outside_packet,
                             parse_json, require, write_json)


def execute(out):
    out = outside_packet(out)
    out.mkdir(parents=True, exist_ok=True)
    require(not any(out.iterdir()), 'Execution directory must be empty')
    report = {'status': 'INCOMPLETE', 'scientific_execution': True,
              'full_stack_validation': False, 'automatic_physical_promotion': False,
              'all_result_bytes_equal': False, 'timeout_seconds': 120, 'steps': []}
    try:
        integrity, documents, _, _ = inspect_packet()
        report.update({key: integrity[key] for key in ('mode', 'github_execution', 'repository',
            'source_sha', 'workflow_sha', 'run_id', 'run_attempt', 'original_source_commit', 'scope_commit')})
        wanted = {name.split('/', 1)[1]: raw for name, raw in documents.items() if name.startswith('results/')}
        declared = parse_json(documents['manifest.json']).get('result_files')
        require(isinstance(declared, list) and len(declared) == len(set(declared))
                and set(declared) == {'PACKET.json', 'VERIFICATION.json', 'CONTROLS.json'}
                and set(wanted) == set(declared), 'Frozen deterministic result-set identity')
        reproduction = out / 'reproduced'
        commands = [('primary', [sys.executable, str(ROOT / 'primary.py'), '--output-dir', str(reproduction)]),
                    ('independent', [sys.executable, str(ROOT / 'independent_verify.py'), '--results', str(reproduction)]),
                    ('rejecting_controls', [sys.executable, str(ROOT / 'rejecting_controls.py'), '--results', str(reproduction)])]
        deadline = time.monotonic() + 120
        for name, command in commands:
            remaining = deadline - time.monotonic()
            require(remaining > 0, 'Bounded scientific resource limit exhausted')
            try:
                result = subprocess.run(command, capture_output=True, timeout=remaining,
                                        env={**os.environ, 'PYTHONHASHSEED': '0', 'PYTHONDONTWRITEBYTECODE': '1'})
            except subprocess.TimeoutExpired as exc:
                stdout, stderr = exc.stdout or b'', exc.stderr or b''
                (out / (name + '.stdout.log')).write_bytes(stdout)
                (out / (name + '.stderr.log')).write_bytes(stderr)
                report['steps'].append({'name': name, 'timed_out': True,
                    'stdout': identity(stdout), 'stderr': identity(stderr)})
                raise
            (out / (name + '.stdout.log')).write_bytes(result.stdout)
            (out / (name + '.stderr.log')).write_bytes(result.stderr)
            report['steps'].append({'name': name, 'exit_code': result.returncode,
                'stdout': identity(result.stdout), 'stderr': identity(result.stderr)})
            require(result.returncode == 0, 'Scientific step failed: ' + name)
        entries = list(reproduction.iterdir())
        require(all(not p.is_symlink() and p.is_file() for p in entries),
                'Fresh results contain a nested, linked, or nonregular entry')
        actual = {p.name: p.read_bytes() for p in entries}
        require(set(actual) == set(wanted), 'Fresh result-set membership mismatch')
        report['results'] = {name: {'committed': identity(wanted[name]), 'fresh': identity(actual[name]),
                                    'exact_bytes_equal': actual[name] == wanted[name]} for name in sorted(wanted)}
        require(all(row['exact_bytes_equal'] for row in report['results'].values()),
                'Fresh deterministic result bytes differ from committed results')
        after, after_documents, _, _ = inspect_packet()
        require(after == integrity and after_documents == documents, 'Frozen packet changed during execution')
        report['all_result_bytes_equal'] = True
        report['status'] = 'PASS'
        print('Paired original-API replay, independent reconstruction, rejecting controls, and all three byte comparisons PASS.')
    except Exception as exc:
        report.update({'status': 'FAIL', 'error_type': type(exc).__name__, 'error': str(exc)})
        raise
    finally:
        write_json(out / 'reproduction.json', report)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    execute(parser.parse_args().output_dir)

