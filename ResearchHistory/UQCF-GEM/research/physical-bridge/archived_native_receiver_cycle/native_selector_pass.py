"""Trace stock selection, physical marker pruning and delivery during one normalization."""
from itertools import product
from pathlib import Path
import json
import sys

from paired_receiver_record import LEFT, RIGHT, actual_cell, local_read, priorities
from pruned_pair_selectors import prepare
from rank_dispatch import load
from recursive_exchange import physical_edits
from width_selected_destination import layout, leaf, run


def fixture(left_first, right_first, markers_first):
    tree,central,holds=prepare(4,5,0,bare=True)
    def rebuild(t):
        name,cs=t
        if not name.startswith("P"):
            return t
        mark=next(c for c in cs if c[0].startswith("M"))
        spare=next(c for c in cs if c[0].startswith("U"))
        inner=rebuild(next(c for c in cs if c not in (mark,spare)))
        if name=="P7":
            for parent,pair,first in (("JLeft",LEFT,left_first),("JRight",RIGHT,right_first)):
                peers=[leaf(parent+str(i)) for i in range(2)]
                for (site,_),j in zip(peers,pair):
                    holds[site]=(j,)
                holds[parent]=holds[inner[0]]
                inner=parent,(peers[first],inner,peers[1-first])
        if name in ("P4","P5") and not markers_first:
            return name,(inner,mark,spare)
        return name,(mark,inner,spare)
    return rebuild(tree),central,holds


def check(demos):
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    atom=load("stock_selector_atom",demos/"v16.26-consistency-increment-law/engine.py")
    av=load("stock_selector_verify",demos/"v16.26-consistency-increment-law/verify.py")
    rows=[]
    reference=None
    for left,right,first,reverse in product(range(2),range(2),(True,False),(False,True)):
        tree,central,holds=fixture(left,right,first)
        # Forget traversal. Both physical incidence and unordered topology agree.
        def unordered(t):
            return t[0],tuple(sorted(unordered(c) for c in t[1]))
        key=(unordered(tree),dict(holds))
        if reference is None:
            reference=key
        assert key==reference
        x,z=LEFT[left],RIGHT[right]
        palette=list(reversed(range(20))) if reverse else list(range(20))
        names,path=run(p,v,tree,holds,palette)
        edits=physical_edits(path,names,palette)
        cn,local,info=actual_cell(p,v,central,holds,x,z)
        offset=names.index("K")
        mask=(1<<len(cn))-1
        projected=[[(raw[palette.index(j)]>>offset)&mask for j in priorities(x,z)] for raw in path]
        hits=[i for i in range(len(path)-len(local)+1) if projected[i:i+len(local)]==local]
        assert len(hits)==1
        lo=hits[0]
        hi=lo+len(local)-1
        assert local_read(names,palette,path[0],path[hi])==info["record"]
        drops=[("M5",RIGHT[1-right],False),("M4",LEFT[1-left],False)]
        cut_steps=[edits.index(e)+1 for e in drops]
        if first:
            assert edits[:2]==drops and lo==2
        else:
            assert lo==0 and min(cut_steps)>hi
        # Independently certify the actual physical losses at their full states.
        parents=[-1]*len(names)
        def visit(t):
            for child in t[1]:
                parents[names.index(child[0])]=names.index(t[0])
                visit(child)
        visit(tree)
        receipts=[]
        for step,(site,label,_) in zip(cut_steps,drops):
            before=[[i for i in range(len(names)) if z>>i&1] for z in path[step-1]]
            rec=atom.atomic(parents,before,palette.index(label),names.index(site))
            av.verify_atomic(rec)
            assert [sum(1<<v for v in row) for row in rec["after"]]==path[step]
            receipts.append(dict(step=step,site=site,removed=label,trigger=rec["trigger"]))
        rows.append(dict(left_visit=left,right_visit=right,markers_first=first,reversed_palette=reverse,
                         central_frames=[lo,hi],record=info["record"],cuts=receipts,global_edits=len(edits)))
    return rows


if __name__=="__main__":
    print(json.dumps(check(Path(sys.argv[1]).resolve()),sort_keys=True,indent=2))
