"""Four-chart equal-work counterexample; exploratory, unreviewed."""
import importlib.util
from pathlib import Path
from hashlib import sha1
from itertools import combinations, product
from collections import Counter
import json
p=Path(__file__).resolve().parent.parent/"kl_leaf_access"/"stock"/"atomic.py"
b=p.read_bytes()
assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()=="c10ac57f988a439144e21898bd2b33ece0838a9b"
spec=importlib.util.spec_from_file_location("atomic",p)
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
parents=(-1,)+(0,)*18
init=((0,2,4,5),(0,1,2,3,4,5),(0,1,3,*range(6,11)),(0,2,3,*range(11,19)))
def edit(s,i,l):
    try: r=a.atomic(parents,s,i,l)
    except ValueError as e:
        assert str(e) in ("leaf","same union")
        return None
    return tuple(tuple(row) for row in r["after"])
def check(s):
    assert set().union(*map(set,s))==set(range(19))
    possible={(i,l) for i,l in product(range(4),range(1,19)) if edit(s,i,l) is not None}
    masks={l:tuple(i for i,row in enumerate(s) if l in row) for l in range(1,19)}
    assert possible=={(i,l) for l,holders in masks.items() for i in holders if len(holders)>1}
    pairs=tuple(combinations(range(4),2))
    work=tuple(4*len(set(s[i])^set(s[j])) for i,j in pairs)
    min_edges=tuple(e for e,w in zip(pairs,work) if w==min(work))
    assert min_edges==((0,1),)
    return {"sizes":[len(row)-1 for row in s],"work":work,"edges":min_edges,
            "C":s[2],"C_legal":[l for i,l in sorted(possible) if i==2],
            "holder_histogram":[(k,v) for k,v in sorted(Counter(masks.values()).items())]}
hist=[]
for word in ((1,2),(3,4)):
    s=init; trace=[check(s)]
    for l in word:
        s=edit(s,1,l); assert s is not None
        trace.append(check(s))
    hist.append(trace)
p,q=(h[-1] for h in hist)
for key in ("sizes","work","edges","C"):
    assert p[key]==q[key],key
assert len(p["C_legal"])==1 and len(q["C_legal"])==2
assert p["holder_histogram"]!=q["holder_histogram"]
print(json.dumps(dict(pair_order=list(combinations(range(4),2)),words=[[1,2],[3,4]],histories=hist),sort_keys=True,indent=2))
