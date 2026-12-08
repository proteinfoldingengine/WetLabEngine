"""Read-only validation of the same native pending cut after different prior routes."""
import importlib
from itertools import groupby
import json
from pathlib import Path
import sys
import p1_q3_exterior_clearance_destination as parent

def run(base):
    history=parent.run(base)
    v=importlib.import_module("verifier")
    tree=(((),()),(),((),(),()),())
    mask=(1<<6)|(1<<8)
    cut=1<<5
    a,b,n=[history[t] for t in ("present","absent","owner_preserving_control")]
    ap,bp,np=(x["path"] for x in (a,b,n))
    av,bv=ap[19],bp[18]
    assert av==[539,551,673,865] and bv==[539,871,673,545]
    assert [x^y for x,y in zip(av,bv)]==[0,mask,0,mask]
    root_sites=(1,4,5,9)
    def roots(row):
        return tuple(tuple(j for j,m in enumerate(row) if m&(1<<s)) for s in root_sites)
    def compact(steps):
        return [row for row,_ in groupby(roots(x) for x in steps)]
    # Traces share the root suffix; compare it against each stock cover plan.
    ra,rb=compact(ap[19:]),compact(bp[18:])
    assert ra==rb
    for x,rs in ((a,ra),(b,rb)):
        plan=[tuple(tuple(j for j in range(4) if j not in missing) for missing in step)
              for step in x["complements"]]
        assert plan[-len(rs):]==rs
    assert ra[0][2]==(1,2,3)
    assert [sorted(set(x)^set(y)) for x,y in zip(ra[0],ra[1])]==[[],[],[3],[]]
    assert ap[23:]==bp[18:] and np[24:]==bp[18:]
    assert len(ap[19:24])==5
    assert [x^y for x,y in zip(bp[18],bp[19])]==[0,0,0,cut]
    # Only the support predicate on the exact resident pair flips at this cut.
    assert av[3]&mask==mask and bv[3]&mask==0
    assert av[1]&mask==0 and bv[1]&mask==mask
    assert [(x["source"],x["recipient"]) for x in a["events"] if x["frame"]==19]==[(3,1)]
    assert all(x["frame"]!=18 for x in b["events"])
    assert np[20]==av
    reject=av[:];reject[3]^=cut
    try:
        v.profile_check(tree,4,reject)
    except ValueError as err:
        assert "state admission" in str(err)
    else:
        raise AssertionError("illegal direct cut passed the independent verifier")
    v.profile_check(tree,4,bp[19])
    return {"present_frame":19,"absent_frame":18,"control_frame":20,
            "pending_root_suffix":ra,"additional_edits_present":ap[19:24],
            "full_shared_suffix":ap[23:],"cut_without_clearance_present":reject,
            "cut_without_clearance_absent":bp[19]}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
