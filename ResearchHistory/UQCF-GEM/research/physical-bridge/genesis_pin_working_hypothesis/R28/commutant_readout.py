"""Exact finite controls for the common-square commutant theorem.
Python 3 / SymPy 1.14; assertions enabled; no sampling or seeds.
"""
import sympy as s
from itertools import combinations
assert __debug__
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
I=s.eye(2); O=s.zeros(2)
def vec(A): return s.Matrix(list(A))
def commutant(ds):
    n=ds[0].rows
    mats=[]
    for i in range(n*n):
        E=s.zeros(n); E[i//n,i%n]=1
        mats.append(s.Matrix.vstack(*(vec(E*d-d*E) for d in ds)))
    return [s.Matrix(n,n,list(v)) for v in s.Matrix.hstack(*mats).nullspace()]
def centered(A): return A*A-s.eye(A.rows)*s.trace(A*A)/A.rows
def norm1(A):
    return s.simplify(sum(s.Abs(v)*m for v,m in A.eigenvals().items()))
def pos(A):
    P=s.zeros(A.rows)
    for v,m,vs in A.eigenvects():
        if v>0:
            for u in vs: P+=u*u.H/(u.H*u)[0]
    return s.simplify(P)
def verify(label,ds,blocks,expected_ranks,contrasts):
    n=ds[0].rows
    assert all(d==d.H and s.trace(d)==0 for d in ds)
    assert s.Matrix.hstack(*(vec(d) for d in ds)).rank()==len(ds)
    pairs=ds+[a-b for a,b in combinations(ds,2)]
    assert s.Matrix.hstack(*(vec(centered(d)) for d in pairs)).rank()==1
    C=commutant(ds)
    offsets=[0]
    for k in blocks: offsets.append(offsets[-1]+k)
    slices=[slice(a,b) for a,b in zip(offsets,offsets[1:])]
    q=[s.Matrix([[s.trace((a[sl,sl]*b[sl,sl]))/k for b in ds] for a in ds]) for k,sl in zip(blocks,slices)]
    ranks=[Q.rank() for Q in q]; assert ranks==expected_ranks
    # Every basis observable in the actual commutant is blind on each rank >=2 block.
    for sl,r in zip(slices,ranks):
        if r!=1:
            assert all(s.trace(c[sl,sl]*d[sl,sl])==0 for c in C for d in ds)
    rho0=s.eye(n)/n
    for d in ds:
        rho=rho0+d/32
        assert all(v>0 for v in rho.eigenvals())
    for c in contrasts:
        A=sum((a*d for a,d in zip(c,ds)),s.zeros(n))/32
        P=s.diag(*(pos(A[sl,sl]) if r==1 else s.zeros(k) for sl,k,r in zip(slices,blocks,ranks)))
        assert P*P==P and P==P.H
        assert all(P*d==d*P for d in ds)
        expected=sum(norm1(A[sl,sl])/2 for sl,r in zip(slices,ranks) if r==1)
        assert s.simplify(s.trace(P*A)-expected)==0
        # Pointer copying is a supplied isometry; unread source retains every contrast.
        for d in ds:
            assert P*d*P+(s.eye(n)-P)*d*(s.eye(n)-P)==d
        assert expected<=norm1(A)/2
        print(label, 'ranks',ranks,'commutant_dim',len(C),'contrast',c,'commuting_distance',expected,'global_distance',norm1(A)/2)
# Two positive-definite quadratic forms; entire commutant blind.
verify('both-full',[s.diag(2*X,Z),s.diag(2*Z,X)],[2,2],[2,2],[(1,0),(1,1)])
# Exact control from the predecessor: only the rank-one block leaks.
verify('one-rank-one',[s.diag(2*X,Z),s.diag(2*Z,O)],[2,2],[2,1],[(1,0),(0,1),(1,1)])
# Both extreme rank-one forms; no loss of available distinguishability.
verify('two-rank-one',[s.diag(Z,O),s.diag(O,Z)],[2,2],[1,1],[(1,0),(1,-1)])
# Intermediate block is rank two; rank-one extreme blocks are the only sources.
verify('interior',[s.diag(Z,X/s.sqrt(2),O),s.diag(O,Z/s.sqrt(2),Z)],[2,2,2],[1,2,1],[(1,0),(1,1)])
# No-common-line and single-direction controls: neither meets the theorem.
A=s.diag(2,-1,-1);B=s.diag(-1,2,-1)
assert s.Matrix.hstack(vec(centered(A)),vec(centered(B))).rank()==2
assert s.trace(A*centered(A))==6
print('Released-common-line and dimension-one premise controls PASS')
print('PASS')
