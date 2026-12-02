"""Trace committed role slots and all physical edits in the registered v16.52 executions."""
import gzip
import hashlib
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

SRC=Path(sys.argv[1]).resolve()
for name,digest in {
    "producer.py":"be2e9d565127a97a5c40b8dc90b4c7e317001e738e240edfaf994f08b2adbc17",
    "verifier.py":"c470ae1fc854465d088157c2ea95e81d9a5ade25fd18122ef224e61cb314b6bc",
    "coverage.py":"af32c777264d094f044727d581fafe90d37b2888f69e68e42ad9499b18244c67"
}.items():
    assert hashlib.sha256((SRC/name).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(SRC))
import producer
import verifier

def cases():
    cert=SRC/"evidence/science/scientific/CERTIFICATE.json.gz"
    assert hashlib.sha256(cert.read_bytes()).hexdigest()=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    return json.loads(gzip.decompress(cert.read_bytes()))["cases"]

def chain(frame):
    out=[]
    while frame:
        if frame.f_code is producer._normalize.__code__:
            out.append(frame)
        frame=frame.f_back
    return out

def physical(frames,role,site):
    for outer in frames[1:]:
        loc=outer.f_locals
        role,site=loc["labels"][role],loc["vs"][site]
    return role,site

def custody(path):
    surviving=path[0][:]
    result=[]
    for row in path:
        surviving=[a&b for a,b in zip(surviving,row)]
        result.append(tuple(surviving))
    return result

def run(case,crosses=None):
    spec=case["spec"]
    path=case["path"]
    pos=0
    calls=[]
    active={}
    pending={}
    last={}
    capturing={}
    def check(j,v,add):
        nonlocal pos
        src=path[pos]
        dest=path[pos+1]
        assert bool(src[j]&(1<<v))!=add and dest[j]==src[j]^(1<<v)
        assert all(x==y for n,(x,y) in enumerate(zip(src,dest)) if n!=j)
        pos+=1

    def observe(f,event,arg):
        if event not in ("call","return") or f.f_code.co_filename!=producer.__file__:
            return
        name=f.f_code.co_name
        if crosses is not None and name=="cross":
            if event=="call":
                loc=f.f_locals
                frames=chain(f)
                data=[]
                for keyname in ("i","j"):
                    slot=loc[keyname]
                    role,site=physical(frames,loc["flat"][slot],frames[0].f_locals["owner"][slot])
                    prev=last.get((frames[0],slot))
                    if prev is not None:
                        assert prev["dst"]==role and prev["root"]==site
                    data.append(dict(slot=slot,role=role,site=site,writer=prev))
                capturing[f]=dict(sequence=len(crosses),reads=data,calls=[],start=pos)
                crosses.append(capturing[f])
            else:
                row=capturing.pop(f)
                assert len(row["calls"])==2 and row["reads"][0]["site"]!=row["reads"][1]["site"]
                for i,e in enumerate(row["calls"]):
                    assert e["src"]==row["reads"][i]["role"] and e["dst"]==row["reads"][1-i]["role"]
                    assert e["root"]==row["reads"][i]["site"]
        if name=="change" and event=="return":
            loc=f.f_locals
            j,v=physical(chain(f),loc["j"],loc["c"])
            check(j,v,loc["add"])
        elif f.f_code is producer.replace_role.__code__:
            loc=f.f_locals
            par=f.f_back
            frames=chain(f)
            if event=="call":
                start=pos
                x,root=physical(frames,loc["x"],loc["child"])
                y,parent=physical(frames,loc["y"],0)
                rec=dict(start=start,src=x,dst=y,root=root,parent=parent)
                if par.f_code.co_name=="replace":
                    p=par.f_locals
                    slot=p["i"]
                    key=(frames[0],slot)
                    assert p["flat"][slot]==loc["x"] and p["owner"][slot]==loc["child"]
                    prev=last.get(key)
                    if prev is not None:
                        assert prev["dst"]==x and prev["end"]<=start and prev["root"]==root
                    rec.update(slot=slot,prior_write=prev["end"] if prev else None,
                               prior_source=prev["src"] if prev else None)
                    pending[par]=(key,loc["y"],rec)
                active[f]=rec
            else:
                rec=active.pop(f)
                used=[physical(frames,0,v)[1] for v in loc["used"]]
                assert used and len(used)==len(set(used))
                for site in used:
                    check(rec["dst"],site,True)
                rec["overlap"]=pos
                for site in reversed(used):
                    check(rec["src"],site,False)
                rec.update(used=used,end=pos)
                calls.append(rec)
                if par in pending:
                    assert par.f_locals["flat"][rec["slot"]]==loc["x"]
        elif name=="replace" and event=="return":
            key,y,rec=pending.pop(f)
            assert f.f_locals["flat"][rec["slot"]]==y and rec["end"]==pos
            last[key]=rec
            if f.f_back in capturing:
                capturing[f.f_back]["calls"].append(rec)

    previous=sys.getprofile()
    try:
        sys.setprofile(observe)
        path2=producer.normalize(case["start"],verifier.SHAPES[spec["tree"]],spec["k"],spec["q"])
    finally:
        sys.setprofile(previous)
    assert path2==path and pos==len(path)-1 and not active and not pending and not capturing
    return calls

def main():
    counts=Counter()
    outcomes=Counter()
    examples={}
    focal=[]
    corpus=cases()
    assert len(corpus)==7236
    for number,c in enumerate(corpus):
        path=c["path"]
        E=custody(path)
        calls=run(c)
        counts["replayed_cases"]+=1
        counts["all_replacements"]+=len(calls)
        groups=defaultdict(list)
        for e in calls:
            if "slot" not in e:
                continue
            counts["disjoint_slot_calls"]+=1
            reuse=e["prior_write"] is not None
            counts["reads_of_earlier_same_slot_write"]+=reuse
            i=e["overlap"]
            for offset,site in enumerate(reversed(e["used"])):
                counts["disjoint_cut_edits"]+=1
                first=bool(E[i+offset][e["src"]]>>site&1)
                counts["disjoint_first_original_losses"]+=first
                if reuse:
                    counts["reused_slot_cut_edits"]+=1
                    counts["reused_slot_first_original_losses"]+=first
            if number==5894 and e["parent"]==7 and e["root"]==8:
                focal.append(e)
            key=(tuple(path[i]),e["parent"],e["root"],e["slot"],tuple(sorted((e["src"],e["dst"]))),tuple(e["used"]))
            groups[key].append(e)
        for rows in groups.values():
            for a,b in combinations(rows,2):
                if a["src"]==b["src"]:
                    continue
                i,j=a["overlap"],b["overlap"]
                assert path[i]==path[j]
                reused=sum(e["prior_write"] is not None for e in (a,b))
                same=E[i]==E[j]
                tag=f"same custody={same}, prior writes={reused}"
                outcomes[tag]+=1
                if tag not in examples:
                    examples[tag]=dict(case=number,table=path[i],first=a,second=b,
                                       surviving_first=E[i],surviving_second=E[j])
    print(json.dumps(dict(counts=counts,opposite_pairs=outcomes,witnesses=examples,
                          focal_leaf_8=focal),indent=2,sort_keys=True))

if __name__=="__main__":
    main()
