"""Python 3. Assertions enabled. Exact integers, no dependencies."""
from itertools import combinations, permutations
from math import comb
from collections import Counter
from functools import lru_cache

def build(k,flip):
    G=[set()]
    danger=None
    for i in range(k):
        for _ in range(comb(k-1,i)):
            s=len(G)
            G.extend(set() for _ in range(4))
            for a,b in [(0,0),(0,1),(1,0),(1,1)]:
                if (a^b)==((i+flip)%2): G[s+a].add(s+2+b)
                if i==a==b==0: danger=(len(G),len(G)+1)
                for _ in range(2+i if a==b==0 else 3):
                    G[s+a].add(len(G))
                    G.append({s+2+b})
    G[0].update(range(1,len(G)))
    return G,danger

def closure(G,D):
    R=[v-D if i not in D else set() for i,v in enumerate(G)]
    # All non-root paths have length at most two, root is universal.
    for i,v in enumerate(G):
        if i not in D:
            for j in v-D:R[i].update(G[j]-D)
    return R

def losses(G):
    R=closure(G,set())
    for n in (1,2):
        for t in combinations(range(len(G)),n):
            D=set(t)
            Z=closure(G,D)
            if any(R[i]-D!=Z[i] for i in range(len(G)) if i not in D):
                yield t

@lru_cache(None)
def canon(rows):
    return min(tuple(int(rows[i][j]) for i in p for j in p)
               for p in permutations(range(len(rows))))
def census(G,h):
    return Counter(canon(tuple(tuple(j in G[i] for j in S) for i in S))
                   for S in combinations(range(len(G)),h))
def witness(G,n):
    return sum(comb(sum(z in G[y] for y in row),n) for row in G for z in row)
def degrees(G):
    return [(len(row),sum(i in r for r in G)) for i,row in enumerate(G)]
for k in range(2,9):
    A,t=build(k,0)
    B,_=build(k,1)
    assert degrees(A)==degrees(B) and closure(A,set())==closure(B,set())
    assert all(sum((-1)**i*comb(k-1,i)*comb(i+2,j) for i in range(k))==0 for j in range(k-1))
    assert witness(A,k-1)-witness(B,k-1)==(-1)**(k-1)
    if k<=4:
        assert list(losses(A))==[] and list(losses(B))==[t]
        for h in range(1,k+1):assert census(A,h)==census(B,h)
    print(k,len(A),witness(A,k-1),witness(B,k-1))
