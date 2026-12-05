"""Replay archive M5 core. The decoder is diagnostic, never inserted in M5."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path as FSPath
import subprocess
import sys

root = FSPath(sys.argv[1]).resolve()
for name, oid in {
    "mechanisms.py": "ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "model.py": "a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"
}.items():
    assert subprocess.check_output(["git","hash-object",str(root/name)],text=True).strip() == oid
sys.path.insert(0,str(root))
from mechanisms import group_core, group_parts, normalize_extras, relocate
from model import Path

def infer(rows):
    E=set(rows)
    V=set().union(*E)
    def same(u,v):
        tr={u:v,v:u}
        return all(frozenset(tr.get(x,x) for x in e) in E for e in E)
    classes={frozenset(v for v in V if same(u,v)) for u in V}
    arcs={(A,B) for A in classes for B in classes if A!=B and
          any(len(e&A)==2 and len(e&B)==1 for e in E)}
    return classes,arcs

def expected(groups):
    G=tuple(map(frozenset,groups))
    return set(G),{(G[i],G[(i+1)%3]) for i in range(3)}

def pairs(E):
    return Counter(frozenset(x) for e in E for x in combinations(e,2))

sizes_seen=0
for sizes in product(range(2,7),repeat=3):
    g=group_parts(sizes)
    rev=[g[0],g[2],g[1]]
    E,F=[group_core(x,3,True) for x in (g,rev)]
    for rows,groups in ((E,g),(F,rev)):
        assert infer(reversed(rows))==expected(groups)
    if len(set(sizes))==1:
        assert pairs(E)==pairs(F) and set(E)!=set(F)
    sizes_seen+=1

g=group_parts([2,4,3])
rev=[g[0],g[2],g[1]]
plus,minus=[group_core(x,3,True) for x in (g,rev)]
neutral=group_core(g,3,False)
receives={}
for name, rows in [('matching',plus),('opposite',minus),('no mixed triples',neutral)]:
    for worker in ('normalize','relocate'):
        r=Path(rows)
        blocks=[set(x) for x in g]
        try:
            if worker=='normalize':
                normalize_extras(r,blocks,3,True,9)
            else:
                relocate(r,blocks,1,2,3,True,9)
        except (StopIteration, RuntimeError) as exc:
            assert (worker == "normalize" and type(exc) is StopIteration or
                    worker == "relocate" and isinstance(exc.__cause__, StopIteration))
            assert name!='matching'
            assert r.last==tuple(rows) and len(r.vertices)==1 and blocks==g
            receives[name,worker]="missing expected row before first edit"
        else:
            assert name=='matching'
            if worker=='relocate':
                assert len(r.vertices)>1
                assert infer(e for e in r.last if len(e)==3)==expected(blocks)
            receives[name,worker]=len(r.vertices)-1
print(json.dumps({"sizes":sizes_seen,"oriented_tables":2*sizes_seen,"results":{" / ".join(k):v for k,v in receives.items()}},sort_keys=True))
