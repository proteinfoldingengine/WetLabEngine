"""Exact archived Green closure check on the recent relay topology."""
from itertools import combinations, product
import ast
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=next(r for r in (HERE,*HERE.parents) if (r/'demos').is_dir())
PY=ROOT/'demos/v16.22-response-selection-closure/engine.py'
spec=importlib.util.spec_from_file_location("retained_green",PY)
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
sp=old.sp

def get_tree():
    # Read the actual old replay tree literal, rather than rebuilding the
    # geometry to fit the formal source test.
    rp=HERE/'v1653_terminal_role_relay.py'
    mod=ast.parse(rp.read_text())
    t=next(s.value for s in mod.body if isinstance(s,ast.Assign) and any(isinstance(a,ast.Name) and a.id=='T' for a in s.targets))
    def parse(t):
        if isinstance(t,ast.Name) and t.id=='L':return ()
        if isinstance(t,ast.Tuple):return tuple(parse(u) for u in t.elts)
        raise ValueError('unsupported tree literal')
    p=[];C=[]
    def flatten(t,parent):
        n=len(p);p.append(parent)
        if parent==0:C.append(n)
        for c in t:flatten(c,n)
    flatten(parse(t),-1)
    return tuple(p),tuple(C)

def matrix_from_source_paths(p):
    # Independent construction: unit edge response is a subtree sum
    # by flow balance. For nonroot point coordinate u balanced at root,
    # this gives exactly the shared root-to-vertex path length.
    def path(v):
        ancestors=[]
        while v:
            ancestors.append(v);v=p[v]
        return ancestors
    return sp.Matrix(len(p)-1,len(p)-1,lambda i,j: sum(e in path(j+1) for e in path(i+1)))

def full_green(p):
    A=old.root_laplacian(p).inv()
    assert A==old.candidate(p) and A==matrix_from_source_paths(p)
    return A

def restrict(p,keep):
    q=tuple(-1 if i==0 else keep.index(p[i]) for i in keep)
    P,I,R,H=old.maps(p,q,keep)
    return q,P,R

def buckets(p,keep):
    f={}
    for v in range(len(p)):
        w=v
        while w not in keep:w=p[w]
        f[v]=w
    return f

def point(n,u,sink):
    v=sp.zeros(n-1,1)
    if u:v[u-1,0]+=1
    if sink:v[sink-1,0]-=1
    return v

def localize():
    p,C=get_tree()
    assert C==(1,5,8,11) and len(p)==14
    donor=(C[0],C[1],C[3]);Rnode=C[2]
    leaves=tuple(i for i,v in enumerate(p) if v==Rnode)
    assert leaves==(9,10)
    observed=(0,Rnode,*leaves)
    allv=list(range(len(p)))
    B=full_green(p)
    X=sp.Matrix.hstack(*(point(len(p),u,leaves[0]) for u in donor))
    assert len({tuple(B[:,u]) for u in range(B.cols)})==B.cols
    assert len({tuple((B*X)[:,u]) for u in range(X.cols)})==3
    q,P,R=restrict(p,observed)
    A=full_green(q)
    assert R*B==A*P
    reference=[tuple((R*B*X)[:,i]) for i in range(3)]
    assert reference==[(-1,-2,-1)]*3
    assert [tuple((P*X)[:,i]) for i in range(3)]==[(0,-1,0)]*3
    outside=[i for i in allv if i not in observed]
    exact_sets=[]
    yes_source=[]
    compatible=0
    rank_counts={}
    for opts in product((False,True),repeat=len(outside)):
        keep=tuple(sorted(observed+tuple(i for i,inc in zip(outside,opts) if inc)))
        if any(p[i] not in keep for i in keep if i):continue
        q,P,R=restrict(p,keep)
        A=full_green(q)
        assert R*B==A*P # inherited exact diagram, evaluated with untouched maps
        assert R*old.candidate(p,use_depth=True)==old.candidate(q,use_depth=True)*P
        assert P.rank()==R.rows and (R*B).rank()==R.rows
        bucket=buckets(p,keep)
        rank_counts[str(len(p)-len(keep))]=rank_counts.get(str(len(p)-len(keep)),0)+1
        images=R*B*X
        classes=[tuple(images[:,i]) for i in range(images.cols)]
        # Same location partition for all unit sources balanced at one fixed sink.
        test=sp.Matrix.hstack(*(point(len(p),u,leaves[0]) for u in allv))
        check=R*B*test
        assert all((check[:,i]==check[:,j])==(bucket[i]==bucket[j]) for i,j in combinations(allv,2))
        assert len(set(classes))==len({bucket[d] for d in donor})
        if len(set(classes))==3:exact_sets.append(keep)
        if classes[0] not in classes[1:]:yes_source.append(keep)
        compatible+=1
    minimal=lambda S:[tuple(i for i in k if i not in observed) for k in S if len(k)==min(map(len,S))]
    both=minimal(exact_sets); one=minimal(yes_source)
    assert compatible==225
    assert one==[(1,)]
    assert sorted(both)==[(1,5),(1,11),(5,11)]
    return dict(parent=p,candidates=donor,sink=leaves[0],receiver_plus_reference=observed,
                coarse_potential=[[int(x) for x in row] for row in reference],coarse_source=[0,-1,0],extensions=compatible,
                min_original_vs_alternatives=one,min_all_attributions=both,
                kernel_dim_counts=rank_counts,all_pair_checks=compatible*len(list(combinations(allv,2))))
if __name__=='__main__':print(json.dumps(localize(),sort_keys=True))
