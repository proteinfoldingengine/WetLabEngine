"""Check when prior actual pruning makes the next global actor unique."""
import importlib.util
import itertools
import json
import sys
from pathlib import Path

def load(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m

def main(d):
    e=load("e",d/"v16.26-consistency-increment-law/engine.py")
    v=load("v",d/"v16.26-consistency-increment-law/verify.py")
    p1=load("p1",d/"v16.25-pruning-refinement-closure/engine.py")
    n=0
    for R,x,y,w in itertools.permutations((1,2,3,4)):
        p=[None]*5
        for a,b in [(0,-1),(R,0),(x,R),(y,R),(w,y)]:
            p[a]=b
        full=(0,R,x,y,w)
        for S in (0,1):
            T=1-S
            B=(full,full)
            def cut(F,i,a):
                k=e.atomic(p,F,i,a)
                v.verify_atomic(k)
                return tuple(map(tuple,k["after"]))
            def candidates(F):
                found=set()
                for j,G in enumerate(F):
                    for a in G[1:]:
                        try: cut(F,j,a)
                        except ValueError as exc:
                            assert str(exc) in ("same union","non-leaf")
                        else: found.add((j,a))
                return found
            assert candidates(B)==set(itertools.product((S,T),(x,w)))
            A=cut(B,S,w)
            X=cut(B,T,x)
            assert candidates(A)=={(S,x),(S,y),(T,x)}
            assert candidates(X)=={(S,w),(T,w)}
            C0=cut(A,T,x)
            C1=cut(X,S,w)
            assert C0==C1 and C0[S]==A[S]
            assert candidates(C0)=={(S,y)}
            assert v.hv(p,A)==v.hv(p,C0)==1
            D=cut(C0,S,y)
            assert not candidates(D)
            init=tuple(int(z==y) for z in full)
            prior=p1.push_between(p,full,C0[S],init)
            assert prior==tuple(int(z==y) for z in C0[S])
            assert p1.push_between(p,C0[S],D[S],prior)==tuple(int(z==R) for z in D[S])
            # Without the witness (on this exact choice of R,x,y), T preempts.
            G=tuple(tuple(a for a in V if a!=w) for V in B)
            H=cut(G,T,x)
            assert candidates(H)=={(S,y),(T,y)}
            # Same-view allocations are counterfactual occurrence controls.
            E=cut(A,S,x)
            assert candidates(E)=={(S,y)}
            F=cut(X,T,w)
            assert candidates(F)=={(T,y)}
            n+=1
    return {"presentations":n,"matched_both_orders":n,
            "unique_global_successors":n,"without_witness_preemption_controls":n,
            "same_view_event_allocation_controls":2*n}
if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True))
