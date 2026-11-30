"""Trace a source-derived transport in the unmodified v16.53 recursive worker."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
STOCK = HERE.parents[2] / "demos" / "v16.53-four-child-boundary"
sys.path.insert(0, str(STOCK))
import producer
import verifier

ID = (0,1,2)
TIPS = (0,1)
PAL = "abcde"


def prepare(orders, palette, source, middle, wide=False, narrow="b"):
    children = {"root":("M","upper","e"),"M":("R","middle","d"),
                "R":("H","source","c"),"H":("X","Y")}
    rows = {"root":"abcde","M":"abcd","R":"abc","H":"ab","upper":"b","middle":middle,
            "source":source,"e":"e","d":"d","c":"c","X":"b","Y":"a"}
    if wide:
        children["H"]=("W","N")
        children["W"]=("X","Y")
        rows.update(W="ab",N=narrow)
    ordering = dict(zip(children,orders))
    names = []
    def build(name):
        names.append(name)
        if name not in children:
            return ()
        return tuple(build(children[name][i]) for i in ordering[name])
    tree=build("root")
    start=[sum(1<<i for i,name in enumerate(names) if label in rows[name]) for label in palette]
    return tree,start,names


def view(columns, palette, ids):
    return tuple("".join(sorted(p for p,col in zip(palette,columns) if col & (1<<v))) for v in ids)


@lru_cache(None)
def canonical(tree, ranks):
    return verifier.model(tree,list(ranks),5)[2]


def stock(orders, palette, source, middle="a", wide=False, narrow="b"):
    tree,start,names=prepare(orders,palette,source,middle,wide,narrow)
    ranks=verifier.profile_check(tree,len(palette),start)
    assert ranks==([2,2,2,1,2] if wide else [2,2,2,2])
    ids=[names.index(v) for v in (("H","W","N","X","Y") if wide else ("H","X","Y"))]
    stack=[]
    stages=[]
    code=producer.normalize.__code__
    helper=producer.transport_child.__code__
    def observe(frame,event,arg):
        if frame.f_code is code:
            if event=="call":
                if stack:
                    parent=frame.f_back.f_locals
                    colors=tuple(stack[-1][j] for j in parent["labels"])
                else:
                    colors=tuple(palette)
                stack.append(colors)
            elif event=="return":
                stack.pop()
        elif frame.f_code is helper and event=="return" and len(stack)==3:
            local=frame.f_locals
            parent=frame.f_back.f_locals
            if not parent["t"][parent["i"]]:
                return
            colors=stack[-1]
            raw_ids=[n-names.index("R") for n in ids]
            # Helper mutates its own roles copy. The caller retains the entry roles.
            oldrole="".join(colors[j] for j in parent["roles"][parent["i"]])
            desired="".join(colors[j] for j in local["desired"])
            stages.append((oldrole,desired,tuple(view(fr,colors,raw_ids) for fr in arg)))
    previous=sys.getprofile()
    sys.setprofile(observe)
    try:
        path=producer.normalize(start,tree,len(palette),ranks)
    finally:
        sys.setprofile(previous)
    end=canonical(tree,tuple(ranks))
    peak=verifier.path_check(tree,len(palette),ranks,path,start,end)
    (roles,desired,stage),=stages
    snapshots=tuple(view(fr,palette,ids) for fr in path)
    # Require all phase primitives to appear contiguously inside the full holdings trajectory.
    starts=[i for i,fr in enumerate(snapshots) if fr==stage[0] and snapshots[i:i+len(stage)]==stage]
    assert starts
    return {"roles":roles,"desired":desired,"stage":stage,"peak":peak,
            "end":tuple(path[-1]),"history":snapshots,"global":tuple(tuple(fr) for fr in path),
            "stage_start_matches":starts}


def changes(seq):
    events=[]
    for pre,post in zip(seq,seq[1:]):
        i,=(i for i,(a,b) in enumerate(zip(pre,post)) if a!=b)
        value,=set(pre[i])^set(post[i])
        events.append(("HXY"[i],("+" if value in post[i] else "-")+value))
    return events


def expected_move(actor, old, new):
    return [("H","+"+new),(actor,"+"+new),(actor,"-"+old),("H","-"+old)]


def panel():
    orders=list(permutations(ID))
    tips=list(permutations(TIPS))
    cases={(a,b,c,t,PAL) for a,b,c,t in product(orders,orders,orders,tips)}
    cases.update((ID,ID,ID,t,"".join(p)) for t,p in product(tips,permutations(PAL)))
    counts=Counter()
    named=Counter()
    sample={}
    for outer,middle,region,leaf,palette in sorted(cases):
        order=(outer,middle,region,leaf)
        pos=stock(order,palette,"b")
        quiet=stock(order,palette,"a")
        assert pos["end"]==quiet["end"]
        assert (pos["roles"],pos["desired"])==("ba","ab")
        assert (quiet["roles"],quiet["desired"])==("ab","ab") and len(quiet["stage"])==1
        stage=pos["stage"]
        u="XY"[stage[0][1:].index("a")]
        v="Y" if u=="X" else "X"
        assert changes(stage)==expected_move(u,"a","c")+expected_move(v,"b","a")+expected_move(u,"c","b")
        assert len(pos["stage_start_matches"])==1
        counts["matched_presentations"]+=1
        counts["positive_full_12_edit_blocks"]+=1
        counts["quiet_H_transports"]+=1
        counts["peak_full_path_defect"]=max(counts["peak_full_path_defect"],pos["peak"],quiet["peak"])
        named[u]+=1
        if order==(ID,ID,ID,TIPS) and palette==PAL:
            sample={"events":changes(stage),"boundary":stage[4],"local_finish":stage[-1],
                    "full_path_block_start":pos["stage_start_matches"][0],"full_path_edits":len(pos["global"])-1}
    return {"counts":counts,"first_tip_by_physical_name":named,"identity_order_sample":sample}


def fresh_and_stop():
    order=(ID,ID,ID,TIPS)
    pos=stock(order,PAL,"b")
    stop=stock((ID,ID,ID,(1,0)),PAL,"a",middle="c")
    start=pos["stage_start_matches"][0]
    other=stop["stage_start_matches"][0]
    assert (stop["roles"],stop["desired"])==("ab","cb")
    assert pos["stage"][:5]==stop["stage"] and len(pos["stage"])==13
    def compressed(history):
        return [x for i,x in enumerate(history) if i==0 or history[i-1]!=x]
    assert compressed(pos["history"][:start+5])==compressed(stop["history"][:other+5])==list(stop["stage"])
    # Re-encode just R at this genuine boundary. H is first here, with either physical tip order.
    tree=( ((),()), (), () )
    checked=0
    for tips,labels in product(permutations("XY"),permutations("abc")):
        names=("R","H",*tips,"S","T")
        rows={"R":"abc","H":"bc","X":"b","Y":"c","S":"b","T":"c"}
        def encode(rs):
            return [sum(1<<i for i,name in enumerate(names) if x in rs[name]) for x in labels]
        before=encode(rows)
        ids=[names.index(s) for s in ("H","X","Y")]
        idx=labels.index
        path=producer.transport_child(before,tree,1,[idx("b"),idx("c")],[idx("a"),idx("b")],[idx(x) for x in "abc"])
        assert tuple(view(fr,labels,ids) for fr in path)==pos["stage"][4:]
        rank=verifier.profile_check(tree,3,before)
        verifier.path_check(tree,3,rank,path,before,path[-1])
        restored=encode(dict(rows,H="abc",Y="ac"))
        assert verifier.profile_check(tree,3,restored)==rank
        local=[restored[:]]
        try:
            producer.replace_role(local[0][:],producer.layout(tree),1,idx("b"),idx("a"),local)
        except ValueError as exc:
            assert str(exc)=="role destination occupied" and len(local)==1
        else:
            raise AssertionError("occupied destination accepted")
        checked+=1
    return {"prefix":stop["stage"],"stop_remaining_local_edits":0,"active_remaining_local_edits":8,
            "fresh_order_and_label_encodings":checked,"restored_occupancy_rejections":checked}


if __name__=="__main__":
    print(json.dumps({"panel":panel(),"controls":fresh_and_stop()},indent=2,sort_keys=True))
