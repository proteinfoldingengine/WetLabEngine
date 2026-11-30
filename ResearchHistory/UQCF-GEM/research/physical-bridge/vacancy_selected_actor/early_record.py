"""Score the first three local holdings and intervene on the retained label at N."""
from collections import Counter
from itertools import permutations, product
import json
import sys
from replay import ID, TIPS, PAL, producer, stock, verifier, view
from local_words import word


def prefix():
    tri=list(permutations(ID))
    bi=list(permutations(TIPS))
    panel={(o,m,r,h,w,PAL) for o,m,r,h,w in product(tri,tri,tri,bi,bi)}
    panel.update((ID,ID,ID,TIPS,TIPS,"".join(p)) for p in permutations(PAL))
    results={}
    for narrow in "ba":
        counts=Counter()
        for *order,p in sorted(panel):
            a,b=(stock(tuple(order),p,s,wide=True,narrow=narrow) for s in "ba")
            assert a["end"]==b["end"]
            aw,bw=(word(t["history"],2,False) for t in (a,b))
            assert aw[:2]==bw[:2]==(narrow,"ab")
            assert aw[:5]==(narrow,"ab","b","ab","a") and bw[2]=="a"
            assert (aw[2]==aw[0])==(narrow=="b")
            assert (bw[2]==bw[0])==(narrow=="a")
            assert len(a["stage"])==21 and len(b["stage"])==1
            counts["matched_pairs"]+=1
            counts["active_predicted_next_two_local_changes"]+=1
        results[narrow]=counts
    return results


def intervene(move):
    # R,H,W,X,Y,N,S,T. H starts its role transport with W and N carrying the derived roles.
    tree=((((),()),()),(),())
    names=("R","H","W","X","Y","N","S","T")
    rows=("abc","ab","ab","b","a","b","b","c")
    labels="abc"
    raw=[sum(1<<i for i,v in enumerate(rows) if x in v) for x in labels]
    ranks=verifier.profile_check(tree,3,raw)
    hits=[]
    def inject(frame,event,arg):
        if event!="call" or frame.f_code is not producer.replace_role.__code__:
            return
        f=frame.f_locals
        if (f["x"],f["y"])!=(1,0):
            return
        cur=f["current"]
        ids=[names.index(x) for x in ("H","W","N")]
        assert view(cur,labels,ids)==("bc","bc","b")
        old=cur[:]
        if move:
            cur[1]&=~(1<<names.index("N"))
            cur[2]|=1<<names.index("N")
        assert verifier.profile_check(tree,3,old)==verifier.profile_check(tree,3,cur)==ranks
        hits.append((len(f["path"])-1,cur[:]))
    prev=sys.getprofile()
    sys.setprofile(inject)
    try:
        route=producer.transport_child(raw,tree,1,[1,0],[0,1],[0,1,2])
    finally:
        sys.setprofile(prev)
    (mark,new),=hits
    suffix=[new]+route[mark+1:]
    verifier.path_check(tree,3,ranks,suffix,new,suffix[-1])
    n_id=[names.index("N")]
    middle_length=6 if move else 8
    first=tuple(view(fr,labels,n_id)[0] for fr in suffix[:middle_length+1])
    last=tuple(view(fr,labels,n_id)[0] for fr in suffix[middle_length:])
    def history(seq):
        return [v for i,v in enumerate(seq) if not i or v!=seq[i-1]]
    return history(first),history(last)


if __name__=="__main__":
    baseline=intervene(False)
    changed=intervene(True)
    assert baseline==(["b","ab","a"],["a"]) and changed==(["c"],["c","bc","b"])
    print(json.dumps({"prefix":prefix(),"native_read":{"baseline":baseline,"changed_N_only":changed}},
                     sort_keys=True,indent=2))
