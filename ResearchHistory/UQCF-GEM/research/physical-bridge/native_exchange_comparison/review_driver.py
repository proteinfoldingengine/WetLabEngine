"""Full-packet review of a freshly reproduced bounded paired exchange replay."""
import sys
sys.dont_write_bytecode = True
import argparse
import importlib
import os
from pathlib import Path

from audit_integrity import (ROOT, REL, HELPERS, identity, inspect_packet, outside_packet,
                             parse_json, require, write_json)

MODEL = 'gemini-3.1-pro-preview'
MAX_PROMPT_BYTES = 2_000_000


def artifact_identities(out):
    result = {}
    for path in sorted(out.rglob('*')):
        require(not path.is_symlink(), 'Artifact symlink is forbidden')
        if path.is_file() and path != out / 'manifest.json':
            result[path.relative_to(out).as_posix()] = identity(path.read_bytes())
    return result


def prompt_bytes(documents, infrastructure, integrity_raw, execution_raw):
    prompt = documents['REVIEW_PROMPT.txt'].decode('utf-8').encode('utf-8') + b'\n'
    all_inputs = {REL + '/' + name: raw for name, raw in documents.items()}
    require(not set(all_inputs) & set(infrastructure), 'Duplicate prompt input')
    all_inputs.update(infrastructure)
    all_inputs['SAME_RUN_EVIDENCE/integrity.json'] = integrity_raw
    all_inputs['SAME_RUN_EVIDENCE/reproduction.json'] = execution_raw
    for name, raw in sorted(all_inputs.items()):
        raw.decode('utf-8')
        digest = identity(raw)
        prompt += ('\nBEGIN EXACT FILE ' + name + '\nUTF8-BYTES ' + str(digest['bytes'])
                   + '\nSHA256 ' + digest['sha256'] + '\n').encode('utf-8')
        prompt += raw + b'\nEND EXACT FILE\n'
    require(len(prompt) <= MAX_PROMPT_BYTES, 'Complete prompt exceeds frozen byte limit; truncation forbidden')
    return prompt, {'files': {name: identity(raw) for name, raw in sorted(all_inputs.items())},
                    'omitted_files': [], 'prompt': identity(prompt), 'bounded_scientific_replay_in_scope': True}


