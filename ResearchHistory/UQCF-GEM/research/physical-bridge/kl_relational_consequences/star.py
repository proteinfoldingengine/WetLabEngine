"""Cover preservation on the two-holder star. Offline count and isometry checks."""
from pathlib import Path
from itertools import product, combinations
from hashlib import sha1
import runpy
import math
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
path=Path(__file__).resolve().parents[1]/"kl_leaf_access"/"stock"/"atomic.py"
raw=path.read_bytes()
assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="c10ac57f988a439144e21898bd2b33ece0838a9b"
atomic=runpy.run_path(str(path))
def rows(s):
    return tuple((0,)+tuple(j for j,x in enumerate(s,1) if x&h) for h in (1,2))
def cover(s):
    return atomic["h"]((-1,)+(0,)*len(s),rows(s))
def flip(t):
    return tuple(3-j if j!=3 else j for j in t)
def transpose(s,i):
    return s[:i]+(s[i+1],s[i])+s[i+2:]
def same(a,b):
    assert np.max(np.abs(a-b)) < 1.e-11
def tag(s):
    return tuple(int(x==3) for x in s)
def coefficient(s,t,p):
    # t must be a legal terminal for s. None is the independent flag control.
    m=s.count(3)
    if not m:
        return 1.
    if p is None or (1 in s and 2 in s):
        return 2.**(-m/2)
    r=2 if m==len(s) else 1
    return math.sqrt(p/r) if len(set(t))==1 else math.sqrt((1-p)/(2**m-r))
def tests(n):
    inp=list(product((1,2,3),repeat=n))
    out=list(product((1,2),repeat=n))
    # Cross-check with atomic.py on every pair (including rejected endpoints).
    legal={s:[] for s in inp}
    for s in inp:
        for t in out:
            allowed=all(u&v for u,v in zip(s,t))
            if n<=4:
                try:
                    atomic["factor"]((-1,)+(0,)*n,rows(s),rows(t))
                except ValueError as exc:
                    assert not allowed and str(exc)=="endpoint"
                else:
                    assert allowed
            if allowed:
                legal[s].append(t)
    P={s:int(cover(s)==1) for s in inp}
    assert all(P[s]==int(not(1 in s and 2 in s)) for s in inp)
    N=2**(n+1)-1
    assert sum(P.values())==N
    assert sum(map(len,legal.values()))==4**n
    for p in (0.,.25,.5,1.,None):
        # Use sparse, mutually disjoint column supports. This checks the
        # Gram matrix AND the off-diagonal entries of the compressed cover.
        occupied=set()
        V={}
        for s in inp:
            V[s]={}
            for t in legal[s]:
                y=(t,tag(s))
                assert y not in occupied
                occupied.add(y)
                V[s][t]=coefficient(s,t,p)
            same(sum(v*v for v in V[s].values()),1.)
            q=sum(v*v*P[t] for t,v in V[s].items())
            if p is not None:
                same(q,P[s]*(p if 3 in s else 1.))
        for s in inp:
            for t,v in V[s].items():
                assert tag(flip(s))==tag(s) and V[flip(s)][flip(t)]==v
                for j in range(n-1):
                    assert tag(transpose(s,j))==transpose(tag(s),j)
                    assert V[transpose(s,j)][transpose(t,j)]==v
        if p==1.:
            for i,j in combinations(range(n),2):
                for u,v in [(i,j),(j,i)]:
                    for label in (1,2):
                        s=tuple(label if x==u else 3 for x in range(n))
                        same(sum(a*a for t,a in V[s].items() if t[v]==label),1.)
        if p is None:
            for s in inp:
                for t,v in V[s].items():
                    same(v, math.prod(1/math.sqrt(2) if x==3 else 1. for x in s))
    print(n, len(inp), len(out), len(occupied), N, (N+1)//2, N-2*(2**n-1))
print("leaves | inputs | terminals | legal pairs | h1 inputs | min tags for h retention | deficit one tag below")
for n in range(2,7):
    tests(n)
print("All legal pairs checked for n=2..6. All pairs tested by inherited factor for n=2..4.")
print("Four common retention choices plus independent flags. Isometry, support, both symmetries, all ordered pairs: PASS.")
