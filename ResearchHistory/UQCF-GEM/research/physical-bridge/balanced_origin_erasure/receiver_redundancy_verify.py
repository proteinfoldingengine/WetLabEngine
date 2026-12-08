"""Independent exact uncolored receiver-module degree and symmetry test."""
from itertools import combinations, permutations
from math import comb, factorial
import json


def edges(S,h):
    return frozenset(frozenset(x) for x in combinations(sorted(S),h))


def move_edges(E,p):
    return frozenset(frozenset(p[x] for x in e) for e in E)


def automorphisms(E,d):
    return [p for p in permutations(range(d)) if move_edges(E,p)==E]


def case(h,m):
    S=frozenset(range(m));v=m;U=frozenset(range(m+1))
    P=frozenset(range(h-1))
    initial=edges(S,h)
    first=initial | {P|{v}}
    final=edges(U,h)
    assert len(first)==comb(m,h)+1
    assert frozenset().union(*first)==U
    degrees={x:sum(x in e for e in first) for x in U}
    group=automorphisms(first,m+1)
    orbit={p[v] for p in group}
    full=automorphisms(final,m+1)
    assert len(full)==factorial(m+1)
    assert {p[v] for p in full}==U
    if m>h:
        assert degrees[v]==1
        assert all(degrees[x]>=comb(m-1,h-1)>=2 for x in S)
        assert {x for x,d in degrees.items() if d==1}=={v}
        assert orbit=={v}
        assert len(group)==factorial(h-1)*factorial(m-h+1)
    else:
        assert len(orbit)==2
        assert {x for x,d in degrees.items() if d==1}=={v, h-1}
        assert len(group)==2*factorial(h-1)
    # Relabel the complete, current receiver view, not a chosen/old edge.
    shift=tuple((i+1)%(m+1) for i in range(m+1))
    test=move_edges(first,shift)
    assert len(automorphisms(test,m+1))==len(group)
    return {'h':h,'m':m,'receiver_edges_first':len(first),'source_degree':degrees[v],
            'min_original_degree':min(degrees[x] for x in S),
            'first_aut':len(group),'first_mover_orbit':len(orbit),
            'final_aut':len(full),'final_mover_orbit':len(U)}


def main():
    declared=[(2,2),(2,3),(3,3),(3,4),(3,5),(4,4),(4,5)]
    cases=[case(*pair) for pair in declared]
    assert [(x['first_mover_orbit'],x['final_mover_orbit']) for x in cases]==[(2,3),(1,4),(2,4),(1,5),(1,6),(2,5),(1,6)]
    print(json.dumps({'scope':'uncolored receiver-local complete h-uniform family, not actual receiving-row ownership','status':'PASS','cases':cases},indent=2,sort_keys=True))

if __name__=='__main__':main()
