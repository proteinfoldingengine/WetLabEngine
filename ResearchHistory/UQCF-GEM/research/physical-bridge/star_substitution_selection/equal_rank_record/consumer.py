"""Original receiver paths and counterfactual masking at the actual ternary anchor read."""
import gzip
import json
import sys
from pathlib import Path
from census import SRC,move,packed,producer,verifier,word

# Previous PR #224 checkpoint contains the verified local-to-physical edit observer.
old=Path(__file__).resolve().parent.parent/"locked_clearance"
if not old.is_dir():
    old=Path(sys.argv[2]).resolve()
sys.path.insert(0,str(old))
from provenance import bindings,original,physical

cases=json.loads(gzip.decompress((SRC/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()))["cases"]
def masked(case,mark_site,source,setting):
    tree=verifier.SHAPES[case["spec"]["tree"]]
    seen=[]
    active={}
    def trace(frame,event,arg):
        if frame.f_code is not producer._normalize.__code__:
            return None
        if event!="line" or frame.f_lineno not in (94,99):
            return trace
        loc=frame.f_locals
        chain=bindings(frame)
        if physical(chain,0,0)[1]!=mark_site:
            return trace
        if frame.f_lineno==94 and frame not in active:
            j=next(j for j in loc["P"] if physical(chain,j,0)[0]==source[0])
            v=next(v for v in range(len(loc["nodes"])) if physical(chain,0,v)[1]==source[1])
            before=loc["current"][:]
            active[frame]=(before, j,v)
            if setting is not None:
                if setting:
                    loc["current"][j]|=1<<v
                else:
                    loc["current"][j]&=~(1<<v)
        if frame.f_lineno==99 and frame in active:
            before,j,v=active.pop(frame)
            role,_=physical(chain,loc["anchor"],0)
            pair=[physical(chain,0,loc["children"][i])[1] for i in loc["chosen"]]
            seen.append(dict(was_present=bool(before[j]>>v&1),read_present=bool(loc["current"][j]>>v&1),
                             selected_anchor=role,selected_pair=pair))
            loc["current"][:]=before
        return trace
    prior=sys.gettrace()
    problem=None
    try:
        sys.settrace(trace)
        try:
            path=producer.normalize(case["start"],tree,case["spec"]["k"],case["spec"]["q"])
        except producer.ConstructionFailure as exc:
            path=exc.path
            problem=str(exc.original)
    finally:
        sys.settrace(prior)
    assert len(seen)==1 and not active
    try:
        peak=verifier.path_check(tree,case["spec"]["k"],case["spec"]["q"],path,case["start"],case["path"][-1])
        valid=True
    except (ValueError,AssertionError) as exc:
        peak=None
        valid=False
        problem=problem or str(exc)
    if setting is None:
        assert path==case["path"] and valid
    return dict(read=seen[0],path_valid=valid,issue=problem,edits=len(path)-1,peak=peak),path

def site_word(path,site):
    n=17
    steps=[move(packed(a,n),packed(b,n)) for a,b in zip(path,path[1:])]
    return [word(step,n) for step in steps if word(step,n)[1]==site]

def prepared_detail():
    rows=[]
    for s in ([63,97,65],[63,97,1],[63,95,1],[63,91,1],[83,55,11],[67,55,11]):
        t=verifier.SHAPES["A"]
        q=verifier.profile_check(t,3,s)
        path=producer.normalize(s,t,3,q)
        _,_,end=verifier.model(t,q,3)
        verifier.path_check(t,3,q,path,s,end)
        record=dict(start=s,spec=dict(k=3,q=q),path=path)
        events,anchors=original(record,t)
        rows.append(dict(start=s,anchors=anchors,edits=[[e["label"],e["site"],e["sign"],e["caller_line"]] for e in events]))
    return rows

def main(census):
    rows=census["archive_same_leaf"]
    assert {tuple(a["arms"]) for a in rows}=={(5895,5894)}
    plus,absent=cases[5895],cases[5894]
    p,t=plus["path"],absent["path"]
    assert all(not z[0]>>10&1 for z in t[:36])
    assert p[23:]==t[20:]
    assert p[:21]==[[s[0]|(1<<10),*s[1:]] for s in t[:21]]
    ev,an=original(plus,verifier.SHAPES["J"])
    passive={n:masked(c,9,(0,10),None)[0] for n,c in [(5895,plus),(5894,absent)]}
    intervention={}
    for i,c,setting in [(5895,plus,False),(5894,absent,True)]:
        result,alt=masked(c,9,(0,10),setting)
        result["matches_factual_path"]=alt==c["path"]
        if result["path_valid"]:
            result["receiver_8_word_equal"]=site_word(alt,8)==site_word(c["path"],8)
            result["receiver_12_word_equal"]=site_word(alt,12)==site_word(c["path"],12)
        intervention[i]=result
    matches=[]
    for z in rows:
        i,j=z["indices"]
        assert p[i]==t[j] and p[i+1]!=t[j+1]
        assert p[i]==t[i-3] and t[j]==p[j+3]
        matches.append(dict(leaf=z["site"],compared_indices=[i,j],aligned_indices=[i,i-3],
                            next_edits=[word(move(packed(a,17),packed(b,17)),17)
                                        for a,b in [(p[i],p[i+1]),(t[j],t[j+1])]]))
    for v in (8,12):
        assert site_word(p,v)==site_word(t,v)
    events,_=original(absent,verifier.SHAPES["J"])
    assert t[21]==t[35]
    local=[]
    for i in (21,35):
        gain,cut=events[i-1:i+1]
        assert gain["site"]==cut["site"]==8 and (gain["sign"],cut["sign"])==("+","-")
        assert {gain["label"],cut["label"]}=={3,4}
        assert gain["invocation"]==cut["invocation"] and cut["used"]==[8]
        local.append(dict(frame=i,table=t[i],prior_gain=gain["label"],next_loss=cut["label"],
                          native_source=cut["source"],native_destination=cut["destination"],
                          used=cut["used"],operand_root=cut["operand_root"],caller_line=cut["caller_line"],
                          primitive=cut["primitive"],caller=cut["caller"]))
    assert local[0]["next_loss"]!=local[1]["next_loss"]
    for field in ("table","used","operand_root","caller_line","primitive","caller"):
        assert local[0][field]==local[1][field]
    return dict(same_invocation_direction=local,passive=passive,read_only_interventions=intervention,
                focal_extra_edits=[[x["label"],x["site"],x["sign"],x["caller"],x["caller_line"]] for x in ev[20:23]],
                common_suffix=dict(first_factual=23,first_control=20,edits=len(p)-24),
                matched_visits=matches,whole_receiver_words={v:site_word(p,v) for v in (8,12)},
                prepared=prepared_detail())

if __name__=="__main__":
    census=json.loads(Path(sys.argv[-1]).read_text())
    print(json.dumps(main(census),indent=2,sort_keys=True))
