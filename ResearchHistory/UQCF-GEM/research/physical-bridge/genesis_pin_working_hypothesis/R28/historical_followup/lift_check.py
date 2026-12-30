"""R28 [104]. Run in 03_multichart_search after fetching pinned PR169 inputs."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from hashlib import sha1
import runpy
if not __debug__:
    raise RuntimeError("Assertions required")
file=Path('src/pr169_verify.py')
data=file.read_bytes()
assert sha1(b'blob %d\0'%len(data)+data).hexdigest()=='49091e4fcfe67406e21c90d5ca934e50b77ed208'
v=runpy.run_path(str(file))
pt=v['point']
columns=[frozenset(pt(a+i*(y if swap else x), b+j*(x if swap else y))
                   for x,y in v['SHAPE'])
         for swap,i,j,a,b in product((False,True),(-1,1),(-1,1),range(11),range(11))]
base=Counter(columns)
assert len(base)==484 and set(base.values())=={2}
assert min(len(a^b) for a,b in combinations(base,2))==8
A,B=([columns[n-1] for n in side] for side in ((41,217,278,454),(91,157,338,404)))
def shift(T,s):
    return frozenset(pt(c%11+s%11,c//11+s//11) for c in T)
assert set(A).isdisjoint(B)
for side in A,B:
    assert all(0 in t for t in side)
    assert Counter(shift(t,s) for s in range(121) for t in side)==Counter(base.keys())
# For erasure of the source and any second chart, retained twin S-pattern
# multisets agree across the two histories, up to permutation of mixed groups.
for j in range(121):
    assert sum(j in t for t in A)==sum(j in t for t in B)
# For the labeled lift, translations carrying a source to chart c always
# remove exactly the same four labels at c within one history.
def label(n,c):
    block,z=divmod(n-1,121)
    x,y=divmod(z,11)
    return block*121+11*((x+c%11)%11)+(y+c//11)%11
for t in range(121):
    for n in (41,217,278,454,91,157,338,404):
        assert columns[label(n,t)]==shift(columns[n-1],t)
print('PASS 484 twin types, separation 8, both translation bijections, pair balance, label covariance')
