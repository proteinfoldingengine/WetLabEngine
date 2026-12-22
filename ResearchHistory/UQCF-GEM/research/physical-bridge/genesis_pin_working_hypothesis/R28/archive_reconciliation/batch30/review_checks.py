"""Checks of two Batch 30 review statements. Python 3.12, standard library."""
from itertools import combinations, permutations, product
from math import comb
import json

if not __debug__:
    raise RuntimeError("Run without -O")


def role_count():
    cases = 0
    control = {}
    for m in range(4, 9):
        for p in range(1, m-2):
            n = m-p
            typed = [t for t in combinations(range(m), 4)
                     if sum(i < p for i in t) == 1]
            smallest = len(typed)
            for pi in permutations(range(m)):
                k = sum(x >= p for x in pi[:p])
                actual = sum(sum(pi[x] < p for x in t) == 1 for t in typed)
                assert actual == (p-k)*comb(n-k, 3) + k*k*comb(n-k, 2)
                smallest = min(smallest, actual)
                cases += 1
                if (p,n) == (3,4):
                    if pi == tuple(range(7)):
                        control["identity"] = actual
                    if pi == (3,4,5,0,1,2,6):
                        control["three_swaps"] = actual
            assert (smallest > 0) == (n >= p+2)
    assert cases == 224184 and control == {"identity":12, "three_swaps":0}
    return dict(comparisons=cases, p3_n4=control)


def ordered_control():
    p = set(range(25))
    source, target = [], []
    for d, e in zip([[(0,1),(1,0)],[(0,2),(2,1)],[(1,1),(2,3)],[(1,3),(3,3)]],
                    [(1,12),(2,9),(3,8),(4,10)]):
        for x,y in product(range(5), repeat=2):
            t = 5*x+y
            source.append(p - {t} - {5*((x+a)%5)+(y+b)%5 for a,b in d})
            target.append(p - {t} - {(t+a)%25 for a in e})
    target[0], target[1] = target[1], target[0]
    assert 0 in target[0] and 0 not in source[0]
    active = source.copy()
    levels = []
    for i, (a,b) in enumerate(zip(source, target)):
        for x in sorted(b-a)+sorted(a-b):
            active[i] = active[i] ^ {x}
            assert min(map(len, active)) >= 22 and not set.intersection(*active)
            # At most 100 triples can miss a support of size >=22.
            pair_hit = any(all(u in r or v in r for r in active)
                           for u, v in combinations(range(25), 2))
            levels.append(2 if pair_hit else 3)
    assert active == target and levels == [2]*303+[3]
    return dict(swapped_slots=[0,1], edits=len(levels), interior_tau=2, final_tau=3)


print(json.dumps(dict(X43C=role_count(), A8=ordered_control()), indent=2, sort_keys=True))
