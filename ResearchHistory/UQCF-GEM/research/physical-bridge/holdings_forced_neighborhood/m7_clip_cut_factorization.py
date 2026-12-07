"""Cut factorization for stock clip (not a new mechanism)."""
import hashlib,json,random
from pathlib import Path as FSPath
from m7_selected_split_geometry import K,Q,COMMON,labels,phase_geometry
from m4_unlabeled_topology import ARCH,case,produce,verify_record
from model import Path,clip,shadow,state,tau

def rankstep_segment(path,level):
    # Separate joins on segments, including a possibly above-cap boundary.
    frames=[shadow(h) if tau(h)==level else h for h in path]
    out=Path(frames[0])
    for h in frames[1:]:
        out.join(h)
    return out.vertices

def local_clip(path,q):
    for level in range(max(map(tau,path)),q,-1):
        path=rankstep_segment(path,level)
    return path

def seam_image(h,q):
    while tau(h)>q:
        old=tau(h)
        h=shadow(h)
        assert tau(h)==old-1
    return h

def check(left,right,q):
    assert left[-1]==right[0]
    joined=left+right[1:]
    whole,layers=clip(joined,q)
    L,R=local_clip(left,q),local_clip(right,q)
    assert L[-1]==R[0]==seam_image(left[-1],q)
    assert whole==L+R[1:]
    assert [r["peak"] for r in layers]==list(range(max(map(tau,joined)),q,-1))
    return L,R,layers,whole

def join(*targets):
    p=Path(targets[0])
    for h in targets[1:]:
        p.join(h)
    return p.vertices

def run():
    stocks=[]
    for z in (4,1):
        rows=[labels(v) for v in [z,*COMMON]]
        c=case("M7","split_path",K,list(map(len,rows)),Q,rows,{})
        r=produce(c)
        assert r["status"]=="PASS" and not verify_record(c,r)
        f=r["facts"]
        a,b=map(lambda path:list(map(state,path)), (f["left_path"],f["right_path"]))
        assert a[-1]==b[-1]
        L,R,_,full=check(a,list(reversed(b)),Q)
        assert full==list(map(state,r["path"]))
        stocks.append((a,list(reversed(b)),L,R,full))
    assert stocks[0][0][-1]==stocks[1][0][-1]
    assert tau(stocks[0][0][-1])==7
    c=stocks[0][2][-1]
    assert stocks[1][2][-1]==c and tau(c)==Q
    assert stocks[0][3]!=stocks[1][3]
    assert all(stocks[i][3][-1]==stocks[i][4][-1] for i in range(2))
    cross=[]
    for i,(left,_,_,_,_) in enumerate(stocks):
        for j,(_,right,_,rightclip,_) in enumerate(stocks):
            L,R,peaks,full=check(left,right,Q)
            assert R==rightclip
            cross.append([i,j,len(L),len(R),[x["peak"] for x in peaks]])
    rng=random.Random(329093)
    def make(n):
        return state([[l for l in range(n) if rng.randrange(2)] or [0] for _ in range(n)])
    tested=different_peak=no_suffix_layer=collapsed_side=0
    for n in range(3,7):
        for j in range(500):
            q=rng.randrange(1,n)
            anchor=state([[0]]*n); high=state([[i] for i in range(n)])
            seam=make(n)
            target=state([[n-1]]*n)
            right=join(seam,target) if j%2 else join(seam,make(n),target)
            if j%11==0:
                seam=target
                right=[seam]
            left0=join(anchor,seam) if j%3 else join(anchor,make(n),seam)
            left1=join(anchor,high,make(n),seam)
            l0,r0,p0,_=check(left0,right,q)
            l1,r1,p1,_=check(left1,right,q)
            assert r0==r1
            different_peak+=p0!=p1 and [x["peak"] for x in p0]!=[x["peak"] for x in p1]
            no_suffix_layer+=max(map(tau,right))<=q and bool(p1)
            collapsed_side+=len(r0)==1
            tested+=1
    assert different_peak>500 and no_suffix_layer>100 and collapsed_side>100
    return dict(original_runs=2, raw_seam_rank=7, clipped_seam_rank=Q,
                clipped_seam=[sorted(row) for row in c], cross_splices=cross,
                paired_paths=tested, differing_global_peak_sequences=different_peak,
                unchanged_low_suffix=no_suffix_layer, single_vertex_suffix=collapsed_side)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
