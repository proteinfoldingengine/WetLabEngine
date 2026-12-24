"""Exact controls for R28 §5.6.80.8. Run python3 -B verify.py with SymPy."""
import certificate  # prior proof, same five rational charts
from inherited import *
assert __debug__
for i,E in enumerate(effects):
    eq(E.H,E)
    for j in [2,3,4]: eq(E[0,j])
    eq(2*eta*E[0,1],3*E[0,5])
    eq(E[0,1],q(3,4)*{3:1,4:-1,5:I,6:-I}.get(i,0))
for l,r in [(3,4),(5,6)]:
    assert set((effects[l]-effects[r]).todok())=={(0,1),(1,0),(0,5),(5,0)}
eq(gram[0,0],q(1,24))
for j in range(1,6):eq(gram[0,j])
for i,B in enumerate(priors):
    eq(Wi*B*Wi,eye[:2,:2]-(2/rt([15,5][i]))*X)
assert rt(a/2)>q(1,2)
assert 260*q(1,3000)+200*q(1,3000)**2<q(37,400)
print("Verified both whitened prior weights and all anchor coefficients of 15 effects.")
import triplet, matched

def inspect(rr):
    A,R,U,C3,V,S=rr
    H=3*R/2+eta*S
    N=(H.H*A).applyfunc(sp.simplify)
    assert H.rank()==2
    M=A.H*(eye-H*(H.H*H).inv()*H.H)*A
    score=sp.simplify(tr(M)+abs(tr(X*M)))
    killed=0
    for eps in [1,-1]:
        v=sp.Matrix([1,eps])/rt(2)
        eq(fro2(A*v),a/2)
        eq((v.H*N*v)[0])
        killed+=int(fro2(N*v)==0)
    assert (N.rank()<A.rank())==(N.det().simplify()==0)==(killed>0)==(score==a)
    if not killed:assert score<a
    if A.rank()==1:assert killed==2
    return killed
assert inspect(identity)==2
assert inspect(triplet.silent)==0
assert inspect(matched.loss)==1 and inspect(matched.equal)==0
for rr in (matched.loss,matched.equal):
    for j,(M,val) in enumerate(zip(triplet.stock_matrices(rr),(a,a,b,b,0,1,0))):
        eq(tr(M),val);eq(tr(X*M));eq(M,triplet.stock_matrices(matched.loss)[j])
print("Every new candidate has full stack rank. Overlap criterion and pure-anchor control passed.")
# Reject a one-row modification violating the real first-harmonic mean.
A,R,U,C3,V,S=triplet.silent
bad=(sp.diag(1,-1,1)*A,R,U,C3,V,S)
eq(bad[0].H*bad[0],A.H*A)
eq(24*pull(gram,bad),24*D)
def count(rr):
    rows0=tuple(M*Wi for M in rr)
    return sum(int(tr(B*(pull(E,rows0)-pull(E,base)))==0) for B in priors for E in effects)
assert count(bad)<30
print("Rejecting phase flip keeps Gram but matches only",count(bad),"of 30 prior probabilities.")
