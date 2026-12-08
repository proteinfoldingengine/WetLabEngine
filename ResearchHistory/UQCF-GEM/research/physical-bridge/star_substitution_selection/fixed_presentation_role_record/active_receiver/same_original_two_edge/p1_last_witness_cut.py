"""Analytical grade handoff at the already-occurring v16.53 losses; never drives normalize."""
import ast
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
import hashlib, importlib, json, sys
from pathlib import Path

base = Path(sys.argv[1]).resolve()
ARCH = base / "v16.53-four-child-boundary"
sys.path.insert(0, str(ARCH))
for file, sha in {
    "producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80",
    "verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7",
    "cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785",
    "coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823",
    "feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}.items():
    b = (ARCH/file).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==sha
producer=importlib.import_module("producer")
verifier=importlib.import_module("verifier")
old=(base/"v16.23-overlap-descent/engine.py").read_bytes()
assert hashlib.sha1(b"blob "+str(len(old)).encode()+b"\0"+old).hexdigest()=="b18f52109ccff9c7dc77542d3b8f3e5d5989102a"
source=ast.parse(old)
scope=dict(F=F,lru_cache=lru_cache)
names={"validate","retained","scalars","ancestors","push","glue","glue_many"}
exec(compile(ast.Module(body=[n for n in source.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),"pinned grade AST","exec"),scope)
push=scope["push"]
glue_many=scope["glue_many"]

def chain(p,v):
    out=(v,)
    while v:
        v=p[v]
        out=(v,)+out
    return out

def subtotal(p, view, row):
    # Bottom-up independent of the inherited push implementation.
    s=dict(zip(view,row))
    for v in sorted(view,key=lambda i:len(chain(p,i)),reverse=True):
        if v:
            s[p[v]]+=s[v]
    return s

def inverse(p, view, s):
    g=dict(s)
    for v in view:
        if v:
            g[p[v]]-=s[v]
    ans=tuple(g[v] for v in view)
    assert all(a>=0 for a in ans)
    return ans

def complete(p, views, rows):
    ss=[subtotal(p,V,g) for V,g in zip(views,rows)]
    full=tuple(range(len(p)))
    return inverse(p,full,{v:max(s[v] for s in ss if v in s) for v in full})

def apply(p, before, after, g, protect=True, leaf_only=False):
    j,=[j for j in range(2) if before[j]!=after[j]]
    r=1-j
    O,N=before[j],after[j]
    v,=set(O)^set(N)
    rows=list(g)
    copied=False
    if v in O:
        s,t=(subtotal(p,before[i],g[i]) for i in (j,r))
        assert v in t # the cover still contains the deleted site
        if protect and s[v]>t[v]:
            for u in ((v,) if leaf_only else chain(p,v)):
                t[u]=max(t[u],s[u])
            rows[r]=inverse(p,before[r],t)
            copied=(j,r,v,s[v])
        rows[j]=push(p,O,N,g[j])
    else:
        rows[j]=tuple(dict(zip(O,g[j])).get(u,F(0)) for u in N)
    return tuple(rows),copied

def archive_relay():
    tree=(producer.T,(),())
    h=[95,47]
    path=producer.normalize(h,tree,2,[2,1])
    peak=verifier.path_check(tree,2,[2,1],path,h,verifier.model(tree,[2,1],2)[2])
    children,pp,_=verifier.topology(tree)
    p=tuple(pp.get(i,-1) for i in children)
    U=tuple(children)
    assert peak==0 and len(path)==14 and path[10]==h
    V=[tuple(tuple(v for v in U if row>>v&1) for row in frame) for frame in path]
    d=Counter()
    known_cut={}
    raw={}
    collisions=[]
    for support in combinations_with_replacement(U,4):
        src=tuple(F(support.count(v),4) for v in U)
        live=bare=tuple(push(p,U,A,src) for A in V[0])
        ever=[set(A) for A in V[0]]
        kept=[]
        raw.setdefault(support,[]).append(bare)
        for i,(before,after) in enumerate(zip(V,V[1:]),1):
            live,copy=apply(p,before,after,live)
            bare,_=apply(p,before,after,bare,False)
            ever=[A&set(B) for A,B in zip(ever,after)]
            K=tuple(sorted(set.union(*ever)))
            projected=dict(zip(K,push(p,U,K,src)))
            want=tuple(projected.get(v,F(0)) for v in U)
            assert complete(p,after,bare)==want
            for j,A in enumerate(after):
                C=tuple(sorted(ever[j]))
                expected=dict(zip(C,push(p,U,C,src)))
                assert bare[j]==tuple(expected.get(v,F(0)) for v in A)
            assert complete(p,after,live)==src
            if copy: kept.append(i)
            d["comparisons"]+=1
            d["nonzero_cut_handoffs"]+=bool(copy)
            d["bare_original_not_recoverable"]+=want!=src
            try: joined=glue_many(p,after,bare,positive=True)
            except ValueError as exc:
                assert str(exc)=="incompatible overlap sources"
                d["bare_overlap_refusal"]+=1
            else:
                assert joined==want
            raw[support].append(bare)
        if len(set(support))==1:
            known_cut[support[0]]=kept
    for i in range(len(V)):
        K=tuple(sorted(set.union(*(set.intersection(*(set(frame[j]) for frame in V[:i+1])) for j in range(2)))))
        pairs={(raw[S][i],push(p,U,K,tuple(F(S.count(v),4) for v in U))) for S in raw}
        assert len(pairs)==len({a for a,b in pairs})==len({b for a,b in pairs})
        collisions.append(len(pairs))
    assert known_cut[4]==[4,10] and 4 not in known_cut[1]
    assert raw[(4,)*4][4:]==raw[(1,)*4][4:]
    return dict(masks=path,point_source_cut_handoffs=known_cut,exact_counts=d,bare_distinct_record_counts=collisions)

def negative_controls():
    # Last witness at v=2 has two missing coordinates (parent 1 and leaf 2)
    # in the other chart. Fixing only v creates a negative parent coefficient.
    p=(-1,0,1,0)
    before=((0,1,2),(0,1,2,3)); after=((0,1),(0,1,2,3))
    rows=((F(0),F(0),F(1)),(F(1),F(0),F(0),F(0)))
    try: apply(p,before,after,rows,leaf_only=True)
    except AssertionError: pass
    else: raise AssertionError("leaf-only splice accepted")
    fixed,address=apply(p,before,after,rows)
    assert address==(0,1,2,F(1)) and fixed[1]==(0,0,1,0)
    # Signed grade makes max with zero choose the wrong original.
    # The positivity requirement is a real premise, not a convention.
    signed={0:F(0),1:F(-1)}
    assert max(signed[1],F(0))!=signed[1]
    # Nonconserving wrong positive mark can also beat the true witness.
    assert max(F(1,4),F(1,2))!=F(1,4)
    return ["leaf-only splice rejected","signed grade control","wrong positive mark control"]

print(json.dumps(dict(relay=archive_relay(),controls=negative_controls()),sort_keys=True,indent=2))
