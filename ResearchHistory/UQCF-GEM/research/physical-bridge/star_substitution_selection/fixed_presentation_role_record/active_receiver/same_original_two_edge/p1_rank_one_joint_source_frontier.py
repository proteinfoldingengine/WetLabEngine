"""Exact first-role provenance and joint-support controls on stock rank-one calls."""
import ast
from functools import lru_cache, reduce
from fractions import Fraction as F
from itertools import combinations, permutations
import json
import operator
from pathlib import Path
import sys

def reader(path):
    funcs={"validate","retained","scalars","ancestors","push","glue","glue_many"}
    root=ast.parse(path.read_text())
    keep=[x for x in root.body if isinstance(x,ast.FunctionDef) and x.name in funcs]
    assert len(keep)==len(funcs)
    ns={"F":F,"lru_cache":lru_cache}
    exec(compile(ast.Module(body=keep,type_ignores=[]),str(path),"exec"),ns)
    return ns

def run(base):
    sys.path.insert(0,str(base/"v16.53-four-child-boundary"))
    try:
        import producer, verifier, cover
    finally:
        sys.path.pop(0)
    rd=reader(base/"v16.23-overlap-descent/engine.py")
    L=(); B=(L,L)
    def test(t,h):
        cs,p0,internal=verifier.topology(t)
        n=len(cs); allv=tuple(range(n)); par=tuple(p0.get(i,-1) for i in cs)
        q=[1]*len(internal)
        k=len(h)
        view=lambda x:tuple(i for i in allv if (x>>i)&1)
        proj=lambda X,Y,g:rd["push"](par,X,Y,g)
        src=lambda inds:tuple(str(F(int(i in inds),len(inds))) for i in allv)
        controls=[(i,) for i in allv]+list(combinations(allv,2))
        full=(1<<n)-1
        out=[]
        for order in permutations(range(k)):
            path=producer.normalize(h,t,k,q,order)
            end=producer.canonical(t,k,q,order)
            ex=verifier.path_check(t,k,q,path,h,end)
            assert ex==0 and all(end[j]==(full if j==order[0] else 1) for j in range(k))
            kept=reduce(operator.and_,(s[order[0]] for s in path))
            assert kept==h[order[0]]
            outcomes={}
            for control in controls:
                g=src(control)
                local=[proj(allv,view(x),g) for x in h]
                for old,new in zip(path,path[1:]):
                    for j,(x,y) in enumerate(zip(old,new)):
                        if x==y:continue
                        if x&~y:
                            local[j]=proj(view(x),view(y),local[j])
                        else:
                            prev=dict(zip(view(x),local[j]));local[j]=tuple(prev.get(z,F(0)) for z in view(y))
                z=rd["glue_many"](par,[view(x) for x in end],local,positive=True)
                reference=tuple(dict(zip(view(kept),proj(allv,view(kept),g))).get(v,F(0)) for v in allv)
                assert z==reference
                assert (z==tuple(map(F,g)))==all((kept>>v)&1 for v in control)
                if control in ((2,),(4,),(2,4)):
                    outcomes[",".join(map(str,control))]={v:str(x) for v,x in enumerate(z) if x}
            out.append({"order":order,"eligible_initial_mask":kept,"path":path,"control_joint_sources":outcomes})
        return out
    a=test((B,L),[27,15])
    b=test((B,L,L,L),[123,15])
    assert [x["eligible_initial_mask"] for x in a]==[27,15]
    assert a[0]["control_joint_sources"]["2,4"]=={1:"1/2",4:"1/2"}
    assert a[1]["control_joint_sources"]["2,4"]=={0:"1/2",2:"1/2"}
    return {"binary":a,"four_child":b}

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
