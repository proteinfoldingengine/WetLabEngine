"""Uncolored first-source certificate cardinality, independent permutation census.

No historical M5 code, row ordering, label identity oracle, or old/new tag
is supplied to the observer. All automorphisms act on the currently visible
union of the hyperedges, not an externally named universe.
"""
from itertools import combinations, permutations
from math import factorial
from collections import Counter
import json


def core(vertices, h):
    return tuple(frozenset(e) for e in combinations(sorted(vertices), h))


def orbit_under_automorphisms(edges, source):
    V = tuple(sorted(set().union(*edges)))
    m = len(V)
    idx = {x: i for i, x in enumerate(V)}
    masks = tuple(sorted(sum(1 << idx[x] for x in e) for e in edges))
    target = set(masks)
    source_i = idx[source]
    orbit = set()
    count = 0
    for p in permutations(range(m)):
        mapped = []
        for mask in masks:
            out = 0
            for i in range(m):
                if mask & (1 << i):
                    out |= 1 << p[i]
            mapped.append(out)
        if set(mapped) == target:
            count += 1
            orbit.add(V[p[source_i]])
    return frozenset(orbit), count


def check(h):
    S = set(range(h+1))
    v = h+1
    P = set(range(h-1))
    E = frozenset(P | {v})
    old = core(S,h)
    by_k = {}
    winners = []
    for k in range(h+2):
        cases = 0
        unique = 0
        orbits = Counter()
        for picked in combinations(old,k):
            edges = frozenset((*picked, E))
            orbit, order = orbit_under_automorphisms(edges, v)
            assert v in orbit
            cases += 1
            if len(orbit) == 1:
                unique += 1
                if k == 2 and h >= 3:
                    winners.append({'old_edges': sorted([sorted(e) for e in picked]),
                                    'new_edge': sorted(E), 'aut_order': order})
            orbits[str(len(orbit))] += 1
        by_k[str(k)] = {'tested':cases,'unique':unique,'mover_orbit_size_histogram':dict(sorted(orbits.items()))}
    earliest = next(k for k in range(h+2) if by_k[str(k)]['unique'])
    assert earliest == (3 if h==2 else 2), (h,earliest)
    assert by_k['1']['unique'] == 0
    if h>=3:
        assert winners
        a,b = 0,1
        explicit = frozenset((frozenset(S-{a}),frozenset(S-{b}),E))
        eo, eo_count=orbit_under_automorphisms(explicit, v)
        assert eo=={v}
    else:
        explicit=frozenset((*old,E)); eo,eo_count=orbit_under_automorphisms(explicit,v)
        assert eo=={v}
    complete = frozenset((*old,E))
    co, _ = orbit_under_automorphisms(complete,v)
    assert co=={v}
    visible=tuple(sorted(set().union(*explicit)))
    rotated={x:visible[(i+1)%len(visible)] for i,x in enumerate(visible)}
    permuted=frozenset(frozenset(rotated[x] for x in e) for e in explicit)
    relabeled_orbit,_=orbit_under_automorphisms(permuted,rotated[v])
    assert relabeled_orbit=={rotated[v]}
    return {'h':h,'initial_receiver_size':h+1,'new_source':v,
            'min_old_edges_needed':earliest,'min_current_edges_total':earliest+1,
            'explicit_witness_old_edges':sorted([sorted(e) for e in explicit if v not in e]),
            'explicit_witness_new_edge':sorted(E),
            'explicit_automorphism_order':eo_count,'counts_by_old_edge_number':by_k,
            'source_orbit_full_receiver':len(co)}


def main():
    cases=[check(h) for h in range(2,6)]
    print(json.dumps({'status':'PASS','scope':'first positive edge only; observer accesses uncolored current hyperedges on their visible support','cases':cases},indent=2,sort_keys=True))


if __name__=='__main__':main()
