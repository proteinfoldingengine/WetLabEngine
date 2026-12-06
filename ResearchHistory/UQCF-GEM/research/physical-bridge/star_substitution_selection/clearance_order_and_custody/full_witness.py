"""Full-call equal-holdings grade control and its typed, identity-resolved replay."""
import json
from custody import ledger, losses
from matched_calls import compare, downstream
from search import case_at, run
from witness import state


def study():
    target=[[2,3],[2,4],[0,1,2,3,4],[0,1,2,3,4],[3,4],[0,1]]
    outputs=[]
    both=[]
    for shift,read in ((3,26),(4,40)):
        c=case_at(0,tuple(range(5)),shift)
        c["identity"][3]["target"]=target
        r,errors=run(c)
        assert not errors and not r["facts"]["parent_record"]["facts"]["layers"]
        ev=ledger(r["nested_path"],r["nodes"])
        bounds=r["facts"]["parent_boundaries"]
        location=14
        history=[]
        for i in range(read+1):
            rloss=losses(r,ev,i)
            earlier=location
            for site,role,_,origins in rloss:
                if role==0 and 14 in origins:
                    assert location==site
                    location=next(p for p,children in enumerate(r["nodes"]) if site in children)
            changes=[e for e in ev[bounds[i]:bounds[i+1]] if e[:2]==(14,0)]
            if changes or i==read:
                history.append(dict(boundary=i,owner_before=earlier,owner_after=location,tip_edits=changes))
        observed=losses(r,ev,read)
        tip,par=observed
        assert tip[:3]==(14,0,"-") and par[:3]==(13,0,"-")
        assert tip[3]==((14,) if shift==3 else ()) and par[3]==((13,14) if shift==3 else ())
        outputs.append(dict(shift=shift,history=history,query_boundary=read,primitive_boundary=bounds[read],
                            query_tip_grade=len(tip[3]),query_parent_grade=len(par[3]),
                            actual_response=downstream(r,read)))
        both.append(r)
    a,b=both
    assert a["nested_path"][0]==b["nested_path"][0]
    meta=compare(a,b)
    assert meta["common_start"]==[16,30] and meta["common_parent_edges"]==14
    assert state(a,22)==state(b,36) and state(a,26)==state(b,40)
    for i,j,size in ((22,36,17),(26,40,13)):
        suffixes=[r["nested_path"][r["facts"]["parent_boundaries"][n]:] for r,n in ((a,i),(b,j))]
        assert suffixes[0]==suffixes[1] and len(suffixes[0])==size
    assert outputs[0]["actual_response"]==outputs[1]["actual_response"]==[[14,3,"+"],[14,0,"-"]]
    return dict(target=target, arms=outputs, shared_fine_suffix_frames=17, equal_frames_from_query=13,
                full_sites=len(state(a,26)), common_parent_table_at_read=a["path"][26])

if __name__=="__main__":
    print(json.dumps(study(),indent=2,sort_keys=True))
