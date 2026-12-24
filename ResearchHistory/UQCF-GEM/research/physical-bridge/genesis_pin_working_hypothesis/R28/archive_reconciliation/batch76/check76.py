"""Python 3.8+, run with assertions enabled and sibling batch74/events.txt."""
from itertools import combinations
from pathlib import Path
from collections import Counter
points=[tuple(map(int,line.split())) for line in (Path(__file__).resolve().parents[1]/'batch74/events.txt').read_text().splitlines()]
V=range(380)
assert len(points)==380 and all(len(p)==4 for p in points)
C=set()
for i,j in combinations(V,2):
    dt=points[j][0]-points[i][0]
    gap=4*dt**2-sum((x-y)**2 for x,y in zip(points[i][1:],points[j][1:]))
    assert dt>0 and gap!=0
    if gap>0:C.add((i,j))
assert len(C)==34825
past=[set() for _ in V]
future=[set() for _ in V]
for i,j in C:
    past[j].add(i)
    future[i].add(j)
for v in V:
    for i in past[v]:
        assert future[v]<=future[i]
via={(i,j) for i,j in C if future[i]&past[j]}
print('strict relations',len(C),'via an event',len(via),'covers',len(C-via),
      'nonempty middle rectangles',sum(bool(past[i] and future[i]) for i in V))
patterns=[
([286,273,260,256,229],[192,149,140,111,180,212,189,204,171,200]),
([266,282,307,323,332],[161,238,172,195,182,126,147,170,210,152])]
def subsets(S):
    for n in range(1,len(S)+1):
        yield from combinations(S,n)
def rect(A,B):
    return {(a,b) for a in A for b in B}
for T,W in patterns:
    E=rect(W,T)&C
    assert E=={(w,t) for w,pair in zip(W,combinations(T,2)) for t in pair}
    assert len(E)==20 and len(rect(W,T)-E)==30
    R=[rect(A,B) for A in subsets(W) for B in subsets(T) if rect(A,B)<=E]
    largest=[r for r in R if len(r)==4]
    assert max(map(len,R))==4 and len(largest)==5 and set.union(*largest)==E
    assert len({frozenset(future[w]&set(T)) for w in W})==10
    # Exhaust possible common original intermediate events.
    mids=[rect(set(W)&past[v],set(T)&future[v]) for v in V]
    assert all(m<=E for m in mids)
    # Two copies have identical marginals, one preserves pairings, one forgets.
    assert set.union(*(rect([w],future[w]&set(T)) for w in W))==E
    assert set.union(*(rect(past[t]&set(W),[t]) for t in T))==E
    print('targets',T,'valid nonempty rectangles by size',sorted(Counter(map(len,R)).items()))
    print('one unrestricted state adds',len(rect(W,T)-E),'minimum exact states 5, deterministic 10')
    print('via recorded middle',len(E&via),'direct covers',len(E-via),
          'largest recorded rectangle',max(map(len,mids)),
          'realized full target stars',sum(r in mids for r in largest))
