"""Two original atomic receipts at one source from a common full-tree preparation."""
import json
from pathlib import Path
import sys

from rank_dispatch import load
from rank_pair_controls import read_pairs, window
from rank_selected_pair import make_tree
from width_selected_destination import layout


def check(demos,n):
    atom = load("same_source_atom",demos/"v16.26-consistency-increment-law/engine.py")
    av = load("same_source_verifier",demos/"v16.26-consistency-increment-law/verify.py")
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    tree,central,prior,palette,_ = make_tree("root_join",(1,),n)
    shape,names=layout(tree)
    parent_map=v.topology(shape)[1]
    parents=[parent_map.get(i,-1) for i in range(len(names))]
    before=[[i for i,site in enumerate(names) if j in prior[site]] for j in palette]
    outcomes=[]
    for removed in (0,10):
        rec=atom.atomic(parents,before,palette.index(removed),names.index("B"))
        av.verify_atomic(rec)
        actual={site:tuple(j for j,row in zip(palette,rec["after"]) if i in row) for i,site in enumerate(names)}
        delta={site:set(prior[site])^set(actual[site]) for site in names if set(prior[site])!=set(actual[site])}
        assert delta=={"B":{removed}}
        rank,labels,cn,local,writes=window(p,v,tree,central,actual,palette)
        record=read_pairs(cn,local,labels)
        assert record==([[4,9]] if removed==10 else [])
        assert [w[1:] for w in writes]==([("K",10,True)] if removed==10 else [])
        info=dict(removed=removed,source_after=sorted(actual["B"]),gate_rank=rank,writes=writes,record=record,
                  trigger=rec["trigger"],delta_h=rec["delta_h"])
        if n==0:
            info["original_atomic_receipt"]=rec
        outcomes.append(info)
    return dict(presentation=n,outcomes=outcomes)


if __name__=="__main__":
    print(json.dumps(check(Path(sys.argv[1]).resolve(),int(sys.argv[2])),sort_keys=True,indent=2))
