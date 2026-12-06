"""Test the inherited undirected membership edge and actual source section."""
import ast
from fractions import Fraction as F
import importlib.util
import itertools
import json
import sys
from pathlib import Path
from types import SimpleNamespace

def load(name,path):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    sys.modules[name]=m
    s.loader.exec_module(m)
    return m

def functions(path, names, imports=(), initial=None):
    parsed=ast.parse(path.read_text(),filename=str(path))
    ns=dict(initial or {})
    body=[n for n in parsed.body if
          (isinstance(n,ast.ImportFrom) and n.module in imports)
          or (isinstance(n,ast.FunctionDef) and n.name in names)]
    assert {n.name for n in body if isinstance(n,ast.FunctionDef)}==set(names)
    exec(compile(ast.Module(body=body,type_ignores=[]),str(path),"exec"),ns)
    return ns

def run(src):
    root=src/"demos"
    atom=load("stock_atomic",root/"v16.26-consistency-increment-law/engine.py")
    gp=load("stock_graph_producer",root/"v16.35-fiber-barrier-closure/producer.py")
    gv=load("stock_graph_verifier",root/"v16.35-fiber-barrier-closure/verifier.py")
    gl=functions(root/"v16.23-overlap-descent/engine.py",
         ("validate","retained","scalars","ancestors","push","glue"),("fractions","functools"))
    f=src/"foundational-closure-verification"
    lin=load("stock_lineage",f/"lineage.py")
    trans=functions(f/"exact_algebra.py",("transpose",))["transpose"]
    matrices=functions(f/"produce_certificates.py",("pruning_data",),
       ("fractions",),{"Pruning":lin.Pruning,"a":SimpleNamespace(transpose=trans)})["pruning_data"]
    result={"presentations":0,"tested_graph_edges":0,"candidate_lifts":0,
            "unique_compatible_lifts":0,"zero_extensions_accepted":0,
            "zero_extensions_refused":0,"changed_retained_profiles":0}
    vals=tuple(map(F,("0","1/3","1/2","1")))
    for R,x,y,w in itertools.permutations((1,2,3,4)):
        p=[None]*5
        for n,a in ((0,-1),(R,0),(x,R),(y,R),(w,y)):p[n]=a
        U=tuple(range(5))
        def key(n):
            return key(p[n])+(n,) if n else ()
        cover=set(gv.covers(p,2))
        for S in (0,1):
            T=1-S
            B=(U,U)
            def cut(H,i,v):
                return tuple(map(tuple,atom.atomic(p,H,i,v)["after"]))
            H=cut(B,S,w)
            W=cut(H,T,x)
            result["presentations"]+=1
            for cur in (H,W):
                dst=list(cur); dst[S]=U; dst=tuple(dst)
                # Barrier code treats both directions alike. Neither q nor adjacency is an action.
                assert cur in cover and dst in cover
                for m in (gp,gv):
                    assert m.edge(cur,dst) and m.edge(dst,cur)
                    assert m.q(p,cur)==m.q(p,dst)
                assert dst[S]==U and dst[T]==cur[T] and w in dst[T]
                result["tested_graph_edges"]+=1
                FINE=lin.Carrier("same-witness-tree",tuple(key(n) for n in U))
                COARSE=lin.Carrier("same-witness-tree",tuple(key(n) for n in cur[S]))
                I=matrices(FINE,COARSE,1,0)["I"]
                input_S=tuple(F(n==y) for n in cur[S])
                zero=tuple(sum(a*b for a,b in zip(row,input_S)) for row in I)
                assert zero==tuple(F(n==y) for n in U)
                for t in vals:
                    original=tuple(t if n==w else (1-t) if n==y else F(0) for n in U)
                    input_T=gl["push"](p,U,cur[T],original)
                    assert gl["push"](p,U,cur[S],original)==input_S
                    witnessed=gl["glue"](p,cur[S],cur[T],input_S,input_T,positive=True)
                    assert witnessed==original
                    for a in vals:
                        trial=tuple(a if n==w else (1-a) if n==y else F(0) for n in U)
                        assert gl["push"](p,U,cur[S],trial)==input_S
                        result["candidate_lifts"]+=1
                        try:
                            z=gl["glue"](p,dst[S],dst[T],trial,input_T,positive=True)
                        except ValueError as exc:
                            assert a!=t and str(exc)=="incompatible overlap sources"
                            if not a:
                                result["zero_extensions_refused"]+=1
                        else:
                            assert a==t and z==original
                            result["unique_compatible_lifts"]+=1
                            if not a:
                                result["zero_extensions_accepted"]+=1
    return result

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
