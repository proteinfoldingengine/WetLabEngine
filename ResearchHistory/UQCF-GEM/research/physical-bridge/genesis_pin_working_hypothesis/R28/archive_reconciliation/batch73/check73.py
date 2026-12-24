"""Use Python 3, NumPy and the pinned verifier files in this directory."""
import numpy as np
from itertools import combinations
from collections import Counter
import causal_slice_lorentzian_metric_verifier as v
import order_distance_embedding_verifier as e

# Small exact example. All times and spatial coordinates are integers.
def witness(h):
    p=np.array([[3,0],[-2,3],[-2,-h]],dtype=int)
    x=np.vstack([p,-p])
    t=np.repeat([0,5],3)
    d2=((x[:,None]-x[None,:])**2).sum(axis=-1)
    dt=t[None,:]-t[:,None]
    C=(dt>0)&(d2<=dt**2)
    assert C.sum()==6 and np.array_equal(C[:3,3:],~np.eye(3,dtype=bool))
    return sorted(d2[:3,:3][np.triu_indices(3,1)].tolist())
print('squared slice distances',witness(3),witness(4))
# Find an induced three-pair crown using only the order.
cfg=v.SliceLorentzConfig()
t,x,keep=v.generate_events(cfg)
C=v.build_causal_matrix(cfg,t,x,keep)
assert keep.all() and np.array_equal(C,v.transitive_closure_bool(C))
def crown(C):
    for A in combinations(range(len(C)),3):
        if C[np.ix_(A,A)].any():continue
        a,b,c=C[list(A)]
        if not (b&c&~a).any() or not (a&c&~b).any() or not (a&b&~c).any():continue
        B=[int(np.flatnonzero(z)[0]) for z in (b&c&~a,a&c&~b,a&b&~c)]
        S=C[np.ix_(list(A)+B,list(A)+B)]
        assert S.sum()==6 and np.array_equal(S[:3,3:],~np.eye(3,dtype=bool))
        return A,B
    raise AssertionError
print('default order',cfg.seed,int(C.sum()),crown(C))
depth=v.longest_depths(C)
# Move one point toward its runner-up within the smallest cone margin.
def flip():
    for sl in v.rank_slices(depth):
        for i in sl:
            d=np.linalg.norm(x-x[i],axis=1)
            j,k=sl[np.argsort(d[sl])[1:3]]
            gap=np.abs(d-cfg.c*np.abs(t-t[i]))
            margin=np.min(np.delete(gap,i))
            u=(x[k]-x[i])/d[k]-(x[j]-x[i])/d[j]
            if np.linalg.norm(u)==0:continue
            y=x.copy()
            y[i]+=0.9*margin*u/np.linalg.norm(u)
            if y.min()<0 or y.max()>1:continue
            after=np.linalg.norm(y-y[i],axis=1)
            if after[k]<after[j] and sl[np.argsort(after[sl])[1]]==k:
                assert d[j]<d[k] and np.array_equal(C,v.build_causal_matrix(cfg,t,y,keep))
                assert np.linalg.norm(y[i]-x[i])<margin
                # Exact integer comparisons for the stored binary rationals.
                scale=max(float(a).as_integer_ratio()[1] for a in np.r_[t,x.ravel(),y.ravel()])
                T=[int(a*scale) for a in t]
                for z,ref in [(x,j),(y,k)]:
                    X=[[int(a*scale) for a in row] for row in z]
                    def sq(u,v):return sum((a-b)**2 for a,b in zip(X[u],X[v]))
                    assert np.all(np.diff(t)>0) and cfg.c==2
                    assert all((sq(u,v)<=4*(T[v]-T[u])**2)==bool(C[u,v]) for u,v in combinations(range(len(t)),2))
                    assert all(sq(i,ref)<sq(i,l) for l in sl if l!=i and l!=ref)
                for z in [x,y]:
                    distances=np.abs(z[sl]-z[i]).sum(axis=1)
                    assert sl[np.argsort(distances)[1]]==40
                print('slice size, successor counts',len(sl),C[[i,j,k]].sum(axis=1).tolist())
                return [int(i),int(j),int(k)], np.round([d[j],d[k],after[j],after[k],margin],10).tolist()
swap=flip()
assert swap and swap[0]==[3,14,21]
print('same order, nearest swap',swap)
for dim in [2,3,4]:
    valid=passed=0
    for sl in v.rank_slices(depth):
        W=v.profile_weighted_adjacency(C,sl,cfg.k_profile_neighbors)
        X=v.laplacian_embedding(W,dim)
        if X is None:continue
        h=v.h_proxy_from_embedding(X,W)
        if h is None:continue
        valid+=1
        g=v.assemble_g(h)
        passed+=int(v.signature_ok(g)[0])
        g[0,0]=1
        assert not v.signature_ok(g)[0]
    print('requested spatial axes, valid, signature',dim,valid,passed)
# Count returns before scaling without changing the sweep configurations.
import sys
stages=Counter()
def trace(frame,event,result):
    if event=='return' and frame.f_code is e.verify_embedding.__code__:
        z=frame.f_locals
        stages['reached MDS' if 'Xemb' in z else 'sparse local matrix' if 'Dlocal' in z else 'too few neighbors' if 'candidates' in z else 'no dimension']+=1
sys.setprofile(trace)
try: result=e.run_sweep()
finally: sys.setprofile(None)
print(result,stages)
assert stages=={'sparse local matrix':55,'no dimension':5}

# Rational probes for the six-event family. The interval proof is in README.
from fractions import Fraction as Q
for h,expected in [(Q(3,2),False),(Q(1501,1000),True),(Q(19,4),True),(Q(24,5),True),(Q(49,10),False)]:
    a=[(3,0),(-2,3),(-2,-h)]
    relations={(i,j) for i,(x,y) in enumerate(a) for j,(u,v) in enumerate(a) if (x+u)**2+(y+v)**2<=25}
    assert (relations=={(i,j) for i in range(3) for j in range(3) if i!=j})==expected
