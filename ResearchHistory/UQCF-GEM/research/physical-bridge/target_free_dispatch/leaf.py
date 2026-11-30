"""A stabilizer of the entire input prevents a single equivariant leaf endpoint."""
from itertools import product
from math import comb
import json

from dispatch import decode_frame
from exchange import run,verifier
from symmetry import signature


def check(h,q):
    n=comb(h+q-2,h)
    tested=[]
    for shift in [0,*range(n+1,2*n)]:
        r,spans=run(h,q,shift,0)
        nodes=r["nodes"]
        lo,hi,i,j=spans[0]
        bounds=r["facts"]["parent_boundaries"]
        cut=r["nested_path"][bounds[lo]:bounds[hi]+1]
        begin=cut[0]
        d,peers=decode_frame(begin,nodes,h)
        assert d==nodes[0][i]
        palette=begin[0]
        identity={x:x for x in palette}
        u,v=nodes[d][:2]
        a,b=begin[u][0],begin[v][0]
        rename={**identity,a:b,b:a}
        def act(f):
            g=[sorted(rename[x] for x in row) for row in f]
            g[u],g[v]=g[v],g[u]
            return g
        transformed=[act(f) for f in cut]
        assert transformed[0]==cut[0] and transformed[-1]!=cut[-1]
        # The two named parents remain the same physical nodes. The intermediate
        # order of individual parent additions may relabel along with the labels.
        assert all(transformed[-1][p]==cut[-1][p] for p in nodes[0])
        assert not verifier.verify_nested(transformed,nodes,r["targets"],len(palette))
        assert signature(cut[:1],nodes,identity)==signature(cut[-1:],nodes,identity)
        full=[p for p in nodes[0] if begin[p]==begin[0]]
        represented={frozenset().union(*(begin[c] for c in nodes[p])) for p in full}
        missing,=[p for p in peers if frozenset(begin[p]) not in represented]
        tested.append(dict(shift=shift,fixed_parents=[d,nodes[0][j]],
                           intrinsic_missing_peer=nodes[0][j]==missing,
                           distinct_leaf_endpoint=True))
    assert sum(x["intrinsic_missing_peer"] for x in tested)==1
    return dict(h=h,q=q,verified_stabilizer_controls=n,tests=tested)


if __name__=="__main__":
    print(json.dumps([check(h,q) for h,q in product((2,3),(3,4))],indent=2,sort_keys=True))
