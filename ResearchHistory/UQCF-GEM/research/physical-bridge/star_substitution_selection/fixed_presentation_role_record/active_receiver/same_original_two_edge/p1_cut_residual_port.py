"""Replay the one-dimensional lost datum at existing 95/47 stock cuts."""
import ast
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha1
import importlib.util
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys
import sympy as sp

base=Path(sys.argv[1]).resolve()

def load(rel, name, oid):
    file=base/rel
    data=file.read_bytes()
    assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==oid
    spec=importlib.util.spec_from_file_location(name,file)
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod

g=load("v16.23-overlap-descent/engine.py","P1_maps","b18f52109ccff9c7dc77542d3b8f3e5d5989102a")
p25=load("v16.25-pruning-refinement-closure/engine.py","P1_push","e9c576a2590c8e16812f1b3fa0436111e3648f1c")
atom=load("v16.26-consistency-increment-law/engine.py","P1_event","c10ac57f988a439144e21898bd2b33ece0838a9b")
va=load("v16.26-consistency-increment-law/verify.py","P1_verify","91cd1e507e955683e744fbdbb0745cac19d66cb3")
field=load("v16.22-response-selection-closure/engine.py","P1_grounded","9b71ce47bbef83132f00270f8a9a19e7721864d6")
geom=load("v15.40-global-balance-geometry-specificity/response_geometry.py","P1_nearest","9128c24b695c1b539ac60dc93aeaf0bd4795c57b")
latest=Path(__file__).with_name("p1_last_witness_cut.py")
raw=latest.read_bytes()
assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="0ec9582bd4823b7b91f7d466eab4ebd38055ecb3"
s=ast.parse(raw)
assert ast.unparse(s.body[-1]).startswith("print(json.dumps")
s.body.pop()
overlay={}
exec(compile(s,str(latest),"exec"),overlay)
producer,verifier=(overlay[k] for k in ("producer","verifier"))
apply=overlay["apply"]
subtotal,inverse=overlay["subtotal"],overlay["inverse"]
tree=(producer.T,(),())
start=[95,47]; ranks=[2,1]
path=producer.normalize(start,tree,2,ranks)
assert verifier.path_check(tree,2,ranks,path,start,verifier.model(tree,ranks,2)[2])==0
children,parents,_=verifier.topology(tree)
U=tuple(children); p=tuple(parents.get(v,-1) for v in U)
V=[tuple(tuple(v for v in U if row>>v&1) for row in frame) for frame in path]
assert len(V)==14 and path[10]==start
loss={}
for i,(aa,bb) in enumerate(zip(V,V[1:]),1):
    j,=[j for j,(a,b) in enumerate(zip(aa,bb)) if a!=b]
    if len(aa[j])>len(bb[j]):
        v,=set(aa[j])-set(bb[j])
        e=atom.atomic(p,aa,j,v)
        va.verify_atomic(e)
        assert tuple(map(tuple,e["after"]))==bb and v in aa[1-j]
        loss[i]=e

@lru_cache(None)
def matrix(view):
    index={v:i for i,v in enumerate(view)}
    return field.root_laplacian(tuple(-1 if v==0 else index[p[v]] for v in view)).inv()

def potential(view,row):
    return dict(zip(view,(F(0),*(F(x) for x in matrix(view)*sp.Matrix(row[1:])))))

def residual(v,A,X,d):
    # Both independently inherited P1 interfaces must produce identical data.
    y=p25.push_between(p,A,X,d)
    pm,im,rm,hm=g.maps(p,A,X)
    assert tuple(map(F,pm*sp.Matrix(d)))==y
    lost=tuple(map(F,(sp.eye(len(A))-im*pm)*sp.Matrix(d)))
    z=dict(zip(A,lost)); a=z[v]
    assert z=={u:a if u==v else -a if u==p[v] else F(0) for u in A}
    f=potential(A,d); fc=potential(X,y)
    assert a==f[v]-f[p[v]] and all(f[u]==fc[u] for u in X)
    pull=hm*sp.Matrix([fc[u] for u in X[1:]])
    assert tuple(F(x) for x in pull)==tuple(fc[u if u!=v else p[v]] for u in A[1:])
    assert tuple(F(x)-F(k) for x,k in zip([f[u] for u in A[1:]],pull))==tuple(a if u==v else F(0) for u in A[1:])
    return y,a

