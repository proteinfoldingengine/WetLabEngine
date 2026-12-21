"""Independent bounded verifier for balance-induced source erasure.

Prospectively scoped in CONTRACT.md on GitHub; this standard-library checker
never imports the M5 worker or reads its output files.
"""
from itertools import combinations, permutations
from math import factorial
import json


def core(group, h):
    return frozenset(frozenset(c) for c in combinations(sorted(group), h))


def pair_core(left, right, h):
    return core(left, h) | core(right, h)


def carry(edges, p):
    return frozenset(frozenset(p[x] for x in e) for e in edges)


def components(edges, count):
    # Distinct labels are not inferred from storage indices; connectivity is
    # calculated from the *full* h-edge set, h>=2.
    adj = {x: set() for x in range(count)}
    for edge in edges:
        for x in edge:
            adj[x].update(edge - {x})
    rem = set(adj)
    out = []
    while rem:
        start = min(rem)
        seen = {start}
        todo = [start]
        while todo:
            x = todo.pop()
            for y in adj[x] - seen:
                seen.add(y)
                todo.append(y)
        rem.difference_update(seen)
        out.append(frozenset(seen))
    return frozenset(out)


def recover_mover(before, after, n, h):
    c0 = components(before, 2*n)
    c1 = components(after, 2*n)
    small = next(c for c in c0 if len(c) == n-1)
    target = [c for c in c1 if small < c]
    assert len(target) == 1
    mover = target[0] - small
    assert len(mover) == 1
    return next(iter(mover))


def automorphisms(edges, count):
    vv = tuple(range(count))
    return [p for p in permutations(vv) if carry(edges,p) == edges]


def run_case(n, h):
    labels = frozenset(range(2*n))
    final_small = frozenset(range(n))
    final_other = labels - final_small
    mover = n-1
    before_small = final_small - {mover}
    before_big = final_other | {mover}
    before = pair_core(before_small, before_big, h)
    after = pair_core(final_small, final_other, h)
    assert len(before_small)==n-1 and len(before_big)==n+1
    assert components(before,2*n)==frozenset((before_small,before_big))
    assert components(after,2*n)==frozenset((final_small,final_other))
    assert recover_mover(before,after,n,h)==mover
    assert pair_core(before_small|{mover},before_big-{mover},h)==after
    assert len({e for e in before if mover in e})>0

    # All labeled predecessor cores, including both direction choices.
    predecessors = set()
    for v in labels:
        receiving = final_small if v in final_small else final_other
        other = final_other if v in final_small else final_small
        small = receiving-{v}
        big = other|{v}
        pre = pair_core(small,big,h)
        assert len(small)==n-1 and len(big)==n+1
        assert pair_core(small|{v},big-{v},h)==after
        assert recover_mover(pre,after,n,h)==v
        predecessors.add(pre)
    assert len(predecessors)==2*n

    # Exhaust the entire permutation group in the two preregistered cells.
    before_sym = automorphisms(before,2*n)
    assert len(before_sym)==factorial(n-1)*factorial(n+1)
    sym = automorphisms(after,2*n)
    expected=2*factorial(n)**2
    assert len(sym)==expected
    assert {p[mover] for p in sym} == set(labels)
    assert any(set(p[x] for x in final_small)==set(final_other) for p in sym)
    assert all(carry(before,p)==pair_core(set(p[x] for x in before_small),
                                           set(p[x] for x in before_big),h)
               for p in permutations(range(2*n)))
    assert all(carry(after,p)==pair_core(set(p[x] for x in final_small),
                                          set(p[x] for x in final_other),h)
               for p in permutations(range(2*n)))

    # Single extra predecessor-crossing h-edge, explicitly NEW/SUPPLIED.
    old_edge=frozenset((mover, *sorted(final_other)[:h-1]))
    assert old_edge not in after and old_edge in before
    marked=after | {old_edge}
    marked_aut=automorphisms(marked,2*n)
    mover_orbit={p[mover] for p in marked_aut}
    assert len(marked)>len(after)
    if h>=3:
        assert mover_orbit=={mover}
    else:
        assert len(mover_orbit)==2
    # Erasing the marker restores full ambiguity, rather than merely causing
    # another difference in numerical hash/entry counts.
    assert marked-{old_edge}==after
    assert {p[mover] for p in automorphisms(marked-{old_edge},2*n)}==set(labels)
    # Reject intentionally altered announced before and false chronological owner.
    assert recover_mover(before,after,n,h)!=next(v for v in labels if v!=mover)
    assert core(before_small,h) != core(before_small|{mover},h)

    return dict(n=n,h=h,before_sizes=[n-1,n+1],end_sizes=[n,n],
                after_hyperedges=len(after),initial_hyperedges=len(before),
                before_aut_count=len(before_sym),
                after_aut_count=len(sym),after_label_orbit_size=len({p[mover] for p in sym}),
                predecessor_count=len(predecessors),
                matched_mover_with_before=True,
                marked_aut_count=len(marked_aut),marked_mover_orbit_size=len(mover_orbit),
                old_edge_absent_from_abstract_endpoint=old_edge not in after)


def main():
    cases=[run_case(3,2),run_case(4,3)]
    assert [x['after_aut_count'] for x in cases]==[72,1152]
    assert [x['marked_aut_count'] for x in cases]==[8,24]
    assert [x['marked_mover_orbit_size'] for x in cases]==[2,1]
    assert [x['predecessor_count'] for x in cases]==[6,8]
    print(json.dumps({'scope':'abstract complete h-core balance, not a physical or full stock M5 rerun',
                      'verification':'bounded independent enumeration PASS',
                      'cases':cases},indent=2,sort_keys=True))

if __name__=='__main__':
    main()