def review(out, prepare_only=False):
    out = outside_packet(out)
    out.mkdir(parents=True, exist_ok=True)
    require(not any(out.iterdir()), 'Review evidence directory must be empty')
    manifest = {'status': 'INCOMPLETE', 'prepare_only': prepare_only,
                'fresh_bounded_replay_verified': False,
                'scientific_execution': False, 'full_stack_validation': False,
                'automatic_physical_promotion': False,
                'model_requested': None if prepare_only else MODEL, 'model_returned': None}
    try:
        report, documents, infrastructure, repo = inspect_packet()
        manifest.update({key: report[key] for key in
                         ('mode', 'github_execution', 'repository', 'source_sha', 'workflow_sha',
                          'run_id', 'run_attempt', 'original_source_commit', 'scope_commit')})
        if prepare_only:
            write_json(out / 'integrity.json', report)
        else:
            require(report['github_execution'], 'Model review is restricted to GitHub Actions')
            require(all(report[name] for name in ('original_source_tree_verified',
                        'committed_packet_verified', 'frozen_scope_verified',
                        'frozen_source_inventory_verified')), 'Required Actions integrity check missing')
            prior_raw = (out.parent / 'integrity' / 'integrity.json').read_bytes()
            require(parse_json(prior_raw) == report, 'Integrity receipt differs from current files or run')
            (out / 'integrity.json').write_bytes(prior_raw)
        execution_raw = (out.parent / 'execution/reproduction.json').read_bytes()
        execution = parse_json(execution_raw)
        require(execution.get('status') == 'PASS' and execution.get('all_result_bytes_equal') is True,
                'Fresh complete scientific replay missing')
        require(execution.get('scope_commit') == report['scope_commit']
                and execution.get('source_sha') == report['source_sha']
                and execution.get('workflow_sha') == report['workflow_sha']
                and execution.get('run_id') == report['run_id']
                and execution.get('run_attempt') == report['run_attempt'], 'Replay run identity mismatch')
        manifest['fresh_bounded_replay_verified'] = True
        prompt, inputs = prompt_bytes(documents, infrastructure, (out / 'integrity.json').read_bytes(), execution_raw)
        (out / 'prompt.txt').write_bytes(prompt)
        (out / 'packet_manifest.json').write_bytes(documents['manifest.json'])
        (out / 'source_manifest.json').write_bytes(documents['SOURCE_MANIFEST.json'])
        write_json(out / 'input_manifest.json', inputs)
        manifest['prompt'] = identity(prompt)
        manifest['source_file_count'] = report['source_file_count']
        manifest['packet_file_count'] = report['packet_file_count']
        write_json(out / 'manifest.json', manifest)
        if prepare_only:
            manifest['status'] = 'PREPARED_LOCAL_ONLY'
            print('Complete bounded-replay review prompt prepared; no credentials read or model call.')
            return
        helper_dir = (repo / '.github/scripts').resolve()
        sys.path.insert(0, str(helper_dir))
        helper = importlib.import_module('uqcf_preparability_review')
        guard = importlib.import_module('uqcf_preparability_integrity')
        for module, name in ((helper, 'uqcf_preparability_review.py'),
                             (guard, 'uqcf_preparability_integrity.py')):
            expected_path = helper_dir / name
            require(Path(module.__file__).resolve() == expected_path, 'Unexpected review helper import')
            require(identity(expected_path.read_bytes()) == HELPERS['.github/scripts/' + name],
                    'Review helper changed after integrity gate')
        require(helper.MODEL == MODEL, 'Review model changed')
        key = os.environ.get('GEMINI_API_KEY', '')
        require(bool(key), 'Actions review credential unavailable')
        raw = helper.call_model(out, key, prompt)
        answer, verdict, returned = helper.parse_response(raw)
        (out / 'review.txt').write_bytes(answer)
        write_json(out / 'verdict.json', verdict)
        manifest['model_returned'] = returned
        request = parse_json((out / 'request.json').read_bytes())
        require(request.get('contents') == [{'role': 'user', 'parts': [{'text': prompt.decode('utf-8')}]}],
                'Actual review request differs from complete frozen prompt')
        require(verdict.get('native_bridge_status') in ('DERIVED_FROM_SOURCES', 'NOT_DERIVED'),
                'Missing or invalid native bridge status')
        require(type(verdict.get('complete_native_example_qualified')) is bool,
                'Missing complete example admission decision')
        require(isinstance(verdict.get('constructive_analysis'), list) and verdict['constructive_analysis'],
                'Missing source-based constructive analysis')
        require(isinstance(verdict.get('next_native_obligation'), str) and verdict['next_native_obligation'].strip(),
                'Missing next native obligation')
        after, after_documents, after_infrastructure, _ = inspect_packet()
        require(after == report and after_documents == documents and after_infrastructure == infrastructure,
                'Reviewed input changed during review')
        helper.accepted(verdict)
        manifest['status'] = 'ACCEPTED'
        manifest['reviewed_native_bridge_status'] = verdict['native_bridge_status']
        manifest['reviewed_complete_native_example_qualified'] = verdict['complete_native_example_qualified']
        print('External bounded-replay review ACCEPTED; no automatic physical promotion.')
    except Exception as exc:
        write_json(out / 'failure.json', {'status': 'REVIEW_NOT_ACCEPTED_OR_INFRASTRUCTURE_FAILURE',
            'scientific_execution': False, 'error_type': type(exc).__name__,
            'http_status': getattr(exc, 'code', None)})
        raise SystemExit('Review incomplete or not accepted; sanitized evidence retained.')
    finally:
        manifest['artifacts'] = artifact_identities(out)
        write_json(out / 'manifest.json', manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--prepare-only', action='store_true')
    args = parser.parse_args()
    review(args.output_dir, args.prepare_only)


if __name__ == '__main__':
    main()

