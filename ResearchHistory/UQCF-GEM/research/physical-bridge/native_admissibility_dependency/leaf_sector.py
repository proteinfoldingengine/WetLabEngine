"""Reconstruct static sectors from all assignments of private leaves."""
from itertools import product
from collections import defaultdict,Counter
from pathlib import Path
from hashlib import sha1
import importlib.util
import numpy as np
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
def ancestors(p,x):
    seen=set()
    while x>=0:
        seen.add(x)
        x=p[x]
    return seen
def check(p,k):
    L=sorted(set(range(1,len(p)))-set(p))
    inn=set(range(len(p)))-set(L)
    groups=defaultdict(set)
    for s in product(a.legal(p),repeat=k):
        if not all(sum(l in row for row in s)==1 for l in L): continue
        assert set().union(*s)==set(range(len(p)))
        groups[tuple(next(i for i,row in enumerate(s) if l in row) for l in L)].add(s)
    assert set(groups)==set(product(range(k),repeat=len(L)))
    for allocation,states in groups.items():
        need=[];allow=[];options=[]
        for i in range(k):
            assigned={l for l,j in zip(L,allocation) if j==i}
            base={0}.union(*(ancestors(p,x) for x in assigned))
            top=inn|assigned
            need.append(tuple(sorted(base)))
            allow.append(tuple(sorted(top)))
            optional=sorted(top-base)
            choices=set()
            for bits in product((0,1),repeat=len(optional)):
                row=base|{x for x,b in zip(optional,bits) if b}
                if all(ancestors(p,x)<=row for x in row): choices.add(tuple(sorted(row)))
            options.append(choices)
        assert set(product(*options))==states
        edges={}
        for s in states:
            for i,row in enumerate(s):
                for x in row[1:]:
                    try: d=a.atomic(p,s,i,x)
                    except ValueError as e:
                        assert str(e) in ('same union','non-leaf')
                        continue
                    t=tuple(map(tuple,d['after']))
                    assert t in states
                    edges[s,t]=(i,x,d['trigger'])
        expected=set()
        for s in states:
            for i,row in enumerate(s):
                for x in set(row)-set(need[i]):
                    candidate=s[:i]+(tuple(y for y in row if y!=x),)+s[i+1:]
                    if candidate in states: expected.add((s,candidate))
        assert expected==set(edges)
        sources=states-{t for s,t in edges}
        sinks=states-{s for s,t in edges}
        assert sources=={tuple(allow)} and sinks=={tuple(need)}
        seen=sinks.copy()
        while True:
            extra={s for s,t in edges if t in seen}-seen
            if not extra: break
            seen|=extra
        assert seen==states
        yield allocation,states,edges
stats=Counter()
for n in range(2,6):
    for q in product(*(range(i) for i in range(1,n))):
        for k in (2,3):
            for alloc,states,edges in check((-1,)+q,k):
                stats['sectors']+=1
                stats['states']+=len(states)
                stats['edges']+=len(edges)
                stats['nontrivial']+=len(states)>1
print('private leaf sector census',dict(stats))
assert a.atomic((-1,0),((0,1),(0,1)),0,1)['after']==[[0],[0,1]]
print('shared leaf holder set can change')
p=(-1,0,1,2,0)
canonical=[]
for (b,i),states,edges in check(p,2):
    if b==i: continue
    assert len(states)==3 and len(edges)==2
    assert all(s[b]==(0,1,2,3) and 4 in s[i] for s in states)
    # Label each basis element by optional memberships, independent of row order.
    code=lambda s:tuple(x for x in s[i] if x in (1,2))
    canonical.append({(code(s),code(t),actor==i,x,tr) for (s,t),(actor,x,tr) in edges.items()})
    assert all(a.factor(p,s,s)['steps']==[] for s in states)
assert canonical[0]==canonical[1]=={((1,2),(1,),True,2,False),((1,),(),True,1,True)}
print('w holder optional memberships xy -> x -> empty; quiet then trigger. Other holder fixed.')
# A diagnostic lift only, no transition is invoked.
labels=[(),(1,),(1,2)]
swaps=[]
for s,t,*rest in sorted(canonical[0]):
    M=np.eye(3)
    j,k=labels.index(s),labels.index(t)
    M[[j,k]]=M[[k,j]]
    swaps.append(M)
constraints=np.vstack([M-np.eye(3) for M in swaps])
assert np.linalg.matrix_rank(constraints)==2
f=np.ones(3)/np.sqrt(3)
pure=np.outer(f,f)
mixed=np.eye(3)/3
assert np.allclose(pure.diagonal(),mixed.diagonal())
for M in swaps:
    assert np.allclose(M@f,f)
    for rho in (pure,mixed): assert np.allclose(M@rho@M.T,rho)
for values in product((0,1),repeat=3):
    D=np.diag(values)
    assert all(np.array_equal(D@M,M@D) for M in swaps)==(len(set(values))==1)
reverse=np.eye(3)[::-1]
assert all(any(np.array_equal(reverse@M@reverse,N) for N in swaps) for M in swaps)
print('common fixed-vector dimension 1, equal diagonal weights in stationary pure and mixed states')
print('only constant invariant diagonal predicates; reversal preserves undirected swap family')
