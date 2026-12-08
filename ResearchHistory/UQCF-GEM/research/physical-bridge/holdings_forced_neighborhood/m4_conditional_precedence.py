"""Pinned order-forcing replay with an independent exact cover certificate."""
from functools import lru_cache
from itertools import combinations, permutations
import json
from m4_balanced_terminal_shape import m,P,K,pin
pin("m4_balanced_terminal_shape.py","155df0a2bc5f406f1ac9f27048ee5b80a6b3c0b9")

@lru_cache(None)
def rank(table):
    palette=tuple(sorted(set().union(*(set(s) for s in table))))
    h=tuple(sum(1<<x for x in s) for s in table)
    for k in range(len(palette)+1):
        for c in combinations(palette,k):
            mask=sum(1<<x for x in c)
            if all(mask&s for s in h):return k
    return None

def summarize(h):
    return tuple(sorted({tuple(sorted(s)) for s in h}))

def trace(h,N,L,cmd):
    inv={v:k for k,v in enumerate(L)}
    req=m.case("M4","clone_sequence",14,[1]*len(N),8,
      [sorted(L[i] for i in h[n]) for n in N],
      {"operations":[[L[i] for i in command] for command in cmd]})
    T=m.produce(req)
    err=set(m.verify_record(req,T))
    if T["status"]=="PASS": assert not err
    else:
        assert err==({"unjustified sufficient-condition refusal","refusal changed state"} if len(T["path"])>1 else {"unjustified sufficient-condition refusal"})
    # Before clipping, if any. For the unique successful exact path and both Y interventions none is needed.
    records=T["facts"]["clones"]
    raw=T["facts"].get("preliminary_path",T["path"])
    path=[{n:frozenset(inv[i] for i in s) for n,s in zip(N,frame)} for frame in raw]
    r=[rank(summarize(t.values())) for t in path]
    if T["status"]=="REFUSED":
        u,v=cmd[len(records)]; S=path[-1]
        slots=sum(u in s and v not in s for s in S.values())
        demands={(s-{v})|{u} for s in S.values() if v in s and u not in s}
        assert len(demands)>slots
    return T,records,path,r

def inputs(H,z,w,N,L):
    # Unmodified trace under all permutations of a fixed three-command menu.
    A=(8,9); B=(9,w); C=(0,8)
    succ=[]
    for perm in permutations(range(3)):
        ops=[(A,B,C)[i] for i in perm]
        T,F,X,r=trace(H,N,L,ops)
        if T["status"]=="PASS" and all(q==8 for q in r):
            assert perm==(0,1,2) and len(r)==13 and len(F)==3 and T["facts"]["layers"]==[]
            assert all(x["exact"] and x["safe"] for x in F)
            succ.append(X)
        elif perm[0]==1:
            assert F and F[0]["end"]==5 and r[5]==9
        elif perm[0]==2 or perm==(0,2,1):
            assert T["status"]=="REFUSED" and len(F)==int(perm[0]==0)
        else: raise AssertionError(perm)
    X,=succ
    # Only the Y input is edited; this is not part of the stock sequence.
    G=H|{"Y":frozenset((8,z))}
    T,F,Q,r=trace(G,N,L,(B,C))
    assert T["status"]=="PASS" and all(q==8 for q in r) and Q==X[1:]
    # A marker-free operand supplies cover feasibility but not the two source outcomes.
    G=H|{"Y":frozenset((8,12))}
    T,F,Q,r=trace(G,N,L,(B,C))
    assert T["status"]=="PASS" and all(q==8 for q in r) and all(x["exact"] for x in F)
    assert F[-1]["end"]==11
    # The same ordinary exact-rank test accepts a different productive action if the menu is enlarged.
    T,F,W,r=trace(X[6],N,L,((8,0),))
    assert T["status"]=="PASS" and all(q==8 for q in r) and F[0]["exact"]
    assert W[-1]!=W[0]
    return Q[-1]

def run():
    total=0
    for w in (10,11):
     for order in permutations(("W","X","Z")):
      for L in (K,tuple((3+5*i)%14 for i in K)):
       endpoints=[]
       for z in (2,5):
        H=m.preparation(z)|{"P":P}
        N=tuple(n for n in H if n not in order)+order
        endpoints.append(inputs(H,z,w,N,L))
        total+=1
       assert endpoints[0]==endpoints[1]
    return dict(panels=total,orders_checked=6*total,rank_8_permutations_per_panel=1,
                replay=[["pulse","wash","relay"]],precopy_matches_suffix=True,
                blank_wash_rank=9,common_precopy_enables_no_contrast=True,
                enlarged_menu_has_competing_exact_edit=True)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
