"""Exact symmetry and order-independent two-record stock correction."""
from itertools import permutations, product
import json
from m4_intracall_marker_correction import OPS,replay
from m4_trusted_donor_repair import clone_tables
from m1_m4_original_direct_receive import m,K,go,diff,gg

PAIR6=(6,9)
PAIR8=(8,9)
def possible_only_one(T):
    # Enumerate independent of any assignment priority. Every untouched
    # slot already misses v, so a full-width fallback cannot preserve it.
    assert len(set(T.values()))==len(T)
    out=set()
    for u,v in permutations(K,2):
        S={n for n,t in T.items() if u in t and v not in t}
        D={(t-{v})|{u} for t in T.values() if v in t and u not in t}
        if len(D)>len(S) or len(D)<len(S)-1:
            continue
        for n in S:
            required={T[j] for j in S-{n}}
            if not required<=D:
                continue
            rem=D-required
            x=next(iter(rem)) if rem else frozenset(K)
            if x!=T[n]:
                out.add(((u,v),n,x))
    return out

def trusted(T):
    return {(uv,n,x) for uv,n,x in possible_only_one(T)
            if n!="Z" and uv[1] in T["Z"] and uv[0] not in T["Z"]}

def run():
    counts={"paired_presentations":0,"both_orders":0,"affected_I_and_carrier":0,"healthy_noops":0}
    for sign,shift,rev in product((1,-1),(0,2,5),(False,True)):
        L=tuple((shift+sign*i)%14 for i in K)
        witnesses={}
        for z in (2,5):
            H=m.preparation(z);N=tuple(H)[::(-1 if rev else 1)]
            _,P,_=replay(H,N,L,OPS)
            T=P[4];live,=(n for n in ("W","Y") if T[n]=={5,8})
            def rs(n):return {live:"I","I":live}.get(n,n)
            def ls(i):return {6:8,8:6}.get(i,i)
            assert T=={rs(n):frozenset(ls(i) for i in row) for n,row in T.items()}
            assert rs("Z")=="Z" and all(ls(i)==i for i in T["Z"])
            expected={((6,9),"I",frozenset({2,6})),((8,9),live,frozenset({2,8}))} if z==2 else set()
            alternatives={((9,6),"Z",frozenset({5,9})),((9,8),"Z",frozenset({5,9}))} if z==2 else set()
            assert possible_only_one(T)==expected|alternatives and trusted(T)==expected
            for uv,n,x in (expected|alternatives):
                r,U=go(T,N,L,"M4",[uv]); a,=r["facts"]["clones"]
                assert a["safe"] and a["exact"] and set(r["tau"])=={6}
                assert U[-1]==T|{n:x} and all(diff(T,t)<={n} for t in U)
            F=[]
            for first,second in ((PAIR6,PAIR8),(PAIR8,PAIR6)):
                a,steps,_=replay(H,N,L,OPS[:4]+[first,second])
                assert steps[4]==T
                assert all(x["safe"] and x["exact"] and x["before"]==x["after"]==6 for x in a[-2:])
                assert trusted(steps[5])=={e for e in expected if e[0]==second}
                assert not possible_only_one(steps[6])
                assert diff(T,steps[6])==({"I",live} if z==2 else set())
                assert gg(steps[6])["trees"]==0
                F.append(steps[6])
                counts["both_orders"]+=1
                counts["affected_I_and_carrier" if z==2 else "healthy_noops"]+=1
            assert F[0]==F[1]
            witnesses[z]=(T,live)
        assert witnesses[2][1]==witnesses[5][1]
        assert diff(witnesses[2][0],witnesses[5][0])=={"Z"}
        counts["paired_presentations"]+=1
    return counts
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
