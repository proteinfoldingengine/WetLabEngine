"""Verify the compact ternary counting obstruction and physical choices at one actual read."""
from collections import Counter
from itertools import permutations,product
import json
import sys
from receiver import (COUNT,G,H,K,L,NODES,RECEIVER,TGT,TREE,V,columns,last_visit,preparation,stock,table,verifier)


def replay():
    order=(0,1,3,4,2,5)
    p=stock.normalize(preparation(),TREE,K,TGT,order)
    f=table(p[last_visit(p)],COUNT)
    roles=f[V]
    counts=Counter()
    for sites,labels in product(permutations((G,H,L)),permutations(roles)):
        tree=tuple(tuple(() for t in NODES[s]) for s in sites)
        vs=[V]+[t for s in sites for t in [s]+NODES[s]]
        src=columns([[labels.index(z) for z in f[t]] for t in vs],3)
        q=[2]+[2 for s in sites if NODES[s]]
        trace=[]
        word=stock.normalize(src,tree,3,q,trace=trace)
        _,_,end=verifier.model(tree,q,3)
        verifier.path_check(tree,3,q,word,src,end)
        ev,=[e for e in trace if e["kind"]=="anchor"]
        pair=tuple(sorted(sites[j] for j in ev["pair"]))
        z=labels[ev["label"]]
        counts[str((pair,z))]+=1
    specs=0
    for widths in product(range(1,13),repeat=3):
        k=max(max(widths),(sum(widths)+1)//2)
        rows=stock.palettes(list(range(k)),widths,2)
        multiplicities=[sum(z in row for row in rows) for z in range(k)]
        assert set(multiplicities)<= {1,2}
        assert multiplicities.count(2)==sum(widths)-k
        assert (multiplicities.count(2)==1)==(widths==(1,1,1))
        specs+=1
    return dict(physical_read_choices=counts,width_profiles_checked=specs)


if __name__=="__main__":
    print(json.dumps(replay(),indent=2,sort_keys=True))
