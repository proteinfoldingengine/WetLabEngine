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
def loss(D):
    reach=[set() for i in V]
    for i in reversed(V):
        if i not in D:
            for j in H[i]-D:
                reach[i].add(j)
                reach[i].update(reach[j])
    return {(i,j) for i,j in R if i not in D and j not in D and j not in reach[i]}
assert not loss(set())
hits=[loss({v}) for v in V]
bad=set.union(*hits)
safe=[v for v in V if not hits[v]]
print(len(R),len(R-bad),len(bad),len(safe),len(V)-len(safe))
print('safe with both neighbors',[v for v in safe if inc[v] and out[v]])
print('extremal',sum(not inc[v] or not out[v] for v in V))
print('max loss',max((len(h),i) for i,h in enumerate(hits)))
assert (0,126) not in bad and (0,126) in loss({80,94})
print('joint loss example 0 to 126 via 80 or 94')
for i,j in combinations(safe,2):
    if any(out[x]&inc[y]=={i,j} for x in inc[i]&inc[j] for y in out[i]&out[j]):
        L=loss({i,j})
        print('safe pair',i,j,len(L),min(L))
        break
# Global preservation iff no nonempty interval interior is fully deleted.
hazards={tuple(sorted(out[x]&inc[y])) for x,y in R if len(out[x]&inc[y])==2 and (out[x]&inc[y])<=set(safe)}
print('unsafe pairs among individually safe vertices',sorted(hazards))
assert out[128]&inc[255]=={221,228}
