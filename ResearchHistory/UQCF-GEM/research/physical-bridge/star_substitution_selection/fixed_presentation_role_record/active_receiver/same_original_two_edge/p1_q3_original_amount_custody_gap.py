"""Exact W1/W2 covariance controls on the reviewed q=3 stock trajectories."""
from itertools import combinations
import json
from pathlib import Path
import sys
import p1_q3_exterior_clearance_destination as stock

P=(0,0,1,1,0,0,5,5,5,0)
SITES=(6,8)
BASE=(10,)*len(P)
def push(g,mask):
    if not mask&1:
        raise ValueError("prefix tree must contain root")
    out=[0]*len(P)
    for v,x in enumerate(g):
        u=v
        while not (mask>>u)&1:
            u=P[u]
        out[u]+=x
    return tuple(out)

def witness(path):
    return [{str(v):[j for j,(x,y) in enumerate(zip(a,b)) if x==y and (x>>v)&1]
             for v in SITES} for a,b in zip(path,path[1:])]

def check(path, ambient):
    charts=[[push(g,s) for s in masks] for g,masks in zip(ambient,path)]
    for masks, gs in zip(path,charts):
        for i,j in combinations(range(len(masks)),2):
            assert push(gs[i],masks[i]&masks[j])==push(gs[j],masks[i]&masks[j]),"W2"
    for a,b,x,y in zip(path,path[1:],charts,charts[1:]):
        assert all(g==h for m,n,g,h in zip(a,b,x,y) if m==n),"W1"
    return charts

def run(base):
    h=stock.run(base)
    a,b,n=(h[k]["path"] for k in ("present","absent","owner_preserving_control"))
    reviews={}
    for key,history,lo,hi,holes in (("A",a,5,24,[19]),("B",b,6,19,[]),("N",n,6,25,[20])):
        w=witness(history)
        assert all(bool(z["6"])==bool(z["8"]) for z in w)
        cuts=[i for i,z in enumerate(w,1) if not z["6"]]
        assert [i for i in cuts if lo<i<=hi]==holes
        reviews[key]={"all_cut_destinations_without_holder":cuts,
                      "copy_boundary":lo,"matched_cut_successor":hi,
                      "window_unprotected":holes}
    assert a[18]==[539,551,673,881] and a[19]==[539,551,673,865]
    assert [x^y for x,y in zip(a[18],a[19])]==[0,0,0,1<<4]
    assert [w[str(6)] for w in witness(a[19:25])]==[[3],[3],[1],[1],[1]]
    assert [w[str(8)] for w in witness(a[19:25])]==[[3],[3],[1],[1],[1]]
    assert a[23:]==b[18:]
    controls=[]
    def perturbed(dx,dy):
        g=list(BASE);g[6]+=dx;g[8]+=dy;g[5]-=dx+dy
        assert all(x>0 for x in g)
        return tuple(g)
    for dx,dy in [(0,0),(5,0),(3,4),(0,5)]:
        aft=perturbed(dx,dy)
        ar=check(a,[BASE]*19+[aft]*(len(a)-19))
        br=check(b,[BASE]*len(b))
        co=lambda gs:tuple(gs[v]-10 for v in SITES)
        assert co(ar[5][0])==(0,0)
        assert co(ar[18][3])==(0,0)
        assert co(ar[19][3])==co(ar[23][1])==co(ar[24][1])==(dx,dy)
        assert co(br[18][1])==co(br[19][1])==(0,0)
        reference=push(BASE,a[21][1])
        changed=ar[21][1]
        assert push(reference,a[19][1])==push(changed,a[19][1])
        # On the grounded unit-edge tree these dipoles have no upstream drop.
        controls.append({"source":co(ar[5][0]),"shift":[dx,dy],
                         "final_received":co(ar[24][1]),"work":dx*dx+dy*dy})
    for path,k in ((a,22),(b,19)):
        try:
            check(path,[BASE]*k+[perturbed(1,2)]*(len(path)-k))
        except AssertionError as e:
            assert str(e)=="W1"
        else:
            raise AssertionError("unchanged holder failed to reject grade jump")
    assert controls[1]["work"]==controls[2]["work"]==25
    return {"windows":reviews,"controls":controls}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
