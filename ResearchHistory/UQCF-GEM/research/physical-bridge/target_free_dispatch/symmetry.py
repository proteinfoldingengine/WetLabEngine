"""Check which distinctions survive site permutations and label renaming."""
from collections import defaultdict
from itertools import combinations, product
from math import comb
import json

from dispatch import decode_frame
from exchange import run


def signature(frames, nodes, rename):
    """One tree isomorphism for the complete sequence, with a supplied label bijection."""
    def visit(v):
        word=tuple(tuple(sorted(rename[x] for x in f[v])) for f in frames)
        return word,tuple(sorted(visit(c) for c in nodes[v]))
    return visit(0)


def label_bijection(palette, missing, active, x, y):
    rename={v:v for v in palette-active}
    for cell in (missing,active-missing):
        for source,target in ((cell&x,cell&y),(cell-x,cell-y)):
            assert len(source)==len(target)
            rename.update(zip(sorted(source),sorted(target)))
    assert set(rename.values())==palette
    return rename


def check(h,q):
    n=comb(h+q-2,h)
    inputs=[0,*range(n+1,2*n)]
    classes=defaultdict(list)
    for shift in inputs:
        r,spans=run(h,q,shift,0)
        lo,hi,row,j=spans[0]
        assert row==0
        bounds=r["facts"]["parent_boundaries"]
        cut=r["nested_path"][bounds[lo]:bounds[hi]+1]
        nodes=r["nodes"]
        d,peers=decode_frame(cut[0],nodes,h)
        assert nodes[0][j] in peers
        active=set.union(*(set(cut[0][v]) for v in peers))
        palette=set(cut[0][0])
        pads=[v for v in nodes[0] if set(cut[0][v])==palette]
        held={frozenset().union(*(cut[0][c] for c in nodes[p])) for p in pads}
        missing,={frozenset(z) for z in combinations(active,h)}-held
        x=set(cut[0][nodes[0][j]])
        classes[len(x&missing)].append((shift,x,cut))
        identity={v:v for v in palette}
        assert signature(cut[:1],nodes,identity)==signature(cut[-1:],nodes,identity)
        assert cut[0][d]!=cut[-1][d]
    counts={}
    for overlap,group in sorted(classes.items()):
        _,x,representative=group[0]
        for _,y,other in group:
            rename=label_bijection(palette,missing,active,x,y)
            assert signature(representative,nodes,rename)==signature(other,nodes,identity)
        counts[overlap]=len(group)
        assert len(group)==comb(h,overlap)*comb(q-2,h-overlap)
    assert len(classes)==1+min(h,q-2)
    return dict(h=h,q=q,n=n,advancing_orbits_by_overlap=counts,
                transition_orbits_including_stop=1+len(classes),unpointed_endpoint_classes=1)


if __name__=="__main__":
    print(json.dumps([check(h,q) for h,q in product((2,3),(3,4))],indent=2,sort_keys=True))
