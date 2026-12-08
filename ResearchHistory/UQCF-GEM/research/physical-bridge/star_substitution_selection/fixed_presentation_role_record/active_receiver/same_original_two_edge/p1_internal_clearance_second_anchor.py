"""Read-only observation of original v16.53 calls across the clearance/revisit boundary."""
import importlib
import json
from pathlib import Path
import sys

def run(base):
    sys.path.insert(0,str(base/"v16.53-four-child-boundary"))
    try:
        p=importlib.import_module("producer")
        v=importlib.import_module("verifier")
        importlib.import_module("cover")
    finally:
        sys.path.pop(0)
    tree=(((),(),()),(),(),());q=[1,2]
    def capture(k,perm):
        entry=p.initial(tree,k,q,perm,"compact")
        frames=[]
        def observe(f,event,arg):
            if f.f_globals is not vars(p):
                return
            a=f.f_locals
            name=f.f_code.co_name
            if event=="call" and name=="clear_role":
                frames.append(dict(kind="clear",child=a["child"],source=a["x"],
                     receiver=a["y"],before=a["state"][:],frame=len(a["path"])-1))
            if event=="return" and name=="_normalize" and a.get("middle"):
                parent=f.f_back.f_back
                if parent.f_code.co_name!="child_call":
                    return
                b=parent.f_locals
                frames.append(dict(kind="anchor",child=b["c"],input=a["state"][:],
                    labels=b["labels"][:],pair=list(a["chosen"]),anchor=a["anchor"],
                    parent_cover=b["current"][:],frame=len(b["path"])-1,
                    inner_path=[t[:] for t in a["path"]]))
        before=sys.getprofile()
        try:
            sys.setprofile(observe)
            changed=p.normalize(entry,tree,k,q)
        finally:
            sys.setprofile(before)
        plain=p.normalize(entry,tree,k,q)
        assert plain==changed
        peak=v.path_check(tree,k,q,plain,entry,p.canonical(tree,k,q))
        reads=[e for e in frames if e["kind"]=="anchor"]
        clears=[e for e in frames if e["kind"]=="clear"]
        cursor=0
        for c in clears:
            c["lift_local_frame"]=c["frame"]
            c["frame"]=plain.index(c["before"],cursor)
            cursor=c["frame"]+1
            root=c["child"];x=c["source"];y=c["receiver"]
            invalid=c["before"][:]
            invalid[x]&=~(1<<root)
            try:
                v.profile_check(tree,k,invalid)
                raise AssertionError("parent deletion before its descendant clearance accepted")
            except ValueError as err:
                assert "state admission" in str(err)
            moved=[n for n in (2,3,4) if c["before"][x]&(1<<n)]
            assert all(not c["before"][y]&(1<<n) for n in (2,3,4))
            # The exact archived additions and removals actually executed.
            idx=c["frame"];n=len(moved);new=plain[idx+2*n+1]
            assert all(plain[idx+n][j]&(1<<s) for j in (x,y) for s in moved)
            assert not new[x]&(1<<root)
            assert not any(new[x]&(1<<s) for s in moved)
            assert all(new[y]&(1<<s) for s in moved)
            c["moved"]=moved
            c["after_parent_cut_frame"]=idx+2*n+1
        second=reads[1]
        # With respect to the same stock worker, the later input is not supplied
        # again; capture its actual full parent state and matched path prefix.
        frame=second["frame"]
        assert frame>=max((c["after_parent_cut_frame"] for c in clears),default=0)
        assert plain[frame]==second["parent_cover"]
        for idx,b in enumerate(second["inner_path"]):
            assert [(plain[frame+idx][j]>>1)&15 for j in second["labels"]]==b
        for a in reads:
            a["global_anchor_label"]=a["labels"][a["anchor"]]
            a["global_anchor_pair"]=[2+i for i in a["pair"]]
        return {"entry":entry,"end":plain[-1],"moves":len(plain)-1,
                "peak":peak,"clears":clears,"anchors":reads}
    active=capture(3,"cyclic")
    anchored=capture(4,"reversal")
    neutral=capture(3,"identity")
    a=active["clears"][0];r=active["anchors"][1]
    assert (a["source"],a["receiver"],a["moved"])==(2,0,[3])
    assert r["labels"]==[0,1] and r["input"]==[5,11] and r["global_anchor_label"]==1
    assert r["inner_path"][1]==[7,11]   # receiver keeps the moved leaf 3 and adds leaf 2
    assert r["frame"]==16
    a=anchored["clears"][0];r=anchored["anchors"][1]
    assert (a["source"],a["receiver"],a["moved"])==(2,0,[2,4])
    assert r["global_anchor_pair"]==[2,4] and r["global_anchor_label"]==0
    assert len(r["inner_path"])==1 and r["frame"]==34
    assert not neutral["clears"] and len(neutral["anchors"][1]["inner_path"])==1
    assert neutral["anchors"][1]["frame"]==14
    assert active["end"]==neutral["end"]
    return {"cyclic_k3":active,"reversal_k4":anchored,"identity_k3":neutral}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True))
