"""Exact replay, Python 3. Combinatorial controls plus rational harmonic solves."""
from fractions import Fraction as F
from itertools import combinations, product
def solve(neighbors, boundary, ones):
    n=len(neighbors)
    A=[]
    for j,N in enumerate(neighbors):
        row=[F(k==j) for k in range(n)]+[F(j in ones)]
        if j not in boundary:
            for k in N:
                row[k]-=F(1,len(N))
        A.append(row)
    for j in range(n):
        i=next(i for i in range(j,n) if A[i][j])
        A[i],A[j]=A[j],A[i]
        A[j]=[x/A[j][j] for x in A[j]]
        for i in range(n):
            if i!=j:
                A[i]=[x-A[i][j]*y for x,y in zip(A[i],A[j])]
    t=[r[-1] for r in A]
    assert all(0<=x<=1 for x in t)
    for j,N in enumerate(neighbors):
        if j not in boundary:
            assert t[j]*len(N)==sum(t[k] for k in N)
    return t
def reachable(N,B,j):
    seen=set()
    todo=[j]
    while todo:
        k=todo.pop()
        if k in seen: continue
        seen.add(k)
        if k not in B: todo.extend(N[k])
    return seen&B
def cuts(N,B):
    R=[reachable(N,B,j) for j in range(len(N))]
    assert all(R)
    for k in range(1,len(B)):
        for subset in combinations(sorted(B),k):
            if min(B) not in subset: continue
            S=set(subset)
            yield S,sum(bool(r&S and r-S) for r in R)
count=checks=0
for n in range(3,6):
    V=set(range(n))
    edges=list(combinations(range(n),2))
    for flags in product((0,1),repeat=len(edges)):
        N=[set() for _ in V]
        for (j,k),f in zip(edges,flags):
            if f: N[j].add(k); N[k].add(j)
        if not all(reachable(N,{0},i) for i in V): continue
        for pair in combinations(range(1,n),2):
            B={0,*pair}
            count+=1
            for S,c in cuts(N,B):
                t=solve(N,B,S)
                assert c==sum(0<x<1 for x in t)
                checks+=1
print("connected graph/boundary instances",count,"binary splits",checks)
count=0
for n in range(3,13):
    N=[{j-1,j+1}&set(range(n)) for j in range(n)]
    for mask in product((0,1),repeat=n-2):
        B={0,n-1}|{j for j,b in enumerate(mask,1) if b}
        b=sorted(B)
        gaps=[y-x-1 for x,y in zip(b,b[1:])]
        c=min(cost for _,cost in cuts(N,B))
        assert c==min(gaps)
        if len(B)==2: assert n+c==2*n-2
        count+=1
print("path ablations",count)
