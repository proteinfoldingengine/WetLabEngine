"""Original state-selected layer dispatch from the same live Y seam."""
from itertools import combinations
import json
from m1_m4_single_record import m,K,go,gg,diff
from m1_cover_selector_bound import oracle

def covers(S):
    rows=list(S.values())
    q=oracle(rows)
    return [c for c in combinations(K,q) if all(r&set(c) for r in rows)]

def packet(S,x,y):
    return {n:r|{x} if y in r else r for n,r in S.items()}

def leg(H,q,reverse):
    S=H; states=[H]; packets=[]; borders=[0]
    while oracle(S.values())>q:
        C=covers(S)[0]  # independent brute force of the ascending lex cover
        x,y=(C[-1],C[-2]) if reverse else C[:2]
        update=packet(S,x,y); packets.append((x,y))
        for n in S:
            if update[n]!=S[n]:
                S=S|{n:update[n]}; states.append(S)
        assert states[-1]==update and oracle(S.values())==len(C)-1
        borders.append(len(states)-1)
    return packets,states,borders

def stock(H,q):
    N=tuple(H)
    c=m.case("M1","layers",14,[1]*len(N),q,[sorted(H[n]) for n in N],{"peak":oracle(H.values())})
    r=m.produce(c)
    assert r["status"]=="PASS" and not m.verify_record(c,r)
    decode=lambda p:[dict(zip(N,map(frozenset,t))) for t in p]
    raw=decode(r["facts"]["original_path"])
    L,A,U=leg(H,q,False)
    R,B,V=leg(H,q,True)
    assert raw==A[::-1]+B[1:]
    assert decode(r["path"])[0]==A[-1] and decode(r["path"])[-1]==B[-1]
    return R,B,V

def run():
    checks={}
    for w in (None,10,11):
        start={}; finals={}; Q={}; finalcodes={}
        for z in (2,5):
            h=m.preparation(z)
            start[z]=h if w is None else go(h,tuple(h),K,"M4",[(8,9),(9,w)])[1][-1]
            H=start[z]; pivot=8 if w is None else 9
            marker="Z" if w is None else "Y"
            assert set.intersection(*map(set,covers(H)))=={pivot,10,11,12,13,z}
            ops,A,idx=stock(H,3);Q[z]=A[idx[-2]]
            before=stock(H,4)[1][-1]; after=stock(H,2)[1][-1]
            assert before==Q[z] and before["C"]==H["C"] and after["C"]==H["C"]|{13}
            expected=(13,6) if z==2 else (13,5)
            assert ops==[(13,12),(13,11),(13,10),(13,pivot),expected]
            assert "C" not in diff(H,Q[z])
            F=A[-1]; finals[z]=F
            assert (13 in F["C"])==(z==5)
            g=gg(F); assert g["trees"]==({2:4,5:5} if w is None else {2:8,5:10})[z]
            finalcodes[z]=g["codes"]
            # A valid common alternative cover would write C in both runs.
            expected_covers=[(1,2,6,13),(2,3,5,13),(2,5,6,13)] if z==2 else [(1,3,5,13),(1,5,6,13),(2,3,5,13),(2,5,6,13)]
            assert covers(Q[z])==expected_covers and (2,3,5,13) in expected_covers
            alternate=packet(Q[z],13,2)
            assert alternate["C"]==H["C"]|{13} and oracle(alternate.values())==3
        assert diff(start[2],start[5])==diff(Q[2],Q[5])=={marker}
        assert finalcodes[2]==finalcodes[5] and len(finalcodes[2])==2
        for z in (2,5):
            swapped=Q[z]|{marker:Q[7-z][marker]}
            assert swapped==Q[7-z] and stock(swapped,3)[1][-1]==finals[7-z]
            raw=stock(start[z],1)[0]
            assert len(raw)==7 and any(z in op for op in raw)
        checks[str(w)]=dict(source_record=marker,floor3_receiver_add={"2":False,"5":True},same_bare_shape_sets=2,
                           rank4_no_receipt=True,rank2_common_receipt=True)
    return checks
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
