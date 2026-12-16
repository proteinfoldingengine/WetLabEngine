"""Replay all first steps through the stock rule. No time parameter."""
from pathlib import Path
from hashlib import sha1
from collections import Counter
import runpy
if not __debug__:
    raise RuntimeError("Use assertions")
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
a=runpy.run_path(str(path))
def edits(p,r):
    for i,y in enumerate(r):
        for v in y[1:]:
            try:
                yield a['atomic'](p,r,i,v)
            except ValueError as e:
                assert str(e) in ['same union','non-leaf']
def show(r):
    return '/'.join(''.join(map(str,x)) for x in r)
C=Counter()
cases=[]
seen=set()
for _,p in a['shapes'](5):
    for r in a['covers'](p):
        m=list(edits(p,r))
        C['sources']+=1
        C['nonterminal']+=bool(m)
        C['moves']+=len(m)
        leaves=set(range(1,len(p)))-set(p)
        C['global_leaf_enabled']+=any(x['leaf'] in leaves for x in m)
        for x in m:
            child=tuple(map(tuple,x['after']))
            key=(p,child,x['index'],x['leaf'])
            assert key not in seen
            seen.add(key)
            i=x['index']
            assert child[:i]+(tuple(sorted(child[i]+(x['leaf'],))),)+child[i+1:]==r
        if m and all(x['delta_h'] for x in m):
            cases.append((p,r,m))
from itertools import permutations
def norm(p,r,drop):
    out=[]
    for order in permutations(range(1,len(p))):
        g=(0,)+order
        if any(g[p[j]]!=p[g[j]] for j in range(1,len(p))):
            continue
        out.append(tuple(sorted(tuple(sorted(g[j] for j in row)) for row in r if not drop or len(row)>1)))
    return (p,min(out))
def leafset(p):
    return set(range(1,len(p)))-set(p)
def trim(p,r):
    L=leafset(p)
    out=[]
    for row in r:
        y={0}
        for j in L.intersection(row):
            while j:
                y.add(j)
                j=p[j]
        out.append(tuple(sorted(y)))
    return tuple(out)

from collections import defaultdict
def actions(p,n):
    for order in permutations(range(1,len(p))):
        g=(0,)+order
        if all(g[p[j]]==p[g[j]] for j in range(1,len(p))):
            for pi in permutations(range(n)):
                yield g,pi
def act(r,g,pi):
    return tuple(tuple(sorted(g[j] for j in r[i])) for i in pi)
def child(x):
    return tuple(map(tuple,x['after']))
def forced(p,r):
    x=list(edits(p,r))
    return x and all(z['delta_h']==1 for z in x)
def later(p,r):
    yield r
    for x in edits(p,r):
        yield from later(p,child(x))

closure={}
pred=defaultdict(set)
for p,r,m in cases:
    for g,pi in actions(p,len(r)):
        src=act(r,g,pi)
        dst=frozenset(act(child(x),g,pi) for x in m)
        assert forced(p,src)
        assert dst==frozenset(child(x) for x in edits(p,src))
        closure[p,src]=dst
        for t in dst:
            pred[p,t].add(src)
assert len(closure)==146 and Counter(map(len,pred.values()))=={1:100,2:38}
# The full relabelled class has disjoint target supports outside the collisions.
# Inside a collision use one of two directions selected by local structure.
def label(p,r):
    branches={(-1,0,0,1,2):(1,2),(-1,0,0,0,1):(2,3)}
    if p not in branches:
        return 0
    x=next(edits(p,r))
    if p==(-1,0,0,1,2):
        return branches[p].index(x['leaf'])
    row=r[x['index']]
    return branches[p].index(next(v for v in branches[p] if v in row))
for (p,t),sources in pred.items():
    if len(sources)==2:
        u,v=sources
        assert closure[p,u]==closure[p,v]=={t}
        assert {label(p,u),label(p,v)}=={0,1}
        assert any(act(t,g,pi)==t and act(u,g,pi)==v for g,pi in actions(p,len(u)))
        for g,pi in actions(p,len(u)):
            j=1 if p==(-1,0,0,1,2) else 2
            assert label(p,act(u,g,pi))==label(p,u)^(g[j]!=j)
# A fixed tag vector is invariant under either tag permutation.
supports=set()
for (p,r),out in closure.items():
    for t in out:
        allowed=(0,1) if len(pred[p,t])==1 else (label(p,r),)
        for z in allowed:
            assert (p,t,z) not in supports
            supports.add((p,t,z))

print("Full scan",sorted(C.items()))
assert (C['sources'],C['nonterminal'],C['global_leaf_enabled'],len(seen))==(3522,3416,3219,19995)
assert len(cases)==20
print("After tree automorphisms and row permutations:",len({norm(p,r,False) for p,r,_ in cases}))
print("Also ignoring root-only rows:",len({norm(p,r,True) for p,r,_ in cases}))
print("Relabelled closure: 146 sources; 100 single-source and 38 double-source destinations.")
print("ID parents | rows | h change | moves (row,vertex) | terminal | symmetric inert-tag block")
stats=Counter()
for j,(p,r,m) in enumerate(cases,1):
    h=a['h'](p,r)
    t=trim(p,r)
    assert not list(edits(p,t))
    assert all(sum(l in y for y in r)==1 for l in leafset(p))
    assert all(x['leaf'] not in leafset(p) for x in m)
    assert all(a['h'](p,z)==h+1 for z in list(later(p,r))[1:])
    assert all({v for v in y if v in leafset(p)}==set(t[i])&leafset(p) for i,y in enumerate(r))
    assert all(z==t for z in later(p,r) if not list(edits(p,z)))
    assert len(a['factor'](p,r,t)['steps'])==len(m)
    blocked=all(len(pred[p,child(x)])==2 for x in m)
    stats[h,len(m),blocked]+=1
    print('%02d'%j,p,'|',show(r),'|',f'{h}->{h+1}','|',
          [(x['index'],x['leaf']) for x in m],'|',show(t),'|', 'yes' if blocked else 'no')
print("Counts by (h, moves, block)",sorted(stats.items()))
assert sum(k for (h,m,b),k in stats.items() if b)==8
assert sum(k for (h,m,b),k in stats.items() if m==2)==2
print("PASS")
print("Receipt differences for the colliding pairs, excluding complete charts")
for i in [8,10,16,18]:
    p,r,m=cases[i]
    q,s,n=cases[i+1]
    x,y=m[0],n[0]
    assert p==q and child(x)==child(y) and len(m)==len(n)==1
    diff=sorted(k for k in x if k not in ('before','after') and x[k]!=y[k])
    assert diff==(['index','leaf'] if i<16 else ['index'])
    print(i+1,i+2,diff)
