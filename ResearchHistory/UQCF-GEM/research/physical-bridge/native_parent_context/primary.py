"""Bounded original-source replay. No replacement native dynamics are defined here."""
import sys
sys.dont_write_bytecode = True
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_COMMIT = '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8'
SCOPE_COMMIT = '498137240ec2ee525bacf4093a9ff6c5e370e4f3'
FROZEN = {'SCOPE.md': 'f3025dc3e2188bda97ef5b0b70a76421838b89ac24f6d114f3d041c019624832',
          'SOURCE_MANIFEST.json': 'b18467c2f89e999fe3ef708c18252fe2faef06a9e3e679224a8663fa58c1219e'}
P = [-1, 0, 0, 0]


def require(value, message):
    if not value:
        raise ValueError(message)


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def write_json(path, value):
    path.write_text(encoded(value) + '\n', encoding='utf-8')


def verify_sources():
    for name, expected in FROZEN.items():
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected,
                'Frozen input changed: ' + name)
    data = json.loads((ROOT / 'SOURCE_MANIFEST.json').read_text())
    require(data['source_commit'] == SOURCE_COMMIT, 'Original source commit')
    seen = set()
    for row in data['files']:
        path = Path(row['file'])
        require(not path.is_absolute() and '..' not in path.parts and path.parts[0] == 'source',
                'Unsafe source path')
        require(row['original_path'].startswith('ResearchHistory/UQCF-GEM/demos/'), 'Original path')
        require(row['file'] == 'source/' + row['original_path'].split('/demos/', 1)[1],
                'Source transport identity')
        require(row['original_path'] not in seen, 'Duplicate original')
        seen.add(row['original_path'])
        raw = (ROOT / path).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        require(row['source_commit'] == SOURCE_COMMIT and len(raw) == row['bytes']
                and hashlib.sha256(raw).hexdigest() == row['sha256'] and blob == row['git_blob'],
                'Original source bytes: ' + row['file'])
    require(len(seen) == 59, 'Complete frozen source inventory')


def module(name, relative):
    path = ROOT / 'source' / relative
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    require(Path(result.__file__).resolve() == path.resolve(), 'Unexpected source import')
    return result


def view_state(supports, k=3):
    return [1 + sum(1 << (i + 1) for i, mask in enumerate(supports) if mask >> j & 1)
            for j in range(k)]


def explicit_views(state, n):
    return [[i for i in range(n) if mask >> i & 1] for mask in state]


def change(before, after):
    moves = [(j, v, 'gain' if y >> v & 1 else 'loss')
             for j, (x, y) in enumerate(zip(before, after))
             for v in range(max(x.bit_length(), y.bit_length())) if (x ^ y) >> v & 1]
    require(len(moves) == 1, 'Expected exactly one incidence move')
    j, v, direction = moves[0]
    return {'view': j, 'node': v, 'direction': direction}


def losses(atomic, parents, proof):
    rows = []
    states = proof['states']
    for edit, (before, after) in enumerate(zip(states, states[1:]), 1):
        event = change(before, after)
        if event['direction'] == 'loss':
            receipt = atomic.atomic(parents, explicit_views(before, len(parents)),
                                    event['view'], event['node'])
            require(receipt['after'] == explicit_views(after, len(parents)), 'Accepted loss adoption')
            rows.append({'edit': edit, 'receipt': receipt})
    return rows


def case_id(r, initial, target):
    return encoded([r, list(initial), list(target)])


def make_case(construct, check, atomic, initial, target, r, permutation=None):
    initial, target = list(initial), list(target)
    a, b = view_state(initial), view_state(target)
    proof = construct.build(P, 3, [r, 0, 0, 0], a, b)
    check.path_states(P, 3, [r, 0, 0, 0], a, b, proof)
    result = {'id': case_id(r, initial, target), 'initial_supports': initial,
              'target_supports': target, 'r': r, 'proof': proof,
              'losses': losses(atomic, P, proof)}
    if permutation is not None:
        result['permutation'] = list(permutation)
    return result


def permuted_supports(values, permutation):
    return [sum(1 << permutation[j] for j in range(3) if mask >> j & 1) for mask in values]


def permuted_views(values, permutation):
    result = [None] * len(values)
    for old, new in enumerate(permutation):
        result[new] = values[old]
    return result


