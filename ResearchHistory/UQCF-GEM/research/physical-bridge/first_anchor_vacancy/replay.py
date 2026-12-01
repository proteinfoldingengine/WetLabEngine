"""Observe original root calls and compare against complete unobserved historical paths."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
DEMOS=HERE.parents[2]/"demos"
if not DEMOS.is_dir():
    DEMOS=HERE.parent/"demos"
STOCK=DEMOS/"v16.52-recursive-ternary-composition"
sys.path.insert(0,str(STOCK))
import producer as p
import verifier as v


def observe(case, tree, q, target, k):
    root=None
    entries=[]
    cuts=[]
    guards=[]
    def visit(frame,event,arg):
        nonlocal root
        if event!="call":
            return
        name=frame.f_code.co_name
        caller=frame.f_back
        if root is None and frame.f_code is p._normalize.__code__:
            root=frame
        elif caller is root and name=="normalize":
            entries.append((caller.f_locals["c"],len(caller.f_locals["path"])-1))
        elif caller is root and name=="change":
            args=frame.f_locals
            if not args["add"]:
                cuts.append((len(caller.f_locals["path"]),args["c"],args["j"]))
        elif frame.f_code is p.replace_role.__code__ and caller.f_code.co_name=="replace" and caller.f_locals["path"] is root.f_locals["path"]:
            args=frame.f_locals
            guards.append((len(args["path"])-1,args["child"],args["x"],args["y"]))
    prev=sys.getprofile()
    try:
        sys.setprofile(visit)
        path=p.normalize(case["start"],tree,k,q)
    finally:
        sys.setprofile(prev)
    assert path==case["path"]
    return dict(anchor=dict(entries)[target],cuts=cuts,guards=guards)


def main():
    blob=(STOCK/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(blob).hexdigest()=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cases=json.loads(gzip.decompress(blob))["cases"]
    assert [r["spec"] for r in cases]==list(v.expected_specs())
    screen=[]
    for idx,row in enumerate(cases):
        s=row["spec"];tree=p.TREES[s["tree"]];q=s["q"];k=s["k"]
        assert row["failure"] is None and p.normalize(row["start"],tree,k,q)==row["path"]
        nodes,rank,_=p.data(tree,q)
        first=next((i for i in rank if len(nodes[i])==3 and rank[i]==2),None)
        if first not in nodes[0]:
            continue
        rec=observe(row,tree,q,first,k)
        earlier=set(nodes[0][:nodes[0].index(first)])
        cuts=[(n,c,z) for n,c,z in rec["cuts"] if c in earlier]
        guards=[g for g in rec["guards"] if g[0]>=rec["anchor"] and g[1] in earlier]
        if not cuts and not guards:
            screen.append([idx,first,rec["anchor"],[],[]])
        else:
            screen.append([idx,first,rec["anchor"],cuts,guards])
    print(json.dumps(screen,separators=(",",":")))

if __name__=="__main__":
    main()
