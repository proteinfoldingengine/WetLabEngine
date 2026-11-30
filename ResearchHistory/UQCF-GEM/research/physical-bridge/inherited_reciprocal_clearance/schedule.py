"""Replay isolated reciprocal swaps under all label and deletion order controls."""
from collections import Counter
from itertools import permutations, product
from math import factorial
from unittest.mock import patch
import json

from exchange import mechanisms, verifier, StockPath, child_values


def run(m, encoding, orders=None, stop=False):
    # The diagnostic parent pair and nested initializer are explicit. Within either
    # physical star, relabeled singleton leaves are identified by their old holdings.
    decode = dict(enumerate(encoding))
    encode = {x:i for i,x in decode.items()}
    left = {encode[x] for x in range(m)}
    right = {encode[x] for x in range(m,2*m)}
    route = StockPath([left,right])
    if orders is None:
        route.swap_roots(0,1)
    else:
        for i,src in enumerate((right,left)):
            for x in sorted(src):
                route.toggle(i,x,True)
        for i,order in enumerate(orders):
            for x in order:
                route.toggle(i,encode[x],False)
    projected = [[sorted(r) for r in frame] for frame in route.vertices]
    if stop:
        projected = projected[:2*m+1]
    case = {"identity":["M9",{"h":m,"q":2,"k":2*m,"a":[m,m]},projected[0],{}]}
    with patch.object(mechanisms,"guards",return_value={"path":projected}):
        record = mechanisms.native(case)
    nodes,frames = record["nodes"],record["nested_path"]
    assert not verifier.verify_nested(frames,nodes,record["targets"],2*m)
    mappings = []
    for node in nodes[0]:
        prev,curr = (child_values(f,nodes[node]) for f in (frames[0],frames[-1]))
        mappings.append({decode[x]:decode[y] for x,y in zip(prev,curr)})
    if stop:
        assert all(x==y for mapping in mappings for x,y in mapping.items())
    return mappings


def test(m):
    hits = Counter()
    labels = tuple(range(2*m))
    for encoding in permutations(labels):
        f,g = run(m,encoding)
        assert all(g[y]==x for x,y in f.items())
        hits[tuple(f[x] for x in range(m))]+=1
    assert len(hits)==factorial(m)
    assert len(set(hits.values()))==1
    schedules = Counter()
    mismatch = None
    for left,right in product(permutations(range(m)),permutations(range(m,2*m))):
        f,g = run(m,labels,(left,right))
        reciprocal = all(g[y] == x for x,y in f.items())
        # beta(i)=right[i]-m, alpha(i)=left[i]. beta = inverse(alpha).
        inverse_orders = all(left[right[i]-m]==i for i in range(m))
        assert reciprocal == inverse_orders
        schedules["reciprocal" if reciprocal else "nonreciprocal"]+=1
        if not reciprocal and mismatch is None:
            mismatch = dict(left_deletions=left,right_deletions=right,left_map=f,right_map=g)
    run(m,labels,stop=True)
    return dict(exclusive_width=m, encodings=sum(hits.values()),matchings=len(hits),
                presentations_per_matching=next(iter(hits.values())),deletion_schedules=schedules,
                stop_at_union_child_edits=0,first_nonreciprocal=mismatch)


if __name__=="__main__":
    print(json.dumps([test(m) for m in (2,3)],indent=2,sort_keys=True))
