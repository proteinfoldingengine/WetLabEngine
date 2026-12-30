"""Python 3. Exact integer masses in units 2^-(n+2)."""
from fractions import Fraction
from itertools import combinations, permutations
from collections import Counter
def measures(n):
    weights=[2**(n+2-j) for j in range(1,n+3)]+[1]
    total=sum(weights)
    assert total==2**(n+2)
    H=Fraction(sum(j*weights[j-1] for j in range(1,n+3))+(n+2),total)
    assert H==2-Fraction(2,total)
    return total,H
for n in range(1,7):
    pairs=list(combinations(range(n),2))
    total,H=measures(n)
    orders=set()
    for mask in range(1<<len(pairs)):
        down=[1<<i for i in range(n)]
        for j in range(n):
            for m,(u,v) in enumerate(pairs):
                if v==j and mask>>m&1:down[v]|=down[u]
        orders.add(tuple(down))
    for down in orders:
        events=[1|(d<<2) for d in down]
        assert all(total//2<sum(total>>(j+1) for j in range(n+2) if e>>j&1)<3*total//4 for e in events)
        assert all((events[i]<events[j] and events[i]&events[j]==events[i])==bool(down[j]>>i&1) for i,j in permutations(range(n),2))
    print(n,len(orders),H)
# Disjoint rare leaves above a common base in one star, then a separate chain.
for n in (10,100,1000):
    total,H=measures(n)
    star=[1]+[1|(1<<(j+2)) for j in range(n)]
    chain=[1]+[1|(((1<<j)-1)<<2) for j in range(1,n+1)]
    assert all(x&y==1 for x,y in combinations(star[1:],2))
    assert all(x&y==x and x!=y for x,y in zip(chain,chain[1:]))
    print('leaves / chain edges',n,'entropy below 2',H<2)
# Classical scalar control, coordinates e0,e1,a1,a2.
h=Fraction(1,12)
P=[[1,0,0,0],[0,1-h,h/2,h/2],[0,h/2,1-h/2,0],[0,h/2,0,1-h/2]]
assert all(sum(r)==1 for r in P+list(zip(*P)))
delta=[Fraction(3,5),Fraction(-3,5),0,0]
v=[sum(a*b for a,b in zip(r,delta)) for r in P]
assert sum(v[:2])==Fraction(1,20) and v[2:]==[-Fraction(1,40)]*2
print('record',sum(v[:2]),'active',*v[2:])
