"""Exhaustive one-fork audit, Python 3.10+, standard library."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from functools import lru_cache
from hashlib import sha1
import runpy
if not __debug__:
    raise RuntimeError("Assertions required")
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
a=runpy.run_path(str(path))

@lru_cache(None)
def children(p,r):
    out=[]
    for i,y in enumerate(r):
        for v in y[1:]:
            if any(p[w]==v for w in y):
                continue
            if not any(v in z for j,z in enumerate(r) if j!=i):
                continue
            u=list(r)
            u[i]=tuple(w for w in y if w!=v)
            out.append(tuple(u))
    return tuple(out)

def replay(p,r):
    out=[]
    for i,y in enumerate(r):
        for v in y[1:]:
            try:
                e=a["atomic"](p,r,i,v)
            except ValueError as err:
                assert str(err) in ("same union","non-leaf")
            else:
                out.append(tuple(map(tuple,e["after"])))
    assert tuple(out)==children(p,r)
    return out

@lru_cache(None)
def two(p,r):
    return Counter(t for s in children(p,r) for t in children(p,s))

def show(r):
    return '/'.join(''.join(map(str,y)) for y in r)

def scan():
    counts=Counter()
    best={}
    for _,p in a["shapes"](5):
        for r in a["covers"](p):
            first=replay(p,r)
            counts["sources"]+=1
            counts["edits"]+=len(first)
            for x,y in combinations(first,2):
                counts["forks"]+=1
                m=tuple(tuple(i for i in s if i in t) for s,t in zip(x,y))
                valid=len(set().union(*m))==len(p)
                assert set(children(p,x))&set(children(p,y))==({m} if valid else set())
                left,right=two(p,x),two(p,y)
                common=left.keys()&right.keys()
                assert common==(set(children(p,m)) if valid else set())
                if valid: counts["one shared at depth one"]+=1
                if len(common)<2: continue
                counts["multiple shared at depth two"]+=1
                sizes={len(children(p,z)) for z in common}
                if len(sizes)>1:
                    counts["distinct next counts"]+=1
                    if 0 in sizes: counts["active vs quiet"]+=1
                if len(first)!=2: continue
                print("sole fork",p,show(r),sorted((show(z),len(children(p,z))) for z in common))
                counts["exactly two initial edits and multiple shared"]+=1
                if len(sizes)<2: continue
                counts["exactly two initial edits and distinct next counts"]+=1
                if len(common)==2 and len({left[z]*right[z] for z in common})==1:
                    counts["balanced products and distinct next counts with sole fork"]+=1
                    key=(sum(len(v)-1 for v in r),len(p),len(r))
                    best.setdefault(key,(p,r))
    print(sorted(counts.items()))
    print("smallest by nonroot memberships, tree size, rows",min(best),best[min(best)])
    print("cache",children.cache_info().currsize)

if __name__=="__main__":
    scan()
