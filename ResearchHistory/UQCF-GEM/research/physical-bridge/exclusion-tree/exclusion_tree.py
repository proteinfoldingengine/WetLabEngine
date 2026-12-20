"""Exact controls, Python 3 standard library. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
def dist(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2
def scores(rows):
    assert all(min(r)>=0 and sum(r)==1 for r in rows)
    return 1-sum(map(min,zip(*rows))),sorted(dist(a,b) for a,b in combinations(rows,2))
def mix(A,B,t):
    return [[(1-t)*x for x in a]+[t*y for y in b] for a,b in zip(A,B)]
for n in range(2,9):
    u=F(1,n)
    I=[[F(i==j) for j in range(n)] for i in range(n)]
    def family(d):
        return [[u+d*(x-u) for x in r] for r in I]
    cap=F(1,n-1)
    for d in {F(0),cap/2,cap,(cap+1)/2,F(1)}:
        A=family(d)
        B=family(-d) if d<=cap else mix(family(-cap),I,(d-cap)/(1-cap))
        for t in [F(0),F(1,3),F(1)]:
            C,D=scores(mix(A,B,t))
            assert D==[d]*comb(n,2) and C==(1-t)*d+t*min(1,(n-1)*d)
print('Equal-distance endpoints and interior checks passed for n = 2 through 8')
# Distinct, nonuniform, varying triples.
for k in [10,20]:
    t=F(1,k)
    a,b,c=F(1,2)+t,F(1,2)-3*t,F(1,2)+2*t
    R=[[0,a,1-a],[b,0,1-b],[c,1-c,0]]
    C,D=scores(R)
    assert C==1 and D==[a,c,1-b]
    print('C =',C,'distances',*D)
# All unordered triples of distinct classical states on the denominator-6 grid.
grid=[tuple(F(x,6) for x in r) for r in product(range(7),repeat=3) if sum(r)==6]
for rows in combinations(grid,3):
    C,D=scores(rows)
    assert D[-1]<=C<=min(1,sum(D[:2]))
print('Grid triples checked:',comb(len(grid),3))
