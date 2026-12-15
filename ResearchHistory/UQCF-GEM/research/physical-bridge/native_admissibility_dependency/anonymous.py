"""Analyst's reversible code on two orbits of star atlases. Python 3.12."""
from itertools import combinations, permutations,product
from pathlib import Path
import importlib.util,random
from hashlib import sha1
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
N=14
V=range(N)
def example(n):
    w={14:6,7:4}[n]
    return {b+j:frozenset(b+(j+k)%n for k in range(w))
            for b in range(0,N,n) for j in range(n)}
def rows(X):
    return {i:frozenset(e for e,H in X.items() if i in H) for i in V}
def recover(X):
    assert len(X)==N and len(set(X.values()))==N
    R=rows(X)
    assert len({len(row) for row in R.values()})==1
    assert len({len(H) for H in X.values()})==1
    scores={(i,j):len(R[i]&R[j]) for i,j in combinations(R,2)}
    m=max(scores.values())
    G={i:set() for i in R}
    for (i,j),s in scores.items():
        if s==m: G[i].add(j);G[j].add(i)
    assert all(len(s)==2 for s in G.values())
    return G
def component(G,H):
    found=set(H)
    while True:
        more=found.union(*(G[i] for i in found))
        if more==found:return found
        found=more
def components(G):
    return {frozenset(component(G,{i})) for i in G}
def middle(G,H):
    while len(H)>2:
        ends={i for i in H if len(G[i]&H)==1}
        assert len(ends)==2
        H=H-ends
    assert len(H)==2 and all(len(G[i]&H)==1 for i in H)
    return frozenset(H)
def encode(X):
    G=recover(X)
    return {e:middle(G,H) for e,H in X.items()}
def decode(Y):
    G=recover(Y)
    X={}
    for e,H in Y.items():
        assert len(H)==2 and all(len(G[i]&H)==1 for i in H)
        for _ in range({14:2,7:1}[len(component(G,H))]):
            H=H.union(*(G[i] for i in H))
        X[e]=frozenset(H)
    return X
def relabel(X,p,q):return {q[e]:frozenset(p[i] for i in H) for e,H in X.items()}
def stock(X):
    return tuple((0,)+tuple(sorted(e+1 for e in row)) for row in rows(X).values())
def reject(X):
    try:recover(X)
    except AssertionError:return
    raise AssertionError('corrupt input accepted')
P=(-1,)+(0,)*N
rng=random.Random(151226)
outs=[]
for n in (14,7):
    X=example(n)
    Y=encode(X)
    outs.append(Y)
    assert decode(Y)==X and encode(decode(Y))==Y and recover(X)==recover(Y)
    assert all(len(h)==2 and h<X[e] for e,h in Y.items())
    reject({e:H for e,H in X.items() if e})
    reject({**Y,0:Y[0]-{min(Y[0])}})
    for _ in range(100):
        p,q=rng.sample(list(V),N),rng.sample(list(V),N)
        xp,yp=relabel(X,p,q),relabel(Y,p,q)
        assert encode(xp)==yp and decode(yp)==xp
    perms=0; charts=set();leaves=set()
    for shift in product(range(n),repeat=N//n):
        for sign in product((-1,1),repeat=N//n):
            for swap in permutations(range(N//n)):
                p=[swap[i//n]*n+(shift[i//n]+sign[i//n]*(i%n))%n for i in V]
                back={H:e for e,H in Y.items()}
                q=[back[frozenset(p[i] for i in Y[e])] for e in V]
                assert relabel(X,p,q)==X and relabel(Y,p,q)==Y
                perms+=1
                charts.add(p[0]);leaves.add(q[0])
    assert charts==leaves==set(V)
    s=stock(X);t=stock(Y)
    edits=0
    for i in V:
        for x in sorted(set(s[i])-set(t[i])):
            s=tuple(map(tuple,a.atomic(P,s,i,x)['after']))
            edits+=1
    assert s==t
    h=a.h(P,t)
    assert h==(N//n)*((n+1)//2)
    print('components',sorted(map(len,components(recover(Y)))),'automorphisms',perms,
          'input row',len(stock(X)[0])-1,'output row',len(t[0])-1,'edits',edits,'cover',h)
assert sorted(map(len,stock(outs[0])))==sorted(map(len,stock(outs[1])))
assert sorted(map(len,outs[0].values()))==sorted(map(len,outs[1].values()))
# Erase cross-row matching by permitting independent relabelings inside each row.
assert all(len(rows(outs[0])[i])==len(rows(outs[1])[j]) for i,j in product(V,repeat=2))
R=frozenset(map(frozenset,[(0,4),(0,1,4),(0,1,2,4),(0,1,2,3)]))
autos=[p for p in permutations(range(5)) if frozenset(frozenset(p[x] for x in row) for row in R)==R]
assert autos==[tuple(range(5))]
opts={x:[y for y in range(5) if x!=y and all(x not in row or y in row for row in R)] for x in range(1,5)}
trees={(-1,)+p for p in product(*opts.values())}
assert len(trees)==6
assert all(all(p[x] in row for row in R for x in row if x) for p in trees)
assert all(len({tuple(g[p[x]] for x in range(1,5)) for g in autos})==1 for p in trees)
print('earlier pooled incidence automorphisms',len(autos),'inequivalent compatible rooted expansions',len(trees))
print('100 random renamings per class, exact inverse, transitivity, bad inputs and anonymous local controls passed')
