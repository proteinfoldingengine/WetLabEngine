"""Retrospective, unnumbered source diagnostic; no native activation claim.

The initial two-arm normalizer diagnostic was explored before this file.
This freezes that counterexample and compares it with the already accepted
direct-lift response. No scientific source is modified or monkey-patched.
"""
from pathlib import Path
import hashlib
import json

import producer
import verifier

HERE = Path(__file__).resolve().parent
EXPECTED = {
    'producer.py': '0501a1b32c0a660646ff95ecbb8a37a8f2e04b80',
    'feasibility.py': '9e995e21c9a477034a2fd4be615e28a2551b0bf9',
    'cover.py': '7680cbacb22eac984f5377ad0b679e95b4632785',
    'verifier.py': 'e19999dfd46cd134d8191a59da7b8bf2cdb74b43',
}
TREE = (((), ()), (), (), ())
K = 5
PROFILE = [2, 2]
NODES = [[1, 4, 5, 6], [2, 3], [], [], [], [], []]
TARGETS = {0: 2, 1: 2}


def encode(rows):
    return [sum(1 << v for v, row in enumerate(rows) if x in row)
            for x in range(K)]


def decode(state):
    return [[x for x in range(K) if state[x] & (1 << v)]
            for v in range(len(NODES))]


def summarize(path, trace):
    raw = [decode(state) for state in path]
    errors = verifier.verify_nested(raw, NODES, TARGETS, K)
    assert not errors, errors
    for endpoint in (raw[0], raw[-1]):
        assert all(verifier.covering_number([endpoint[c] for c in NODES[v]]) == q
                   for v, q in TARGETS.items())
    edits = []
    for before, after in zip(raw, raw[1:]):
        changed = [v for v in range(len(NODES)) if before[v] != after[v]]
        assert len(changed) == 1
        v = changed[0]
        labels = set(before[v]) ^ set(after[v])
        assert len(labels) == 1
        x = next(iter(labels))
        edits.append({'site': v, 'label': x, 'add': x in after[v],
                      'before': before[v], 'after': after[v]})
    projected = []
    for state in raw:
        roots = [state[c] for c in NODES[0]]
        if not projected or projected[-1] != roots:
            projected.append(roots)
    return {'states': raw, 'edits': edits, 'trace': trace,
            'root_projection': projected,
            'primitive_steps': len(edits), 'original_verifier_errors': errors}


def lift(rows):
    before = [set(rows[c]) for c in NODES[0]]
    after = [set(row) for row in before]
    after[0].remove(4)
    trace = []
    path = producer.lift_root_path(encode(rows), TREE, PROFILE,
                                  [before, after], list(range(K)), trace)
    return summarize(path, trace)


def normalize(rows):
    trace = []
    path = producer.normalize(encode(rows), TREE, K, PROFILE, trace=trace)
    return summarize(path, trace)


def main():
    sources = []
    for name, expected in EXPECTED.items():
        data = (HERE / name).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        assert blob == expected, (name, blob, expected)
        sources.append({'file': name, 'git_blob': blob,
                        'sha256': hashlib.sha256(data).hexdigest()})
    positive = [{0,1,2,3,4}, {2,3,4}, {3}, {4}, {2}, {3}, {2}]
    quiet = [{0,1,2,3,4}, {2,3,4}, {3}, {2}, {2}, {3}, {2}]
    outputs = {name: {'lift': lift(rows), 'normalize': normalize(rows)}
               for name, rows in [('positive', positive), ('quiet', quiet)]}
    lp = outputs['positive']['lift']
    lq = outputs['quiet']['lift']
    np = outputs['positive']['normalize']
    nq = outputs['quiet']['normalize']
    assert lp['primitive_steps'] == 3 and lq['primitive_steps'] == 1
    assert lp['states'][-1][3] == [2]
    assert all(state[2:] == lq['states'][0][2:] for state in lq['states'])
    assert np['root_projection'] == nq['root_projection']
    assert np['states'][-1] == nq['states'][-1]
    assert nq['states'][0][3] != nq['states'][-1][3]
    expected_loss = {'site': 1, 'label': 4, 'add': False,
                     'before': [2,3,4], 'after': [2,3]}
    assert expected_loss in lp['edits'] and expected_loss in lq['edits']
    assert expected_loss not in np['edits'] and expected_loss not in nq['edits']
    retention = []
    for spare in (1, 2):
        present = [set(row) for row in positive]
        present[1] = {spare, 3, 4}
        direct, full = lift(present), normalize(present)
        assert direct['states'][-1][3] == [spare]
        retention.append({'retained_spare': spare, 'direct_lift': direct,
                          'full_normalizer': full})
    assert retention[0]['full_normalizer']['states'][-1] == retention[1]['full_normalizer']['states'][-1]
    answer = {
        'status': 'PASS',
        'kind': 'retrospective bounded source-substitution falsifier',
        'source_commits': {
            'producer_and_dependencies': 'f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8',
            'independent_verifier': '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8'},
        'sources': sources, 'matched_controls': outputs, 'retention_controls': retention,
        'conclusions': {
            'normalizer_constructs_parent_path_internally': True,
            'direct_lift_matches_declared_quiet_family': True,
            'full_normalizer_keeps_declared_quiet_receiver': False,
            'full_normalizer_preserves_fixed_loss_complete_boundary': False,
            'full_normalizer_preserves_two_spare_final_receiver_response': False,
            'new_native_activation_rule_derived': False,
            'archive_wide_absence_theorem': False}}
    (HERE / 'results.json').write_text(json.dumps(answer, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'status': answer['status'],
        'positive_direct_steps': lp['primitive_steps'], 'quiet_direct_steps': lq['primitive_steps'],
        'positive_normalizer_steps': np['primitive_steps'], 'quiet_normalizer_steps': nq['primitive_steps'],
        'quiet_receiver_initial': nq['states'][0][3], 'quiet_receiver_final': nq['states'][-1][3],
        'retention_direct_endpoints': [r['direct_lift']['states'][-1][3] for r in retention],
        'retention_normalizer_endpoints': [r['full_normalizer']['states'][-1][3] for r in retention]}, sort_keys=True))


if __name__ == '__main__':
    main()
    import check_arity4
    check_arity4.main()
