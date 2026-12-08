"""Focused, read-only regression of the original q=3 destination contrast."""
import importlib
import json
from pathlib import Path
import sys

def run(base):
    sys.path.insert(0,str(base/"v16.53-four-child-boundary"))
    try:
        p=importlib.import_module("producer")
        v=importlib.import_module("verifier")
        c=importlib.import_module("cover")
    finally:
        sys.path.pop(0)
    tree=(((),()),(),((),(),()),())
    q=[3,2,2]
    ck=[369,23,171,513]
    dn=[369,7,171,513]
    ctrl=[353,23,171,513]
    expected=[23,363,161,513]
    child=5
    pair=(6,8)
    region=sum(1<<i for i in (5,6,7,8))
    assert [x&region for x in ck]==[x&region for x in dn]==[352,0,160,0]
    assert [a^b for a,b in zip(ck,dn)]==[0,16,0,0]
    assert [a^b for a,b in zip(ck,ctrl)]==[16,0,0,0]
    def get(entry):
        clear=[]; comp=[]; reads=[]
        def obs(f,event,result):
            row=f.f_locals; name=f.f_code.co_name
            if f.f_globals is vars(c) and name=="reconfigure" and event=="return":
                comp.append([[sorted(x) for x in step] for step in result])
            if f.f_globals is vars(p) and name=="clear_role" and event=="call":
                clear.append({"source":row["x"],"recipient":row["y"],"child":row["child"],
                              "before":row["state"][:]})
            if f.f_globals is vars(p) and name=="_normalize" and event=="return" and row.get("middle"):
                reads.append({"raw":row["state"][:],"edits":len(result)-1,
                              "pair_indexes":list(row["chosen"]),"anchor":row["anchor"]})
        prev=sys.getprofile()
        try:
            sys.setprofile(obs)
            path=p.normalize(entry,tree,4,q)
        finally:
            sys.setprofile(prev)
        assert path==p.normalize(entry,tree,4,q)
        assert v.path_check(tree,4,q,path,entry,expected)==1
        assert p.canonical(tree,4,q)==expected
        assert len(comp)==1 and len(reads)==2
        comp=comp[0]
        # Independent reconstruction of first owners from initial complement.
        owners=[min(i for i,b in enumerate(comp[0]) if j in b) for j in range(4)]
        for event in clear:
            frame=path.index(event["before"])
            event["frame"]=frame
            s,r,ch=event["source"],event["recipient"],event["child"]
            if ch==child:
                masks=sum(1<<i for i in pair)
                assert path[frame][s]&masks==masks and not(path[frame][r]&masks)
                assert path[frame+2][r]&masks==masks and path[frame+2][s]&masks==masks
                assert not(path[frame+4][s]&masks) and path[frame+4][r]&masks==masks
                assert path[frame+4][s]&(1<<ch) and not(path[frame+5][s]&(1<<ch))
        return dict(path=path,owners=owners,complements=comp,events=clear,reads=reads)
    a,b,n=map(get,(ck,dn,ctrl))
    assert a["owners"]==n["owners"]==[0,2,1,0]
    assert b["owners"]==[0,1,1,0]
    routes=lambda arm:[(z["source"],z["recipient"]) for z in arm["events"] if z["child"]==child]
    assert routes(a)==routes(n)==[(0,3),(3,1)]
    assert routes(b)==[(0,1)]
    assert a["reads"]==b["reads"]==n["reads"]
    assert a["reads"][1]=={"raw":[11,5],"edits":0,"pair_indexes":[0,2],"anchor":0}
    return {"present":a,"absent":b,"owner_preserving_control":n}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
