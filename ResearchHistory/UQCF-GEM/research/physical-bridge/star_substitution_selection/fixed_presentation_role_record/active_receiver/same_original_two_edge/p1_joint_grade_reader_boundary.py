"""Exact fork replay using inherited grade gluing and retained pruning."""
import ast
from fractions import Fraction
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

def v23_grade_functions(path):
    # Execute exact original bodies of the grade routines and their helpers.
    # The unrelated symbolic campaign imports SymPy, which these functions do not use.
    parsed=ast.parse(path.read_text(),filename=str(path))
    selected={"validate","retained","scalars","ancestors","push","glue","glue_many"}
    ns={}
    body=[z for z in parsed.body if
          (isinstance(z,ast.ImportFrom) and z.module in ("fractions","functools"))
          or (isinstance(z,ast.FunctionDef) and z.name in selected)]
    if {z.name for z in body if isinstance(z,ast.FunctionDef)}!=selected:
        raise ValueError("missing stock grade routine")
    exec(compile(ast.Module(body=body,type_ignores=[]),str(path),"exec"),ns)
    return ns

def run(d):
    e=load("e",d/"v16.26-consistency-increment-law"/"engine.py")
    v=load("v",d/"v16.26-consistency-increment-law"/"verify.py")
    p1=load("p1",d/"v16.25-pruning-refinement-closure"/"engine.py")
    g=v23_grade_functions(d/"v16.23-overlap-descent"/"engine.py")
    checks={"presentations":0,"joint_distinctions":0,"matched_receiver_grades":0,
            "incompatible_grade_rejections":0}
    for R,x,y,w in itertools.permutations((1,2,3,4)):
        p=[None]*5
        for n,a in ((0,-1),(R,0),(x,R),(y,R),(w,y)):
            p[n]=a
        U=tuple(range(5))
        for S in (0,1):
            T=1-S
            B=(U,U)
            def cut(H,i,a):
                k=e.atomic(p,H,i,a)
                v.verify_atomic(k)
                return tuple(map(tuple,k["after"]))
            A=cut(B,S,w)
            C=cut(A,T,x)
            D=cut(C,S,y)
            grades=[]
            checks["presentations"]+=1
            for original in (w,y):
                u=tuple(Fraction(int(a==original)) for a in U)
                H=B
                X=(u,u)
                supports=[]
                for i,a,Q in ((S,w,A),(T,x,C),(S,y,D)):
                    prior=X
                    X=tuple(p1.push_between(p,H[j],Q[j],X[j]) for j in range(2))
                    assert X[1-i]==prior[1-i]
                    H=Q
                    for j in range(2):
                        assert X[j]==g["push"](p,U,H[j],u)
                    glued=g["glue_many"](p,H,X,positive=True)
                    assert glued==u
                    assert g["push"](p,U,H[S],glued)==X[S]
                    assert g["glue_many"](p,H[::-1],X[::-1],positive=True)==u
                    bad=list(X)
                    bad[T]=tuple(2*k for k in bad[T])
                    try:
                        g["glue_many"](p,H,bad,positive=True)
                        raise AssertionError("changed overlap grade should be refused")
                    except ValueError as ex:
                        assert str(ex)=="incompatible overlap sources"
                    checks["incompatible_grade_rejections"]+=1
                    supports.append((H[S],X[S],glued))
                grades.append(supports)
            for L,Q in zip(*grades):
                assert L[:2]==Q[:2] and L[2]!=Q[2]
                checks["joint_distinctions"]+=1
                checks["matched_receiver_grades"]+=1
            assert dict(zip(*grades[0][-1][:2]))[R]==1
    return checks

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
