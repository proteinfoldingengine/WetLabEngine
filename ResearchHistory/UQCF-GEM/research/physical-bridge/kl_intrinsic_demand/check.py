"""Python 3.10+ with SymPy for the inherited audit. No sampling."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, permutations, product
from collections import Counter
import runpy
if not __debug__:
    raise RuntimeError("Enable assertions")
with redirect_stdout(StringIO()):
    prior=runpy.run_path(str(Path(__file__).resolve().parents[1]/'kl_mutual_cover'/'check.py'))
a,audit=prior['a'],prior['audit']
counts=Counter()
for _,p in a['shapes'](7):
    rows,covers,tight,C=audit(p)
    if len(p)==1:
        continue
    joint=[(x,y,z) for x,y in tight for w,z in tight if y==w]
    d=len(tight)
    assert len(joint)==d and all(x==z for x,y,z in joint)
    assert {t[:2] for t in joint}=={t[1:] for t in joint}==set(tight)
    local=Counter((frozenset(t[:2]),frozenset(t[1:])) for t in joint)
    assert len(local)==d//2 and set(local.values())=={2}
    assert len({t[1] for t in joint})==d
    assert all(a['factor'](p,t,t)['steps']==[] for t in joint)
    counts.update(trees=1,joint=d,isolated_profiles=len(local))
print('two linked pairs, fixed tree labels',dict(counts))

# One nonroot leaf. Enumerate all connected simple labeled graphs up to 5 rows.
def connected(n,E):
    seen={0}
    for _ in range(n):
        for i,j in E:
            if i in seen or j in seen:
                seen.update([i,j])
    return len(seen)==n

def classify(n,E):
    solutions=[v for v in product((0,1),repeat=n) if all(v[i]!=v[j] for i,j in E)]
    if not solutions:
        return 'inconsistent'
    assert len(solutions)==2
    u,v=solutions
    assert all(u[i]+v[i]==1 for i in range(n))
    for perm in permutations(range(n)):
        if all(tuple(sorted((perm[i],perm[j]))) in E for i,j in E):
            if tuple(u[i] for i in perm)==v:
                return 'one orbit'
    return 'two orbits'

for n in range(2,6):
    edges=list(combinations(range(n),2))
    hist=Counter()
    for k in range(n-1,len(edges)+1):
        for E in combinations(edges,k):
            if connected(n,E):
                hist[classify(n,E)]+=1
    assert sum(hist.values())==[1,4,38,728][n-2]
    print(n,'rows',dict(hist))
# Symmetry control, three-row path versus four-row path and triangle.
assert classify(3,[(0,1),(1,2)])=='two orbits'
assert classify(4,[(0,1),(1,2),(2,3)])=='one orbit'
assert classify(3,[(0,1),(1,2),(0,2)])=='inconsistent'
# Equal total occupancy with unequal degree profiles on the two sides.
E=[(0,3),(0,4),(0,5),(1,3),(2,4)]
assert classify(6,E)=='two orbits'
for x in ((1,1,1,0,0,0),(0,0,0,1,1,1)):
    assert sum(x)==3 and all(x[i]+x[j]==1 for i,j in E)
    deg=[sum(i in edge for edge in E) for i in range(6)]
    print('balanced',x,'occupied degrees',sorted(deg[i] for i in range(6) if x[i]))
# Controls on the earlier two-branch tree with simultaneous branch exchange.
_,_,pairs,C=audit((-1,0,0,1,2))
def branch(x):
    return tuple(sorted((0,2,1,4,3)[i] for i in x))
centers={min(x,branch(x)) for x,y in pairs}
profiles={min(x,branch(x),y,branch(y)) for x,y in pairs}
assert (len(centers),len(profiles))==(3,2)
print('fork under branch exchange: joint',len(centers),'isolated profiles',len(profiles))
