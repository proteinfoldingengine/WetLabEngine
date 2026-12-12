"""Pinned original M5 access-minimality and row-floor-order challenge.

This program imports the unmodified historical code and independent verifier.
Interleaved and delete-first paths are supplied NON-STOCK interventions;
their outcomes are reported without silently promoting them to stock runs.
"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import sys

STOCK=Path(__file__).resolve().parents[3]/"demos/v16.54-parent-support-connectivity"
BLOBS={
    "model.py":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
    "mechanisms.py":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
    "verifier.py":"e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}

def blob(path):
    d=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(d)).encode()+b"\0"+d).hexdigest()

def components(edges,h):
    remaining=set(edges)
    result=[]
    while remaining:
        seed=remaining.pop()
        reached={seed}
        work=[seed]
        while work:
            t=work.pop()
            for a in list(remaining):
                if len(t&a)==h-1:
                    remaining.remove(a)
                    work.append(a)
                    reached.add(a)
        result.append(reached)
    return result

def main():
    for path,digest in BLOBS.items():
        assert blob(STOCK/path)==digest,(path,blob(STOCK/path),digest)
    sys.path.insert(0,str(STOCK))
    import model,mechanisms,verifier

    # Historical (3,5),h=3 stock and NON-STOCK deletion-first comparison.
    groups=mechanisms.group_parts([3,5])
    old=mechanisms.group_core(groups,3,False)
    r=model.Path(old)
    move=mechanisms.relocate(r,groups,1,0,3,False,8)
    assert len(r.vertices)-1==27
    c={"identity":["M5",{
       "kind":"relocate","h":3,"form":"module","sizes":[3,5],
       "k":8,"a":[3]*len(old),"q":4
       },[sorted(x) for x in old],[1,0]]}
    facts={"relocation":dict(move,start=0,end=len(r.vertices)-1)}
    result=mechanisms.result(c,r.vertices,facts)
    assert verifier.verify_record(c,result)==[]
    slot=move["slots"][0]
    original=old[slot]
    target=frozenset(move["new_star"][0])
    add=sorted(target-original)
    delete=sorted(original-target)
    assert len(add)==len(delete)==2 and len(original)==3

    bad=model.Path(old)
    bad.toggle(slot,delete[0],False)
    params=c["identity"][1]
    bad_err,_=verifier._primitive(bad.vertices,params,low=3,high=4)
    assert "width floor" in bad_err
    assert len(bad.last[slot])==2

    # A mixed add-delete, rather than stock add-add-delete-delete; no scheduling
    # claim. Every row remains >=h at each edit. The first complete new edge
    # and whole current unordered table agree with the factual first rewrite.
    mixed=model.Path(old)
    for x,on in ((add[0],True),(delete[0],False),(add[1],True),(delete[1],False)):
        mixed.toggle(slot,x,on)
    assert mixed.last==r.vertices[4]
    mixed_err,_=verifier._primitive(mixed.vertices,params,low=3,high=4)
    assert "width floor" not in mixed_err and "nonprimitive transition" not in mixed_err
    comp=components(set(mixed.last),3)
    supports=[set().union(*component) for component in comp]
    assert len(comp)==2 and supports[0]&supports[1]=={3}

    # New (4,6),h=3 original stock run: exactly 3 unmarked visible edges
    # suffice, two pre-existing receiver-core edges and ONE newly written
    # donor-slot edge. The stock M5 receiver owns no new storage by itself.
    groups2=mechanisms.group_parts([4,6])
    old2=mechanisms.group_core(groups2,3,False)
    act=model.Path(old2)
    move2=mechanisms.relocate(act,groups2,1,0,3,False,10)
    assert len(act.vertices)-1==52 and move2["label"]==4
    c2={"identity":["M5",{
       "kind":"relocate","h":3,"form":"module","sizes":[4,6],
       "k":10,"a":[3]*len(old2),"q":6
       },[sorted(x) for x in old2],[1,0]]}
    facts2={"relocation":dict(move2,start=0,end=len(act.vertices)-1)}
    assert verifier.verify_record(c2,mechanisms.result(c2,act.vertices,facts2))==[]
    receiving=set(range(4));source=4
    E=frozenset(move2["new_star"][0])
    assert E=={0,1,4}
    a,b=sorted(E-{source})
    oldone=frozenset(receiving-{a});oldtwo=frozenset(receiving-{b})
    loc1=next(i for i,row in enumerate(old2) if row==oldone)
    loc2=next(i for i,row in enumerate(old2) if row==oldtwo)
    locnew=move2["slots"][0]
    assert loc1<4 and loc2<4 and locnew>=4
    first=act.vertices[4]
    assert first[loc1]==oldone and first[loc2]==oldtwo and first[locnew]==E
    minimal={first[loc1],first[loc2],first[locnew]}
    degrees=Counter(x for edge in minimal for x in edge)
    assert len(minimal)==3 and {x for x,n in degrees.items() if n==1}=={source}
    print(json.dumps({
      "status":"PASS","stock_blobs":BLOBS,
      "original_3_5":{"actual_primitive_edits":27,
                      "delete_first_width":len(bad.last[slot]),
                      "delete_first_verifier_errors":bad_err,
                      "interleave_primitive_edits":len(mixed.vertices)-1,
                      "interleave_first_completed_matches_stock":True,
                      "interleave_primitive_guard_errors":mixed_err,
                      "overlap_component_support_intersection":sorted(supports[0]&supports[1]),
                      "interleave_is_supplied_not_stock":True},
      "original_4_6":{"actual_primitive_edits":52,"source":source,
                      "three_edge_current_witness":[sorted(x) for x in sorted(minimal,key=lambda x:tuple(sorted(x)))],
                      "source_degree":degrees[source],
                      "unique_degree_one_vertex":source,
                      "original_receiving_row_slots":[loc1,loc2],
                      "incoming_original_donor_slot":locnew,
                      "independent_original_verifier_errors":[],
                      "native_receiver_owned_new_row":False}
    },indent=2,sort_keys=True))

if __name__=="__main__":main()
