"""Compute invariant endpoints, the minimum transition and the two stock traces."""
from collections import Counter
import json

import vacancy_space as space
from reentry import action, masks


def cells(words):
    return space.encode([list(map(int,w)) for w in words.split()])


def fixed(n):
    return all(bool(r&1)==bool(r&2) for r in masks(n))


def possible_bridges(states):
    left = [s for s in states if masks(s)[0]&1]
    right = [s for s in states if not masks(s)[0]&1]
    distances = [( (s^t).bit_count(),s,t) for s in left for t in right]
    minimum = min(d for d,s,t in distances)
    closest = [(s,t) for d,s,t in distances if d==minimum]
    return dict(states=len(states),ownership_classes=[len(left),len(right)],minimum=minimum,
                closest=[[space.decode(s),space.decode(t)] for s,t in closest])


def run():
    start,target = cells('01 23 012'),cells('23 01 012')
    first,last = cells('013 23 012'),cells('23 013 012')
    floor = space.floors(start)
    valid = list(space.states_in(space.legal_states(floor)))
    endpoints = [x for x in valid if space.floors(x)==floor]
    widest_fixed = [x for x in endpoints if masks(x)[2]==masks(start)[2]]
    # The full stabilizer of the entry consists exactly of identity and the 0/1 exchange.
    stabilizer = [g for g in space.presentations() if g[start]==start]
    assert len(stabilizer)==2 and all(fixed(n)==all(g[n]==n for g in stabilizer) for n in valid)
    anchored = [n for n in widest_fixed if fixed(n)]
    assert set(anchored)=={start,target}
    protected = start & target
    invariant = [n for n in valid if fixed(n)]
    assert all(sum(bool(r&1) for r in masks(n)[:2])==1 and masks(n)[2]&3==3 for n in invariant)
    bare_bridge = possible_bridges(invariant)
    protected_bridge = possible_bridges([n for n in invariant if n&protected == protected])
    assert bare_bridge['minimum']==protected_bridge['minimum']==6
    assert protected_bridge['closest']==[[space.decode(first),space.decode(last)]]

    paths = Counter()
    orbit = set()
    for g in space.presentations():
        orbit.add((g[start],g[target]))
        record = space.stock(g[start],g[target])
        inv = {n:i for i,n in enumerate(g)}
        paths[tuple(inv[space.encode(rows)] for rows in record['path'])] += 1
    traces = []
    for p,count in sorted(paths.items()):
        assert len(p)==11 and p[1]==first and p[9]==last
        edits = [action(a,b) for a,b in zip(p,p[1:])]
        a = edits[1][2]
        b = 1-a
        assert edits==[(0,'+',3),(0,'-',a),(1,'+',a),(1,'-',3),
                       (1,'+',3),(1,'-',2),(0,'+',2),(0,'-',b),(1,'+',b),(1,'-',3)]
        # The intermediate loss and reacquisition of 3 form one reversible excursion.
        assert p[3]==p[5]
        simple = p[:4]+p[6:]
        assert len(simple)-1==(start^target).bit_count()==8
        assert all((u^v).bit_count()==1 for u,v in zip(simple,simple[1:]))
        assert all(n in valid and n&protected==protected for n in simple)
        assert [i for i in range(1,len(simple)) if (simple[i]^simple[i-1])==1<<7]==[8]
        traces.append(dict(presentations=count,stock_edits=edits,
                           protected_geodesic=[space.decode(s) for s in simple]))
    assert len(orbit)==72 and sorted(paths.values())==[72,72]
    return dict(entry=space.decode(start),active_target=space.decode(target),
                stabilizer_size=len(stabilizer),labeled_orbit_size=len(orbit),legal_endpoints=len(endpoints),
                fixed_widest_without_symmetry=len(widest_fixed),
                symmetry_without_fixed_widest=[space.decode(n) for n in endpoints if fixed(n)],
                fixed_widest_and_symmetry=[space.decode(n) for n in anchored],
                bare_fixed_graph=bare_bridge,protected_fixed_graph=protected_bridge,
                stock_traces=traces)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
