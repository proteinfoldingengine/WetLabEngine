"""Exact finite tests. Python 3.10+, standard library only."""
import contextlib, io, runpy
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations, product
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions required")
path=Path(__file__).resolve().parents[1]/"kl_internal_capacity/check.py"
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    data=runpy.run_path(str(path))
assert buf.getvalue()==path.with_name("results.txt").read_text()
a,edits,act,actions,child,p,P,Q,C,A,B,T=[data[k] for k in
    ("a","edits","act","actions","child","p","P","Q","C","A","B","T")]
print("internal capacity and stationarity replays matched")
def immediate(p,r):
    return {r}|{child(e) for e in edits(p,r)}
def meet(r,s):
    return tuple(tuple(x for x in u if x in v) for u,v in zip(r,s))
def classify(p,r,s):
    z=meet(r,s)
    if set().union(*z)!=set(range(len(p))):
        return 0
    # A repeated global leaf is deletable, as is any row tip internal
    # to the tree because another row must cover its child.
    parents=set(p)
    tips=[x for row in z for x in row if x and not any(p[y]==x for y in row)]
    return 2 if len(tips)!=len(set(tips)) or parents.intersection(tips) else 1

counts=Counter()
step=Counter()
n=0
for _,tree in a["shapes"](5):
    groups=defaultdict(list)
    for r in a["covers"](tree):
        groups[len(r)].append(r)
        n+=1
    for group in groups.values():
        out={r:immediate(tree,r) for r in group}
        for r,s in combinations(group,2):
            step[len(out[r]&out[s])]+=1
            counts[classify(tree,r,s)]+=1
assert n==3522 and max(step)==1
print("stock starts",n,"same-tree same-row-count unordered pairs",sum(counts.values()))
print("single withdrawal or idle, shared outputs",sorted(step.items()))
print("descendant overlap, 2 means at least two",sorted(counts.items()))

def descendants(u):
    seen={u}
    stack=[u]
    while stack:
        for v in immediate(p,stack.pop())-seen:
            seen.add(v)
            stack.append(v)
    return seen
blocks=set()
for g,pi in actions(p,3):
    x,y,z,u,v,t=[act(r,g,pi) for r in (P,Q,C,A,B,T)]
    assert [len(immediate(p,r))-1 for r in (x,y,z,u,v,t)]==[1,1,2,1,1,0]
    assert immediate(p,x)=={x,t} and immediate(p,y)=={y,t}
    assert immediate(p,z)=={z,u,v}
    assert descendants(u)=={u,t} and descendants(v)=={v,t}
    assert descendants(t)=={t}
    assert all(descendants(r)&descendants(s)=={t} for r,s in combinations((u,v,t),2))
    assert descendants(z)&descendants(u)=={u,t}
    blocks.add((frozenset([x,y]),z,frozenset([u,v]),t))
assert len(blocks)==6
assert len(set().union(*(x|u|{z,t} for x,z,u,t in blocks)))==36
print("renamed blocks",len(blocks),"disjoint basis charts",36)
# Symmetric and antisymmetric modes are paired by the inherited transport.
# In basis (symmetric, C, antisymmetric) to (symmetric, T, antisymmetric)
# use H_2 direct sum 1. Represent rows with common denominator sqrt(2)
# on the symmetric block. Test the sign under exchange separately.
H=((1,1),(1,-1))
for i,j in product(range(2),repeat=2):
    assert sum(H[k][i]*H[k][j] for k in range(2))==2*int(i==j)
def display(col):
    d,t=col
    return F(d*d,4),F(d*d,4),F(t*t,2)
assert display(H[0])==display(H[1])==(F(1,4),F(1,4),F(1,2))
assert sum(H[0][i]*H[1][i] for i in range(2))==0
print("display weights on A,B,T for both inputs: 1/4 1/4 1/2")
print("contrast: initial menu 1, all descendant chart tests 0, coherent global test 1")
# Explicit exhaustive descendant check for all pairs of the 6 charts.
for x,z,u,t in blocks:
    for r,s in combinations(x|u|{z,t},2):
        assert min(2,len(descendants(r)&descendants(s)))==classify(p,r,s)
print("direct reachability cross-checks",15*len(blocks))
