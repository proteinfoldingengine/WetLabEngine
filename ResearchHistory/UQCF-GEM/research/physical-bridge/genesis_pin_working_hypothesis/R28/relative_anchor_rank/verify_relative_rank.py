"""Exact controls; use inherited.py byte-identical to e843fa68 first-null verifier.
No random search. Run with assertions enabled."""
import sympy as sp
from inherited import *
def test(rowset, expected_ranks, expected_beta2):
    A,R,U,A3,V,S=rowset
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    ranks=(A.rank(),N.rank())
    assert ranks==expected_ranks
    ks=N.nullspace()
    if ks:
        Q=sp.Matrix.hstack(*ks)
        P=(Q*(Q.H*Q).inv()*Q.H).applyfunc(sp.simplify)
    else:
        P=sp.zeros(2)
    M=(P*A.H*A*P).applyfunc(sp.simplify)
    eigenvalues=list(M.eigenvals())
    assert all(x.is_nonnegative for x in eigenvalues)
    beta2=max(eigenvalues)
    eq(beta2,expected_beta2)
    print("anchor rank, harmonic rank:",ranks,"beta^2:",beta2)
    return beta2
test(rows,(2,2),0)
test(identity,(1,0),a)
# Premise logic only: nonzero rank-one N with both actual-prior means zero.
# This is NOT asserted to satisfy the full six-slot calibration.
AA=sp.Matrix([[1,0],[0,1],[0,0]])
NN=sp.Matrix([[1,1],[-1,-1]])
HH=(NN*AA.H).H
eq(HH.H*AA,NN);eq(tr(NN));eq(tr(X*NN))
assert AA.rank()==2 and NN.rank()==1
v=NN.nullspace()[0]; assert AA*v!=sp.zeros(3,1)
# Rank-one N by itself does not logically entail relative rank loss.
Ar=sp.Matrix([[1,1],[0,0],[0,0]])
eq(HH.H*Ar,NN);assert Ar.rank()==NN.rank()==1;eq(Ar*v,sp.zeros(3,1))
print('Algebraic strictness and rank-only warning checked (not full-domain examples).')
# Test conservative bound transfer constants without numeric sampling.
g0=q(37,400)
assert 260*q(1,3000)+200*q(1,3000)**2<g0
assert 3*g0/260<1
assert a/2>q(1,4)
eq(q(17,25920)*q(1,3000)**2,q(17,233280000000))
print('Exact threshold, moved-plane nondegeneracy and recovery of full-null constant checked.')
