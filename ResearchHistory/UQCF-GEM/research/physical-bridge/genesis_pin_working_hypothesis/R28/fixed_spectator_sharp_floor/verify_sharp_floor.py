"""Exact fixed-spectator sharp floor; finite analytic examples, not enumeration.
Inherited 27D model at a679ee1b..., no random search, SymPy 1.14.0."""
from inherited import *
from itertools import product
dmax=b*(a-b)/a
eq(dmax,q(10,63))
smin=a-2*dmax;eq(smin,q(41,126))
k=3*rt(a)/(2*eta*rt(b))
def rec(d,eps):
    assert 0<=d<=dmax and eps in (-1,1)
    if d==0:return identity
    r2=a-d*(1+a/(a-b)); t2=b*d/(a-b)
    r=rt(r2); t=(-eps*d+I*rt(r2*t2-d*d))/r
    p=rt(d/(1+k*k))
    A=z*sp.Matrix([[r,t]])+(x-eps*k*u)*sp.Matrix([[p,eps*p]])
    Q=(D-A.H*A).applyfunc(sp.simplify)
    eq(Q.det());eq(tr(Q),b)
    assert Q[0,0]>0
    C=z*sp.Matrix([[rt(Q[0,0]),Q[0,1]/rt(Q[0,0])]])
    eq(C.H*C,Q)
    return (A,*identity[1:3],C,*identity[4:])
def audit(rr,d,eps):
    A,R,U,C,V,S=rr
    N=check(rr,True,d==0,False,True)
    for M,val in [(A.H*A,a),(R.H*R,a),(C.H*C,b),(S.H*S,b),(R.H*S+S.H*R,0),(U.H*U+V.H*V,1),(U.H*V+V.H*U,0)]:
        eq(tr(M),val);eq(tr(X*M))
    eq(suff_leak(rr,z),a-2*d)
    expected=[q(17,2592)*(a-2*d+2*eps*c*d/rt(a*b)) for c in (rt(3)/7,q(3,7))]
    for B,j in zip(priors,expected):eq(J(rr,B,z),j)
    if d>0:
        assert (A.rank(),N.rank())==(2,1)
        v=sp.Matrix([1,-eps])/rt(2);eq(N*v,sp.zeros(2,1));eq(fro2(A*v),a/2)
        st=sp.Matrix.vstack(*(sp.Matrix(1,6,list(ar)) for ar in rr));assert st.rank()==6
    else:assert(A.rank(),N.rank())==(1,0)
    print('d=',d,'eps=',eps,'s^2=',suff_leak(rr,z),'J=',tuple(map(sp.simplify,expected)),'ranks=',(A.rank(),N.rank()))
for eps in (-1,1):
    for d in (q(0),dmax/2,dmax):audit(rec(d,eps),d,eps)
# Exact lower endpoints in the negative sign stratum.
lo = [q(17,2592)*(smin-2*c*dmax/rt(a*b)) for c in (rt(3)/7,q(3,7))]
eq(lo[0],q(697,326592)-17*rt(15)/61236)
eq(lo[1],q(697,326592)-17*rt(5)/20412)
assert all(v>0 for v in lo)
# At above-bound d, product of required squared moduli falls below the squared prescribed real product.
beyond=dmax+q(1,1000);r2=a-beyond*(1+a/(a-b));t2=b*beyond/(a-b)
assert r2*t2-beyond*beyond<0
# Prior silent exact candidate violates rank-loss; its spectators are identical.
check(rows,True,False,True,True)
assert rows[0].rank()==((3*rows[1]/2+eta*rows[5]).H*rows[0]).rank()==2
# Fixed-spectator positive witness under common pointer rotation; normal must rotate with rows.
neg=rec(dmax,-1); rot=tuple(P*ar for ar in neg)
for E in effects:eq(pull(E,rot),pull(E,neg))
eq(pull(gram,rot),pull(gram,neg))
for B in priors:eq(J(rot,B,P*z),J(neg,B,z))
print('Sharp fixed-spectator floor s^2=',smin,'J floors=',tuple(map(sp.simplify,lo)), 'above-bound control rejected; prior silent rank-equal retained; covariance.')
