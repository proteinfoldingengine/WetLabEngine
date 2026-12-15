"""No network, no hand averaging over leaf permutations. Run python witness.py."""
import sys,runpy,json
from pathlib import Path
from collections import Counter
from itertools import combinations
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(__file__).resolve().parent/'stock'
sys.path.insert(0,str(base))
import pr169_replay as p
for name,pin in json.loads((base.parent/'pins.json').read_text()).items():p.pinned(base/name,pin)
import producer,atomic,push
o=runpy.run_path(str(base/'orbit_probe.py'))
rows=[1+2*x for x in o['rows']]
def tc(i,g):return (i%11+g%11)%11+11*((i//11+g//11)%11)
def tl(i,s):
    b,a=divmod(i-1,121)
    return b*121+11*((a//11+s%11)%11)+(a%11+s//11)%11+1
C=[tc(i,14) for i in p.chart_order(0,117,15)]
src=(0,1,2)
def world(arm,g):
    w=rows.copy()
    for j in src:
        s=tc(j,g)
        for i in p.RELEASE[arm]:
            a=tl(i,s)
            assert w[s]>>a&1 and sum(y>>a&1 for y in w)==25
            w[s]^=1<<a
    return w
def twins(w):
    return [s^((1<<4)|(1<<488)) if ((s>>4)^(s>>488))&1 else s for s in w]
assert twins(rows)==rows
def test(w):
    info,word,end=p.writer(w,C,33,producer.normalize,push.push)
    return info,word,end
print('Fixed cover',C,'receiver 33')
for arm in (0,1):
    counts=Counter(); different=[]
    for g in range(121):
        w=world(arm,g)
        a,word,end=test(w)
        gain=any(cur.bit_count()>old.bit_count() for old,cur in zip(word,word[1:]))
        assert gain==(a['first_gain'] is not None)
        counts[gain]+=1
        if not gain:different.append(g)
    print('arm',arm,'has local count increase',counts[True],'no increase',counts[False],different)
    assert different==([] if arm==0 else [12,13,14])
# All possible source subsets. Removing at every covered chart simultaneously
# gives a lower bound on union and on the number of permanently private leaves.
for arm in (0,1):
    lo=[rows[i]^sum(1<<tl(v,i) for v in p.RELEASE[arm]) for i in C]
    assert p.union(lo)==p.FULL
    private=[(r & ~p.union([rows[i] for i in C if i!=j])).bit_count() for r,j in zip(lo,C)]
    assert private==[24]*11
    assert [s for s in C if 4 in [tl(v,s) for v in p.RELEASE[arm]]]==([14] if arm else [])
assert [s for s in C if rows[s]>>4&1]==[14,33,63]
print('All-source bounds: full cover, 24 permanently private leaves per chart, inside this cover address 4 removable only by B at 14.')
w=world(1,14)
z=twins(w)
assert [i for i in range(121) if w[i]!=z[i]]==[14]
assert p.work(w)==p.work(z)
assert w[33]==z[33]
# Use the real v16.26 operation on this same translated cover.
for leaf,expected in [(4,w),(488,z)]:
    b=[p.view(rows[i]) for i in C]
    for a in [leaf,191,251,438]:
        rec=atomic.atomic(p.PARENTS,b,0,a)
        assert not rec['trigger']
        b=rec['after']
    assert list(map(tuple,b))==[p.view(expected[i]) for i in C]
    a,path,end=test(expected)
    local=[s.bit_count()-1 for s in path]
    print('Withdrawal',leaf,'local edits',len(path)-1,'first gain',a['first_gain'],'counts at edits 99..102',local[99:103])
    if leaf==4:
        assert a['first_gain'] is None
        base=local; final=end
    else:
        assert end==final and local[:101]==base[:101] and local[101]==101 and base[101]==99
        assert a['first_gain']['address']==4
        assert twins(expected)==w
assert twins(twins(w))==w
print('PASS')
