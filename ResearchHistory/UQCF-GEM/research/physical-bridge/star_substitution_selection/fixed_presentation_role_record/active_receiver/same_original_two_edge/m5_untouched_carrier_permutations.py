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

from functools import lru_cache
cases=[sum(1<<j for j in a) for n in range(1,10) for a in combinations(range(9),n)]
@lru_cache(maxsize=None)
def irank(key):
    return next(m.bit_count() for m in cases if all(m&e for e in key))
def independent(path):
    for n,rows in enumerate(path):
        key=tuple(sorted({sum(1<<j for j in row) for row in rows}))
        assert min(map(len,rows))>=3 and 5<=irank(key)==tau(rows)<=6
        if n:
            assert sum(len(a^b) for a,b in zip(path[n-1],rows))==1
def run(shuffle_pads):
    seed=20261205
    witnesses=set();positions=set();steps=set();lengths=[];total_steps=[];ref=None;seen=0
    for n in range(256):
        rows=([palette]*2 if shuffle_pads else [])+list(orig)
        if n:
            for i in range(len(rows)-1,0,-1):
                seed=(1664525*seed+1013904223)&0xffffffff
                j=seed%(i+1)
                rows[i],rows[j]=rows[j],rows[i]
        if not shuffle_pads: rows=[palette]*2+rows
        route=Path(rows);g=group_parts(list(map(len,rotation)))
        normalize_extras(route,g,3,True,9)
        first=relocate(route,g,2,0,3,True,9)
        req=[e for e in group_core(g,3,True) if min(g[0]) in e]
        at=min(i for i,state in enumerate(route.vertices) if all(r in state for r in req))
        token,=[r for r in req if r not in route.vertices[at-1]]
        assert sorted(names[x] for x in token)==[1,2,6]
        slot=route.vertices[at].index(token)
        current=Counter(route.last)
        steps.add(at);positions.add(slot);witnesses.add(tuple(sorted(names[x] for x in rows[slot])))
        lengths.append(len(route.vertices)-1)
        relocate(route,g,0,1,3,True,9)
        pair=(current,Counter(route.last))
        if n==0: ref=pair
        else: assert pair==ref
        independent(route.vertices)
        total_steps.append(len(route.vertices)-1)
    return dict(shuffle_pads=shuffle_pads,eligible_edits=sorted(steps),positions=len(positions),
        carrier_supports=len(witnesses),first_length=[min(lengths),max(lengths)],all_length=[min(total_steps),max(total_steps)])
for sh in (False,True): print(json.dumps(run(sh),sort_keys=True))
