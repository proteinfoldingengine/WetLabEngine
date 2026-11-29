"""Test a receiver boundary observable across all presentations of a five-site fixture."""
from collections import Counter
from copy import deepcopy
from itertools import combinations, permutations
import json

from fork_packet import covers as fork_covers, read as fork_read
from fork_record import with_extra
from replay import atom, atom_verifier
from write import case, clone_verifier, completions, produce, tau

SITES = ('R','X','S','Y','Z')
LABELS = (0,1,2,3)
PRIOR = tuple(map(frozenset, ((0,1,2,3), (0,1,3), (0,), (0,1), (0,2))))
X = SITES.index('X')
CUT_LABEL = 0


def all_trees(rows):
    return completions(dict(zip(SITES, rows)))


def compatible(edges, rows):
    return all(rows[SITES.index(child)] <= rows[SITES.index(parent)] for child,parent in edges)


def counts(rows):
    return [sum(x in row for row in rows) for x in LABELS]


def source_event(site):
    edgesets = all_trees(PRIOR)
    assert len(edgesets) == 2
    views = [[i for i,row in enumerate(PRIOR) if label in row] for label in LABELS]
    receipts = []
    for edges in edgesets:
        parents = dict(edges)
        p = [-1] + [SITES.index(parents[name]) for name in SITES[1:]]
        receipt = atom.atomic(p, views, CUT_LABEL, SITES.index(site))
        assert atom_verifier.verify_atomic(receipt) == (1,True)
        assert (receipt['h_before'],receipt['h_after']) == (1,2)
        receipts.append(receipt)
    assert receipts[0]['after'] == receipts[1]['after']
    rows = tuple(frozenset(x for x,view in enumerate(receipts[0]['after']) if i in view)
                 for i in range(len(SITES)))
    assert all_trees(rows) == edgesets and rows[X] == PRIOR[X]
    return rows,receipts


def endpoint(rows, add, source):
    return tuple(row | {add} if source in row else row for row in rows)


def check_arm(site, rows, receipt):
    source = SITES.index(site)
    survivor, = rows[source]
    assert rows[SITES.index('S')] == {CUT_LABEL}
    minimum_pairs = [c for c in combinations(LABELS,2) if all(r.intersection(c) for r in rows)]
    assert minimum_pairs == [(CUT_LABEL,survivor)] and tau(rows) == receipt['h_after']
    keep = endpoint(rows, survivor, CUT_LABEL)
    undo = endpoint(rows, CUT_LABEL, survivor)
    assert CUT_LABEL not in keep[source] and CUT_LABEL in undo[source]
    assert keep != undo and tau(keep) == tau(undo) == receipt['h_before']
    assert all(compatible(tree,m) for tree in all_trees(rows) for m in (keep,undo))

    target, peak = receipt['h_before'], receipt['h_after']
    local_words = Counter()
    endpoints = Counter()
    example = {}
    for priority in permutations(LABELS):
        rank = {x:i for i,x in enumerate(priority)}
        for order in permutations(range(len(SITES))):
            index_x = order.index(X)
            raw = [sorted(rank[x] for x in rows[i]) for i in order]
            request = case('M1','layers',len(LABELS),[1]*len(rows),target,raw,{'peak':peak})
            result = produce(request)
            assert result['status'] == 'PASS' and not clone_verifier.verify_record(request,result)
            path = result['path']
            def named(frame):
                return tuple(frozenset(priority[x] for x in frame[order.index(i)]) for i in range(len(rows)))
            first,last = named(path[0]),named(path[-1])
            assert {first,last} == {keep,undo}
            assert set(result['tau']) == {target}
            # The common four-leaf star remains compatible at every returned frame.
            assert all(all(set(row)<=set(frame[order.index(0)]) for row in frame) for frame in path)
            word = []
            for frame in path:
                local = frozenset(priority[x] for x in frame[index_x])
                assert local in (PRIOR[X],frozenset(LABELS))
                if not word or word[-1] != len(local):
                    word.append(len(local))
            local_words[tuple(word)] += 1
            endpoints[(word[0],word[-1])] += 1
            assert (len(word)-1) % 2 == int(survivor not in PRIOR[X])
            if priority == LABELS and order == tuple(range(len(SITES))):
                example = {'keeps_cut': [sorted(r) for r in keep],
                           'reverses_cut': [sorted(r) for r in undo],
                           'X_sizes_on_stock_path': [len(f[index_x]) for f in path]}
                bad = deepcopy(result)
                bad['path'][-1][index_x] = []
                assert clone_verifier.verify_record(request,bad)
    return dict(source=site, minimum_pair=minimum_pairs[0], checks=sum(local_words.values()),
                local_words={str(k):v for k,v in sorted(local_words.items())},
                endpoint_sizes={str(k):v for k,v in sorted(endpoints.items())},
                receipts=source_event_receipt_summary(receipt),example=example)


def source_event_receipt_summary(receipt):
    return {k:receipt[k] for k in ('trigger','h_before','h_after','delta_h')}


def main():
    shield = (*range(2,12),0,1)
    for marker,tag in ((2,10),(2,11),(5,10),(5,11)):
        result = fork_read(marker,tag,shield,fork_covers(with_extra((marker,tag))))
        assert result['X'] == [0,1]

    quiet,q_receipts = source_event('Y')
    active,a_receipts = source_event('Z')
    assert counts(quiet) == counts(active)
    assert sorted(map(len,quiet)) == sorted(map(len,active))
    assert tau(PRIOR) == 1
    noop = case('M1','layers',4,[1]*5,1,PRIOR,{'peak':1})
    control = produce(noop)
    assert not clone_verifier.verify_record(noop,control) and len(control['path']) == 1

    # An alternative cover-one repair can preserve the cut at Z and leave X untouched.
    # It is a holdings-level control outside the two stock M1 endpoints.
    counterexample = list(active)
    for name in ('S','Z'):
        i = SITES.index(name)
        counterexample[i] = counterexample[i] | {1}
        assert all(compatible(tree,counterexample) for tree in all_trees(active))
    assert tau(counterexample) == 1 and 0 not in counterexample[-1] and counterexample[X] == PRIOR[X]

    report = dict(sites=SITES,prior=[sorted(row) for row in PRIOR],common_trees=all_trees(PRIOR),
                  label_counts_after_either_cut=counts(active),shielded_13_site_X=[0,1],
                  quiet=check_arm('Y',quiet,q_receipts[0]),active=check_arm('Z',active,a_receipts[0]),
                  alternative_nonpacket_endpoint=[sorted(row) for row in counterexample])
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
