"""A source changes the unique M1 cover pair without a priority tie-break."""
from itertools import product
import json
import m1_state_schedule_shape_monotonicity as controls

m=controls.m
K=controls.K
H=(63,53,40,51,1,47,60,14)
PAIRS={1:(0,3),2:(1,5)}
def replay(z,order):
    rows=H[:4]+(z,)+H[5:]
    named=controls.sites(rows)
    old=m.infer(named,4)
    assert controls.hitting_sets(rows)==[PAIRS[z]]
    L={v:i for i,v in enumerate(order)}
    x,y=sorted(PAIRS[z],key=L.get)
    req=m.case("M1","layers",6,[1]*8,1,[sorted(L[v] for v in row) for row in named.values()],{"peak":2})
    r=m.produce(req)
    assert r["status"]=="PASS" and not m.verify_record(req,r)
    unrename=lambda s:controls.masks([[order[j] for j in p] for p in s])
    outs=[unrename(r["path"][i]) for i in (0,-1)]
    assert outs==[controls.packet(rows,x,y),controls.packet(rows,y,x)]
    assert unrename(r["facts"]["original_path"][0])==outs[0]
    assert unrename(r["facts"]["original_path"][-1])==outs[1]
    counts=[]
    for a in outs:
        assert len(set(a))==8
        support=controls.sites(a)
        out=m.infer(support,4)
        assert old<=out
        counts.append(len(controls.shape(out,support)))
    return old,counts,[a[2] for a in outs]

def run():
    out={}
    for a,b in product((False,True),repeat=2):
        P=list(K)
        if a:P[0],P[3]=P[3],P[0]
        if b:P[1],P[5]=P[5],P[1]
        A,ac,ax=replay(1,P)
        B,bc,bx=replay(2,P)
        assert A==B and len(A)==1
        assert ac==[2,2] and sorted(bc)==[1,2]
        assert ax==([40,41] if a else [41,40])
        assert bx==([40,42] if b else [42,40])
        out[str((a,b))]={"shape_counts":{"source_0":ac,"source_1":bc},"receiver_masks":{"source_0":ax,"source_1":bx}}
    return {"orders":out,"unique_pairs":{"source_0":[0,3],"source_1":[1,5]}}
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
