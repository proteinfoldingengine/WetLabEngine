"""Coordinator cross-check after freezing the proof. Canonicalize the actual subsets.
Uses the frozen graph builder but does not invoke the proposed bijection.
"""
from itertools import combinations, permutations
from collections import Counter
from functools import lru_cache
from check81 import build, degrees


@lru_cache(None)
def canonical(colors, edges):
    # Try every ordering. Degrees refer to the entire graph.
    return min((tuple(colors[i] for i in p),
                tuple(edges[i][j] for i in p for j in p if i!=j))
               for p in permutations(range(len(colors))))


def counts(V,E,s):
    deg = degrees(V,E)
    return Counter(canonical(tuple(deg[i] for i in S),
                   tuple(tuple((i,j) in E for j in S) for i in S))
                   for S in combinations(V,s))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('k s | subsets | degree-colored types G H | unmatched copies per side')
    for k in (2,3,4):
        V,G,H,*_ = build(k,2)
        for s in range(1,min(k+1,4)+1):
            u,v = counts(V,G,s),counts(V,H,s)
            assert (u==v)==(s<=k)
            print(k,s,'|',sum(u.values()),'|',len(u),len(v),'|',sum((u-v).values()))
