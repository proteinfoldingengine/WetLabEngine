"""Cut-fiber audit of the unchanged Task 30 counting-mean response comparator."""
from fractions import Fraction as F
from hashlib import sha1
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np
import sympy as sp
from v1653_return_joint_grade import basis, members, read, stock
from v1653_stock_arrival_pair import producer, verifier, edit_stream, root


def load_comparator():
    path = root / "demos/v15.56-response-selector-obstruction/pruning_response.py"
    raw = path.read_bytes()
    assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == "937325efc761d988d3cf34eb3378035a610e0773"
    spec = importlib.util.spec_from_file_location("historical_pruning_response", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


old = load_comparator()


def original_driver():
    uses = []
    def observe(frame,event,_):
        if event=="call" and frame.f_code is old.ray.__code__:
            caller = frame.f_back
            assert caller.f_code is old.run.__code__
            arg=frame.f_locals["x"]
            uses.append(next(k for k in ("pa","pc") if caller.f_locals[k] is arg))
    before=sys.getprofile()
    sys.setprofile(observe)
    try:
        result=old.run()
    finally:
        sys.setprofile(before)
    assert uses==["pa","pc"]*4
    return dict(cases=result["case_count"],actual_ray_inputs=uses,returned_keys=sorted(result))


def prefix_keys(parents):
    # Prefix addresses reproduce the given rooted incidence. Numerical site
    # names merely name siblings; compare below under a new naming.
    paths=[()]
    for site in range(1,len(parents)):
        paths.append(paths[parents[site]]+(site,))
    return paths


def original_eval(keys,A,X,values):
    fine=[keys[v] for v in A]
    coarse=[keys[v] for v in X]
    j=np.array(values,dtype=float)
    y=old.push(j,fine,coarse)
    pf=old.solve(fine,j)
    pa=old.aggregate(pf,fine,coarse)
    pc=old.solve(coarse,y)
    m=(np.linalg.norm(old.ray(pa)-old.ray(pc)) if np.linalg.norm(pa)*np.linalg.norm(pc)>0
       else np.linalg.norm(pa-pc))
    retained=np.array([pf[A.index(v)] for v in X])
    return y,pa,old.ray(pa),float(m),retained-retained.mean()


def incidence_check(parents,A,removed):
    # Compare exact derivative to the original floating-point comparator.
    X=[v for v in A if v not in removed]
    m=len(X)
    C=sp.eye(m)-sp.ones(m)/m
    keys=prefix_keys(parents)
    matrix=sp.zeros(m,len(removed))
    zero=np.zeros(len(A))
    for col,v in enumerate(removed):
        u=parents[v]
        assert u in X and all(parents[w]!=v for w in A)
        fiber_size=1+sum(parents[w]==u for w in removed)
        matrix[:,col]=C[:,X.index(u)]/fiber_size
        dipole=zero.copy()
        dipole[A.index(v)],dipole[A.index(u)]=1,-1
        y,field,_,_,retained=original_eval(keys,A,X,dipole)
        target=np.array(matrix[:,col],dtype=float).reshape(m)
        assert np.allclose(y,0,atol=1e-12) and np.allclose(retained,0,atol=1e-12)
        assert np.allclose(field,target,atol=1e-12)
    distinct=len({parents[v] for v in removed})
    rank=matrix.rank()
    assert rank==distinct-int(distinct==m)
    return int(rank)


def relay():
    tree=(producer.T,(),())
    path,peak=stock(tree,[2,1],[95,47])
    children,par,_=verifier.topology(tree)
    parents=tuple(par.get(i,-1) for i in children)
    keys=prefix_keys(parents)
    ranks=[]
    for i,(v,j,add) in enumerate(edit_stream(path),1):
        if not add:
            A=members(path[i-1][j],7)
            ranks.append(incidence_check(parents,A,[v]))
            X=members(path[i][j],7)
            u=parents[v]
            L=old.lap([keys[w] for w in X])
            indicator=np.array([float(w==u) for w in X])
            for a in (0,1/len(A),0.25,0.625,1):
                loads=np.array([a if w==v else 1-a if w==u else 0 for w in A])
                _,avg,_,_,restricted=original_eval(keys,A,X,loads)
                balanced=old.push(loads-loads.mean(),[keys[w] for w in A],[keys[w] for w in X])
                assert np.allclose(L@restricted,balanced,atol=1e-12)
                assert np.allclose(L@avg-balanced,(a-loads.mean())*(L@indicator)/2,atol=1e-12)
    assert peak==0 and ranks==[1]*8
    A=members(path[3][0],7)
    X=members(path[4][0],7)
    assert A==(0,1,4,6) and X==(0,1,6)
    t=sp.symbols("t",real=True)
    # Exact independent Laplacian solve. Solve on mean-zero representatives.
    def green(V):
        L=sp.zeros(len(V))
        for v in V:
            if v==0:continue
            i,j=V.index(v),V.index(parents[v])
            L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
        return L.pinv()
    phi=green(A)*sp.Matrix([0,1-t,t,0])
    center=sp.eye(3)-sp.ones(3)/3
    mean=center*sp.Matrix([phi[0],(phi[1]+phi[2])/2,phi[3]])
    pc=green(X)*sp.Matrix([0,1,0])
    assert mean==sp.Matrix([-t/6-sp.Rational(1,24),t/3+sp.Rational(1,3),-t/6-sp.Rational(7,24)])
    cos2=sp.factor(mean.dot(pc)**2/(mean.dot(mean)*pc.dot(pc)))
    a0,a1=sp.Rational(1,8),sp.Rational(37,92)
    assert cos2.subs(t,a0)==cos2.subs(t,a1) and mean.dot(pc).subs(t,a0)>0 and mean.dot(pc).subs(t,a1)>0
    assert cos2.subs(t,sp.Rational(1,4))==1
    def sample(a):
        src=tuple(a if i==4 else 1-a if i==1 else 0 for i in children)
        rows=read(tree,path,src,[3,4])
        donor=rows[3][1][0]
        values=[donor[v] for v in A]
        y,pa,unit,m,retained=original_eval(keys,A,X,values)
        assert np.allclose(pa,[float(x.subs(t,sp.Rational(a))) for x in mean],atol=1e-12)
        assert np.allclose(y,[0,1,0],atol=1e-12)
        for z in (pa,unit):
            decoded=((z[1]-z[0])/(z[0]-z[2])-1.5)/2
            assert abs(decoded-float(a))<1e-12
        # Prefix renaming and independent fine/coarse row order control.
        renamed=[tuple(100-u for u in k) for k in keys]
        yr,pr,_,mr,_=original_eval(renamed,A[::-1],X[::-1],values[::-1])
        assert np.allclose(pr[::-1],pa) and np.allclose(yr[::-1],y) and abs(mr-m)<1e-12
        return rows[4][1],tuple(np.round(retained,12)),tuple(np.round(unit,12)),m
    grid=[sample(F(i,64)) for i in range(65)]
    sizes=[len({row[k] for row in grid}) for k in range(3)]
    assert sizes==[1,1,65]
    first,second=sample(F(1,8)),sample(F(37,92))
    assert abs(first[-1]-second[-1])<1e-12 and first[2]!=second[2]
    assert grid[16][-1]<1e-12
    return dict(stock_cut_ranks=ranks,cut_four_distinct_bare_states=sizes[0],
                distinct_restricted_fields=sizes[1],distinct_normalized_means=sizes[2],
                cosine_squared=str(cos2),mismatch_alias=["1/8","37/92"],
                shared_mismatch=round(first[-1],12),zero_mismatch_at="1/4",
                balanced_equation_controls=5*len(ranks))


def simultaneous():
    parents=(-1,0,1,1,1,0,0)
    leaves=(2,3,4,5,6)
    counts={}
    for size in range(1,6):
        for subset in combinations(leaves,size):
            rank=incidence_check(parents,list(range(7)),subset)
            counts[rank]=counts.get(rank,0)+1
    # Every retained row touched: the common shift is centered away.
    assert incidence_check((-1,0,0,1),[0,1,2,3],[2,3])==1
    assert incidence_check((-1,0),[0,1],[1])==0
    return dict(leaf_subset_rank_counts=counts,all_retained_parents_hit_control_rank=1,
                coarse_singleton_rank=0)


if __name__=="__main__":
    print(json.dumps(dict(original_driver=original_driver(),relay=relay(),blocks=simultaneous()),indent=2))
