"""Matched marginal counts, independent root-incidence interventions, and removal of the priority hierarchy."""
from itertools import product
from pathlib import Path
import json
import sys

from rank_selected_pair import JOIN_ORDER, make_tree, watch_call
from recursive_exchange import physical_edits
from width_selected_destination import run


def margin(holds):
    k,a,b=(set(holds[n]) for n in ("K","A","B"))
    return dict(sizes=[len(k),len(a),len(b)],intersections=[len(k&a),len(k&b),len(a&b)],
                triple=sorted(k&a&b),union=len(k|a|b))


def window(p,v,tree,central,holds,palette):
    names,path,entries=watch_call(p,v,tree,holds,palette,["J"])
    entry=entries["K"]
    labels=entry["labels"]
    cn=entry["names"]
    local_holds={name: [j for j,raw in zip(labels,entry["raw"]) if raw & (1<<i)] for i,name in enumerate(cn)}
    assert all(set(local_holds[n])==set(holds[n]) for n in cn if n!="K")
    _,local=run(p,v,central,local_holds,labels)
    assert local[0]==entry["raw"]
    off=names.index("K")
    mask=(1<<len(cn))-1
    projected=[[(raw[palette.index(j)]>>off)&mask for j in labels] for raw in path]
    hits=[i for i in range(len(path)-len(local)+1) if projected[i:i+len(local)]==local]
    assert len(hits)==1
    lo=hits[0]
    before=physical_edits(path[:lo+1],names,palette)
    writes=[(i+1,n,j,add) for i,(n,j,add) in enumerate(before) if n in cn]
    return entries["J"]["rank"], labels, cn, local, writes


def read_pairs(names,path,labels):
    def holding(name,raw):
        bit=1<<names.index(name)
        return {j for j,mask in zip(labels,raw) if mask & bit}
    prior=holding("W",path[0])
    pairs=[holding(f"W{i}",path[-1]) for i in range(3)]
    return sorted(sorted(pair) for pair in pairs if not pair & prior)


def bare_tree(tree):
    if tree[0]=="J":
        return tree
    return bare_tree(next(c for c in tree[1] if c[1]))


def check(p,v,n):
    equal,forced,bare=[],[],[]
    for present in (False,True):
        tree,k,holds,palette,_=make_tree("same_counts",(present,),n)
        rank,labels,cn,local,writes=window(p,v,tree,k,holds,palette)
        pairs=read_pairs(cn,local,labels)
        assert rank==(1 if present else 2)
        assert pairs==([[4,9]] if present else [])
        assert {tuple(row[1:]) for row in writes}==({("K",10,True),("K",11,True)} if present else set())
        equal.append(dict(present=present,margins=margin(holds),rank=rank,entry=labels,writes=writes,record=pairs))
    assert equal[0]["margins"]["sizes"]==equal[1]["margins"]["sizes"]
    assert equal[0]["margins"]["intersections"]==equal[1]["margins"]["intersections"]
    histories={}
    for ten,eleven in product((False,True),repeat=2):
        tree,k,holds,_,_=make_tree("same_counts",(True,),n)
        labels=[j for j in JOIN_ORDER+(11,) if (j!=10 or ten) and (j!=11 or eleven)]
        holds["K"]=tuple(labels)
        cn,local=run(p,v,k,holds,labels)
        pairs=read_pairs(cn,local,labels)
        assert pairs==([[4,9]] if ten else [])
        edits=physical_edits(local,cn,labels)
        histories[ten,eleven]=edits
        forced.append(dict(ten=ten,eleven=eleven,record=pairs,edits=len(edits)))
    assert all(histories[ten,False]==histories[ten,True] for ten in (False,True))
    for present,convention in product((False,True),("ascending","descending","prepared")):
        tree,k,holds,_,_=make_tree("root_join",(present,),n)
        palette={"ascending":list(range(11)),"descending":list(reversed(range(11))),"prepared":JOIN_ORDER}[convention]
        rank,labels,cn,local,writes=window(p,v,bare_tree(tree),k,holds,palette)
        assert [row[1:] for row in writes]==([("K",10,True)] if present else [])
        pairs=read_pairs(cn,local,labels)
        if convention=="prepared":
            assert pairs==([[4,9]] if present else [])
        bare.append(dict(present=present,palette=convention,rank=rank,record=pairs,writes=writes))
    return dict(presentation=n,equal_counts=equal,root_interventions=forced,bare=bare)


if __name__=="__main__":
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    print(json.dumps(check(p,v,int(sys.argv[2])),indent=2,sort_keys=True))
