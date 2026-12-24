"""Exact Python 3 audit. No external dependencies."""
from functools import lru_cache
from itertools import permutations
@lru_cache(None)
def canon(h,F):
    return min(tuple(sorted((p[i],p[j]) for i,j in F)) for r in permutations(range(1,h-1)) for p in [(0,)+r+(h-1,)])
from itertools import combinations
from collections import Counter
def cap(d,L):
    if d==0 or L==0:return 0
    return sum(d*(d-1)**(min(i,L-i)-1) for i in range(1,L))
def closure(V,E):
    R=set()
    R={(i,j) for i in V for j in V if (i,j) in E}
    for z in V:
        R.update([(x,y) for x in V for y in V if (x,z) in R and (z,y) in R])
    return R
def recover(E,V,M):
    # Subsets with a spanning reachable pair and no direct shortcut.
    # A full interval contributes its proper spanning subsets as well.
    types=Counter()
    for h in range(3,min(M,len(V))+1):
        for S in combinations(sorted(V),h):
            x,y=S[0],S[-1]
            if (x,y) in E:continue
            R=closure(S,E)
            if all((x,z) in R and (z,y) in R for z in S[1:-1]):
                F=tuple((i,j) for i,j in combinations(range(h),2) if (S[i],S[j]) in E)
                types[h,canon(h,F)]+=1
    ans=Counter()
    for h,F in sorted(types,reverse=True):
        c=types[h,F]
        assert c>=0
        if not c:continue
        ans[h-2]+=c
        for m in range(3,h):
            for I in combinations(range(1,h-1),m-2):
                S=(0,)+I+(h-1,)
                R=closure(S,F)
                if all((0,z) in R and (z,h-1) in R for z in I):
                    types[m,canon(m,tuple((a,b) for a,b in permutations(range(m),2) if (S[a],S[b]) in F))]-=c
    return ans
for n in range(1,7):
    V=set(range(n))
    pairs=list(combinations(range(n),2))
    passed=0
    for mask in range(1<<len(pairs)):
        E={e for i,e in enumerate(pairs) if mask>>i&1}
        degree=max(sum(i in e for e in E) for i in V)
        heights=[]
        for y in range(n):heights.append(max([heights[x]+1 for x in range(y) if (x,y) in E]+[0]))
        M=2+cap(degree,max(heights))
        R=closure(V,E)
        actual=Counter(sum((x,z) in R and (z,y) in R for z in V) for x,y in R-E)
        assert recover(E,V,M)==actual
        cost=min(actual,default=n)
        for j in range(min(2,n)+1):
            fail=False
            for D in combinations(V,j):
                U=V.difference(D)
                if closure(U,E)!={(x,y) for x,y in R if x in U and y in U}:
                    fail=True
                    break
            if fail:break
        assert (cost<=2 and bool(actual))==fail
        if fail:assert j==cost
        passed+=1
    print(n,passed)
