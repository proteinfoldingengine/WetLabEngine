"""Exact combinatorial test for the repeated PR169 vector, optional Run 4 comparison."""
from pathlib import Path
import runpy,sys,json
from itertools import combinations
from collections import Counter
if not __debug__: raise RuntimeError('Enable assertions')
cols=runpy.run_path(str(Path(__file__).parent/'stock/orbit_probe.py'))['orbit']
def add(i,j):return (i%11+j%11)%11+11*((i//11+j//11)%11)
def neg(i):return (-i)%11+11*((-(i//11))%11)
def sub(i,j):return add(i,neg(j))
def leaf(i,s):
    f,r=divmod(i-1,121)
    return f*121+11*((r//11+s%11)%11)+(r%11+s//11)%11
types=set(cols)
assert len(types)==484 and set(Counter(cols).values())=={2}
assert min((a^b).bit_count() for a,b in combinations(types,2))>=8
arms=((41,217,278,454),(91,157,338,404))
def edits(s,a):return {cols[leaf(i,s)] for i in arms[a]}
for a in range(2):
    assert len(set.union(*(edits(s,a) for s in range(121))))==484
for s in range(121):
    p,q=edits(s,0),edits(s,1)
    assert len(p)==len(q)==4 and not p&q
    assert all(c>>s&1 for c in p|q)
    for j in range(121):
        assert sum(c>>j&1 for c in p)==sum(c>>j&1 for c in q)
print('E1 L1/L2/L4 premises: 484 twin types, separated by >=8, distinct edits per arm and balanced neighbor counts at every source.')
def canon(t):return min(tuple(sorted(sub(i,g) for i in t)) for g in t)
classes=sorted({canon((0,i,j)) for i,j in combinations(range(1,121),2)})
assert len(classes)==2380
old={}
if len(sys.argv)>1:
    for line in open(sys.argv[1]):
        r=json.loads(line)
        assert old.setdefault(r['index'],r)==r
    assert len(old)==2380
hist=Counter()
near=0
for ix,T in enumerate(classes):
    dif=Counter(sub(i,j) for i in T for j in T)
    assert dif[0]==3
    # For a directed nonzero difference with multiplicity two,
    # two translates share two sources. There are 121 starts per direction and two arms.
    pairs=242*sum(v==2 for v in dif.values())
    assert pairs in (0,484)
    near+=bool(pairs)
    local=Counter({3:121})
    for d in range(1,121):
        if d<neg(d):local[6-dif[d]]+=121
    assert sum(local.values())==7381
    hist.update(local)
    if old:
        row=old[ix]
        assert tuple(row['sources'])==T
        for k,r in row['result'].items():
            assert r['counts']=={'fail_diagonal':7381} and r['max_cross_norm']==0
            assert r['offdiag_compatible_pairs']==pairs
            assert {int(i):v for i,v in r['trace_distance_x121_histogram'].items()}==local
    assert sum(14 in [add(i,g) for i in T] for g in range(121))==3
print('Classes',len(classes),'with compatible within-arm pairs',near)
print('Trace distance numerator over 121',sorted(hist.items()),'total',sum(hist.values()))
print('Each class has 3 translations with source 14. Run 4 rows compared',len(old))
print('PASS')
