from pathlib import Path
import importlib.util, hashlib, json, sys
from fractions import Fraction as F
ROOT=Path(__file__).parent
def blob(path):
    b=path.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def load(path, name):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m
gatepath=ROOT/'v16.15F-graded-obstruction-descent/gate.py'
pcpath=ROOT/'v15.56-response-selector-obstruction/pruning_consistency_audit.py'
assert blob(gatepath)=='8b0ebe14f073437f3f5f97c3e750aa09fc86531a'
assert blob(pcpath)=='94d946dfc5fb5aa150834a807eb35c29b3133604'
gate=load(gatepath,'gate'); PC=gate.PC
orig=gate.audit()
assert orig['metrics']=={'stages':12,'descending_stages':4,'history_retaining_stages':8}
def orders(X,Y):
    if set(X)==set(Y):
        yield (X,)
    else:
        for v in X:
            if v in Y or any(len(w)==len(v)+1 and w[:-1]==v for w in X):
                continue
            for tail in orders(tuple(w for w in X if w!=v),Y):
                yield (X,)+tail
def column(X,v):
    return [[F(w==v)-F(w==v[:-1])] for w in X]
def indicator(X,v):
    count=sum(w[:len(v)]==v for w in X)
    return [[F(w[:len(v)]==v)-F(count,len(X))] for w in X]
def assert_equal(a,b):
    assert a==b,(a,b)
def test_state(X,Y,T):
    P=PC.operators(X,Y)['P']; n=len(X)
    K=gate.nullspace(P); removed=[v for v in X if v not in Y]
    assert len(K)==len(removed)
    if not K:
        return {'kernel_dim':0,'response_rank':0}
    B=[PC.flat(column(X,v)) for v in removed]
    B=gate.matcols(B,n)
    assert PC.rank(B)==len(removed)
    assert_equal(PC.mul(P,B),PC.zeros(len(Y),len(removed)))
    assert_equal(PC.mul(T,B),gate.matcols([PC.flat(indicator(X,v)) for v in removed],n))
    assert PC.rank(PC.mul(T,B))==len(removed)
    assert PC.rank(PC.mul(T,gate.matcols(K,n)))==len(removed)
    # Positive normalized distinct sources, with exactly equal current pushforward.
    for v in removed:
        u=[[F(1,n)] for _ in X]
        x=PC.add(u,PC.scale(column(X,v),F(1,2*n)))
        assert min(PC.flat(x))>0
        assert sum(PC.flat(x))==1
        assert_equal(PC.mul(P,u),PC.mul(P,x))
        assert_equal(PC.sub(PC.mul(T,x),PC.mul(T,u)),PC.scale(indicator(X,v),F(1,2*n)))
    return {'kernel_dim':len(K),'response_rank':len(K)}
records=[]; total_histories=0; total_path_stages=0
for X,Y in PC.CASES:
    T=PC.mul(PC.center(len(X)),PC.green(PC.laplacian(X)))
    assert_equal(PC.mul(PC.laplacian(X),T),PC.center(len(X)))
    routes=list(orders(X,Y))
    signatures=set(); terminal=set(); distinct_states=set()
    for route in routes:
        # Canonical initial coordinate flags: sequence of disappearing vertices.
        sig=tuple(next(v for v in a if v not in b) for a,b in zip(route,route[1:]))
        signatures.add(sig)
        for S in route[1:]:
            distinct_states.add(S)
            row=test_state(X,S,T)
            total_path_stages+=1
        P=PC.operators(X,route[-1])['P']; K=gate.nullspace(P)
        terminal.add(tuple(tuple(c) for c in PC.mul(T,gate.matcols(K,len(X)))))
    assert len(signatures)==len(routes)
    assert len(terminal)==1
    records.append({'fine_n':len(X),'coarse_n':len(Y),'orders':len(routes),'distinct_intermediate_and_final_carriers':len(distinct_states),'distinct_full_flags':len(signatures),'distinct_endpoint_obstruction_matrices':len(terminal)})
    total_histories+=len(routes)
out={'original_gate':orig,'source_blobs':{'gate':blob(gatepath),'pc':blob(pcpath)},'exact_replay':records,'total_histories':total_histories,'total_path_stages':total_path_stages,'interpretation':'The rank test is determined by the kernel dimension, not actual retained source values; final obstruction and pushforward forget order. Positive source twins are algebraic controls, not physical preparations.'}
print(json.dumps(out,sort_keys=True,indent=2))
