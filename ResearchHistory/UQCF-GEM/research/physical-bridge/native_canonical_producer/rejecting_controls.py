#!/usr/bin/env python3
"""Exact-guard corruptions of the bounded canonical-producer evidence.

Every mutation is confined to a temporary copy of the checker, its frozen
inputs and the five scientific result documents. Only the independent checker
is imported. An unrelated exception never counts as a successful control.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
INPUTS = ('ORIGINAL.json', 'PACKED.json', 'PRESENTATION.json', 'FIXED_CONTROLS.json', 'TRACE.json')


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def compact(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n')


def get(value, parts):
    for part in parts:
        value = value[part]
    return value


def replace(file, path, value):
    return {'operation': 'replace', 'file': file, 'path': path, 'value': value}


def remove(file, path):
    return {'operation': 'remove', 'file': file, 'path': path}


def move(file, path, destination):
    return {'operation': 'move', 'file': file, 'path': path, 'destination': destination}


def append_bytes(file, suffix):
    return {'operation': 'append_bytes', 'file': file, 'suffix': suffix}


def cases(documents):
    """Select declared identities from baseline evidence, never native imports."""
    original, packed, presentation, fixed, trace = (documents[name] for name in INPUTS)
    o, p, v, f, t = INPUTS
    entry = original['document']['entries'][0]
    graph = entry['graph']
    graph_path = ['document', 'entries', 0, 'graph']
    norms_path = ['document', 'entries', 0, 'normalizations']
    qp = next(i for i, row in enumerate(graph['profiles']) if row['q'][0] == 3)
    pair_path = graph_path + ['profiles', qp, 'pairs']
    edge = next(i for i, mask in enumerate(graph['forward_moves']) if mask)
    witness = next(i for i, row in enumerate(packed['cases']) if row['start'] == [9, 3, 5])
    wi = packed['cases'][witness]['state_id']
    ni = next(i for i, row in enumerate(entry['normalizations']) if row['state'] == wi)
    loss = next(i for i, row in enumerate(packed['cases'][witness]['losses']) if row['step'] == 4)
    loss_path = ['cases', witness, 'losses', loss]
    receipt_path = loss_path + ['receipt']
    final_loss = len(packed['cases'][witness]['losses']) - 1
    nonpacked = next(row['state'] for row in entry['normalizations'] if row['q'] != 3)
    nonidentity = next(i for i, row in enumerate(presentation['comparisons']) if row['permutation'] != [0, 1, 2])
    quiet_nonidentity = next(i for i, row in enumerate(fixed['quiet_normalizations']) if row['permutation'] != [0, 1, 2])
    result = []

    def add(identifier, purpose, message, mutation):
        result.append({'id': identifier, 'purpose': purpose,
                       'expected_exception': 'VerificationError', 'expected_message': message,
                       'mutation': mutation})

    add('source_byte_identity', 'Harmless textual source alteration cannot retain an immutable original identity.',
        'original Git blob: source/demos/v16.43-star-fiber-classification/producer.py: exact value mismatch',
        append_bytes('source/demos/v16.43-star-fiber-classification/producer.py', '\n# isolated rejecting-control mutation\n'))
    add('manifest_immutable_identity', 'Equivalent parsed inventory cannot replace frozen manifest bytes.',
        'source manifest immutable identity', append_bytes('SOURCE_MANIFEST.json', '\n'))
    add('scope_immutable_identity', 'The prospective scope retains its exact committed bytes.',
        'prospective scope immutable identity', append_bytes('SCOPE.md', '\n'))
    add('prospective_knowledge_identity', 'The pre-execution prior-knowledge amendment must retain its committed bytes.',
        'prospective knowledge identity: PRIOR_KNOWLEDGE_UPDATE.md', append_bytes('PRIOR_KNOWLEDGE_UPDATE.md', '\n'))
    add('prior_comment_identity', 'The exact prior discussion evidence must remain available for the novelty boundary.',
        'prospective knowledge identity: reports/COMMENT_7636290569.json', append_bytes('reports/COMMENT_7636290569.json', '\n'))
    add('claimed_source_commit', 'Results must identify the actual immutable original source revision.',
        'original source provenance: exact value mismatch', replace(o, ['source_commit'], '0' * 40))
    add('claimed_pre_amendment_scope', 'Results must identify the final pre-execution knowledge pin.',
        'original scope provenance: exact value mismatch',
        replace(o, ['scope_commit'], '52a49611b3f43ec1910dcca659a309de1fda9825'))
    add('missing_admitted_state', 'The graph must contain every one of the 343 exact state identities.',
        'complete admitted state identities: exact value mismatch', remove(o, graph_path + ['states', 0]))
    add('same_count_duplicate_state', 'A repeated state cannot substitute for another admitted identity.',
        'complete admitted state identities: exact value mismatch',
        replace(o, graph_path + ['states', 0], graph['states'][1]))
    mask = graph['forward_moves'][edge]
    add('missing_primitive_edge', 'One omitted legal forward incidence invalidates complete graph coverage.',
        'complete primitive edges: exact value mismatch',
        replace(o, graph_path + ['forward_moves', edge], mask & (mask - 1)))
    add('wrong_profile_assignment', 'A graph state cannot borrow another cover class.',
        'state profile assignment: exact value mismatch',
        replace(o, graph_path + ['profile_ids', 0], (graph['profile_ids'][0] + 1) % 3))
    add('missing_component_pair', 'All fifteen distinct packed component pairs must be present.',
        'complete component-pair identities', remove(o, pair_path + [0]))
    add('same_count_duplicate_component_pair', 'Pair counts alone cannot establish component-pair identity coverage.',
        'component-pair indices: exact value mismatch',
        replace(o, pair_path + [0], graph['profiles'][qp]['pairs'][1]))
    add('wrong_component_representative', 'A legal pair may not be attributed to reversed component representatives.',
        'component representative endpoints: exact value mismatch',
        replace(o, pair_path + [0, 'endpoints'], list(reversed(graph['profiles'][qp]['pairs'][0]['endpoints']))))
    add('false_zero_barrier', 'Exact-profile isolation forces a nonzero scalar barrier.',
        'independent scalar barriers: exact value mismatch',
        replace(o, pair_path + [0, 'primary_bounds', 'B1'], [0, 0]))
    add('missing_normalization', 'Every admitted state must own one normalization record.',
        'complete normalization identities: exact value mismatch', remove(o, norms_path + [0]))
    add('same_count_duplicate_normalization', 'Duplicate normalization identities cannot replace missing inputs.',
        'complete normalization identities: exact value mismatch',
        replace(o, norms_path + [0], entry['normalizations'][1]))
    add('wrong_native_parent_profile', 'The normalizer target profile must come from its actual input state.',
        'normalization target profile: exact value mismatch', replace(o, norms_path + [ni, 'q'], 2))
    add('canonical_endpoint_replaced_by_start', 'A legal input state cannot replace the derived canonical endpoint.',
        'canonical normalization: canonical endpoint: exact value mismatch',
        replace(o, norms_path + [ni, 'path', len(entry['normalizations'][ni]['path']) - 1], wi))
    add('two_incidence_jump', 'Deleting an intermediate gain creates an illegal compound jump despite correct endpoints.',
        'single native incidence move', remove(o, norms_path + [ni, 'path', 1]))
    add('missing_packed_case', 'All six packed starts are required.',
        'complete packed path identities: exact value mismatch', remove(p, ['cases', 0]))
    add('same_count_duplicate_packed_case', 'A repeated packed start cannot stand in for a different permutation.',
        'complete packed path identities: exact value mismatch', replace(p, ['cases', 0], packed['cases'][1]))
    add('same_count_substituted_nonpacked_identity', 'An admitted nonpacked state cannot substitute for a packed identity.',
        'complete packed path identities: exact value mismatch', replace(p, ['cases', 0, 'state_id'], nonpacked))
    add('missing_authentic_loss', 'Loss coverage includes every deletion rather than only successful continuations.',
        'complete packed loss identities: exact value mismatch', remove(p, ['cases', witness, 'losses', 0]))
    add('wrong_receipt_source', 'Indexed source is part of the complete authentic occurrence.',
        'complete authentic loss receipt: exact value mismatch', replace(p, receipt_path + ['index'], 1))
    add('parent_q_substituted_for_receipt_tau', 'The retained parent target cannot replace the primitive pre-event cover.',
        'complete authentic loss receipt: exact value mismatch', replace(p, receipt_path + ['tau_before'], 3))
    add('authentic_strict_trigger_erased', 'The strict original loss must keep its authenticated trigger.',
        'complete authentic loss receipt: exact value mismatch', replace(p, receipt_path + ['trigger'], False))
    add('factor_forged_adoption', 'The standalone factor must adopt the exact occurrence post-state.',
        'factor exact adoption and stop: exact value mismatch',
        replace(p, loss_path + ['factor', 'after'], packed['cases'][witness]['losses'][loss]['receipt']['before']))
    add('terminal_loss_invented_continuation', 'A terminal authentic loss does not require another consumer.',
        'packed actual next consumer or stop: exact value mismatch',
        replace(p, ['cases', witness, 'losses', final_loss, 'next_move'], {'view': 0, 'node': 1, 'add': True}))
    add('missing_presentation_comparison', 'All six starts by six label permutations must be compared.',
        'presentation exact comparison coverage: exact value mismatch', remove(v, ['comparisons', 0]))
    add('same_count_duplicate_presentation', 'A repeated comparison cannot satisfy transported identity coverage.',
        'presentation exact comparison coverage: exact value mismatch',
        replace(v, ['comparisons', 0], presentation['comparisons'][1]))
    add('false_endpoint_covariance', 'Unequal indexed canonical endpoints cannot be labelled equivariant.',
        'presentation endpoint covariance: exact value mismatch',
        replace(v, ['comparisons', nonidentity, 'endpoint_equal'], True))
    add('false_path_covariance', 'A transported route cannot be declared equal to an unchanged indexed normalization.',
        'presentation path covariance: exact value mismatch',
        replace(v, ['comparisons', nonidentity, 'path_equal'], True))
    add('fixed_active_trigger_erased', 'The approved six-vertex active occurrence keeps its original trigger.',
        'fixed authentic active receipt: exact value mismatch', replace(f, ['receipts', 0, 'receipt', 'trigger'], False))
    add('fixed_quiet_source_replaced', 'The quiet occurrence cannot borrow the active event source.',
        'fixed authentic quiet receipt: exact value mismatch', replace(f, ['receipts', 1, 'receipt', 'index'], 2))
    add('fixed_receiver_relabelled', 'The tested receiver is part of the transported fixed fixture.',
        'fixed receiver_view: exact value mismatch', replace(f, ['receipts', 0, 'receiver_view'], 0))
    add('fixed_constructor_admission_forged', 'The original sufficient constructor must reject the actual fixed post-state.',
        'fixed structural exclusion: exact value mismatch', replace(f, ['construct_rejections', 0, 'classification', 'sc'], True))
    add('wrong_vertex_coordinate_map', 'The supplied representation isomorphism must preserve its declared vertex correspondence.',
        'fixed domain and coordinate transport: exact value mismatch', replace(f, ['vertex_map'], list(range(6))))
    add('quiet_palette_order_reset', 'Resetting numerical order after label transport changes the declared native context.',
        'quiet transported palette order: exact value mismatch',
        replace(f, ['quiet_normalizations', quiet_nonidentity, 'order'], [0, 1, 2]))
    add('quiet_occurrence_elided', 'A later route is not evidence unless it contains the exact approved quiet occurrence.',
        'quiet authentic event binding: exact value mismatch', replace(f, ['quiet_normalizations', 0, 'quiet_event_step'], None))
    add('quiet_receiver_change_erased', 'The first subsequent change must be located on the nominated receiver.',
        'quiet nominated receiver response: exact value mismatch', replace(f, ['quiet_normalizations', 0, 'first_receiver_change'], None))
    add('quiet_receiver_preservation_forged', 'Native continuation ownership cannot turn a changing receiver into a quiet one.',
        'quiet receiver preservation verdict: exact value mismatch', replace(f, ['quiet_normalizations', 0, 'receiver_quiet'], True))
    add('quiet_suffix_stop_forged', 'The suffix must remain nonempty after the authentic quiet event.',
        'quiet suffix termination verdict: exact value mismatch', replace(f, ['quiet_normalizations', 0, 'suffix_quiet'], True))
    trace_cases(documents, add)
    return result


def trace_cases(documents, add):
    """Change ownership, copying or chronology without altering scientific paths."""
    t = 'TRACE.json'
    trace = documents[t]
    calls = trace['calls']
    owner = next(i for i, row in enumerate(calls)
                 if row['role'] == 'state_normalization' and row['start'] == [9, 3, 5])
    call = calls[owner]
    events = call['events']
    event_path = ['calls', owner, 'events']
    first_write = next(i for i, event in enumerate(events) if event['kind'] == 'write')
    donors = [i for i, event in enumerate(events) if event['kind'] == 'donor_selected']
    require(len(donors) == 2, 'The declared canonical witness has two donor selections')
    ni = next(i for i, row in enumerate(trace['normalizations']) if row['start'] == [9, 3, 5])
    add('missing_native_proof_call', 'The trace must cover all fifteen pair-owned and six normalization-owned calls.',
        'trace complete native call identities: exact value mismatch', remove(t, ['calls', 0]))
    add('same_count_duplicate_native_call', 'Repeated call tokens cannot satisfy exact original call coverage.',
        'trace complete native call identities: exact value mismatch', replace(t, ['calls', 0], calls[1]))
    add('pair_construction_relabelled_normalization', 'A graph pair certificate cannot be presented as normalization ownership.',
        'trace native call role: exact value mismatch', replace(t, ['calls', 0, 'role'], 'state_normalization'))
    add('native_caller_relabelled_as_harness', 'The witnessed continuation must belong to its actual original caller.',
        'trace authentic caller provenance: exact value mismatch', replace(t, ['calls', owner, 'caller', 'file'], 'primary.py'))
    add('producer_ownership_chain_broken', 'Matching immediate caller is insufficient when the enclosing producer is misidentified.',
        'trace original producer ownership chain: exact value mismatch',
        replace(t, ['calls', owner, 'native_call_chain', 1, 'function'], 'run'))
    add('input_working_alias_forged', 'The local adopted list must remain distinct from its unchanged caller input.',
        'trace distinct input and adopted working object', replace(t, ['calls', owner, 'working_token'], call['input_token']))
    add('snapshot_working_alias_forged', 'A copied path snapshot cannot share the mutable working-list identity.',
        'trace copied snapshot and working object separation',
        replace(t, ['calls', owner, 'snapshot_tokens', 0], call['working_token']))
    add('working_copy_creation_forged', 'The observer must identify an actual copy rather than invented in-place adoption.',
        'trace adopted working-object creation: exact value mismatch',
        replace(t, event_path + [0, 'same_object'], True))
    add('later_donor_reads_unadopted_input', 'The second donor selection must read the changed full working state.',
        'trace state-derived next donor selection: exact value mismatch',
        replace(t, event_path + [donors[1], 'state'], call['start']))
    add('write_owned_by_input_instead_of_working_copy', 'An incidence write must retain the same adopted working-list owner.',
        'trace native writes and same working-object adoption: exact value mismatch',
        replace(t, event_path + [first_write, 'working_token'], call['input_token']))
    add('terminal_working_adoption_forged', 'The completed consumer must return the independently reconstructed adopted endpoint.',
        'trace terminal adoption and return: exact value mismatch',
        replace(t, event_path + [len(events) - 1, 'working_state'], call['start']))
    add('next_consumer_before_preceding_loss_adoption', 'Correct event subsequences do not permit the later read to precede the source loss.',
        'trace chronological consumer ordering: exact value mismatch',
        move(t, event_path + [donors[1]], event_path + [donors[1] - 1]))
    add('normalization_bound_to_pair_certificate', 'The outer normalization must consume its own original proof call.',
        'trace producer-normalizer-consumer binding: exact value mismatch',
        replace(t, ['normalizations', ni, 'proof_call_id'], 1))


def apply_mutation(packet, baseline, mutation):
    file = mutation['file']
    is_result = file in INPUTS
    path = packet / 'results' / file if is_result else packet / file
    record = copy.deepcopy(mutation)
    if mutation['operation'] == 'append_bytes':
        before = path.read_bytes()
        after = before + mutation['suffix'].encode()
        require(after != before, 'A byte mutation must change its target')
        path.write_bytes(after)
        record.update({'before_sha256': sha256(before), 'after_sha256': sha256(after)})
        return record
    require(is_result, 'JSON mutation must name a scientific input')
    document = json.loads(baseline[file])
    parts = mutation['path']
    parent = get(document, parts[:-1])
    before = copy.deepcopy(parent[parts[-1]])
    if mutation['operation'] == 'replace':
        require(compact(before) != compact(mutation['value']), 'A replacement must change its target')
        parent[parts[-1]] = copy.deepcopy(mutation['value'])
    elif mutation['operation'] == 'remove':
        del parent[parts[-1]]
    elif mutation['operation'] == 'move':
        destination = mutation['destination']
        require(parts[:-1] == destination[:-1] and isinstance(parent, list), 'A move stays in one event array')
        require(parts[-1] != destination[-1], 'An event move must change its position')
        item = parent.pop(parts[-1])
        parent.insert(destination[-1], item)
    else:
        raise AssertionError('Unknown mutation operation')
    record['before'] = before
    write_json(path, document)
    return record


def run(results):
    results = results.resolve()
    baseline = {name: (results / name).read_bytes() for name in INPUTS}
    documents = {name: json.loads(raw) for name, raw in baseline.items()}
    checker_raw = (ROOT / 'independent_verify.py').read_bytes()
    mutations = cases(documents)
    require(len({row['id'] for row in mutations}) == len(mutations), 'Control identities must be unique')
    records = []
    with tempfile.TemporaryDirectory(prefix='canonical_producer_rejection_') as tmp:
        packet = Path(tmp) / 'packet'
        packet.mkdir()
        # Include frozen knowledge inputs and original files; copied primary
        # files, if present, are data and are never imported or executed.
        for source in ROOT.iterdir():
            if source.is_file():
                shutil.copyfile(source, packet / source.name)
        for directory in ('source', 'reports'):
            shutil.copytree(ROOT / directory, packet / directory)
        result_copy = packet / 'results'
        result_copy.mkdir()
        for name, raw in baseline.items():
            (result_copy / name).write_bytes(raw)
        spec = importlib.util.spec_from_file_location('isolated_canonical_producer_verifier', packet / 'independent_verify.py')
        verifier = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verifier)
        verified = verifier.verify_directory(result_copy)
        require(verified['status'] == 'PASS', 'Unmutated independent baseline must pass')
        for definition in mutations:
            file = definition['mutation']['file']
            target = result_copy / file if file in INPUTS else packet / file
            original_bytes = target.read_bytes()
            observed = None
            patch = None
            try:
                patch = apply_mutation(packet, baseline, definition['mutation'])
                try:
                    verifier.verify_directory(result_copy)
                except Exception as exc:
                    observed = {'type': type(exc).__name__, 'message': str(exc)}
            finally:
                target.write_bytes(original_bytes)
            expected = {'type': definition['expected_exception'], 'message': definition['expected_message']}
            records.append({'id': definition['id'], 'purpose': definition['purpose'], 'mutation': patch,
                            'expected_rejection': expected, 'actual_rejection': observed,
                            'rejected_by_intended_guard': observed == expected})
        restored = verifier.verify_directory(result_copy)
        require(restored == verified, 'All mutations must restore the exact independent baseline')
    require(all((results / name).read_bytes() == raw for name, raw in baseline.items()),
            'The actual scientific input bytes changed during isolated controls')
    require((ROOT / 'independent_verify.py').read_bytes() == checker_raw,
            'The actual independent checker changed during controls')
    passed = all(row['rejected_by_intended_guard'] for row in records)
    report = {'schema': 'canonical-producer-rejecting-controls-v1', 'status': 'PASS' if passed else 'FAIL',
              'source_commit': verified['source_commit'], 'scope_commit': verified['scope_commit'],
              'source_manifest_sha256': verified['source_manifest_sha256'],
              'checker_sha256': sha256(checker_raw), 'input_sha256': verified['input_sha256'],
              'baseline_status': verified['status'], 'restored_baseline_identical': True,
              'controls': records, 'control_count': len(records),
              'rejected_by_intended_guard_count': sum(row['rejected_by_intended_guard'] for row in records),
              'distinct_exact_rejection_messages': len({row['expected_rejection']['message'] for row in records}),
              'method': {'api': 'independent_verify.verify_directory(path)', 'primary_imported': False,
                         'original_scientific_modules_imported': False, 'source_mutations_isolated': True,
                         'accepts_unexpected_exception_as_success': False,
                         'execution_timestamps_or_temporary_paths_recorded': False}}
    write_json(results / 'REJECTING_CONTROLS.json', report)
    require(passed, 'At least one adversarial control did not reach its intended semantic guard')
    print(compact({'status': report['status'], 'control_count': len(records),
                   'rejected_by_intended_guard_count': report['rejected_by_intended_guard_count'],
                   'distinct_exact_rejection_messages': report['distinct_exact_rejection_messages']}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results', type=Path, required=True)
    run(parser.parse_args().results)
