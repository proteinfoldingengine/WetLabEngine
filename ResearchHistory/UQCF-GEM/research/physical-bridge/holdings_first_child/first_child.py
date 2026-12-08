"""Check indistinguishable siblings, invariant priority experiments and an all-order obstruction."""
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import groupby, permutations, product
from math import factorial, prod
from pathlib import Path
import json
import sys

entry=Path(sys.argv.pop(1))
assert sha256((entry/"test_entry.py").read_bytes()).hexdigest()=="e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0,str(entry))
from test_entry import left, packed, native, producer
rows=(*left,31)
trees=native["completions"](packed(left))
witness=(6,7,1,1,6,11,7,11,11,11,7)
all_palettes=list(permutations(range(5)))
def remap(v,p):
    return sum(1<<p[k] for k in range(5) if v>>k&1)
def signatures(values):
    encodings=[tuple(remap(v,p) for v in values) for p in all_palettes]
    canonical=min(tuple(sorted(v)) for v in encodings)
    minima=[v for v in encodings if tuple(sorted(v))==canonical]
    keys=[tuple(sorted(v[i] for v in minima)) for i in range(len(values))]
    return keys,len(minima)
keys,nlabels=signatures(rows)
for perm in all_palettes:
    transformed=[remap(v,perm) for v in reversed(rows)]
    # Canonical encodings on any relabeling are the same set, in the new site order.
    k,n=signatures(transformed)
    assert k==list(reversed(keys)) and n==nlabels
autos=[p for p in all_palettes if sorted(remap(v,p) for v in rows)==sorted(rows)]
assert len(autos)==nlabels
forced=[(c,trees[0][c]) for c in range(11) if all(t[c]==trees[0][c] for t in trees)]
def children(t):
    groups=defaultdict(list)
    for c,p in sorted(t.items()):groups[p].append(c)
    return dict(sorted(groups.items()))
def presentations(groups,priority=None):
    orders=[]
    for p,cs in groups.items():
        if priority is None: orders.append(list(permutations(cs)));continue
        ordered=sorted(cs,key=lambda c:priority(p,c))
        blocks=[list(permutations(g)) for _,g in groupby(ordered,key=lambda c:priority(p,c))]
        orders.append([sum(parts,()) for parts in product(*blocks)])
    yield from product(*orders)
def encode(groups,ordering):
    g=dict(zip(groups,ordering));idx=[]
    def visit(v):
        idx.append(v)
        return tuple(visit(c) for c in g.get(v,()))
    t=visit(11)
    cols=[sum(1<<i for i,v in enumerate(idx) if rows[v]>>k&1) for k in range(5)]
    q=[producer.coordinate(cols,ch) for ch in producer.layout(t) if ch]
    return idx,t,cols,q
def succeeds(data,palette):
    idx,t,cols,q=data
    try:trace=producer.normalize(cols,t,5,q,order=list(palette))
    except producer.ConstructionFailure as exc:trace=exc.path
    desired=((10,2),(6,0));n=0
    for a,b in zip(trace,trace[1:]):
        if a==b:continue
        site,k=desired[n]
        expected=a[:];expected[k]|=1<<idx.index(site)
        if b!=expected:return False
        n+=1
        if n==2:return True
    return False
wt=dict(enumerate(witness)); wg=children(wt)
byroot=defaultdict(Counter); byinner=defaultdict(Counter); byboth=defaultdict(Counter)
for order in presentations(wg):
    g=dict(zip(wg,order))
    yes=succeeds(encode(wg,order),all_palettes[0])
    for table,key in ((byroot,str(g[11][0])),(byinner,str(g[7])),(byboth,str((g[11][0],g[7])))):
        table[key]["total"]+=1;table[key]["pass"]+=int(yes)
policies=[(d,f) for d in (1,-1) for f in (False,True)]
summary={}; obstruction=None
for tree in trees:
    groups=children(tree)
    @cache
    def check(order):
        return succeeds(encode(groups,order),all_palettes[0])
    for direction,prefer in policies:
        name=("smaller" if direction==1 else "larger")+("_forced_first" if prefer else "")
        rec=summary.setdefault(name,{"all_ties":0,"some_ties":0})
        def priority(p,c):
            return (int(prefer and (c,p) not in forced),tuple(direction*x for x in keys[c]))
        orders=list(presentations(groups,priority))
        results=[check(o) for o in orders]
        rec["all_ties"]+=all(results);rec["some_ties"]+=any(results)
        if tuple(tree[i] for i in range(11))==witness: rec["witness"]=[sum(results),len(results)]
        if all(results) and "example" not in rec:
            passes=sum(all(succeeds(encode(groups,o),pal) for o in orders) for pal in all_palettes)
            rec["example"]={"tree":[tree[i] for i in range(11)],"palettes_all_ties":passes,
                            "tie_orders":len(orders)}
    if obstruction is None and len(groups[11]) in (2,3) and tree[10]!=11:
        ds=encode(groups,tuple(tuple(g) for g in groups.values()))
        if ds[3][0]==1:
            obstruction={"tree":[tree[i] for i in range(11)],"root_children":groups[11],
                         "root_rank":1,"common_labels":sorted(set.intersection(*(set(packed(left)[i]) for i in groups[11])))}
    check.cache_clear()
assert obstruction is not None
print(json.dumps({"trees":len(trees),"forced":forced,"automorphism_label_permutations":autos,
    "site_and_label_automorphisms":len(autos)*prod(factorial(n) for n in Counter(rows).values()),
    "keys":keys,"witness_by_first_root":byroot,"witness_by_site7_order":byinner,
    "witness_joint":byboth,"policies":summary,"obstruction":obstruction},indent=2,sort_keys=True))
