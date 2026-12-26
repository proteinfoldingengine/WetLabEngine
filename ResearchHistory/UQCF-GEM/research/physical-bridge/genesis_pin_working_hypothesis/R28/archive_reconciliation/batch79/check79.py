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
for i,j in sorted(A|B):
    W=bypass(i,j)
    print(i,j,W[:3])
    assert j in out[i]-H[i]
    assert len(W)>=3 or (i,j)==(128,255)
assert out[128]&inc[255]=={221,228}
assert sorted(i for i,j in A)==sorted(i for i,j in B)
assert sorted(j for i,j in A)==sorted(j for i,j in B)
def closure(extra,D):
    T=[0]*380
    for i in reversed(V):
        if i in D:continue
        for j in (H[i]|{b for a,b in extra if a==i})-D:
            T[i]|=T[j]|(1<<j)
    return T
for D in [set()]+[{v} for v in V]:
    assert closure(A,D)==closure(B,D)
D={221,228}
X,Y=closure(A,D),closure(B,D)
assert [(i,j) for i in V for j in V if (X[i]^Y[i])>>j&1]==[(128,255)]
assert X[128]>>255&1
print('covers',sum(map(len,H)),'single deletions',len(V),'sole difference',128,255)
