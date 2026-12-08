"""Registered v16.52 cases: directed support write and late-grade loss."""
import ast
from fractions import Fraction as F
import hashlib
import importlib
import json
import sys
from pathlib import Path

def grade_code(path):
    node=ast.parse(path.read_text(),filename=str(path))
    selected={"validate","retained","scalars","ancestors","push","glue"}
    body=[n for n in node.body if
       (isinstance(n,ast.ImportFrom) and n.module in ("fractions","functools"))
       or (isinstance(n,ast.FunctionDef) and n.name in selected)]
    assert {n.name for n in body if isinstance(n,ast.FunctionDef)}==selected
    ns={}
    exec(compile(ast.Module(body=body,type_ignores=[]),str(path),"exec"),ns)
    return ns

def inspect(src):
    base=src/"demos/v16.52-recursive-ternary-composition"
    env=sys.path[:]
    sys.path.insert(0,str(base))
    try:
        p=importlib.import_module("producer")
        v=importlib.import_module("verifier")
    finally:
        sys.path[:]=env
    hold=base/"evidence/science/scientific/SUMMARY.json"
    b=hold.read_bytes()
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()=="0edf0410595b4593582397faf0a15385de7f42fc"
    historical=json.loads(b)["finite_result"]["results"]
    gl=grade_code(src/"demos/v16.23-overlap-descent/engine.py")
    def holds(mask):
        return tuple(i for i in range(7) if mask>>i&1)
    cases={}
    for i in range(6,12):
        spec=p.specs()[i]
        tree=p.TREES[spec["tree"]]
        assert spec==v.expected_specs()[i]
        q,k=spec["q"],spec["k"]
        assert spec["tree"]=="A" and q==[1,1] and k==2
        B=p.initial(tree,k,q,spec["permutation"],spec["mode"])
        path=p.normalize(B,tree,k,q)
        peaks=v.path_check(tree,k,q,path,B,p.canonical(tree,k,q))
        assert historical[i]=={"case":i,"steps":len(path)-1,"peaks":peaks}
        if i not in (8,10):
            cases[str(i)]={"entry":B,"terminal":path[-1],"peaks":peaks,"steps":len(path)-1}
            continue
        assert path[3:8]==[[99,127],[103,127],[111,127],[127,127],[127,123]]
        assert path[-1]==[127,1]
        y,w=1,2
        children=p.layout(tree)
        parents=[-1]*len(children)
        for j,K in enumerate(children):
            for child in K: parents[child]=j
        U=tuple(range(len(children)))
        V=tuple(map(holds,path[3]))
        S,T=V
        results=[]
        for orig in (y,w):
            u=tuple(F(i==orig) for i in U)
            A=gl["push"](parents,U,S,u)
            B=gl["push"](parents,U,T,u)
            assert A==tuple(F(i==y) for i in S)
            assert gl["glue"](parents,S,T,A,B,positive=True)==u
            h=(A,B)
            old=V
            glue_late=[]
            for m in path[4:]:
                next_views=tuple(map(holds,m))
                outcome=[]
                for prev,nxt,r in zip(old,next_views,h):
                    if set(prev)<=set(nxt):
                        # Exact inherited zero section; missing atom gets zero.
                        q=dict(zip(prev,r))
                        ng=tuple(q.get(j,F(0)) for j in nxt)
                        assert gl["push"](parents,nxt,prev,ng)==r
                    else:
                        ng=gl["push"](parents,prev,nxt,r)
                    outcome.append(ng)
                try:
                    joint=gl["glue"](parents,*next_views,*outcome,positive=True)
                except ValueError as exc:
                    assert str(exc)=="incompatible overlap sources"
                    joint=None
                forced=tuple(gl["push"](parents,U,K,u) for K in next_views)
                assert gl["glue"](parents,*next_views,*forced,positive=True)==u
                glue_late.append((joint,tuple(outcome),forced))
                h=tuple(outcome)
                old=next_views
            results.append(glue_late)
        yarm,warm=results
        assert all(a[0] is not None for a in yarm)
        assert all(b[0] is None for b in warm[:3])
        assert all(a[:2]==b[:2] for a,b in zip(yarm[3:],warm[3:]))
        assert all(a[2][0]!=b[2][0] for a,b in zip(yarm,warm))
        cases[str(i)]={"entry":path[0],"terminal":path[-1],"peaks":peaks,"steps":len(path)-1,
                      "frame_before_write":path[3],"frame_of_receiver_write":4,
                      "frame_of_donor_erase":7,"prior_quotient_sources_equal":True,
                      "both_input_grades_equal_after_zero_extension_and_donor_erase":True,
                      "first_w_arm_rejection_frame":4,"first_compatible_but_merged_frame":7}
    return {"registered_science_summary_blob":"0edf0410595b4593582397faf0a15385de7f42fc",
            "cases":cases,"qualification":"Support path is stock; grade updates are independently tested candidate compositions."}

if __name__=="__main__":
    print(json.dumps(inspect(Path(sys.argv[1]).resolve()),sort_keys=True,indent=2))
