"""Explore a four-command M4 family on the published common-prior fork."""
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, product
import json

from write import case, clone_verifier, completions, produce, tau


ROWS = dict(R=range(12), A=(0,1,2,3,4,8,9,10,11), B=(0,1,5,6,7,8,9,10,11),
            C=(2,4,5,7), D=(3,6), E=(1,2), F=(2,3), H=(1,5), I=(5,6),
            X=(0,1), W=(5,8,10,11), Y=(8,9), Z=(2,9,10,11))
NAMES = tuple(ROWS)
PRIOR = tuple(map(frozenset, ROWS.values()))
Y = NAMES.index('Y')
COMMANDS = tuple(product((8, 9), (10, 11)))


def with_extra(labels):
    rows = list(PRIOR)
    rows[Y] = rows[Y].union(labels)
    return tuple(rows)


@lru_cache(None)
def trees(rows):
    # PR #186 checks equality of the full named edge sets returned by two methods.
    return tuple(completions(dict(zip(NAMES, rows))))


def parents(rows):
    return sorted({dict(edges)['X'] for edges in trees(rows)})


def extra(rows):
    return sorted(rows[Y] - PRIOR[Y])


def stock(rows, commands):
    request = case('M4', 'clone_sequence', 12, [1]*len(rows), 4, rows,
                   dict(operations=[list(cmd) for cmd in commands]))
    record = produce(request)
    errors = clone_verifier.verify_record(request, record)
    frames = [tuple(map(frozenset, frame)) for frame in record['path']]
    assert frames[0] == rows and set(record['tau']) == {4}
    assert all(frame == with_extra(extra(frame)) for frame in frames)
    return request, record, errors, frames


def main():
    bits = (2, 5, 10, 11)
    states = [with_extra(s) for size in range(5) for s in combinations(bits, size)]
    table, controls = [], []
    for rows in states:
        y = rows[Y]
        expected_parents = sorted(name for marker, name in ((2,'A'), (5,'B')) if marker not in y)
        assert parents(rows) == expected_parents and len(trees(rows)) == len(expected_parents)
        assert tau(rows) == 4
        _, empty, errors, frames = stock(rows, [])
        assert empty['status'] == 'PASS' and not errors and frames == [rows]
        entries = []
        for u, v in COMMANDS:
            _, record, errors, frames = stock(rows, [(u,v)])
            slots = [i for i,row in enumerate(rows) if u in row and v not in row]
            demands = {(row-{v})|{u} for row in rows if v in row and u not in row}
            target = with_extra(({8:2, 9:5}[u], {10:11, 11:10}[v]))
            assert demands == {target[Y]}
            if v in y:
                assert slots == [] and record['status'] == 'REFUSED' and frames == [rows]
                assert record['facts']['reason'] == 'slot criterion'
                assert errors == ['unjustified sufficient-condition refusal']
            else:
                assert slots == [Y] and record['status'] == 'PASS' and not errors
                fact, = record['facts']['clones']
                assert fact['safe'] and fact['exact'] and frames[-1] == target
            entries.append(dict(command=[u,v], status=record['status'], errors=errors,
                                y_extra=[extra(frame) for frame in frames],
                                tree_counts=[len(trees(frame)) for frame in frames]))
        table.append(dict(extra=extra(rows), parents=parents(rows), cover=4, probes=entries))

    # Test persistence from actual reached states, as one producer call.
    reached = {}
    for prefix in COMMANDS:
        _, rec, errors, path = stock(PRIOR, [prefix])
        assert not errors and rec['status'] == 'PASS' and len(path) == 3
        reached[prefix] = path[-1]
    assert len(set(reached.values())) == 4
    for u in (8, 9):
        assert trees(reached[u,10]) == trees(reached[u,11])
    for prefix, before in reached.items():
        for follow in COMMANDS:
            request, record, errors, path = stock(PRIOR, [prefix, follow])
            assert path[2] == before
            _, second, second_errors, suffix = stock(before, [follow])
            assert path[2:] == suffix
            # A refused two-command call retains the completed first command.
            expected_errors = second_errors + (['refusal changed state'] if second_errors else [])
            assert errors == expected_errors
            assert record['status'] == second['status']
            if follow[1] != prefix[1]:
                assert record['status'] == 'REFUSED' and len(suffix) == 1
            elif follow == prefix:
                assert record['status'] == 'PASS' and len(suffix) == 1
            else:
                assert record['status'] == 'PASS' and not errors
                assert [len(trees(f)) for f in suffix] == [1,0,1]
                assert parents(suffix[0]) != parents(suffix[-1])
                # The only other shortest single-edit path is deletion first.
                a,b = suffix[0][Y],suffix[-1][Y]
                assert len(a-b) == len(b-a) == 1 and suffix[1][Y] == a|b
                midpoint = with_extra((a&b)-PRIOR[Y])
                assert tau(midpoint) == 4 and len(trees(midpoint)) == 2
                fake = deepcopy(record)
                for field in (fake['path'],fake['facts']['preliminary_path']):
                    field[3][Y] = sorted(midpoint[Y])
                rejecting_errors = clone_verifier.verify_record(request, fake)
                assert 'clone slot-by-slot trace changed' in rejecting_errors
                controls.append(dict(prefix=prefix, follow=follow,
                                     observed=[extra(f) for f in suffix],
                                     alternative_midpoint=extra(midpoint),
                                     rejecting_errors=rejecting_errors))
    print(json.dumps(dict(states=table, order_controls=controls), sort_keys=True,
                     separators=(',',':')))


if __name__ == '__main__':
    main()