class Observer:
    """Read-only trace. Records frames; never modifies the native computation."""
    def __init__(self, construct):
        self.filename = str(Path(construct.__file__).resolve())
        self.events = []
        self.full_states = {}
        source_lines = Path(self.filename).read_text().splitlines()
        self.selection_line = next(i for i, line in enumerate(source_lines, 1)
                                   if line.strip() == 'recolor(i,goal[i])')

    def trace(self, frame, event, arg):
        if str(Path(frame.f_code.co_filename).resolve()) != self.filename:
            return None
        name, values = frame.f_code.co_name, frame.f_locals
        if name == 'build':
            if event == 'call':
                self.events.append({'kind': 'build_call', 'caller': frame.f_back.f_code.co_name,
                    'caller_file': Path(frame.f_back.f_code.co_filename).name,
                    **{key: list(values[key]) if key in ('p', 'q', 'a', 'b') else values[key]
                       for key in ('p', 'k', 'q', 'a', 'b')}})
            if event == 'line' and 'M' in values:
                current = list(values['M'])
                if self.full_states.get(id(frame)) != current:
                    self.events.append({'kind': 'full_state_snapshot', 'support': current})
                    self.full_states[id(frame)] = current
            if event == 'return':
                self.events.append({'kind': 'build_return', 'state_count': len(arg['states'])})
        elif name == 'local_path':
            if event == 'call':
                self.events.append({'kind': 'local_call', 'initial': list(values['initial']),
                    'target': list(values['target']), 'k': values['k'], 'r': values['r']})
            if event == 'line' and frame.f_lineno == self.selection_line:
                used = sorted(values['used'])
                self.events.append({'kind': 'goal_selection', 'current': list(values['current']),
                    'goal': list(values['goal']), 'r': values['r'], 'used': used,
                    'missing': sorted(values['missing']) if len(used) == values['r'] - 1 else None,
                    'position': values['i'], 'new': values['goal'][values['i']],
                    'path_length': len(values['path'])})
            if event == 'return':
                self.events.append({'kind': 'local_return', 'path': [list(x) for x in arg]})
        elif name == 'recolor' and event in ('call', 'return'):
            parent = frame.f_back
            self.events.append({'kind': 'recolor_' + event,
                'caller_line': parent.f_lineno, 'current': list(values['current']),
                'position': values['i'], 'new': values['new'], 'path_length': len(values['path'])})
        return self.trace

    def run(self, function, *args):
        require(sys.gettrace() is None, 'Existing trace observer')
        try:
            sys.settrace(self.trace)
            result = function(*args)
        finally:
            sys.settrace(None)
        return result


def expected_failure(function, *args):
    try:
        function(*args)
    except ValueError as exc:
        return {'type': type(exc).__name__, 'message': str(exc)}
    raise ValueError('Required rejecting control unexpectedly succeeded')


