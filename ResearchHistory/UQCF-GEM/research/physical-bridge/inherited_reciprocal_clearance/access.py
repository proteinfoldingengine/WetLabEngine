"""Bound the information needed for the PR #203 receiver rule."""
from collections import Counter
from itertools import product
from math import comb
import json

from exchange import mechanisms, universe, verifier, StockPath
from advance import advance
from cover_read import covers, pad_view


def native(h,q,shift,rev):
    c = universe.guard_case(h,q,2*comb(h+q-2,h),shift,rev,"M9")
    r = mechanisms.produce(c)
    assert not verifier.verify_record(c,r)
    return r


def sites(rows):
    return tuple(map(frozenset,rows))


def parent_core(frame,nodes,h):
    tight = {frozenset(frame[p]) for p in nodes[0] if len(frame[p])==h}
    return frozenset(x for row in tight if any(row != other and row & other for other in tight)
                     for x in row)


def projected_deliveries(frame,nodes,retained):
    answer = sites(frame)
    next_rows = list(answer)
    for p in nodes[0]:
        if answer[p] != answer[0]:
            continue
        if not retained[p] <= parent_core(frame,nodes,len(nodes[p])):
            return None
        pair = parent_core(frame,nodes,len(nodes[p])) - retained[p]
        children = nodes[p]
        row = frozenset.union(*(answer[v] for v in children))
        if len(pair) != 2 or len(pair & row) != 1:
            continue
        old, = pair & row
        new, = pair - row
        move = StockPath([answer[v] for v in children])
        move.packet(new,old)
        for v,values in zip(children,move.last):
            next_rows[v] = values
    return tuple(next_rows)


def initial_memory(start,nodes):
    return {p:frozenset(x for v in nodes[p] for x in start[v]) for p in nodes[0]}


def lower_bound(h):
    rec = native(h,4,0,0)
    nodes = rec["nodes"]
    start,frame = rec["nested_path"][0],rec["nested_path"][-1]
    before = sites(frame)
    pads,words = pad_view(frame,nodes)
    A = parent_core(frame,nodes,h)
    baseline = advance(frame,nodes)
    memory = initial_memory(start,nodes)
    assert projected_deliveries(frame,nodes,memory)==baseline
    focal = {p for p in pads if any(before[v]!=baseline[v] for v in nodes[p])}
    count = Counter()
    witness = None
    for pad,row in zip(pads,words):
        for child in nodes[pad]:
            for z in sorted(A-row):
                changed = list(before)
                changed[child] = changed[child] | {z}
                changed = tuple(changed)
                assert not verifier.verify_nested([frame,[sorted(x) for x in changed]],nodes,rec["targets"],len(A)+h)
                assert all(verifier.covering_number([changed[c] for c in nodes[p]])==q
                           for k,q in rec["targets"].items() for p in [int(k)])
                assert advance(changed,nodes)==changed
                assert len(covers(pad_view(changed,nodes)[1]))==2
                count["single_incidence_interventions"]+=1
                for remote in focal-{pad}:
                    assert all(before[v] == changed[v] for v in [0,*nodes[0],*nodes[remote]])
                    shortcut = projected_deliveries(changed,nodes,memory)
                    assert any(shortcut[v]!=changed[v] for v in nodes[remote])
                    count["unchanged_receiving_subtree_stop_comparisons"]+=1
                    if witness is None:
                        witness=dict(changed_node=child,added=z,remote_parent=remote,
                                     remote_expected=[[v,sorted(baseline[v]-before[v])]
                                                      for v in nodes[remote] if baseline[v]!=before[v]],
                                     two_minimum_pairs=covers(pad_view(changed,nodes)[1]))
    return dict(h=h,counts=count,example=witness)


def local_word(r,p):
    ids = [p,*r["nodes"][p]]
    last = None
    word = []
    for frame in r["nested_path"]:
        view = tuple(tuple(frame[v]) for v in ids)
        if view != last:
            word.append(view)
            last = view
    return tuple(word)


def main():
    counts = Counter()
    sample = None
    for h,q in product((2,3),(3,4)):
        for shift in range(2*comb(h+q-2,h)):
            a,b = [native(h,q,shift,rev) for rev in (0,1)]
            nodes = a["nodes"]
            assert a["nested_path"][0] == b["nested_path"][0] and nodes==b["nodes"]
            starts = initial_memory(a["nested_path"][0],nodes)
            ends = [r["nested_path"][-1] for r in (a,b)]
            moves = [advance(f,nodes) for f in ends]
            for rev, (f,after) in enumerate(zip(ends,moves)):
                proxy = projected_deliveries(f,nodes,starts)
                counts["shortcut_undefined" if proxy is None else "shortcut_exact" if proxy==after else "shortcut_wrong"]+=1
                if (shift,rev)==(0,0):
                    assert proxy==after
            pa,pb = [pad_view(f,nodes)[0] for f in ends]
            assert pa==pb
            for p in pa:
                counts["matched_pad_comparisons"]+=1
                words = [local_word(r,p) for r in (a,b)]
                updates = [tuple((v,tuple(sorted(after[v]-set(f[v])))) for v in nodes[p]
                                 if after[v]!=set(f[v])) for f,after in zip(ends,moves)]
                equal = words[0]==words[1]
                different = updates[0]!=updates[1]
                counts["equal_local_words"]+=equal
                counts["equal_local_words_different_write"]+=equal and different
                if equal and different and sample is None:
                    sample=dict(h=h,q=q,shift=shift,pad=p,leaves=nodes[p],word=words[0],updates=updates)
    return dict(remote_tests=[lower_bound(h) for h in (2,3)], panel=counts,local_word_witness=sample)


if __name__ == "__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
