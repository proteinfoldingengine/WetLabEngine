"""Python 3, sibling batch74/events.txt, no external libraries."""
from pathlib import Path
from itertools import combinations
P=[tuple(map(int,l.split())) for l in (Path(__file__).resolve().parents[1]/'batch74/events.txt').read_text().splitlines()]
V=range(len(P))
assert len(P)==380
R=set()
for i,j in combinations(V,2):
    t,x,y,z=P[i]
    u,a,b,c=P[j]
    assert u>t
    if 4*(u-t)**2 >= (x-a)**2+(y-b)**2+(z-c)**2:R.add((i,j))
out=[set() for i in V]
inc=[set() for i in V]
for i,j in R:out[i].add(j);inc[j].add(i)
assert all(out[j]<=out[i] for i,j in R)
H=[{j for j in out[i] if not out[i]&inc[j]} for i in V]
def bypass(i,j):
    return sorted(H[i]&inc[j] & {v for v in inc[j] if j in H[v]})
A={(128,255),(0,273)}
B={(128,273),(0,255)}
def census(extra):
    G=[H[i]|{b for a,b in extra if a==i} for i in V]
    T=sum(len(row&G[j]) for row in G for j in row)
    return T, T%2
for E in [set(),A,B]:print(census(E))
C={(128,255),(1,273)}
D={(128,273),(1,255)}
from math import comb
def verify(E):
    G=[H[i]|{b for a,b in E if a==i} for i in V]
    L=[len(G[i]&inc[j]&{k for k in inc[j] if j in G[k]}) for i,j in sorted(E)]
    assert all(j in out[i]-H[i] and len(bypass(i,j))>=2 for i,j in E)
    assert sum(L)==census(E)[0]
    return (sum(L),sum(comb(x,2) for x in L))
assert out[128]&inc[255]=={221,228}
for X,Y in [(A,B),(C,D)]:
    assert all(sorted(e[k] for e in X)==sorted(e[k] for e in Y) for k in (0,1))
    print(verify(X),verify(Y))
assert verify(C)==(6,7) and verify(D)==(6,6)
