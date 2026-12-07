"""Compare exact full M6 peak with its four-row rank certificate."""
from collections import Counter
from itertools import combinations, permutations
import json
from m9_matched_cut_local_gate import P, K, make
from mechanisms import produce
from model import state,tau,shadow,cover,Path
from verifier import verify_record

I=tuple(range(K))
PICK=(4,2,3,5)
def permute(rows,p):
    return Counter(frozenset(p[i] for i in r) for r in rows)

def stabilizer(rows,domain):
    want=Counter(rows)
    for q in permutations(domain):
        p=list(I)
        for x,y in zip(domain,q):p[x]=y
        if permute(rows,p)==want:yield tuple(p)

def mincovers(rows,domain):
    for k in range(1,len(domain)+1):
        cs=[frozenset(c) for c in combinations(domain,k) if all(r.intersection(c) for r in rows)]
        if cs:return cs

def eligible(cs):
    return {p for c in cs for p in permutations(c,2)}

def intrinsic_pair(rows,cs):
    sup={x:frozenset(i for i,r in enumerate(rows) if x in r) for x in set().union(*rows)}
    k=max(map(len,sup.values()))
    ys=[y for y in sup if len(sup[y])==k]
    if len(ys)!=1:return None
    y=ys[0]
    score={x:len(sup[y]-sup[x]) for x,b in eligible(cs) if b==y}
    if not score:return None
    xs=[x for x,s in score.items() if s==min(score.values())]
    return ((xs[0],y),score) if len(xs)==1 else None

def orient_check(rows,cs,pair,recipient):
    x,y=pair
    target=shadow(rows,pair)
    assert tau(target)==3
    changed=[i for i,(a,b) in enumerate(zip(rows,target)) if a!=b]
    assert changed==recipient
    return changed

def run():
    c=make(5); c['identity'][0]='M6';c['identity'][1]['kind']='guards'
    R=produce(c)
    assert not verify_record(c,R)
    raw=[state(r) for r in R['facts']['preliminary_path']]
    i=next(i for i,r in enumerate(raw) if tau(r)==4)
    assert i==3 and raw[i-1][P]-raw[i][P]=={3}
    H=raw[i]
    assert [sorted(r) for r in H]==[[0,1,3,5],[0,1,2,5],[0,2],[3,4],[1,5,8],[6,7],[6,7],[1,6,7]]
    H0=tuple(H[i] for i in PICK)
    both={}
    for name,rows in [('full',H),('projected',H0)]:
        rank=tau(rows);assert rank==4
        cs=mincovers(rows,I); assert len(cs[0])==rank
        aut=list(stabilizer(rows,I))
        possible=eligible(cs)
        fixed={x for x in I if all(a[x]==x for a in aut)}
        pairs=sorted((x,y) for x,y in possible if {x,y}<=fixed)
        both[name]=dict(group=len(aut),fixed=sorted(fixed),possible_pairs=len(possible),fixed_pairs=pairs,
                        covers=len(cs))
    assert both['projected']['group']==288 and not both['projected']['fixed_pairs']
    assert both['full']['group']==2 and both['full']['fixed']==[0,1,2,3,4,5,8]
    cs=mincovers(H,I);pair,score=intrinsic_pair(H,cs)
    assert pair==(0,1) and score=={0:2,2:3,3:3,4:4,6:3,7:3}
    assert cover(H)[:2]==pair
    for order in (tuple(reversed(I)),(1,0,2,3,4,5,6,7,8),(0,1,2,3,4,5,7,6,8)):
        # Re-encode and reverse row presentation: neither determines the partial selector.
        rows=tuple(frozenset(order[x] for x in H[i]) for i in reversed(range(len(H))))
        out=intrinsic_pair(rows,mincovers(rows,I))
        assert out[0]==tuple(order[x] for x in pair)
        assert out[1]=={order[x]:v for x,v in score.items()}
    plus=orient_check(H,cs,pair,[4,7])
    minus=orient_check(H,cs,pair[::-1],[2])
    # Both original outputs are independently realizable by an eligible priority.
    assert pair in eligible(cs) and pair[::-1] in eligible(cs)
    return dict(peak=i,full=[sorted(r) for r in H],stabilizers=both,score=score,
                packet=list(pair),changed=plus,reverse_changed=minus)

if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
