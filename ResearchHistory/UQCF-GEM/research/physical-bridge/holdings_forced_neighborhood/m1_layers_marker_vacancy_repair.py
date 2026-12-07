"""First stock marker delivery, vacancy repair, and wrong-label acceptance."""
from itertools import combinations, permutations
import json
from m1_layers_source_selected_write import m,K,gg,diff,covers,packet,oracle

def stock(H,L,N,floor):
    inv={v:i for i,v in enumerate(L)}
    p=m.case("M1","layers",14,[1]*len(N),floor,
             [sorted(L[i] for i in H[n]) for n in N],{"peak":oracle(H.values())})
    r=m.produce(p)
    assert r["status"]=="PASS" and not m.verify_record(p,r)
    decode=lambda path:[{n:frozenset(inv[i] for i in row) for n,row in zip(N,t)} for t in path]
    q=oracle(H.values())
    raw=decode(r["facts"]["original_path"]); C=decode(r["path"])
    if q==floor:
        assert raw==C==[H]
        return None,C[-1],C
    assert q==floor+1
    # Independent complete pre-state cover enumeration, numeric order, and path construction.
    T=min(tuple(sorted(L[i] for i in c)) for c in covers(H))
    def leg(x,y):
        output=[H]
        for n in N:
            cur=output[-1]; z=cur[n]
            if y in z and x not in z:
                output.append(cur|{n:z|{x}})
        return output
    f=leg(inv[T[0]],inv[T[1]])
    x,y=inv[T[-1]],inv[T[-2]]
    g=leg(x,y)
    assert raw==f[::-1]+g[1:]
    assert C[0]==f[-1] and C[-1]==g[-1]==packet(H,x,y)
    assert oracle(C[-1].values())==floor
    return (x,y),C[-1],g

def run():
    H={z:m.preparation(z) for z in (2,5)}
    assert diff(H[2],H[5])=={"Z"} and H[2]["Y"]==H[5]["Y"]=={8}
    fixed={8,10,11,12,13}
    assert [set(map(frozenset,(set(x)-fixed for x in covers(H[z])))) for z in (2,5)]==[
        set(map(frozenset,[(1,2,6),(2,3,5),(2,5,6)])),
        set(map(frozenset,[(1,3,5),(1,5,6),(2,3,5),(2,5,6)]))]
    G={z:packet(H[z],z,8) for z in (2,5)}
    G0={z:gg(H[z]) for z in H}
    G1={z:gg(G[z]) for z in H}
    assert G0[2]["codes"]==G0[5]["codes"] and len(G0[2]["codes"])==2
    assert (G1[2]["trees"],G1[5]["trees"])==(30,28)
    assert set(G1[5]["codes"])<set(G1[2]["codes"]) and [len(G1[z]["codes"]) for z in (2,5)]==[7,5]
    counts={"relay":0,"off_order_reject":0,"empty_repair":0,"wrong_marker_accepted":0,"untouched_no_repair":0}
    for z in (2,5):
        D=G[z]|{"Y":frozenset({8})}
        E=G[z]|{"Y":frozenset({8,7-z})}
        assert covers(D)==covers(H[z]) and oracle(D.values())==8 and oracle(E.values())==7
        assert covers(E)==[(2,3,5,10,11,12,13),(2,5,6,10,11,12,13)]
        # Priority-free exact receiver-only restoration: all distinct ordered pairs,
        # checked by both complete minimum-cover membership and explicit new rank.
        local=[]
        for x,y in permutations(K,2):
            F=packet(D,x,y)
            if diff(D,F)=={"Y"}:
                q=oracle(F.values())
                assert (q==7)==any(x in C and y in C for C in covers(D))
                if q==7:local.append((x,y))
        assert local==[(z,8)]
        for p in permutations((1,3,6)):
          for top in [(2,5),(5,2)]:
            low=[i for i in K if i not in {*p,8,*top}]
            alpha=low+list(p)+[8]+list(top)
            L=tuple(alpha.index(i) for i in K)
            for reverse in (False,True):
                N=tuple(H[z])[::(-1 if reverse else 1)]
                xy,F,P=stock(H[z],L,N,7)
                if z==2 and p[0]==3:
                    assert F["Y"]=={8} and xy[1] in (2,5)
                    counts["off_order_reject"]+=1
                    continue
                assert xy==(z,8) and F==G[z] and F["Y"]=={8,z}
                counts["relay"]+=1
                xy,R,Q=stock(D,L,N,7)
                assert xy==(z,8) and diff(D,R)=={"Y"} and len(Q)==2 and R==F
                counts["empty_repair"]+=1
                for h,k in [(F,"untouched_no_repair"),(E,"wrong_marker_accepted")]:
                    xy,U,V=stock(h,L,N,7)
                    assert xy is None and U==h and len(V)==1
                    counts[k]+=1
    return dict(counts=counts,initial_bare=2,terminal_bare=[7,5],terminal_shared=5,
                fixed_receiving_row="Y",wrong_label_detected=False,
                priority_free_repair_if_other_rows_fixed={"2":[2,8],"5":[5,8]})
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
