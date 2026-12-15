"""Predict and replay the routing of two releases from a single unchanged source."""
from collections import Counter
from itertools import permutations, product
import json
import re
from pathlib import Path
import sys

from guarded_width_record import fixture, trajectory, audit, layout
from rank_dispatch import load


def first_gain(edits, site, label):
    return edits.index((site,label,True))


def check_arm(p,v,wide,order,flips,chosen,tag):
    tree,supports=fixture(wide,order,flips)
    narrow="B" if wide=="A" else "A"
    if tag is not None:
        supports[narrow]+=(tag,)
    palette=(0,1,2,chosen,4,5,9-chosen,7)
    nodes,path,edits,seam=trajectory(p,v,tree,supports,palette)
    observed=audit(nodes,path,edits,seam,palette,wide,chosen)
    owner=next(n for n in order if chosen not in supports[n])
    goal=next(n for n in order if n!=wide)
    predicted=goal if owner==wide else "cleanup"
    assert predicted==observed
    return dict(tree=tree,nodes=nodes,palette=palette,path=path,edits=edits,seam=seam,channel=observed)


def receipt(atom,verifier,row,frame,site,label):
    nodes=row["nodes"]
    parents=[-1]*len(nodes)
    shape=layout(row["tree"])[0]
    def visit(tree,pos):
        end=pos+1
        for child in tree:
            parents[end]=pos
            end=visit(child,end)
        return end
    assert visit(shape,0)==len(nodes)
    before=row["path"][frame]
    views=[[i for i in range(len(nodes)) if mask>>i&1] for mask in before]
    event=atom.atomic(parents,views,row["palette"].index(label),nodes.index(site))
    verifier.verify_atomic(event)
    assert [sum(1<<i for i in view) for view in event["after"]]==row["path"][frame+1]
    return event



def two_absences(p,v):
    import cover
    from width_selected_destination import run
    from rank_dispatch import edit
    counts=Counter()
    witnesses=[]
    for wide,chosen in product("AB",(3,6)):
        narrow="B" if wide=="A" else "A"
        palette=(0,1,2,chosen,4,5,9-chosen,7)
        for order in permutations("SABU"):
            for flips in product((False,True),repeat=2):
                tree,supports=fixture(wide,order,flips)
                supports["S"]=(9-chosen,)
                supports[narrow]+=(chosen,)
                supports["U"]+=(chosen,)
                missing={n for n in order if chosen not in supports[n]}
                assert missing=={"S",wide}
                transfers=[]
                def record(frame,event,arg):
                    if event=="call" and frame.f_globals is cover.__dict__ and frame.f_code.co_name=="transfer":
                        f=frame.f_locals
                        if palette[f["x"]]==chosen:
                            transfers.append((order[f["j"]],order[f["owners"][f["x"]]]))
                old=sys.getprofile()
                try:
                    sys.setprofile(record)
                    nodes,path=run(p,v,tree,supports,palette)
                finally:
                    sys.setprofile(old)
                edits=[(nodes[n],palette[j],gain) for a,b in zip(path,path[1:]) for n,j,gain in [edit(a,b)]]
                assert len(transfers)<=1
                owner=next(n for n in order if n in missing)
                goal=next(n for n in order if n!=wide)
                assert transfers==([] if owner==goal else [(goal,owner)])
                held=path[-1][palette.index(chosen)]
                assert {n for i,n in enumerate(nodes) if n in order and (held>>i)&1}=={wide}
                if not transfers:
                    counts["no_guarded_transfer"]+=1
                    continue
                src,dest=transfers[0]
                if src!="S":
                    counts["other_guarded_source"]+=1
                    continue
                counts["S_to_wide"]+=1
                assert dest==wide
                load_frame=edits.index(("S",chosen,True))+1
                frame=edits.index(("S",chosen,False))+1
                assert load_frame<frame and edits[frame]==(wide,chosen,True)
                leaf_gains=[i+1 for i,(site,x,add) in enumerate(edits) if x==chosen and add and
                            site.startswith(wide) and site!=wide and i+1>frame+1]
                assert leaf_gains
                if order==(wide,"S",narrow,"U") and not any(flips):
                    witnesses.append(dict(wide=wide,chosen=chosen,order=order,load=load_frame,release=frame,
                            receive=frame+1,descendant_gains=leaf_gains,nodes=nodes,path=path,palette=palette))
    return dict(counts=counts,witnesses=witnesses)



