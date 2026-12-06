"""Replay source-dependent loss of a receiver option with stock v16.26 and P1."""
import importlib.util
import itertools
import json
import sys
from pathlib import Path

def get(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

def main(d):
    atom=get("atom",d/"v16.26-consistency-increment-law/engine.py")
    verifier=get("certificate",d/"v16.26-consistency-increment-law/verify.py")
    p1=get("p1",d/"v16.25-pruning-refinement-closure/engine.py")
    n=0
    for perm in itertools.permutations((1,2,3)):
        R,x,y=perm
        p=[None]*4
        for a,b in ((0,-1),(R,0),(x,R),(y,R)):
            p[a]=b
        S=(0,R,x,y)
        for i in range(2):
            t=1-i
            Y=(S,S)
            def action(B,j,v):
                return atom.atomic(p,B,j,v)
            def after(D):
                verifier.verify_atomic(D)
                return tuple(map(tuple,D["after"]))
            def candidates(B):
                for j,vw in enumerate(B):
                    for v in vw[1:]:
                        try:
                            D=action(B,j,v)
                        except ValueError as ex:
                            assert str(ex) in ("non-leaf","same union")
                            continue
                        yield j,v,after(D)
            assert {(j,v) for j,v,_ in candidates(Y)}==set(itertools.product((i,t),(x,y)))
            results=[]
            for source,other in ((x,y),(y,x)):
                P=action(Y,t,source)
                B=after(P)
                assert B[i]==Y[i] and (P["h_before"],P["h_after"],P["trigger"])==(1,1,False)
                try:
                    action(B,i,source)
                    raise AssertionError("last occurrence not protected")
                except ValueError as ex:
                    assert str(ex)=="same union"
                opts=list(candidates(B))
                assert {(j,v) for j,v,_ in opts}=={(i,other),(t,other)}
                future=[]
                def walk(U,word):
                    assert source in U[i] and R in U[i]
                    C=list(candidates(U))
                    if not C:
                        future.append(word)
                    for j,v,V in C:
                        if j==i:
                            assert v==other
                        walk(V,word+((j,v),))
                walk(B,())
                assert set(future)=={((i,other),),((t,other),(t,R))}
                direct=action(B,i,other)
                A=after(direct)
                assert (direct["h_before"],direct["h_after"])==(1,2)
                basis=tuple(int(z==x) for z in S)
                gt=p1.push_between(p,S,A[i],basis)
                assert tuple(gt)==tuple(int(z==(R if other==x else x)) for z in A[i])
                cold=p1.push_between(p,S,A[i],(0,0,0,0))
                assert cold==(0,0,0)
                results.append(int(gt[A[i].index(R)]))
                # A third unchanged holder makes the same prohibited cut legal.
                C=after(action((S,S,S),t,source))
                assert after(action(C,i,source))[i]==tuple(z for z in S if z!=source)
                n+=1
            assert results==[0,1]
    return {"matched_label_and_view_presentations":12,
            "conditioned_source_arms":n,"maximal_suffixes_per_arm":2,
            "local_grade_at_R_after_receiver_act_when_source_cuts_x_or_y":[0,1],
            "fixed_receiver_candidates_after_source_x":["y"],
            "fixed_receiver_candidates_after_source_y":["x"]}

if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1])),sort_keys=True,indent=2))
