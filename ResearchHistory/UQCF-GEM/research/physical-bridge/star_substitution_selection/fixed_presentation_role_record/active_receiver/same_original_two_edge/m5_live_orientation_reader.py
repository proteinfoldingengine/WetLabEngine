"""Two original M5 arrivals and rank/pair-matched challenges to the inherited tail."""
from collections import Counter
from hashlib import sha1
from itertools import combinations
import json
import linecache
from pathlib import Path
import sys
from unittest.mock import patch

archive=Path(sys.argv[1])
for f,d in (
 ("model.py","a4a6407990c36084ab3b6e8e7da9022a4f9d63a8"),
 ("mechanisms.py","ab3541cba29d5e1ebd4fe6c56128daf020c1a81f"),
 ("verifier.py","e19999dfd46cd134d8191a59da7b8bf2cdb74b43"),
 ("universe.py","517ab8e20bc364c106e9a9b3ffaac23dc3a3b258"),
 ("protocol.json","bfdddee9ae99cbb32257f786f9913d2a65b306e6"),
):
    b=(archive/f).read_bytes()
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==d
sys.path.insert(0,str(archive))
import mechanisms as stock
from model import state
from universe import m5
from verifier import independent_m5,verify_record,covering_number

arms=[
 ("forward",[4,2,3],"ABC",[3,0,1,2,4,5,6,7,8],{3,4,6}),
 ("reverse",[2,3,4],"BAC",[4,5,0,1,2,3,6,7,8],{0,3,4}),
]
protocol=json.loads((archive/"protocol.json").read_bytes())
def select(gen,w):
    return next(c for c in gen(protocol) if c["identity"][1].get("kind")=="balance"
        and c["identity"][1].get("form")=="cyclic"
        and c["identity"][1].get("sizes")==w and c["identity"][1].get("d")==0)
def pair(core):
    return Counter(q for t in core for q in combinations(sorted(t),2))
def width3(rows):
    return {frozenset(r) for r in rows if len(r)==3}
def independent_core(gs):
    out=set()
    for t in map(frozenset,combinations(range(9),3)):
        w=[len(t&g) for g in gs]
        if 3 in w or any(w[i]==2 and w[(i+1)%3]==1 for i in range(3)):
            out.add(t)
    return out

original=stock.relocate
def observed(case,witness,mode):
    _,p,rows,_=case["identity"]
    o={}
    def bridge(route,gs,*arg):
        assert not o.get("moved")
        move=original(route,gs,*arg)
        o["moved"]=move
        current=route.last
        assert [len(g) for g in gs]==[3,3,3]
        tri=width3(current)
        assert tri==independent_core(gs)
        assert sum(len(r)==3 for r in current)==len(tri)
        assert witness in tri and witness not in width3(rows)
        idx=current.index(witness)
        assert idx in move["slots"]
        injected=list(current)
        if mode=="flip":
            opposite=independent_core([gs[0],gs[2],gs[1]])
            assert opposite!=tri and pair(tri)==pair(opposite)
            # Keep unchanged rows and padding at their actual indices.
            lost=sorted(tri-opposite,key=lambda r:tuple(sorted(r)))
            gained=sorted(opposite-tri,key=lambda r:tuple(sorted(r)))
            for a,b in zip(lost,gained):injected[injected.index(a)]=b
            assert witness not in injected and width3(injected)==opposite
        elif mode=="swap":
            q=next(i for i,r in enumerate(current) if len(r)==3 and r!=witness)
            injected[idx],injected[q]=injected[q],injected[idx]
        assert pair(width3(injected))==pair(tri)
        assert covering_number(current)==covering_number(injected)==6
        if mode!="honest":route.vertices[-1]=tuple(injected)
        o["stop_before"]=current
        o["stop_after"]=tuple(injected)
        return move
    def trace(frame,event,argument):
        if frame.f_code is stock.balance_route.__code__ and event=="line":
            src=linecache.getline(frame.f_code.co_filename,frame.f_lineno).strip()
            L=frame.f_locals
            if src.startswith("reps={"):
                transform=L["mapping"]
                obs_row=frozenset(transform[x] for x in witness)
                o["scan_started"]=True
                o["scan_has_witness"]=obs_row in L["route"].last
                if o["scan_has_witness"]:assert L["route"].last.count(obs_row)==1
                o["scan_index"]=list(L["route"].last).index(obs_row) if o["scan_has_witness"] else None
                o["canonical_witness"]=obs_row
            if src.startswith("for i in range(len(rows))") and o.get("scan_started"):
                o["scan_read_witness"]=o["scan_index"] if o["scan_index"] in L["reps"] else None
        return trace
    sys.settrace(trace)
    try:
        with patch.object(stock,"relocate",bridge):
            out=stock.produce(case)
    except StopIteration as exc:
        if mode!="flip":raise
        tb=exc.__traceback__
        lines=[]
        while tb:
            frame=tb.tb_frame
            if frame.f_code.co_filename.endswith("mechanisms.py"):
                lines.append(linecache.getline(frame.f_code.co_filename,tb.tb_lineno).strip())
            tb=tb.tb_next
        assert any(s.startswith("reps={") for s in lines)
        assert o.get("scan_started") and not o.get("scan_has_witness")
        assert "scan_read_witness" not in o
        o["rejected_at_reps"]=True
        return None,o
    finally:sys.settrace(None)
    assert mode!="flip" and o["scan_has_witness"] and o["scan_read_witness"]==o["scan_index"]
    return out,o

