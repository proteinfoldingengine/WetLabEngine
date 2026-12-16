"""Exhaustive archived-menu replay. Python 3.10+, no external packages."""
import sys
from pathlib import Path
from itertools import permutations, product
from fractions import Fraction as F
from collections import defaultdict
if not __debug__:
    raise RuntimeError("Assertions required")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"kl_branch_origin"))
from scan import a, replay, children, show

def menu(p,r):
    out={}
    for s in children(p,r):
        i,= [j for j in range(3) if r[j]!=s[j]]
        v,=set(r[i])-set(s[i])
        out[i,v]=s
    return out

p=(-1,0,0,1,3)
root=((0,1,3),(0,1,2,3),(0,1,3,4))
hist=defaultdict(list)
covered=0
for r in product(a["legal"](p),repeat=3):
    if set().union(*r)!=set(range(5)):
        continue
    covered+=1
    assert set(replay(p,r))==set(children(p,r))
    hist[frozenset(menu(p,r))].append(r)
print("ordered covering charts including repeats",covered)

def check_fiber(k):
    i,j=[t for t in range(3) if t!=k]
    target=frozenset([(i,1),(j,1)])
    M=hist[target]
    assert len(M)==3
    m={next(b for b in range(3) if 2 in z[b]):z for z in M}
    assert len(m)==3
    for b in (i,j,k):
        z=m[b]
        assert a["h"](p,z)==1
        profile=tuple(int(a["atomic"](p,z,t,1)["trigger"]) for t in (i,j))
        assert profile==(int(b==i),int(b==j))
        if k==2:
            print("menu carrier",show(z),"trigger profile",profile)
    src={}
    private={}
    for order in permutations(range(3)):
        r=tuple(root[t] for t in order)
        if 4 not in r[k]:
            continue
        b=next(t for t in (i,j) if 2 in r[t])
        for s in replay(p,r):
            label=("X" if 3 in s[b] else "Y",b)
            src[label]=s
            out=set(replay(p,s))
            assert out.intersection(M)=={m[b]}
            private[label],=out-set(M)
            if k==2:
                print(label,show(s),"private",show(private[label]))
    assert len(set(src.values()))==len(set(private.values()))==4
    assert len(set(M)|set(src.values())|set(private.values()))==11
    for key,r in src.items():
        assert all(2 in t[key[1]] for t in children(p,r))
    return set(M)|set(src.values())|set(private.values())
assert len(set.union(*(check_fiber(k) for k in range(3))))==33

# Verify all tree/row transports carry input and output blocks consistently.
seen=defaultdict(set)
for perm in permutations(range(1,5)):
    g=(0,)+perm
    tree=[-1]*5
    for v in range(1,5):
        tree[g[v]]=g[p[v]]
    tree=tuple(tree)
    for order in permutations(range(3)):
        r=tuple(tuple(sorted(g[v] for v in root[t])) for t in order)
        k=order.index(2)
        for s in replay(tree,r):
            z,=[t for t in replay(tree,s) if set(menu(tree,t))==
                {(j,g[1]) for j in range(3) if j!=k}]
            seen[tree,k].add(s)
assert len(seen)==72 and all(len(ss)==4 for ss in seen.values())
print("renamed blocks",len(seen),"four arrivals per block")

# Real rotations in the even subspace of the row exchange.
# Ordered columns X1,X2,Y1,Y2; output coordinates M+, M0, L-, N-.
# A common 1/sqrt(2) multiplies each column.
def check(c,s):
    assert c*c+s*s==1
    cols=[(c,s,1,0),(c,s,-1,0),(-s,c,0,1),(-s,c,0,-1)]
    for u,v in product(range(4),repeat=2):
        assert sum(x*y for x,y in zip(cols[u],cols[v]))==2*int(u==v)
    for j,z in enumerate(cols):
        assert tuple(z[:2])+tuple(-x for x in z[2:])==cols[j^1]
        assert sum(v*v for v in z[:2])==1
    assert sum(a*b for a,b in zip(cols[0][:2],cols[2][:2]))==0
    # Conditional chart weights in the M1,M2,M0 basis.
    return [(F(1,2)*z[0]**2,F(1,2)*z[0]**2,z[1]**2) for z in cols[::2]]

for j in range(101):
    t=F(j,100)
    check((1-t*t)/(1+t*t),2*t/(1+t*t))
assert check(1,0)==[(F(1,2),F(1,2),0),(0,0,1)]
# Exact equal weights using integer numerators and common divisor sqrt(2)
# for each conditional M vector, coordinates M+, M0.
u,w=(1,1),(-1,1)
assert sum(x*y for x,y in zip(u,w))==0
for v in (u,w):
    assert (F(v[0]**2,4),F(v[0]**2,4),F(v[1]**2,2))==(F(1,4),F(1,4),F(1,2))
print("101 rational rotations passed, plus exact equal-weight control")
print("P(menu)=1/2 for each source, conditional trigger gaps 1/2 and 0")
both=check(F(3,5),F(4,5))
assert all(min(v)>0 for v in both)
assert abs(both[0][0]-both[1][0])==F(7,50)
print("same occupied chart support, conditional trigger gap 7/50 versus 0")
