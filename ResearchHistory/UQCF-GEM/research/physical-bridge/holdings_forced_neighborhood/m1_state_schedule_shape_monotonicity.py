"""Source-selected stock M1 packets can enlarge, not discard, old tree possibilities."""
from itertools import combinations
import json
import m4_unlabeled_topology as m

BASE=(63,53,40,49,3,47,60,14)
K=tuple(range(6))
SOURCE=4

def masks(rows):
    return tuple(sum(1<<i for i in row) for row in rows)
def sites(rows):
    return {i:frozenset(j for j in K if s&(1<<j)) for i,s in enumerate(rows)}
def shape(trees,h):
    return {m.canonical(edges,h) for edges in trees}

def hitting_sets(H):
    for rank in range(1,len(K)+1):
        ret=[z for z in combinations(K,rank)
             if all(sum(1<<i for i in z)&s for s in H)]
        if ret:
            return ret
    raise AssertionError("empty support")

def packet(H,x,y):
    return tuple(s|1<<x if s&(1<<y) else s for s in H)

def replay(z,priority):
    H=BASE[:SOURCE]+(z,)+BASE[SOURCE+1:]
    prior=sites(H)
    old=m.infer(prior,4)
    covers=hitting_sets(H)
    assert all(len(C)==2 for C in covers)
    presentation={v:i for i,v in enumerate(priority)}
    cover=min(tuple(sorted(presentation[v] for v in C)) for C in covers)
    x,y=(priority[i] for i in cover)
    left,right=packet(H,x,y),packet(H,y,x)
    C=m.case("M1","layers",6,[1]*8,1,
             [sorted(presentation[i] for i in prior[n]) for n in prior],{"peak":2})
    r=m.produce(C)
    assert r["status"]=="PASS" and not m.verify_record(C,r)
    unrename=lambda p:masks([[priority[j] for j in s] for s in p])
    assert [unrename(r["path"][i]) for i in [0,-1]]==[left,right]
    assert [unrename(r["facts"]["original_path"][i]) for i in [0,-1]]==[left,right]
    assert r["tau"][0]==r["tau"][-1]==1 and len(r["facts"]["layers"])>=1
    endpoints=[]
    for F in [left,right]:
        assert len(set(F))==8
        after=sites(F)
        got=m.infer(after,4)
        assert old<=got
        endpoints.append(dict(named=len(got),anonymous=sorted(shape(got,after))))
    return dict(cover_family=covers,selected=[x,y],old=len(old),receiver_masks=[left[2],right[2]],
                old_shapes=sorted(shape(old,prior)),endpoints=endpoints),old

def run():
    a,A=replay(3,K)
    b,B=replay(2,K)
    assert A==B and len(A)==1
    assert a["selected"]==[0,3] and b["selected"]==[1,5]
    assert [len(e["anonymous"]) for e in a["endpoints"]]==[3,3]
    assert [len(e["anonymous"]) for e in b["endpoints"]]==[2,1]
    assert a["old_shapes"]==b["old_shapes"]
    assert a["receiver_masks"]==[41,40] and b["receiver_masks"]==[42,40]
    alternate=[replay(z,(1,5,0,2,3,4))[0]["selected"] for z in (3,2)]
    assert alternate==[[1,5],[1,5]]
    # Sharp premises: global packets can merge strict supports;
    # a selective addition can destroy strict containment without collision.
    assert packet((8,9),0,3)==(9,9)
    assert 1&3==1 and 5&3!=5 and 5!=3
    return dict(nominal={3:a,2:b},same_pair_under_alternate=alternate,
                before_named_edges=sorted(next(iter(A))))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
