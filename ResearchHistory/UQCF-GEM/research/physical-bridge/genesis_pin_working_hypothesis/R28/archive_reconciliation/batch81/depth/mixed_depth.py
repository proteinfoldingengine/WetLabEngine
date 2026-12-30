"""Joint-census control for the short-path construction. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb


def graph(k,flip):
    edges=set()
    n=1
    for i in range(k):
        for _ in range(comb(k-1,i)):
            a,b,c,d=range(n,n+4)
            n+=4
            edges.update([(a,d),(b,c)] if (i+flip)%2 else [(a,c),(b,d)])
            for x,y,m in [(a,c,2+i),(a,d,3),(b,c,3),(b,d,3)]:
                for _ in range(m):
                    edges.update([(x,n),(n,y)])
                    n+=1
    edges.update((0,v) for v in range(1,n))
    out=[set() for _ in range(n)]
    inc=[set() for _ in range(n)]
    for x,y in edges:
        out[x].add(y)
        inc[y].add(x)
    R=[set(row) for row in out]
    for z in range(n):
        for x in range(n):
            if z in R[x]:
                R[x].update(R[z])
    degrees=[(len(inc[i]),len(out[i])) for i in range(n)]
    colored=sum(degrees[x]==(1,6) and degrees[y]==(7,0) for x,y in edges)
    witness=sum(comb(len(out[x]&inc[y]),k-1) for x,y in edges)
    return [bytes((j in out[i])+(j in R[i]) for j in range(n)) for i in range(n)],degrees,colored,witness


@lru_cache(None)
def typ(rows):
    return min(bytes(rows[i][j] for i in p for j in p if i!=j)
               for p in permutations(range(len(rows))))


def count(M,h):
    return Counter(typ(tuple(bytes(M[i][j] for j in S) for i in S))
                   for S in combinations(range(len(M)),h))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('k vertices joint_sizes_checked colored_edge_A colored_edge_B witness_gap')
    for k in range(2,7):
        A,da,ca,wa=graph(k,0)
        B,db,cb,wb=graph(k,1)
        assert da==db and (ca,cb)==(1,0) and wa-wb==(-1)**(k-1)
        assert all((x>0)==(y>0) for a,b in zip(A,B) for x,y in zip(a,b))
        upto=min(4,k+1) if k<=3 else 0
        for h in range(1,upto+1):
            assert (count(A,h)==count(B,h))==(h<=k)
        print(k,len(A),upto,ca,cb,wa-wb)
