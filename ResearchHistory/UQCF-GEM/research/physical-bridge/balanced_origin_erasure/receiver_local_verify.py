"""Receiver-local fixed-module provenance-orbit census (all permutations)."""
from itertools import permutations
from math import factorial
import json


def carry(edges,p):
    return frozenset(frozenset(p[x] for x in e) for e in edges)


def auts(edges,d):
    return [p for p in permutations(range(d)) if carry(edges,p)==edges]


def test_case(h,k):
    v=h
    U=frozenset(range(h+1))
    S=U-{v}
    omitted=frozenset([v]+list(range(k)))
    R=frozenset(U-{x} for x in omitted)
    assert frozenset().union(*R)==U
    group=auts(R,h+1)
    mover_orbit={p[v] for p in group}
    assert mover_orbit==omitted
    assert len(group)==factorial(k+1)*factorial(h-k)
    # Single old-edge provenance flag: mark the pre-existing S, not every new row.
    marked=[p for p in group if frozenset(p[x] for x in S)==S]
    assert {p[v] for p in marked}=={v}
    # The tag is diagnostic; removing it must restore the full orbit.
    assert len({p[v] for p in auts(R,h+1)})==k+1
    # Covariant relabeling control, not dependent on numeric IDs.
    q=tuple((x+1)%(h+1) for x in range(h+1))
    permuted=carry(R,q)
    qinv={y:x for x,y in enumerate(q)}
    conjugate=[tuple(q[p[qinv[x]]] for x in range(h+1)) for p in group]
    assert all(carry(permuted,t)==permuted for t in conjugate)
    assert len(auts(permuted,h+1))==len(group)
    return dict(h=h,k=k,edge_count=len(R),labels=h+1,automorphisms=len(group),mover_orbit_size=len(mover_orbit),marked_mover_orbit_size=len({p[v] for p in marked}),marked_automorphisms=len(marked))


def main():
    cases=[test_case(h,k) for h in range(2,6) for k in range(1,h+1)]
    h3=[dict(k=x['k'],automorphisms=x['automorphisms'],mover_orbit_size=x['mover_orbit_size']) for x in cases if x['h']==3]
    assert h3==[{'k':1,'automorphisms':4,'mover_orbit_size':2},{'k':2,'automorphisms':6,'mover_orbit_size':3},{'k':3,'automorphisms':24,'mover_orbit_size':4}]
    print(json.dumps({'status':'PASS','kind':'all label permutations, receiver-local h-uniform edge sets only','declared_h':list(range(2,6)),'h3_orbits':h3,'cases':cases},sort_keys=True,indent=2))

if __name__=='__main__': main()
