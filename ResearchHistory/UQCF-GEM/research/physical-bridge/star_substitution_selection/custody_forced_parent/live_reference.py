"""Observe original ternary choices and positive tip losses under a reference-only intervention."""
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import json
import sys

from silent_handoff import edits, engines, masks, move


def tree_layout(producer, outer, inner):
    names = 'R' + ''.join('A' + inner if c == 'A' else c for c in outer)
    tree = tuple(((), (), ()) if c == 'A' else () for c in outer)
    children = producer.layout(tree)
    parent = tuple(next((i for i, cs in enumerate(children) if v in cs), -1)
                   for v in range(len(names)))
    return names, tree, parent


def prepare(rows, names, roles, parent, cut, verifier):
    state = [{v: [v] for v in range(len(names))} for _ in roles]
    for z, role in enumerate(roles):
        for v in reversed(range(1, len(names))):
            if role not in rows[names[v]]:
                move(state, parent, cut, verifier, z, v, '-')
    return state


def owners(state):
    return {(z, birth): v for z, row in enumerate(state)
            for v, units in row.items() for birth in units}


def run_worker(producer, check, cut, verifier, tree, parent, names, roles, palette, state):
    start = masks(state)
    assert check.profile_check(tree, len(roles), start) == [2, 2]
    reads = {}

    def capture(frame, event, arg):
        if frame.f_code is not producer._normalize.__code__:
            return None
        # The pinned source has bound the chosen pair and label at this line.
        if event == 'line' and frame.f_lineno == 99 and frame.f_locals['middle']:
            local = frame.f_locals
            children = local['children']
            labels = list(range(local['k']))
            cursor = frame.f_back
            while cursor:
                if cursor.f_code is producer._normalize.__code__:
                    upper = cursor.f_locals
                    children = [upper['vs'][v] for v in children]
                    labels = [upper['labels'][z] for z in labels]
                cursor = cursor.f_back
            location = 'outer' if local['t'] == tree else 'inner'
            reads[location] = [''.join(names[children[i]] for i in local['chosen']),
                               roles[labels[local['anchor']]]]
        return capture

    previous = sys.gettrace()
    try:
        sys.settrace(capture)
        path = producer.normalize(start, tree, len(roles), [2, 2], palette)
    finally:
        sys.settrace(previous)
    end = check.model(tree, [2, 2], len(roles))[2]
    check.path_check(tree, len(roles), [2, 2], path, start,
                     [end[palette.index(i)] for i in range(len(roles))])
    first = {}
    for step, (z, v, sign) in enumerate(edits(path), 1):
        packet = move(state, parent, cut, verifier, z, v, sign)
        if names[v] in 'BUV' and names[v] not in first:
            first[names[v]] = dict(step=step, role=roles[z], sign=sign,
                                   originals=[names[u] for u in packet], parent=names[parent[v]])
    for site in 'UV':
        assert first[site]['sign'] == '-' and first[site]['originals'] == [site]
        assert first[site]['parent'] == 'A' and first[site]['role'] == first['U']['role']
    assert set(reads) == {'outer', 'inner'}
    return dict(reads=reads, first=first, path_hash=sha256(json.dumps(path).encode()).hexdigest())


def run(root):
    producer, check, cut, verifier, _ = engines(root)
    result = {}
    roles = 'xyzws'
    for layout in ('reference_at_B', 'shared_with_C'):
        rows = dict(R=roles, A='xyz', U='xy', V='xy', Z='z',
                    B='xys' if layout == 'reference_at_B' else 'xs',
                    C='w' if layout == 'reference_at_B' else 'ws')
        outcomes = []
        for outer in permutations('ABC'):
            names, tree, parent = tree_layout(producer, outer, 'UVZ')
            for palette in (list(range(5)), list(reversed(range(5)))):
                ledger = {}
                arms = {}
                for tag in ('present', 'absent', 'empty'):
                    state = prepare(rows, names, roles, parent, cut, verifier)
                    source = names.index('B')
                    if layout == 'reference_at_B':
                        move(state, parent, cut, verifier, 0, source, '-')
                        move(state, parent, cut, verifier, 0, source, '+')
                    if tag != 'present':
                        assert move(state, parent, cut, verifier, 4, source, '-') == [source]
                    if tag == 'empty':
                        move(state, parent, cut, verifier, 4, source, '+')
                    ledger[tag] = owners(state)
                    arms[tag] = run_worker(producer, check, cut, verifier, tree, parent, names,
                                           roles, palette, state)
                assert ledger['absent'] == ledger['empty']
                assert all(ledger['present'][i] == ledger['empty'][i] for i in ledger['present'] if i[0] != 4)
                assert arms['present']['path_hash'] == arms['empty']['path_hash']
                twin = [arms[tag]['first']['U']['role'] for tag in ('absent', 'empty')]
                source = [arms[tag]['first'].get('B', {}).get('role') for tag in ('absent', 'empty')]
                if ''.join(outer) == 'BCA' and palette[0] == 4:
                    example = arms
                    if layout == 'shared_with_C':
                        assert twin == ['y', 'x']
                        assert arms['absent']['reads'] == {'outer': ['BA', 'x'], 'inner': ['UV', 'x']}
                        assert arms['empty']['reads'] == {'outer': ['BC', 's'], 'inner': ['UV', 'y']}
                    else:
                        assert source == ['x', 's'] and twin == ['x', 'x']
                outcomes.append(dict(order=''.join(outer), palette=''.join(roles[i] for i in palette),
                                     absent_empty_tip_cuts=twin, absent_empty_first_B_roles=source))
        switches = sum(a != b for a, b in (row['absent_empty_tip_cuts'] for row in outcomes))
        assert switches == (3 if layout == 'shared_with_C' else 0)
        result[layout] = dict(presentations=len(outcomes), twin_switches=switches,
                              example_BCA_reverse=example, outcomes=outcomes)
    return result


if __name__ == '__main__':
    print(json.dumps(run(Path(sys.argv[1])), indent=2))
