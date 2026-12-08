"""Adversarial matched exterior cut test on an unchanged stock worker."""
import ast
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

PINS={
 "v16.23-overlap-descent/engine.py":"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",
 "v16.26-consistency-increment-law/engine.py":"c10ac57f988a439144e21898bd2b33ece0838a9b",
 "v16.26-consistency-increment-law/verify.py":"91cd1e507e955683e744fbdbb0745cac19d66cb3",
 "v16.53-four-child-boundary/producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
 "v16.53-four-child-boundary/verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7",
 "v16.53-four-child-boundary/coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823",
 "v16.53-four-child-boundary/feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9",
 "v16.53-four-child-boundary/cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785",
}

def load_grade(path):
    names={"validate","retained","scalars","ancestors","push","glue","glue_many"}
    f=[x for x in ast.parse(path.read_text()).body if isinstance(x,ast.FunctionDef) and x.name in names]
    assert len(f)==len(names)
    ns={"F":F,"lru_cache":lru_cache}
    exec(compile(ast.Module(body=f,type_ignores=[]),str(path),"exec"),ns)
    return ns

def bare_module(path):
    ns={"__name__":"archived_not_main"}
    exec(compile(path.read_bytes(),str(path),"exec"),ns)
    return ns

def run(base):
    for f,oid in PINS.items():
        b=(base/f).read_bytes()
        assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==oid
    sys.path.insert(0,str(base/"v16.53-four-child-boundary"))
    try:
        import producer as p
        import verifier as v
    finally:
        sys.path.pop(0)
    cut=bare_module(base/"v16.26-consistency-increment-law/engine.py")["atomic"]
    verify=bare_module(base/"v16.26-consistency-increment-law/verify.py")["verify_atomic"]
    ops=load_grade(base/"v16.23-overlap-descent/engine.py")
    t=(p.B,p.T); q=[2,2,3]
    pre=[7,49,17,81,11,145,17]
    k=len(pre); ch,pp,_=v.topology(t); V=tuple(ch)
    par=tuple(pp.get(j,-1) for j in V); order=tuple(range(k))
    vw=lambda m:tuple(i for i in V if m>>i&1)
    mask=lambda vs:sum(1<<i for i in vs)
    recv=lambda row:tuple(s&14 for s in row)
    project=lambda X,Y,g:ops["push"](par,X,Y,g)
    def state_grade(src,history):
        values=[project(V,vw(x),src) for x in history[0]]
        common=history[0][:]
        records=[list(values)]
        for prev,nxt in zip(history,history[1:]):
            for j,(x,y) in enumerate(zip(prev,nxt)):
                if x==y:continue
                common[j]&=y
                if x&~y:values[j]=project(vw(x),vw(y),values[j])
                else:
                    a=dict(zip(vw(x),values[j]))
                    values[j]=tuple(a.get(i,F(0)) for i in vw(y))
            # Independent full-history continuity identity, proved separately in prior work.
            for j,y in enumerate(nxt):
                a=dict(zip(vw(common[j]),project(V,vw(common[j]),src)))
                assert values[j]==tuple(a.get(i,F(0)) for i in vw(y))
            records.append(list(values))
        return records
    def at(i):
        return tuple(F(i==j) for j in V)
    def sparse(vs,a):
        return {i:str(x) for i,x in zip(vs,a) if x}
    def active(m,site):
        return tuple(i for i,x in enumerate(m) if x>>site&1)
    assert v.profile_check(t,k,pre)==q
    paths={}
    for removed in (2,6):
        d=cut(par,list(map(vw,pre)),removed,4)
        assert verify(d)==(0,False)
        start=list(map(mask,d["after"]))
        assert recv(start)==recv(pre) and v.profile_check(t,k,start)==q
        trace=[]; path=p.normalize(start,t,k,q,order,trace)
        assert path==p.normalize(start,t,k,q,order)
        end=p.canonical(t,k,q,order)
        peak=v.path_check(t,k,q,path,start,end)
        before=next(e["end"] for e in trace if e["kind"]=="disjoint_transport")
        local_returns=[i for i in range(before+1,len(path)) if recv(path[i])==recv(path[before])]
        other=[(i,e) for i,e in enumerate(trace) if e["kind"]=="child_normalization"]
        compact=active(path[other[-1][1]["end"]],4)
        exams={}
        hist=[pre,*path]
        for src in (0,2,3,7):
            histories=state_grade(at(src),hist)
            own_before=sparse(vw(path[before][0]),histories[before+1][0])
            own_after=sparse(vw(path[-1][0]),histories[-1][0])
            try:
                joint=sparse(V,ops["glue_many"](par,list(map(vw,end)),histories[-1],positive=True))
            except ValueError as e:
                joint=str(e)
            exams[src]={"own_entry":sparse(vw(pre[0]),histories[0][0]),"own_before":own_before,
                        "own_after":own_after,"joint_final":joint}
        index=[i for i,s in enumerate(path) if not s[0]&4]
        assert peak==1
        assert exams[0]["own_after"]=={0:"1"} and exams[0]["joint_final"]=={0:"1"}
        assert exams[2]["own_before"]=={2:"1"}
        assert exams[2]["own_after"]==({2:"1"} if removed==2 else {0:"1"})
        assert exams[2]["joint_final"]==("incompatible overlap sources" if removed==2 else {0:"1"})
        assert bool(index)==(removed==6)
        if removed==6:
            # Global rows at the matched local checkpoints are not claimed equal.
            assert before==13 and index[0]==20 and path[20][0]==51 and path[21][0]==49
            assert 37 in local_returns and path[before]!=path[37] and recv(path[before])==recv(end)
        else:
            assert all(recv(path[i])==recv(path[before]) for i in range(before,len(path)))
        paths[removed]={"cut":d,"path":path,"trace":trace,"peak":peak,
                        "compact_right":compact,"first_common_receiver_frame":before,
                        "receiver_changed_after_common_frame":list(index),
                        "same_receiver_at_frames_after_common_frame":local_returns,"grade_controls":exams}
    assert paths[2]["path"][-1]==paths[6]["path"][-1]
    assert paths[2]["compact_right"]==(1,3,5) and paths[6]["compact_right"]==(1,2,3)
    a,b=(paths[key] for key in (2,6))
    assert recv(a["path"][a["first_common_receiver_frame"]])==recv(b["path"][b["first_common_receiver_frame"]])
    return {"pins":PINS,"tree":t,"pre":pre,"target":q,"receiver":"role 0, leaf 2 under subtree 1","arms":paths}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
