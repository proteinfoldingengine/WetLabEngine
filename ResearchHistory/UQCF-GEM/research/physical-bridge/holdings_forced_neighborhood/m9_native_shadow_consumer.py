"""Stock M9 consumes a state-selected transient membership via M6, on a nonarchive fixture."""
from itertools import combinations
from pathlib import Path
import json,sys

D=next(p for p in Path(__file__).resolve().parents if (p/"demos").is_dir())/"demos"/"v16.54-parent-support-connectivity"
sys.path.insert(0,str(D))
from mechanisms import produce
from universe import case
from verifier import verify_record,verify_nested

K=tuple(range(7))
P,Z=4,3
TARGET=(11,53,25,33,34,64,64,64)
def labels(s):
    return [i for i in K if s&(1<<i)]
def bits(s):
    return sum(1<<i for i in s)
def rank(s):
    for t in range(1,len(K)+1):
        for a in combinations(K,t):
            if all(b&bits(a) for b in s):
                return a
    raise AssertionError("no cover")

def independent_leaf_writes(states):
    active=[min(labels(s)) for s in states[0]]
    events=[]
    for j,(a,b) in enumerate(zip(states,states[1:]),1):
        i,=(i for i,(x,y) in enumerate(zip(a,b)) if x!=y)
        x=active[i]
        if not b[i]&(1<<x):
            y=min(t for t in labels(a[i]) if t!=x)
            assert b[i]&(1<<y)
            events.append((j,i,x,y))
            active[i]=y
    return events,active

def stock(z):
    H=(41,53,24,z,40,64,64,64)
    C=case("M9","native",7,[1]*8,3,list(map(labels,H)),
           {"shift":4,"reversal":0,"target":list(map(labels,TARGET))},h=1,N=4)
    r=produce(C)
    assert not verify_record(C,r) and r["status"]=="PASS"
    p=r["facts"]["parent_record"]
    b=lambda data:[tuple(map(bits,row)) for row in data]
    raw=b(p["facts"]["preliminary_path"])
    applied=b(p["path"])
    assert raw[0]==applied[0]==H and raw[-1]==applied[-1]==TARGET
    assert p["facts"]["target_order"]==list(range(8))
    child=r["nodes"][0][P]
    leaf,=r["nodes"][child]
    writes,end=independent_leaf_writes(applied)
    B=r["facts"]["parent_boundaries"]
    expected=[]
    for j,i,x,y in writes:
        owner=r["nodes"][0][i]
        dst,=r["nodes"][owner]
        before=r["nested_path"][B[j-1]]
        assert before[dst]==[x]
        assert r["nested_path"][B[j-1]+1][dst]==sorted([x,y])
        assert r["nested_path"][B[j-1]+2][dst]==[y]
        before=r["nested_path"][B[j-1]+2]
        after=r["nested_path"][B[j]]
        assert [k for k,(a,b) in enumerate(zip(before,after)) if a!=b]==[owner]
        expected.append((owner,x,y))
    assert expected==[(v["child"],v["x"],v["y"]) for v in r["facts"]["clearance"]]
    assert all(r["nested_path"][-1][r["nodes"][c][0]]==[v] for c,v in zip(r["nodes"][0],end))
    assert independent_leaf_writes(raw)[0]==[(2,P,3,1)]
    assert child==9 and leaf==10
    return r,raw,applied,writes,p["facts"]["layers"]

def main():
    a,ra,pa,wa,la=stock(21)
    b,rb,pb,wb,lb=stock(5)
    assert len(ra)==9 and len(rb)==8
    assert all(tuple(r[i] for i in range(8) if i!=Z)==tuple(s[i] for i in range(8) if i!=Z)
               for r,s in zip(ra[:7],rb[:7]))
    aa=a["nested_path"][0];bb=b["nested_path"][0]
    assert [i for i,(x,y) in enumerate(zip(aa,bb)) if x!=y]==[7]
    assert all(len(rank(s))==3 for s in ra)
    assert [j for j,s in enumerate(rb) if len(rank(s))==4]==[2,3,4]
    assert all(rank(rb[j])[:2]==(0,1) for j in [2,3,4])
    assert not la and lb==[{"peak":4,"before":8,"after":10}]
    assert wa==[(2,P,3,1)] and wb==[(3,P,3,0),(7,P,0,1)]
    assert all(not s[P]&1 for s in rb)
    assert pb[2][P:5]==(43,) and pb[3][P:5]==(35,)
    assert a["nested_path"][-1]==b["nested_path"][-1]
    # Reject an externally injected receiver record: token 6 is not in its
    # parent at this step; it cannot be recovered by merely matching endpoints.
    bad=[[list(s) for s in v] for v in b["nested_path"]]
    bad[4][10]=[6]
    assert "native nesting" in verify_nested(bad,b["nodes"],b["targets"],7)
    print(json.dumps({"raw_ranks":{"source21":[len(rank(s)) for s in ra],
                                  "source5":[len(rank(s)) for s in rb]},
                      "writes":{"source21":wa,"source5":wb},"layers":lb,
                      "final_same":True,"receiver_leaf":10},sort_keys=True))
if __name__=="__main__":
    main()