report={};tables=[];ends=[]
for name,w,order,ns_to_physical,p_witness in arms:
    case=select(m5,w)
    assert case==select(independent_m5,w)
    unmapped={y:x for x,y in enumerate(ns_to_physical)}
    witness=frozenset(unmapped[lab] for lab in p_witness)
    initial=stock.group_parts(w)
    project=lambda r:frozenset(ns_to_physical[i] for i in r)
    assert project(initial[order.index("B")])=={4,5}
    plain=stock.produce(case)
    assert not verify_record(case,plain)
    honest,o=observed(case,witness,"honest")
    assert honest==plain
    prefix=plain["facts"]["balancing"]
    assert len(prefix)==1 and all(prefix[0][k]==val for k,val in o["moved"].items())
    event=prefix[0]
    eligible=[(i,(i+1)%3) for i in range(3) if w[i]>=w[(i+1)%3]+2]
    assert eligible==[(event["source"],event["destination"])]
    assert order[event["destination"]]=="B" and ns_to_physical[event["label"]]==3
    initial[event["source"]].remove(event["label"]);initial[event["destination"]].add(event["label"])
    assert [project(initial[order.index(l)]) for l in "ABC"]==[{0,1,2},{3,4,5},{6,7,8}]
    assert covering_number(o["stop_before"])==6
    tables.append({project(t) for t in width3(o["stop_before"])})
    ends.append(plain["path"][-1])
    swapped,s=observed(case,witness,"swap")
    assert swapped["path"][-1]==plain["path"][-1] and s["scan_index"]!=o["scan_index"]
    reject,f=observed(case,witness,"flip")
    assert reject is None and f["rejected_at_reps"]
    report[name]=dict(numeric_sizes=w,physical_order=order,physical_source=order[event["source"]],
        physical_arrival=3,physical_witness=sorted(p_witness),stop_edits=event["end"],
        read_at=o["scan_index"],moved_read_at=s["scan_index"],matched_flip_rejected=True,
        complete_edits=len(plain["path"])-1)
assert tables[0]!=tables[1]
assert pair(tables[0])==pair(tables[1])
assert ends[0]==ends[1]
assert report["forward"]["physical_source"]=="A" and report["reverse"]["physical_source"]=="C"
print(json.dumps(dict(arms=report,identical_ordered_canonical_return=True,
  distinct_stop_triples=len(tables[0]-tables[1]),pair_and_rank_matched=True),indent=2,sort_keys=True))
