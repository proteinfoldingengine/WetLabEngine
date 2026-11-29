"""Test which members of a label footprint can be copied with no chosen tree."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
import json

from anchored_withdrawal import all_completions
from collective_copy_closure import change
from reconstructed_copy import parent_search, ranks, trees
from two_sided_receiver import layout, replay


def common_parent_growth(rows, family, x, y):
    root = frozenset({0})
    assert {i for i,row in enumerate(rows) if x in row} == root and y in rows[0]
    footprint = frozenset(i for i,row in enumerate(rows) if y in row)
    parents = {i:{p[i] for p in family} for i in footprint-root}
    assert all(ps and ps<=footprint for ps in parents.values())
    fronts = []
    reached = root
    while True:
        ready = frozenset(i for i,ps in parents.items() if i not in reached and ps<=reached)
        if not ready:
            break
        fronts.append(ready)
        reached = reached | ready

    @lru_cache(None)
    def sequences(held):
        options = [i for i in reached-held if parents[i]<=held]
        return sum(sequences(held|{i}) for i in options) if options else 1

    return footprint, parents, fronts, reached, sequences(root)


def family_check(rows, targets, x, y):
    initial = frozenset(trees(rows,targets))
    footprint, parents, fronts, reached, paths = common_parent_growth(rows,initial,x,y)
    options = sorted(footprint-{0})
    tested = 0
    ideals = []
    for k in range(len(options)+1):
        for subset in combinations(options,k):
            occupied = frozenset(subset)|{0}
            end = change(rows,[(i,x) for i in subset])
            expected = frozenset(p for p in initial if all(p[i] in occupied for i in subset))
            assert expected == frozenset(parent_search(end,targets))
            if expected==initial:
                ideals.append(occupied)
            tested += 1
    # If a cycle was filled atomically, it can be a common ideal unreachable by primitives.
    accessible = {frozenset({0}):1}
    for held in sorted(ideals,key=len):
        if len(held)>1:
            count = sum(accessible.get(held-{i},0) for i in held-{0})
            if count:
                accessible[held]=count
    assert set().union(*accessible)==set(reached) and accessible[reached]==paths
    return tested, len(accessible)


def positive(depth):
    names,stages,_ = replay(depth)
    s = stages[-1]
    pset = [layout(names,t) for t in all_completions(dict(zip(names,s)))]
    assert len(pset)==2
    q, = {ranks(s,p) for p in pset}
    footprint,parents,fronts,reached,paths = common_parent_growth(s,pset,1,0)
    assert reached==footprint
    assert [sorted(names[i] for i in front) for front in fronts][-1]==['T','W']
    assert parents[names.index('T')]==parents[names.index('W')]=={names.index('H'),names.index('P'+str(depth))}
    # Fix either tree. Each receiver can legally copy before the OTHER candidate parent has it.
    for p in pset:
        for tip in ('T','W'):
            path = []
            at = names.index(tip)
            while at:
                path.append(at)
                at = p[at]
            end = change(s,[(i,1) for i in path])
            assert all(end[i]<=end[p[i]] for i in range(1,len(s))) and ranks(end,p)==q
            assert not all(1 in end[v] for v in parents[names.index(tip)])
    return dict(sites=len(s),trees=len(pset),copy_rounds=[sorted(names[i] for i in layer) for layer in fronts],
                single_write_orders=paths,tip_parent_alternatives=sorted(names[i] for i in parents[names.index('T')]))


def cycle_control():
    # Two designated internal sites and four leaf sites have identical y holdings.
    rows = (frozenset({0,1,2}),)+(frozenset({0}),)*6
    q = (1,1,1,0,0,0,0)
    ts = trees(rows,q)
    assert ts==parent_search(rows,q)
    footprint,parents,fronts,reached,paths = common_parent_growth(rows,ts,1,0)
    assert parents[1]>={2} and parents[2]>={1} and not fronts and reached=={0}
    for p in ts:
        assert common_parent_growth(rows,[p],1,0)[3]==footprint
    tests,accessible = family_check(rows,q,1,0)
    return dict(sites=len(rows),compatible_trees=len(ts),can_complete_with_any_one_fixed=True,
                universally_writeable_nonroot_sites=len(reached)-1,all_footprint_subsets_checked=tests,
                accessible_held_sets=accessible)


def small_panel():
    count = Counter()
    for n in range(3,6):
        # Root-only label 3 keeps the root identifiable, even after a full copy of label 1.
        for other in combinations_with_replacement(({0},{2},{0,2}),n-1):
            rows = (frozenset(range(4)),)+tuple(map(frozenset,other))
            if not any(0 in row for row in other):
                continue
            all_trees = parent_search(rows)
            profiles = {ranks(rows,p) for p in all_trees}
            for q in sorted(profiles):
                tested,accessible = family_check(rows,q,1,0)
                count['profiles']+=1
                count['footprint_subsets']+=tested
                count['reachable_held_sets']+=accessible
    return dict(count)


if __name__=='__main__':
    print(json.dumps(dict(family=[positive(d) for d in (2,3,4)],cycle=cycle_control(),
                          small_equivalence_check=small_panel()),indent=2,sort_keys=True))
