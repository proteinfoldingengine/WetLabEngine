"""Enumerate labeled roots and trees. Input to infer is just a set of sets."""
import itertools as it
from collections import Counter,defaultdict
from hashlib import sha1
import importlib.util
from pathlib import Path
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
def parents(n):
    for root in range(n):
        for p in it.product(*[[-1] if v==root else [x for x in range(n) if x!=v] for v in range(n)]):
            paths={}
            for v in range(n):
                seen=set()
                while v!=-1 and v not in seen:
                    seen.add(v)
                    v=p[v]
                if v!=-1: break
                paths[len(paths)]=seen
            if len(paths)==n: yield p,paths
def profiles(rows):
    return {v:frozenset(s for s in rows if v in s) for v in set().union(*rows)}
def infer(rows):
    H=profiles(rows)
    if len(set(H.values()))!=len(H): return None
    result={}
    for x,h in H.items():
        up=[y for y,k in H.items() if h<k]
        nearest=[y for y in up if not any(h<H[u]<H[y] for u in up)]
        if not up:
            assert h==rows
            result[x]=-1
        else:
            assert len(nearest)==1
            result[x]=nearest[0]
    return result
def agrees(rows,p):
    return all(all(p[x]<0 or p[x] in s for x in s) for s in rows)
def sector(p,paths):
    root=p.index(-1)
    V=set(range(len(p)))
    leaves=sorted(V-set(p))
    order=[root]+sorted(V-{root})
    native=tuple([-1]+[order.index(p[x]) for x in order[1:]])
    views=[frozenset(order[x] for x in s) for s in a.legal(native)]
    options={}
    for size in range(len(leaves)+1):
        for part in it.combinations(leaves,size):
            part=frozenset(part)
            base={root}.union(*(paths[x] for x in part))
            free=sorted(V-set(leaves)-base)
            generated={frozenset(base.union(*(paths[x] for x,b in zip(free,bits) if b)))
                       for bits in it.product((0,1),repeat=len(free))}
            stock={s for s in views if s.intersection(leaves)==part}
            assert generated==stock
            options[part]=stock
    for k in [2,3]:
        for assignment in it.product(range(k),repeat=len(leaves)):
            sets=[options[frozenset(x for x,j in zip(leaves,assignment) if i==j)] for i in range(k)]
            yield frozenset().union(*sets)
groups=defaultdict(set)
stats=Counter()
for n in range(2,6):
    trees=dict(parents(n))
    assert len(trees)==n**(n-1)
    for p,paths in trees.items():
        stats['trees']+=1
        for obs in sector(p,paths):
            stats['allocations']+=1
            groups[obs].add(p)
            result=infer(obs)
            if result is None: continue
            assert result==dict(enumerate(p))
            H=profiles(obs)
            assert all((H[x]<=H[y])==(y in paths[x]) for x in H for y in H)
            stats['distinct_allocations']+=1
print('counts',dict(stats))
classes=Counter()
for obs,ps in groups.items():
    d=infer(obs)
    if d is not None: assert len(ps)==1
    classes['distinct' if d else ('tie_unique' if len(ps)==1 else 'tie_ambiguous')]+=1
print('pooled data sets',len(groups),dict(classes))
p=(-1,0,1,2,0)
R=frozenset(map(frozenset,[(0,4),(0,1,4),(0,1,2,4),(0,1,2,3)]))
for perm in it.permutations(range(5)):
    obs=frozenset(frozenset(perm[x] for x in s) for s in R)
    predicted=infer(obs)
    assert predicted=={perm[x]:perm[y] if y>=0 else -1 for x,y in enumerate(p)}
    assert len(groups[obs])==1
alts={q for q in trees if agrees(R,q)}
assert len(alts)==6 and groups[R]=={p}
print('prior example: compatible',len(alts),'complete-sector trees',len(groups[R]),'all 120 name permutations passed')
short=R-{frozenset((0,1,4))}
assert infer(short) is None
assert profiles(short)[1]==profiles(short)[2]
print('missing middle: profiles x,y coincide. Compatible trees',sum(agrees(short,q) for q in trees))
s=((0,1,2,4),(0,1,2,3))
def menu(p,s):
    out={}
    for i,row in enumerate(s):
        for x in row[1:]:
            try:d=a.atomic(p,s,i,x)
            except ValueError as exc:
                assert str(exc) in ('non-leaf','same union')
                continue
            out[i,x]=tuple(map(tuple,d['after']))
    return out
star=(-1,0,0,0,0)
assert star in alts and (0,1) in menu(star,s) and (0,1) not in menu(p,s)
print('chain vs star first menus',sorted(menu(p,s)), sorted(menu(star,s)))
states=[(row,s[1]) for row in [(0,4),(0,1,4),(0,1,2,4)]]
edges={(u,t) for u in states for t in menu(p,u).values()}
neighbors={(u,t) for u,t in it.permutations(states,2) if len(set(u[0])^set(t[0]))==1}
assert edges=={(states[2],states[1]),(states[1],states[0])}
assert neighbors==edges|{(t,u) for u,t in edges}
print('unordered adjacency',len(neighbors)//2,'stock oriented edits',len(edges))
for obs,ps in groups.items():
    if len(ps)>1:
        print('ambiguity witness',sorted(tuple(sorted(s)) for s in obs),sorted(ps)[:2])
        break
