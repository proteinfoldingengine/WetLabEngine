"""A stock preparation breaks the competing repair symmetry."""
from itertools import product
import json
from m4_repair_orbit import trusted,possible_only_one,PAIR8
from m4_intracall_marker_correction import replay
from m1_m4_original_direct_receive import m,K,diff,gg

OPS=[(8,9),(4,7),(8,6),(6,10),(3,4),(8,9)]

def run():
    counts={"paired_panels":0,"live_Y":0,"live_W":0,"wrong_unique_repair":0,"right_no_trusted_repair":0}
    for sign,shift,rev in product((1,-1),(0,1,3,6),(False,True)):
        L=tuple((shift+sign*i)%14 for i in K)
        Q={}
        for z in (2,5):
            H=m.preparation(z); N=tuple(H)[::(-1 if rev else 1)]
            cs,P,path=replay(H,N,L,OPS)
            assert [x["after"] for x in cs]==[8,8,7,8,7,7]
            live,=(n for n in ("W","Y") if P[3][n]=={5,8})
            trash,=(n for n in ("W","Y") if P[3][n]=={3,8})
            assert diff(P[3],P[4])=={"D","I"}
            assert {P[4][n] for n in ("D","I")}=={frozenset({6}),frozenset({0,1,6,11})}
            assert diff(P[4],P[5])=={"F",trash}
            assert {P[5][n] for n in ("F",trash)}=={frozenset({2,3,5,7}),frozenset({0,1,3,5,6,8,9,10,11})}
            assert P[5][live]=={5,8} and P[5]["Z"]=={9,z}
            # Candidate enumeration permits all assignments and does not know the target.
            all_quiet=possible_only_one(P[5])
            assert trusted(P[5])==({(PAIR8,live,frozenset({2,8}))} if z==2 else set())
            if z==2:
                assert ((9,8),"Z",frozenset({5,9})) in all_quiet
            assert len(cs[-1]["slots"])==len(cs[-1]["demands"])==1
            assert cs[-1]["safe"] and cs[-1]["exact"] and cs[-1]["before"]==cs[-1]["after"]==7
            assert diff(P[5],P[6])==({live} if z==2 else set())
            assert all(diff(P[5],T)<={live} for T in path[cs[-1]["start"]:cs[-1]["end"]+1])
            assert gg(P[-1])["trees"]==0
            Q[z]=(P[5],P[6],live)
            counts["wrong_unique_repair" if z==2 else "right_no_trusted_repair"]+=1
        assert Q[2][2]==Q[5][2]
        assert diff(Q[2][0],Q[5][0])=={"Z"} and diff(Q[2][1],Q[5][1])=={"Z",Q[2][2]}
        counts["paired_panels"]+=1;counts["live_"+Q[2][2]]+=1
    return counts
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
