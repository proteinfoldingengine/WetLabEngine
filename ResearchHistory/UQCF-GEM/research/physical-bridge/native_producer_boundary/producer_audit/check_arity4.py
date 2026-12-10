"""Retrospective six-state follow-up to the first symbolic q=(4,2) candidate.

The aligned active and aligned quiet controls passed before this file. The
swapped quiet and retargeted controls also ran before this file and exposed
the limitation. This complete compact fixture preserves that adverse evidence.
"""
from itertools import permutations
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
K = 6
PROFILE = [4, 2]
NODES = [[1, 4, 5, 6], [2, 3], [], [], [], [], []]
TARGETS = {0: 4, 1: 2}

def encode(rows):
    return [sum(1 << v for v, row in enumerate(rows) if x in row) for x in range(K)]

def decode(state):
    return [[x for x in range(K) if state[x] & (1 << v)] for v in range(len(NODES))]

def verified(path):
    raw = [decode(state) for state in path]
    errors = verifier.verify_nested(raw, NODES, TARGETS, K)
    assert not errors, errors
    for endpoint in (raw[0], raw[-1]):
        assert all(verifier.covering_number([endpoint[c] for c in NODES[v]]) == q
                   for v, q in TARGETS.items())
    projected = []
    for state in raw:
        root = [state[v] for v in NODES[0]]
        if not projected or projected[-1] != root:
            projected.append(root)
    return raw, projected, errors

def main():
    source = []
    for name, expected in EXPECTED.items():
        data = (HERE / name).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        assert blob == expected, (name, blob)
        source.append({'file': name, 'blob': blob, 'sha256': hashlib.sha256(data).hexdigest()})
    cases = []
    for left, right in permutations((0, 1, 5), 2):
        rows = [set(range(K)), {0,1,5}, {left}, {right}, {2}, {3}, {4}]
        roots = [rows[v] for v in NODES[0]]
        next_roots = [{0,1}, {2}, {3}, {4}]
        nt, lt = [], []
        normal, projection, ne = verified(producer.normalize(encode(rows), TREE, K, PROFILE, trace=nt))
        direct, direct_projection, le = verified(producer.lift_root_path(
            encode(rows), TREE, PROFILE, [roots, next_roots], list(range(K)), lt))
        expected_projection = [[sorted(row) for row in roots], [sorted(row) for row in next_roots]]
        assert projection == direct_projection == expected_projection
        quiet = 5 not in (left, right)
        direct_quiet = all(s[2:] == direct[0][2:] for s in direct)
        normal_quiet = all(s[2:] == normal[0][2:] for s in normal)
        assert direct_quiet == quiet
        cases.append({'leaf_pair': [left, right], 'declared_quiet': quiet,
            'direct_lift_path': direct, 'normalizer_path': normal,
            'normalizer_trace': nt, 'direct_lift_trace': lt,
            'root_projection': projection,
            'direct_verifier_errors': le, 'normalizer_verifier_errors': ne,
            'normalizer_matches_direct_path': normal == direct,
            'direct_descendants_unchanged': direct_quiet,
            'normalizer_descendants_unchanged': normal_quiet})
    assert len(cases) == 6
    quiet_cases = [c for c in cases if c['declared_quiet']]
    assert len(quiet_cases) == 2
    assert sum(c['normalizer_descendants_unchanged'] for c in quiet_cases) == 1
    assert sum(c['normalizer_matches_direct_path'] for c in cases) == 3
    payload = {'kind': 'retrospective complete compact fixture audit',
        'status': 'PASS with preserved claim-level quiet counterexample',
        'sources': source, 'source_commit': 'f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8',
        'verifier_commit': '0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8',
        'cases': cases,
        'scope': {'explicit_future_parent_transition_removed_by_normalizer': True,
            'same_complete_parent_event_all_six': True,
            'normalizer_preserves_full_declared_quiet_family': False,
            'native_event_to_normalizer_activation_derived': False,
            'physical_event_correspondence_derived': False,
            'archive_wide_no_go': False}}
    (HERE / 'arity4_results.json').write_text(json.dumps(payload, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'status': payload['status'], 'case_count': len(cases),
        'cases': [{'leaf_pair': c['leaf_pair'], 'quiet': c['declared_quiet'],
            'normalizer_steps': len(c['normalizer_path'])-1,
            'direct_steps': len(c['direct_lift_path'])-1,
            'equal_paths': c['normalizer_matches_direct_path']} for c in cases]}, sort_keys=True))

if __name__ == '__main__':
    main()
