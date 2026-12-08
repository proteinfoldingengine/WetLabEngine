"""Targeted stock regressions for the analytical rank theorem; not a campaign."""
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
    t=(((),(),()),(),(),()); k=5
    def capture(order, ranks, outer, q, exchange=False):
        # Fixture supports are specified in palette ranks, while stock uses labels.
        state=[1]*k
        first,second=(order[x] for x in ranks[:2])
        for rank in ranks:
            state[order[rank]]|=2
        pair,single=(second,first) if exchange else (first,second)
        state[pair]|=4|16
        state[single]|=8
        for site,labels in zip((5,6,7),outer):
            for rank in labels:
                state[order[rank]]|=1<<site
        reads=[]; transfers=[]
        def trace(frame,event,arg):
            if frame.f_globals is not vars(p):
                return
            row=frame.f_locals
            if frame.f_code.co_name=="clear_role" and event=="call" and row["child"]==1:
                transfers.append([order.index(row["x"]),order.index(row["y"]),
                                  (row["state"][row["x"]]>>1)&15])
            if frame.f_code.co_name=="_normalize" and row.get("middle") and event=="return":
                reads.append({"input":row["state"][:],"path":[z[:] for z in arg],
                              "anchor":row["anchor"]})
        prior=sys.getprofile()
        try:
            sys.setprofile(trace)
            path=p.normalize(state,t,k,[q,2],order)
        finally:
            sys.setprofile(prior)
        assert path==p.normalize(state,t,k,[q,2],order)
        v.path_check(t,k,[q,2],path,state,p.canonical(t,k,[q,2],order))
        assert len(reads)==2
        final=reads[1]
        reverse=ranks[0]==1 and ranks[1]>1
        assert final["input"]==([5,11] if reverse else [11,5])
        assert len(final["path"])==(7 if reverse else 1)
        assert final["anchor"]==int(reverse)
        assert not reverse or all(z[2]!=11 for z in transfers)
        assert final["path"][-1]==[11,5]
        return {"order":order,"ranks":ranks,"outer_q":q,"state":state,
                "transfers":transfers,"first":reads[0],"second":final}
    order=[4,1,3,0,2]
    moved=capture(order,[2,4],[(2,),(2,),(2,)],1)
    assert moved["transfers"]==[[2,0,11],[4,1,5]]
    base=capture(order,[1,2],[(1,),(2,),(1,)],2)
    exterior=capture(order,[1,2],[(2,),(1,),(2,)],2)
    assert base["state"]!=exterior["state"]
    assert base["transfers"]==exterior["transfers"]==[[2,0,5]]
    assert base["second"]==exterior["second"]
    normalized=capture(order,[1,2,4],[(1,),(1,),(1,)],1,True)
    assert normalized["first"]["input"]!=normalized["first"]["path"][-1]
    assert normalized["second"]==base["second"]
    keep=capture(order,[0,4],[(0,),(0,),(0,)],1)
    assert keep["transfers"]==[[4,1,5]]
    clean=capture(order,[0,1],[(0,),(0,),(0,)],1)
    assert clean["transfers"]==[]
    return dict(moved_pair=moved,one_source=base,other_exterior=exterior,
                noncanonical_initial=normalized,kept_pair=keep,no_clearance=clean)

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