def receive(e,y,a,b):
    # A post-cut consumer can reconstruct the prior from precisely this operand.
    # The adapter is not a caller of the archived worker.
    j,v=e["index"],e["leaf"]
    A,X,B=tuple(e["before"][j]),tuple(e["after"][j]),tuple(e["before"][1-j])
    prior=dict(zip(X,y))
    assert 0<=a<=prior[p[v]]
    prior[v]=a; prior[p[v]]-=a
    bsum=subtotal(p,B,b)
    if a<=bsum[v]:
        return tuple(b)
    dsum=subtotal(p,A,tuple(prior[u] for u in A))
    chain=overlay["chain"](p,v)
    for w in chain:
        bsum[w]=max(bsum[w],dsum[w])
    return inverse(p,B,bsum)

counts={"loss_interfaces":0,"handoffs_without_structural_trigger":0,"handoffs_with_structural_trigger":0}
for s in combinations_with_replacement(U,4):
    source=tuple(F(s.count(v),4) for v in U)
    vals=tuple(p25.push_between(p,U,Y,source) for Y in V[0])
    for i in range(1,len(V)):
        before,after=V[i-1:i+1]
        expected,copy=apply(p,before,after,vals)
        if i in loss:
            e=loss[i];j,v=e["index"],e["leaf"]
            y,a=residual(v,before[j],after[j],vals[j])
            b=receive(e,y,a,vals[1-j])
            assert y==expected[j] and b==expected[1-j]
            counts["loss_interfaces"]+=1
            if copy:
                counts["handoffs_with_structural_trigger" if e["trigger"] else "handoffs_without_structural_trigger"]+=1
        vals=expected
assert len(loss)==8 and counts["loss_interfaces"]==1680

L=(0,F(1,2),F(1,4),F(1,4),0,0,0)
R=(0,F(1,4),F(1,8),F(1,8),F(1,4),F(1,4),0)
B=V[3][1]; e=loss[4]
def edge(b):
    rows=(b, *(p25.push_between(p,U,B,t) for t in (L,R)))
    J=[r[1:] for r in rows]
    phi=[tuple(potential(B,r)[u] for u in B[1:]) for r in rows]
    out=geom.construct_response_geometry((0,1,2),J,phi)
    assert geom.metric_passes(out)
    return sorted("".join("GLR"[j] for j in sorted(pair)) for pair in out.neighbors)

after_signatures=[]; nearest={}; field_drops=[]
for i in range(65):
    a=F(i,256)
    source=tuple(a if v==4 else 1-a if v==1 else F(0) for v in U)
    rows=tuple(p25.push_between(p,U,Y,source) for Y in V[0])
    for t in range(1,4):
        rows,_=apply(p,V[t-1],V[t],rows,False)
    y,port=residual(4,V[3][0],V[4][0],rows[0])
    assert port==a
    b=receive(e,y,port,rows[1])
    assert b[B.index(4)]==a
    untreated,_=apply(p,V[3],V[4],rows,False)
    after_signatures.append((untreated,tuple(potential(V[4][0],y).items()),e))
    got=edge(b)
    assert edge(untreated[1])==["GL"]
    assert got==(["GL"] if a<F(3,16) else ["GL","GR"] if a==F(3,16) else ["GR"])
    if a in (0,F(1,8),F(3,16),F(1,4)):
        nearest[str(a)]=got
    field_drops.append(port)
assert all(x==after_signatures[0] for x in after_signatures)
assert len(set(field_drops))==65
assert loss[4]["trigger"] is False and loss[10]["trigger"] is False
print(json.dumps(dict(archive_edits=len(V)-1,structural_loss_triggers={i:e["trigger"] for i,e in loss.items()},
                      matched_complete_unaided_after_states=1,matching_port_amounts=len(set(field_drops)),
                      selected_nearest_outcomes=nearest,checks=counts),indent=2,sort_keys=True))
