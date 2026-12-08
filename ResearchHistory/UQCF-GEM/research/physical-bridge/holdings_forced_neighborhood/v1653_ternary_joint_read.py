"""Unchanged v16.53: source singleton selects a real structural receiver action."""
from itertools import permutations
import hashlib,json,sys
from pathlib import Path

ROOT=next(x for x in Path(__file__).resolve().parents if (x/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary").is_dir())
ARCH=ROOT/"ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary"
for name,oid in dict(producer="0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",cover="7680cbacb22eac984f5377ad0b679e95b4632785",feasibility="9e995e21c9a477034a2fd4be615e28a2551b0bf9",verifier="54e23706c170d0bb82c1b78161290145b6b99af7",coverage="e90576a0285357f62ca2f9d9cac872b2a226e823").items():
    b=(ARCH/(name+".py")).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==oid
sys.path.insert(0,str(ARCH))
import producer as p,verifier as v

T=((),((),((),())),()); Q=[2,1,2]
N,R,W=p.data(T,Q)
A=[63,85,129]; B=[61,87,129]
SUB=[2,3,4,5,6]; M=sum(1<<i for i in SUB)
EXPECT=[
    [[15,21],[15,23],[15,21]],
    [[21,15],[23,15],[23,13],[31,13],[31,5],[31,21],[15,21]]]

def stock(s,P,arm):
    trace=[]; rec={}
    def spy(f,e,val):
        prev=f.f_back
        if f.f_code is p.normalize.__code__ and prev and prev.f_code is p._normalize.__code__ and prev.f_locals.get("c")==2 and prev.f_locals.get("t")==T:
            if e=="call":
                assert not rec
                rec.update(labels=prev.f_locals["labels"][:],raw=f.f_locals["state"][:],frame=prev.f_locals["current"][:])
            if e=="return":rec.update(interior=val)
        return spy
    sys.settrace(spy)
    try:path=p.normalize(s,T,3,Q,P,trace)
    finally:sys.settrace(None)
    assert path==p.normalize(s,T,3,Q,P)
    target=p.canonical(T,3,Q,P)
    cost=v.path_check(T,3,Q,path,s,target)
    assert cost in (0,1)
    assert trace[0]==dict(kind="anchor",pair=[0,1],label=arm,end=0)
    assert rec["labels"]==[arm,1-arm]
    assert [z&M for z in rec["frame"]]==[z&M for z in s]
    assert rec["raw"]==EXPECT[arm][0] and rec["interior"]==EXPECT[arm]
    mapped=[]
    for w in rec["interior"]:
        row=[z&~M for z in rec["frame"]]
        for j,z in zip(rec["labels"],w):
            for i,c in enumerate(SUB):
                if z>>i&1:row[j]|=1<<c
        mapped.append(row)
    assert mapped==path[:len(mapped)] # previous source leaf call made no edits
    rank=[v.profile_check(T,3,row)[2] for row in mapped]
    assert rank==([2,2,2] if arm==0 else [2,2,2,1,1,1,2])
    rec.update(anchor=trace[0],rank=rank,end=target,path_peak_cost=cost)
    return rec

def anchored_overlap(s):
    H=[{j for j,z in enumerate(s) if z>>i&1} for i in range(len(N))]
    x,=H[2]&(H[1]|H[7])
    return int(x in H[3])

def run():
    assert N==[[1,2,7],[],[3,4],[],[5,6],[],[],[]]
    assert [a^b for a,b in zip(A,B)]==[2,2,0]
    assert anchored_overlap(A)==1 and anchored_overlap(B)==0
    for sides in (False,True):
        for deep in (False,True):
            m=list(range(len(N)))
            if sides:m[1],m[7]=m[7],m[1]
            if deep:m[5],m[6]=m[6],m[5]
            assert all(sorted(m[j] for j in N[i])==sorted(N[m[i]]) for i in range(len(m)))
            assert sorted(sum(1<<m[j] for j in range(len(m)) if z>>j&1) for z in A)!=sorted(B)
    rows=[]
    for P in permutations(range(3)):
        pair=[stock(s,list(P),i) for i,s in enumerate((A,B))]
        assert pair[0]["end"]==pair[1]["end"]
        rows.append(dict(priority=P,arms=pair))
    def swapped(s):
        out=[]
        for z in s:
            out.append((z&~96)|((z&32)<<1)|((z&64)>>1))
        return out
    reversed_control=[]
    for P in permutations(range(3)):
        trace=[]
        for s in (A,B):
            start=swapped(s)
            path=p.normalize(start,T,3,Q,list(P))
            assert v.path_check(T,3,Q,path,start,p.canonical(T,3,Q,list(P))) in (0,1)
            trace.append(min(v.profile_check(T,3,row)[2] for row in path))
        assert trace==[1,2]
        reversed_control.append(dict(priority=P,whole_path_min_binary_rank=trace))
    return dict(starts=[A,B],priority_pairs=rows,swapped_deep_presentation_control=reversed_control)

if __name__=="__main__": print(json.dumps(run(),sort_keys=True))
