"""Exact checks from the pinned sibling chart inputs. Run without -O."""
import sys,runpy
from collections import Counter
from math import prod
from itertools import product
if not __debug__:raise RuntimeError('Run with assertions')
from shared import chart as base
sys.path.insert(0,str(base))
import atomic,pr169_replay as p
o=runpy.run_path(str(base/'orbit_probe.py'))
def holders(x):
    return tuple(i for i in o['charts'] if x>>i&1)
H=tuple(map(holders,o['orbit']))
assert len(H)==968 and set(map(len,H))=={25}
def quantum(h):
    D=prod((1<<k)-1 for k in h)
    T=prod(h)
    r=(D+T-1)//T
    assert T*(r-1)<D<=T*r and T*r-D<T
    return D,T,r
d,t,r=quantum(list(map(len,H)))
print('Original incidence surplus',sum(len(x)-1 for x in H))
assert sum(len(x)-1 for x in H)==23232
print('Ceiling log2 of all accessible charts, terminal charts, minimum complement',[(n-1).bit_length() for n in (d,t,r)])
assert (r-1).bit_length()==19705
def atomic_checks(before):
    k=sum(len(row)-1 for row in before)-1
    parent=(-1,)+(0,)*k
    owner=Counter(l for row in before for l in row[1:])
    assert set(owner)==set(range(1,k+1)) and sorted(owner.values())==[1]*(k-1)+[2]
    l=next(x for x in owner if owner[x]==2)
    outputs=[]
    for i,row in enumerate(before):
        if l not in row:continue
        rec=atomic.atomic(parent,before,i,l)
        assert all(n==1 for n in Counter(x for v in rec['after'] for x in v[1:]).values())
        for j,y in enumerate(rec['after']):
            for x in y[1:]:
                try:atomic.atomic(parent,rec['after'],j,x)
                except ValueError as e:assert str(e)=='same union'
                else:raise AssertionError('terminal move')
        outputs.append((i,l,rec['tau_before'],rec['tau_after'],rec['trigger']))
    assert {x[-1] for x in outputs}=={True,False}
    assert len(outputs)==2
    return outputs
print('Two leaves. Actor, leaf, covers before/after, trigger',atomic_checks(((0,1,2),(0,1))))
# Every leaf retains a holder in the stock 11-chart cover. Retain one
# more holder for the first leaf. Omit 109 root-only rows for cover checks.
cover=p.C
kept=[next(i for i in cover if i in h) for h in H]
extra=next(i for i in H[0] if i not in cover)
vs=cover+(extra,)
before=[(0,)+tuple(j for j,i in enumerate(kept,1) if i==v) for v in cover]+[(0,1)]
assert all(len(y)>2 for y in before[:-1])
assert all(v in H[x-1] for v,row in zip(vs,before) for x in row[1:])
print('Atlas. Actor, leaf, covers before/after, trigger',[(vs[i],*tail) for i,*tail in atomic_checks(before)])
# Small descendant universes: saturating legal assignments by matching.
# Label j in row i stands for bit i set in column j.
def small(h):
    D,T,r=quantum(h)
    left=list(product(*(range(1,1<<k) for k in h)))
    right=list(product(*(tuple(1<<j for j in range(k)) for k in h)))
    assert len(left)==D and len(right)==T
    options={x:[y for y in right if all(a&b for a,b in zip(x,y))] for x in left}
    # Check literal Hall inequalities by enumerating subsets of terminals.
    # Any set X of inputs is included among all inputs whose lists lie in N(X).
    worst=0
    from itertools import combinations
    for count in range(1,T+1):
        for ys in combinations(right,count):
            s=set(ys)
            n=sum(all(y in s for y in v) for v in options.values())
            worst=max(worst,(n+count-1)//count)
    assert worst==r
    print('Hall minimum',h,'D,T,r',D,T,r)
for h in [(1,1),(2,2),(2,3),(3,3),(2,2,2),(3,4)]:small(h)
print('PASS')
