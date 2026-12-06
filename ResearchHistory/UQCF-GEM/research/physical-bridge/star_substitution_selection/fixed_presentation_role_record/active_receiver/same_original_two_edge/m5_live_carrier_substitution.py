"""Exploratory PR #201 live-carrier controls. Supply a local copy of the pinned archive directory."""
from collections import Counter
from itertools import combinations
from pathlib import Path as File
import json, subprocess, sys

root=File(sys.argv[1]).resolve()
for name,expected in {"mechanisms.py":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
                      "model.py":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"}.items():
    assert subprocess.check_output(["git","hash-object",str(root/name)],text=True).strip()==expected
sys.path.insert(0,str(root))
from mechanisms import group_core, group_parts, relocate, normalize_extras
from model import Path,tau

initial_physical=[(0,1),(2,3,4,5),(6,7,8)]
palette=frozenset(range(9))
rotation=initial_physical[2:]+initial_physical[:2]
names=sum(rotation,())
encode={v:i for i,v in enumerate(names)}
orig=[frozenset(encode[v] for v in r) for r in group_core(initial_physical,3,True)]

def first(pads):
    route=Path([palette]*pads+orig)
    groups=group_parts(list(map(len,rotation)))
    normalize_extras(route,groups,3,True,9)
    relocate(route,groups,2,0,3,True,9)
    return route,groups

def independent_rank(rows):
    return next(n for n in range(1,10)
        if any(all(set(labels)&e for e in rows) for labels in combinations(range(9),n)))

def check(route):
    for i,rows in enumerate(route.vertices):
        assert min(map(len,rows))>=3
        assert 5<=independent_rank(rows)==tau(rows)<=6
        if i:
            assert sum(len(a^b) for a,b in zip(rows,route.vertices[i-1]))==1

raw,_=first(0)
route,g=first(2)
check(raw);check(route)
assert len(raw.vertices)==len(route.vertices)==45
assert all(tuple(p[2:])==q and p[:2]==(palette,palette) for p,q in zip(route.vertices,raw.vertices))
mover=min(g[0]); assert names[mover]==6
required=[r for r in group_core(g,3,True) if mover in r]
assert min(i for i,x in enumerate(route.vertices) if all(r in x for r in required))==14
token,=[r for r in required if r not in route.vertices[13]]
assert sorted(names[v] for v in token)==[1,2,6]
carrier=route.vertices[14].index(token)
assert carrier==14 # 12 without the two added padding rows

def attempt(p,groups):
    old=p.last; size=len(p.vertices)
    try:
        return relocate(p,groups,0,1,3,True,9)
    except RuntimeError as exc:
        assert isinstance(exc.__cause__,StopIteration)
        assert groups==g and p.last==old and len(p.vertices)==size
        return None

assert attempt(Path(route.vertices[13]),[s.copy() for s in g]) is None
out={}
for mode,i in (("genuine",14),("copy_before_source",13),("swap_same_multiset",14),("both_copies",14)):
    p=Path(route.vertices[i]); old=p.last
    if mode!="genuine": p.replace(0,token)
    if mode=="swap_same_multiset":
        p.replace(carrier,palette)
        assert Counter(p.last)==Counter(old)
    if mode=="both_copies": assert set(p.last)==set(old)
    second=attempt(p,[s.copy() for s in g]); assert second is not None
    slots=second["slots"]
    assert (carrier in slots)==(mode=="genuine")
    assert (0 in slots)==(mode!="genuine")
    for a,b in zip(route.vertices[i:],route.vertices[i+1:]):
        v,=[j for j,(x,y) in enumerate(zip(a,b)) if x!=y]
        assert p.last[v]==a[v]
        p.replace(v,b[v])
    check(p)
    out[mode]=dict(slots=slots,final=p.last,remaining=[j for j,row in enumerate(p.last) if row==token])

assert Counter(out["genuine"]["final"])==Counter(out["swap_same_multiset"]["final"])
assert out["genuine"]["remaining"]==out["swap_same_multiset"]["remaining"]==[]
assert out["copy_before_source"]["remaining"]==out["both_copies"]["remaining"]==[carrier]
print(json.dumps({k:{n:v for n,v in row.items() if n!="final"} for k,row in out.items()},indent=2,sort_keys=True))
