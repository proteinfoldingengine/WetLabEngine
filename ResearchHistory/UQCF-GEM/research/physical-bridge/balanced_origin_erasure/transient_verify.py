"""Independent, standard-library M5-style primitive reconstruction and source-orbit audit.

Original pinned algorithms: v16.54 mechanisms.py balance_route/relocate and
model.py Path.replace at stock commit 3558f52. This module is not imported
from that original source; its output requires independent archived replay.
"""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial
import json


def core(group, h):
    return sorted([sum(1 << a for a in e) for e in combinations(sorted(group), h)],
                  key=lambda mask: tuple(i for i in range(max(group)+1) if mask >> i & 1))


def emit_frames(n, h):
    k = 2 * n
    s = set(range(n - 1)); t = set(range(n - 1, k)); mover = n - 1
    original = sorted(set(core(s, h) + core(t, h)),
                      key=lambda m: tuple(i for i in range(k) if m >> i & 1))
    rows = original.copy()
    oldslots = sorted(next(i for i, row in enumerate(rows) if row == edge)
                      for edge in original if edge >> mover & 1)
    s.add(mover); t.remove(mover)
    future = sorted([r for r in set(core(s, h) + core(t, h)) if r >> mover & 1],
                    key=lambda m: tuple(i for i in range(k) if m >> i & 1))
    trace = [tuple(rows)]; completed = {0: 0}
    for j, slot in enumerate(oldslots):
        target = future[j] if j < len(future) else (1 << k) - 1
        # Original Path.replace semantics: additions before deletions, sorted labels.
        for x in range(k):
            if target >> x & 1 and not rows[slot] >> x & 1:
                rows[slot] |= 1 << x
                trace.append(tuple(rows))
        for x in range(k):
            if rows[slot] >> x & 1 and not target >> x & 1:
                rows[slot] &= ~(1 << x)
                trace.append(tuple(rows))
        assert rows[slot] == target
        completed[j + 1] = len(trace) - 1
    assert len(oldslots) == comb(n, h-1)
    assert len(future) == comb(n-1, h-1)
    assert len(oldslots) - len(future) == comb(n-1, h-2)
    finalrows = [r for r in rows if r.bit_count() == h]
    assert set(finalrows) == set(core(s, h) + core(t, h))
    assert all(r.bit_count() in (h,k) for r in rows)
    return mover, trace, completed, len(oldslots), len(future)


def label_symmetry(trace, k, mover):
    """No row names, source sets or expected symmetry groups enter this test."""
    tables = [Counter(rows) for rows in trace]
    masks = set(m for tab in tables for m in tab)
    counts = [0] * len(trace)
    orbits = [set() for _ in trace]
    for p in permutations(range(k)):
        bitmap = [1 << x for x in p]
        rename = {}
        for m in masks:
            t = 0
            for x in range(k):
                if m >> x & 1:
                    t |= bitmap[x]
            rename[m] = t
        for i, tab in enumerate(tables):
            if all(tab.get(rename[m], 0) == c for m, c in tab.items()):
                counts[i] += 1
                orbits[i].add(p[mover])
    return counts, [sorted(x) for x in orbits]


def overlap_components(exact_rows, h):
    remaining = {frozenset(x for x in range(max(r.bit_length() for r in exact_rows)) if r >> x & 1)
                 for r in exact_rows}
    components = []
    while remaining:
        stack = [remaining.pop()]; group = set(stack)
        while stack:
            e = stack.pop()
            for f in tuple(remaining):
                if len(e & f) == h - 1:
                    remaining.remove(f)
                    group.add(f)
                    stack.append(f)
        components.append(group)
    return components


def results(n, h):
    v, trace, complete, old, new = emit_frames(n, h)
    counts, orbits = label_symmetry(trace, 2*n, v)
    assert counts[-1] == 2 * factorial(n)**2
    assert len(orbits[-1]) == 2*n
    assert len(trace) - 1 == (27 if (n,h)==(4,3) else 8)
    # Nontrivial rejecting controls: identity permutation always accepted,
    # initial source ambiguous, endpoint mover no longer identified.
    assert counts[0] == factorial(n-1)*factorial(n+1)
    assert len(orbits[0]) == n+1
    frozen = [{'complete_rows': t, 'frame': frame,
               'automorphisms': counts[frame], 'mover_orbit': orbits[frame]}
              for t,frame in complete.items()]
    first = next((i for i,o in enumerate(orbits) if len(o)==1), None)
    last = next((i for i in reversed(range(len(orbits))) if len(orbits[i])==1),None)
    firstfull = next((x['frame'] for x in frozen if len(x['mover_orbit'])==1), None)
    return {'n':n, 'h':h, 'source':v, 'row_replacements':old,
            'original_exact_slots':old,'new_exact_star':new,
            'full_padding_rows':old-new,
            'primitive_edits':len(trace)-1,'first_unique':first,
            'last_unique':last,'first_complete_unique':firstfull,
            'completed':frozen,'primitive_mover_orbit_sizes':[len(x) for x in orbits],
            'primitive_automorphism_counts':counts},trace,complete


def overlap_witness(n,h,trace,complete):
    first=trace[complete[1]]
    assert all(x.bit_count()==h for x in first)
    groups=overlap_components(first,h)
    supports=[set().union(*g) for g in groups]
    if h==2:
        assert len(groups)==1
        return {'components':1,'source_recovered_by_overlap':False}
    assert len(groups)==2
    intersection = sorted(supports[0]&supports[1])
    assert intersection==[n-1]
    assert sorted(len(c) for c in groups)==sorted((comb(n-1,h)+1,comb(n+1,h)-1))
    assert sorted(map(len,supports))==[n,n+1]
    return {'components':2,'component_edge_counts':sorted(len(c) for c in groups),
            'component_support_sizes':sorted(map(len,supports)),
            'source_intersection':intersection,'source_recovered_by_overlap':True}


def main():
    cases=[]
    for n,h in ((3,2),(4,3)):
        out,trace,complete=results(n,h)
        out['overlap_first_complete']=overlap_witness(n,h,trace,complete)
        cases.append(out)
    print(json.dumps({'scope':'independent literal reimplementation of M5-style row replacement; not direct import of historical worker',
                      'algorithm':'all label permutations applied to complete unordered row multiset at EVERY primitive frame',
                      'status':'PASS','cases':cases},indent=2,sort_keys=True))


if __name__=='__main__':main()
