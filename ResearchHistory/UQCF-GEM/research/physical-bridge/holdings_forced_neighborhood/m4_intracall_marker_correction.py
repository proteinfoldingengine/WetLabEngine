"""One original M4 invocation generates receiver coalescence and corrects it."""
from itertools import product
import json
from m4_trusted_donor_repair import clone_tables
from m1_m4_original_direct_receive import m,K,go,diff,gg

OPS=[(8,9),(4,7),(8,6),(3,0),(8,9)]

def replay(H,N,L,ops):
    r,T=go(H,N,L,"M4",ops)
    cs=r["facts"]["clones"]
    P=[H]
    # Reconstruct completed clones independently from slot/demand identities.
    for a,(u,v) in zip(cs,ops):
        F,S,D=clone_tables(P[-1],u,v,N,L)
        assert F is not None and len(S)==len(D)
        assert {N[i] for i in a["slots"]}==set(S)
        assert {tuple(sorted(L[i] for i in f)) for f in D}=={tuple(k) for k in a["demands"]}
        P.append(F)
    original=r["facts"].get("preliminary_path")
    if original is not None:
        inv={y:x for x,y in enumerate(L)}
        raw=[dict(zip(N,(frozenset(inv[x] for x in z) for z in frame))) for frame in original]
    else:
        raw=T
    assert P[1:]==[raw[a["end"]] for a in cs] and P[-1]==T[-1]
    return cs,P,raw

def run():
    counts={"live_receiver_Y":0,"live_receiver_W":0,"paired_panels":0,
            "same_supply":0,"last_step_ranks":[6,6]}
    for sign,shift,rev in product((1,-1),range(7),(False,True)):
        L=tuple((shift+sign*i)%14 for i in K)
        arms={}
        for z in (2,5):
            H=m.preparation(z); N=tuple(H)[::(-1 if rev else 1)]
            cs,P,raw=replay(H,N,L,OPS)
            assert len(cs)==5 and [a["after"] for a in cs]==[8,8,7,6,6]
            assert all(f["Z"]=={9,z} for f in raw)
            live,=(n for n in ("W","Y") if P[3][n]=={5,8})
            trash,=(n for n in ("W","Y") if P[3][n]=={3,8})
            assert {N[i] for i in cs[3]["slots"]}=={"D","F",trash}
            assert P[4][live]=={5,8} and {N[i] for i in cs[-1]["slots"]}=={live}
            assert all(diff(P[4],f)<={live} for f in raw[cs[-1]["start"]:cs[-1]["end"]+1])
            assert P[-1][live]=={z,8}
            assert diff(P[4],P[-1])==({live} if z==2 else set())
            assert gg(P[-1])["trees"]==0
            # Without the fourth clone, the original corrector sees two slots and one demand.
            q,U=go(H,N,L,"M4",OPS[:3]+OPS[4:]);a=q["facts"]["clones"][-1]
            assert len(a["slots"])==2 and len(a["demands"])==1
            assert sum(row==frozenset(K) for row in U[-1].values())>=2
            arms[z]=(live,P)
            counts["same_supply"]+=1
        assert arms[2][0]==arms[5][0]
        live=arms[2][0]; A,B=(arms[z][1] for z in (2,5))
        assert diff(A[0],B[0])=={"Z"} and diff(A[1],B[1])=={"Y","Z"}
        assert diff(A[3],B[3])==diff(A[4],B[4])=={"Z"}
        assert diff(A[5],B[5])=={"Z",live}
        counts["live_receiver_"+live]+=1
        counts["paired_panels"]+=1
    return counts
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