def archive(p,v):
    import gzip
    from hashlib import sha1
    from guarded_peer_transfer import observe
    doc=p.produce()
    raw=gzip.compress((json.dumps(doc,sort_keys=True,separators=(",",":"))+"\n").encode(),mtime=0)
    blob=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert blob=="9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e"
    cases=0
    events=0
    hits=[]
    for i,row in enumerate(doc["records"]):
        if row["identity"][0]!="R" or row["q"]!=[3]:
            continue
        cases+=1
        start=row["start"]
        path,calls=observe(p,start,[3])
        assert path==row["path"]
        v.path_check(p.Q,len(start),[3],path,start,row["end"])
        seen=set()
        for frame,x,s,t in calls:
            events+=1
            missing={k for k in range(1,5) if not start[x] & (1<<k)}
            if x not in seen and s in missing and len(missing)==2:
                assert missing-{s}=={t}
                hits.append(dict(case=i,label=x,source=s,receiver=t,release=frame+1))
            seen.add(x)
    return dict(blob=blob,cases=cases,total_transfers=events,qualifying=hits)


def main(demos):
    sys.path.insert(0,str(demos/"v16.53-four-child-boundary"))
    import producer as p
    import verifier as v
    atom=load("route_atom",demos/"v16.26-consistency-increment-law/engine.py")
    av=load("route_verify",demos/"v16.26-consistency-increment-law/verify.py")
    counts=Counter()
    focal=[]
    for wide,chosen in product("AB",(3,6)):
        other=9-chosen
        narrow="B" if wide=="A" else "A"
        for order in permutations("SABU"):
            for flips in product((False,True),repeat=2):
                for tag in (None,chosen,other):
                    arm=check_arm(p,v,wide,order,flips,chosen,tag)
                    tag_type="none" if tag is None else ("chosen" if tag==chosen else "other")
                    counts[tag_type,arm["channel"]=="S"]+=1
        order=("S",narrow,wide,"U")
        baseline,a,b=[check_arm(p,v,wide,order,(False,False),chosen,tag) for tag in (None,chosen,other)]
        assert baseline["channel"]=="cleanup" and a["channel"]=="S" and b["channel"]=="cleanup"
        assert sum((x^y).bit_count() for x,y in zip(baseline["path"][0],a["path"][0]))==1
        src_bit=1<<a["nodes"].index("S")
        assert len(a["path"])==len(b["path"])
        assert all(not (x^y)&src_bit for left,right in zip(a["path"],b["path"]) for x,y in zip(left,right))
        entries=[]
        for arm,targets in [(a,(wide,narrow)),(b,(narrow,wide))]:
            events=[]
            for label,target in zip((chosen,other),targets):
                f=arm["edits"].index(("S",label,False))
                assert arm["edits"][f+1]==(target,label,True)
                # Before the release, adding the label at its destination would cover every branch.
                target_state=arm["path"][f][:]
                target_state[arm["palette"].index(label)] |= 1<<arm["nodes"].index(target)
                shape=layout(arm["tree"])[0]
                assert v.profile_check(shape,len(target_state),target_state)[0]==1
                events.append(dict(release=f+1,gain=f+2,label=label,target=target,
                                   receipt=receipt(atom,av,arm,f,"S",label)))
            entries.append(dict(events=events,path=arm["path"],reader_entry=arm["seam"]))
        assert [[e["release"] for e in z["events"]] for z in entries]==[[85,87],[85,87]]
        assert a["path"][87]!=b["path"][87] and a["path"][88:]==b["path"][88:]
        assert a["seam"]==b["seam"]==106 and len(a["edits"][106:])==6
        focal.append(dict(wide=wide,chosen=chosen,palette=a["palette"],nodes=a["nodes"],arms=entries,
                          baseline_wide_gain=first_gain(baseline["edits"],wide,chosen)+1,
                          tagged_wide_gain=first_gain(a["edits"],wide,chosen)+1))
    return dict(counts=[dict(tag=t,direct_from_S=direct,runs=n) for (t,direct),n in sorted(counts.items())],
                focal=focal,two_absences=two_absences(p,v),archive=archive(p,v))


if __name__=="__main__":
    report=json.dumps(main(Path(sys.argv[1]).resolve()),indent=2,sort_keys=True)
    print(re.sub(r"\[\s*-?\d+(?:,\s*-?\d+)*\s*\]",lambda m:json.dumps(json.loads(m[0])),report))
