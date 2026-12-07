"""Original M9 reads a local bit at the same derived post-reset cut."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
import json,sys
root=next(x for x in Path(__file__).resolve().parents if (x/"demos").is_dir())
arch=root/"demos"/"v16.54-parent-support-connectivity"
sys.path.insert(0,str(arch))
from mechanisms import produce
from universe import case,bits
from verifier import verify_record,verify_nested
from model import state,cover,tau

P=4;SOURCE=2;K=9
TARGET=[9,53,33,25,258,200,192,192]
WHOLE=[[0,3],[0,2,4,5],[0,5],[0,3,4],[0,1,8],[3,6,7],[6,7],[6,7]]
def make(z):
    return case('M9','native',K,[2]*8,3,[bits(w) for w in [43,39,z,24,40,192,192,194]],
                dict(target=[bits(w) for w in TARGET],shift=4,reverse=False),N=4,h=2)
def leaf_projection(s):return [t[0] for t in s]
def analyze(z):
    c=make(z);record=produce(c)
    assert not verify_record(c,record)
    assert not verify_nested(record["nested_path"],record["nodes"],record["targets"],K)
    f=record["facts"]; parent=f["parent_record"]; m=parent["facts"]
    assert m["target_order"]==list(range(8))
    raw=m["preliminary_path"]; states=record["path"]; nested=record["nested_path"]
    rid=record["nodes"][0][P]; leaves=record["nodes"][rid]
    assert leaves==[14,15]
    ps=[i for i,s in enumerate(raw) if tau(state(s))==4]
    assert ps==(list(range(7,14)) if z==21 else list(range(3,13)))
    assert [i for i,s in enumerate(raw) if tau(state(s))>3]==ps
    assert all(cover(state(raw[i]))==(0,1,3,6) for i in ps)
    assert all(0 not in s[P] for s in raw)
    assert [s[P] for i,s in enumerate(raw) if not i or s[P]!=raw[i-1][P]]==[[3,5],[1,3,5],[1,3,5,8],[1,5,8],[1,8]]
    j=len(states)-2
    assert j==(15 if z==21 else 16)
    same_target=deepcopy(WHOLE);same_target[P]=[1,8]
    assert states[j]==WHOLE and states[j+1]==same_target and states[j][SOURCE]==states[j+1][SOURCE]==[0,5]
    start,end=f["parent_boundaries"][j:j+2]
    same=nested[start];last=nested[end]
    active=leaf_projection([same[i] for i in leaves])
    after=leaf_projection([last[i] for i in leaves])
    assert active==([1,8] if z==21 else [0,1])
    assert after==([1,8] if z==21 else [8,1])
    earlier=[(d["x"],d["y"]) for d in f["clearance"] if d["child"]==rid and d["start"]<start]
    assert earlier==([(3,1),(5,8)] if z==21 else [(3,0),(5,1)])
    events=[d for d in f["clearance"] if start<=d["start"]<end]
    if z==21:
        assert not events and end-start==1
    else:
        assert events==[dict(child=rid,x=0,y=8,start=start,end=start+2)]
        assert [nested[i][leaves[0]] for i in range(start,end+1)]==[[0],[0,8],[8],[8]]
        assert [nested[i][rid] for i in range(start,end+1)]==[[0,1,8]]*3+[[1,8]]
        adverse=deepcopy(record)
        adverse["facts"]["clearance"].pop(adverse["facts"]["clearance"].index(events[0]))
        assert verify_record(c,adverse), "accepted missing actual clearance"
    histogram=sorted(Counter(same[i][0] for i,children in enumerate(record["nodes"]) if not children).values())
    return dict(z=z,raw_peaks=ps,parent_cut=j,boundary=[start,end],active=active,after=after,
                events=events,histogram=histogram,entry=same,exit=last)
def run():
    A,B=[analyze(z) for z in (21,5)]
    assert [i for i,(a,b) in enumerate(zip(A["entry"],B["entry"])) if a!=b]==[14,15]
    assert A["histogram"]==[1,1,1,1,1,2,3,3,3] and B["histogram"]==[1,1,1,1,2,3,3,4]
    tail=deepcopy(B["exit"]);tail[14],tail[15]=tail[15],tail[14]
    assert tail==A["exit"]
    return [A,B]
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
