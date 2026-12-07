"""Stock M4 relay after removing the original source contrast."""
from collections import Counter
from functools import lru_cache
import hashlib,json
from pathlib import Path
from m4_exact_one_edit import cover, m

def pin(file,oid):
    raw=Path(__file__).with_name(file).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==oid

pin("m4_exact_one_edit.py","3b7a1e3bf9a5d5bff6f728e2e3aee92aca39a7c8")

def freeze(h):
    return tuple((n,tuple(sorted(s))) for n,s in sorted(h.items()))

@lru_cache(None)
def geometry(state):
    h={n:frozenset(s) for n,s in state}
    if len(set(h.values()))!=len(h):return None
    t=m.infer(h,4)
    return dict(trees=len(t),codes=sorted({m.canonical(e,h) for e in t}),
       signature=m.intrinsic_signature(next(iter(t)),h) if len(t)==1 else None)

def stock(h,ops,ns,L,graded=True):
    rows=[sorted(L[x] for x in h[n]) for n in ns]
    inverse={v:k for k,v in enumerate(L)}
    cmd=[[L[x] for x in op] for op in ops]
    floors=[2 if n=="Z" and graded else 1 for n in ns]
    req=m.case("M4","clone_sequence",14,floors,8,rows,{"operations":cmd})
    out=m.produce(req)
    assert out["status"]=="PASS" and not m.verify_record(req,out)
    assert out["facts"]["layers"]==[]
    res=[{n:frozenset(inverse[x] for x in s) for n,s in zip(ns,r)} for r in out["path"]]
    assert all(cover(r.values())==8 for r in res)
    facts=out["facts"]["clones"]
    assert all(f["safe"] and f["exact"] for f in facts)
    return res,facts

def boundary(path, facts, marker,wash,names,L):
    inv={j:i for i,j in enumerate(L)}
    p,w,r=facts
    assert [f["end"] for f in facts]==[1,6,20]
    assert set(path[1]["Y"]-path[0]["Y"])=={marker}
    assert path[0]["X"]==path[6]["X"]=={0,1,10,11}
    assert path[6]["Y"]=={8,marker}
    assert path[6]["Z"]=={0,1,9,21-wash}
    assert path[6]["W"]=={9}
    assert [names[j] for j in r["slots"]]==["X","Z"]
    assert [sorted(inv[j] for j in s) for s in r["demands"]]==[[0,marker]]
    assert path[7]["X"]-path[6]["X"]=={marker}
    assert all(path[i]["Z"]==path[6]["Z"] for i in range(7,11))
    assert path[10]["X"]=={0,marker} and path[10]["Y"]=={8,marker}
    assert path[11]["Z"]!=path[10]["Z"]
    assert path[20]["Z"]==path[20]["R"]==frozenset(range(14))
    g=[geometry(freeze(path[i])) for i in range(6,11)]
    assert g[0]["trees"]==6 and len(g[0]["codes"])==2
    assert g[-1]["trees"]==1 and g[-1]["signature"]=={2:[1,1],5:[0,2]}[marker]
    assert geometry(freeze(path[-1])) is None
    # Complete X replacement is the pre-fallback boundary, not a terminal M4 state.
    return g

def run():
    witnesses={};timing=Counter();panels=0
    for wash in (10,11):
        for sign in (1,-1):
          for shift in range(14):
            L=tuple((shift+sign*i)%14 for i in range(14))
            for reverse in (False,True):
                paths={}; gs={}
                for z in (2,5):
                    h=m.preparation(z)
                    ns=list(h);ns=ns[::-1] if reverse else ns
                    P,F=stock(h,[(8,9),(9,wash),(0,8)],ns,L)
                    paths[z]=P;gs[z]=boundary(P,F,z,wash,ns,L)
                assert [n for n in ns if paths[2][6][n]!=paths[5][6][n]]==["Y"]
                assert gs[2][0]["codes"]==gs[5][0]["codes"]
                assert set(gs[2][-1]["codes"]).isdisjoint(gs[5][-1]["codes"])
                first=next(i+6 for i,(ga,gb) in enumerate(zip(gs[2],gs[5]))
                    if ga is not None and gb is not None and ga["trees"]==gb["trees"]==1
                    and set(ga["codes"]).isdisjoint(gb["codes"]))
                timing[first]+=1
                panels+=1
                if not reverse and sign==1 and shift==0:
                    ctl={}
                    for z in (2,5):
                        s=paths[z][6]; donor=7-z; altered=s|{"Y":frozenset({8,donor})}
                        # Explicit intervention at the observed handoff, not another part of the stock sequence.
                        C,cf=stock(altered,[(0,8)],ns,L)
                        assert altered==paths[donor][6] and C==paths[donor][6:]
                        ctl[str(z)]=dict(substituted=donor,next=sorted(C[1]["X"]),replacement=sorted(C[4]["X"]))
                    witnesses[str(wash)]=dict(geometry=gs,intervention=ctl,frames={
                      str(z):[{n:sorted(s) for n,s in p.items()} for p in paths[z]]
                      for z in (2,5)})
    # Remove the distinguishing floor as an explicit recipient-selection control.
    ungraded={}
    for z in (2,5):
       h=m.preparation(z);ns=list(h)[::-1]
       P,F=stock(h,[(8,9),(9,10),(0,8)],ns,tuple(range(14)),graded=False)
       ungraded[str(z)]={"X":sorted(P[-1]["X"]),"slots":[ns[j] for j in F[-1]["slots"]]}
       assert P[-1]["X"]==P[-1]["R"]
    return dict(paired_stock_panels=panels,total_stock_sequences=2*panels,
                first_both_unique_histogram=dict(timing),reference=witnesses,
                row_priority_control=ungraded)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