def run(output):
    verify_sources()
    output = output.resolve()
    require(output != ROOT and ROOT not in output.parents or output == ROOT / 'results',
            'Output must be the results directory or outside packet')
    output.mkdir(parents=True, exist_ok=True)
    require(not any(output.iterdir()), 'Results directory must be empty')
    atomic = module('native_atomic26', 'v16.26-consistency-increment-law/engine.py')
    producer = module('native_producer37', 'v16.37-certified-closure/producer.py')
    verifier = module('native_verifier37', 'v16.37-certified-closure/verifier.py')
    construct = module('construct', 'v16.39-theorem-validation/construct.py')
    check = module('check', 'v16.39-theorem-validation/check.py')
    campaign = module('native_campaign39', 'v16.39-theorem-validation/campaign.py')

    base = producer.produce(bound=3)
    base_verification = verifier.verify(base, bound=3)
    observer = Observer(construct)
    construction = observer.run(campaign.produce, base)
    campaign_verification = campaign.verify(base, construction)
    require(campaign.produce(base) == construction, 'Tracing altered original campaign result')
    write_json(output / 'ORIGINAL_BASE.json', base)
    write_json(output / 'ORIGINAL_CAMPAIGN.json', construction)
    observations = [{'name': 'original_bound3_campaign', 'events': observer.events}]

    endpoints = sorted(x for x in itertools.product((1, 2, 4), repeat=3) if len(set(x)) == 2)
    cases = [make_case(construct, check, atomic, a, b, 2) for a in endpoints for b in endpoints]
    by_id = {row['id']: row for row in cases}
    stop_cases = []
    comparisons = []
    for permutation in itertools.permutations(range(3)):
        initial = permuted_supports([1, 2, 2], permutation)
        goals = [('node3', permuted_supports([2, 2, 1], permutation)),
                 ('node2', permuted_supports([2, 1, 2], permutation))]
        stop = make_case(construct, check, atomic, permuted_supports([3, 2, 2], permutation),
                         permuted_supports([2, 2, 2], permutation), 1, permutation)
        stop_cases.append(stop)
        triple = [(role, by_id[case_id(2, initial, goal)], 2) for role, goal in goals]
        triple.append(('stop', stop, 1))
        arms = []
        receipts = []
        afters = []
        for role, case, loss_edit in triple:
            receipt = next(x['receipt'] for x in case['losses'] if x['edit'] == loss_edit)
            states = case['proof']['states']
            following = change(states[loss_edit], states[loss_edit + 1]) if loss_edit + 1 < len(states) else None
            arms.append({'role': role, 'case_id': case['id'], 'loss_edit': loss_edit, 'next': following})
            receipts.append(receipt)
            afters.append(states[loss_edit])
            observed = Observer(construct)
            result = observed.run(construct.build, P, 3, [case['r'], 0, 0, 0],
                                  states[0], states[-1])
            require(result == case['proof'], 'Tracing altered designated context')
            observations.append({'name': role + ':' + encoded(list(permutation)),
                                 'case_id': case['id'], 'events': observed.events})
        require(receipts[0] == receipts[1] == receipts[2], 'Complete receipt equality failed')
        require(afters[0] == afters[1] == afters[2], 'Common adopted membership failed')
        comparisons.append({'permutation': list(permutation), 'receipt': receipts[0],
                            'post_state': afters[0], 'arms': arms})
    alignment_id = case_id(2, [1, 1, 2], [4, 4, 2])
    aligned = by_id[alignment_id]
    observed = Observer(construct)
    result = observed.run(construct.build, P, 3, [2, 0, 0, 0],
                          aligned['proof']['states'][0], aligned['proof']['states'][-1])
    require(result == aligned['proof'], 'Tracing altered alignment example')
    observations.append({'name': 'alignment', 'case_id': alignment_id, 'events': observed.events})
    provenance = {'source_commit': SOURCE_COMMIT, 'scope_commit': SCOPE_COMMIT}
    diagnostics = {'schema': 'parent-context-diagnostics-v1', **provenance,
                   'singleton_cases': cases, 'stop_cases': stop_cases,
                   'comparisons': comparisons, 'alignment_case_id': alignment_id}
    write_json(output / 'DIAGNOSTICS.json', diagnostics)

    p = [-1, 0, 0, 0, 1, 1]
    rows = []
    for permutation in itertools.permutations(range(3)):
        a = permuted_views([1, 23, 47], permutation)
        quiet = permuted_views([5, 23, 43], permutation)
        z = permuted_views([1, 23, 43], permutation)
        active_receipt = atomic.atomic(p, explicit_views(a, 6), permutation[2], 2)
        quiet_receipt = atomic.atomic(p, explicit_views(quiet, 6), permutation[0], 2)
        require(active_receipt['after'] == quiet_receipt['after'] == explicit_views(z, 6),
                'Fixed actual occurrence changed')
        profile = check.profile(p, 3, z)
        classification = construct.classify(p, 3, profile, z, z)
        require(classification == check.classify(p, 3, profile, z, z), 'Original classifier mismatch')
        rejection = expected_failure(construct.build, p, 3, profile, z, z)
        old_q = check.profile(p, 3, a)
        old_rejection = expected_failure(check.path_states, p, 3, old_q, z, z,
                                        {'states': [z], 'zero_prefix': 0, 'zero_suffix': 0})
        rows.append({'permutation': list(permutation), 'active': active_receipt, 'quiet': quiet_receipt,
                     'post_state': z, 'profile': profile, 'classification': classification,
                     'build_rejection': rejection, 'old_profile_rejection': old_rejection})
    write_json(output / 'FIXED_CONTROLS.json', {'schema': 'parent-context-fixed-controls-v1',
                                              **provenance, 'rows': rows})
    write_json(output / 'TRACE.json', {'schema': 'parent-context-trace-v1', **provenance,
               'original_verification': {'base': base_verification, 'campaign': campaign_verification},
               'observations': observations})
    print(encoded({'status': 'ORIGINAL_REPLAY_COMPLETE', 'base_summary': base['summary'],
                   'singleton_cases': len(cases), 'stop_cases': len(stop_cases),
                   'fixed_occurrences': 2 * len(rows), 'complete_native_example_qualified': False}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    run(args.output_dir)
