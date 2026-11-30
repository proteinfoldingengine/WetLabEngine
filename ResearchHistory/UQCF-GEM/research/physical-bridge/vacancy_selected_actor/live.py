"""Intervene on the live holder and test a uniquely identified physical branch."""
from collections import Counter
from itertools import permutations, product
import json
import sys
from replay import ID, TIPS, PAL, producer, stock, verifier, view


def redirect(swap):
    labels="abc"
    tree=(((),()),(),())
    # R,H,X,Y,S,T immediately before H's active transport.
    rows=("abc","ab","b","a","b","c")
    initial=[sum(1<<i for i,r in enumerate(rows) if x in r) for x in labels]
    rank=verifier.profile_check(tree,3,initial)
    hits=[]
    def intervene(frame,event,arg):
        if event!="call" or frame.f_code is not producer.replace_role.__code__:
            return
        f=frame.f_locals
        if (f["x"],f["y"])!=(1,0):
            return
        current=f["current"]
        assert view(current,labels,(1,2,3))==("bc","b","c")
        assert frame.f_back.f_locals["roles"]==[1,2]
        if swap:
            for j in (1,2):
                current[j]^=(1<<2)|(1<<3)
        hits.append((len(f["path"])-1,current[:]))
    previous=sys.getprofile()
    sys.setprofile(intervene)
    try:
        path=producer.transport_child(initial,tree,1,[1,0],[0,1],[0,1,2])
    finally:
        sys.setprofile(previous)
    (offset,boundary),=hits
    suffix=[boundary]+path[offset+1:]
    verifier.path_check(tree,3,rank,suffix,boundary,suffix[-1])
    return tuple(view(s,labels,(1,2,3)) for s in suffix)


def first_event(seq):
    pre,post=seq[:2]
    return next(i for i,(a,b) in enumerate(zip(pre,post)) if a!=b)


def broad():
    tris=list(permutations(ID))
    bis=list(permutations(TIPS))
    panel={(a,b,c,h,w,PAL) for a,b,c,h,w in product(tris,tris,tris,bis,bis)}
    panel.update((ID,ID,ID,TIPS,TIPS,"".join(p)) for p in permutations(PAL))
    counts=Counter()
    for *order,p in sorted(panel):
        a,b=(stock(tuple(order),p,s,wide=True) for s in "ba")
        assert a["end"]==b["end"] and len(b["stage"])==1
        assert (a["roles"],a["desired"])==("ba","ab")
        stage=a["stage"]
        # Footprints of old a and b contain 3 and 4 sites respectively.
        assert len(stage)==21
        first,middle,last=stage[:7],stage[6:15],stage[14:]
        for seq in (first,last):
            assert first_event(seq)==0 and first_event(seq[1:])==1
            assert all(s[2]==seq[0][2] for s in seq)
        assert first[0][1]=="ab" and first[1][1]=="ab" and first[2][1]=="abc"
        assert all(s[2]=="b" for s in first)
        assert middle[-1][2]=="a" and any(s[2]=="ab" for s in middle)
        assert last[2][1]=="abc" and last[1][1]=="ac"
        assert len(a["stage_start_matches"])==1
        counts["matched_presentations"]+=1
        counts["fixed_wide_branch_first_proper_site_on_both_replacements"]+=1
        counts["narrow_site_changes_only_in_middle_replacement"]+=1
        counts["all_outer_endpoints_equal"]+=1
    return counts


if __name__=="__main__":
    same=redirect(False)
    swapped=redirect(True)
    assert all((h,y,x)==t for (h,x,y),t in zip(same,swapped)) and len(same)==len(swapped)==9
    for tip_order,observed in [(TIPS,same),((1,0),swapped)]:
        actual=stock((ID,ID,ID,tip_order),PAL,"b")["stage"]
        assert actual[4:]==observed
    print(json.dumps({"live_intervention":{"sham":same,"swapped":swapped,
                     "eight_edit_suffix_matches_opposite_natural_boundary":True},
                     "wide_receiver":broad()},indent=2,sort_keys=True))
