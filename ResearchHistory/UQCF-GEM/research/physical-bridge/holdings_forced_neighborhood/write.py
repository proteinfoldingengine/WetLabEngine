"""Use the original M4 producer without a tree and decode its actual output."""
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json
import sys

from replay import DEMOS, block_partitions, holdings, native_run, parent_assignments

CLONE = DEMOS / 'v16.54-parent-support-connectivity'
sys.path.insert(0, str(CLONE))
from mechanisms import produce
from model import tau
from universe import case

spec = spec_from_file_location('holdings_m4_verifier', CLONE / 'verifier.py')
clone_verifier = module_from_spec(spec)
spec.loader.exec_module(clone_verifier)


def initial(marker, guard):
    rows = holdings((8,))
    del rows['G'], rows['J']
    for site in ('R', 'A', 'B'):
        rows[site] |= {9}
    rows['Z'] = frozenset((9,)) if marker is None else frozenset((9, marker))
    if guard:
        rows['W'] = frozenset((8, 9))
    return rows


def completions(rows):
    edges = parent_assignments(rows, 4)
    assert edges == block_partitions(rows, 4)
    return sorted(edges)


def write(rows, reverse_rows, reverse_labels):
    names = list(rows)
    if reverse_rows:
        names.reverse()
    translate = {l: 9-l if reverse_labels else l for l in range(10)}
    matrix = [sorted(translate[l] for l in rows[n]) for n in names]
    request = case('M4', 'clone_sequence', 10, [1] * len(matrix), tau(matrix), matrix,
                   {'operations': [[translate[8], translate[9]]]})
    record = produce(request)
    errors = clone_verifier.verify_record(request, record)
    assert not errors, errors
    assert record['status'] == 'PASS'
    # Exercise rejecting semantics on the same case and frame count.
    bad = deepcopy(record)
    bad['path'][-1][names.index('Y')] = []
    assert clone_verifier.verify_record(request, bad)
    reverse = {v:k for k,v in translate.items()}
    after = {s: frozenset(reverse[l] for l in row) for s,row in zip(names,record['path'][-1])}
    edit_sites = [s for s in names if rows[s] != after[s]]
    assert edit_sites == (['Y'] if len(rows['Z']) > 1 else [])
    assert len(record['path']) == 1 + len(edit_sites)
    return after, dict(measured_cover=request['identity'][1]['q'], facts=record['facts']['clones'][0],
                       primitive_frames=record['path'], row_order=names, label_order=translate)


def reverse_command(rows):
    """Counterfactual on the same guarded input, with the two command roles exchanged."""
    names = list(rows)
    matrix = [sorted(rows[n]) for n in names]
    request = case('M4', 'clone_sequence', 10, [1] * len(matrix), tau(matrix),
                   matrix, {'operations': [[9, 8]]})
    record = produce(request)
    errors = clone_verifier.verify_record(request, record)
    assert not errors, errors
    assert record['status'] == 'PASS'
    after = {s: frozenset(row) for s, row in zip(names, record['path'][-1])}
    assert after == initial(None, True)
    trees = completions(after)
    return dict(primitive_frames=record['path'], facts=record['facts']['clones'][0],
                changed_sites=[s for s in names if rows[s] != after[s]],
                compatible_trees=len(trees), parents_X=sorted({dict(e)['X'] for e in trees}))


def main():
    result = {}
    for guard, marker in product((False, True), (None, 2, 5)):
        rows = initial(marker, guard)
        before = completions(rows)
        outcomes = []
        for reverse_rows, reverse_labels in product((False, True), repeat=2):
            after, record = write(rows, reverse_rows, reverse_labels)
            post = completions(after)
            assert {dict(e)['X'] for e in before} == {'A', 'B'}
            if marker is None:
                assert after == rows and post == before
            else:
                assert after['Y'] == {8, marker} and len(post) == 1 and post[0] in before
                assert dict(post[0])['X'] == {2:'B', 5:'A'}[marker]
                facts = record['facts']
                assert facts['safe'] == facts['exact'] == guard
                assert facts['before'] - facts['after'] == (0 if guard else 1)
            outcomes.append(record)
        calls = []
        if marker is not None:
            edges, = post
            for reverse in (False, True):
                palette = tuple(reversed(range(10))) if reverse else tuple(range(10))
                run = native_run(edges, after, 'DCBA' if reverse else 'ABCD',
                                 reverse, palette, detail=True)
                assert run['cut_zero'][dict(edges)['X']] == 'non-leaf'
                assert sorted(run['cut_zero'].values()) == ['accepted', 'non-leaf']
                calls.append(run)
        relaxed_parents = set()
        local_panel = []
        if guard and marker is not None:
            relaxed = parent_assignments(after, 5)
            assert relaxed == block_partitions(after, 5)
            relaxed_parents = {dict(e)['X'] for e in relaxed}
            assert {'A', 'B'} <= relaxed_parents
            for siblings in permutations('ABCD'):
                for rev_children, rev_labels in product((False, True), repeat=2):
                    palette = tuple(reversed(range(10))) if rev_labels else tuple(range(10))
                    local_panel.append(native_run(edges, after, siblings, rev_children, palette))
        key = ('guarded' if guard else 'original') + '_' + str(marker)
        result[key] = dict(holdings_before={s:sorted(v) for s,v in rows.items()},
                           holdings_after={s:sorted(v) for s,v in after.items()},
                           trees_before=before, trees_after=post, clone_presentations=outcomes,
                           native_presentations=calls, parent_X_at_cap_five=sorted(relaxed_parents),
                           native_panel=local_panel)
    result['reverse_command_controls'] = {marker: reverse_command(initial(marker, True))
                                          for marker in (2, 5)}
    left, right = result['guarded_2'], result['guarded_5']
    assert len(left['native_panel']) == len(right['native_panel']) == 96
    result['paired_panel_summary'] = {
        field: sum(a[field] != b[field] for a, b in zip(left['native_panel'], right['native_panel']))
        for field in ('edits_X', 'endpoint_X')
    }
    return result


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
