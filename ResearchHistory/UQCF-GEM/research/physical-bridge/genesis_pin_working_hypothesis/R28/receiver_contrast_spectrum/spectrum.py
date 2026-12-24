"""Deterministic exact audit of the frozen matched six-row triplet.
Dependencies: intrinsic_relative_rank/inherited.py and triplet.py from
58002e7cd10479072f628887a8c26919b84fe554. No random search."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intrinsic_relative_rank'))
from triplet import *
if not __debug__: raise RuntimeError("Assertions required")
def sm(M): return M.applyfunc(sp.simplify)
def form(rr,B):
    return sm(q(17,2592)*sum((w*r*Wi*B*Wi*r.H for w,r in zip((1,22,1),rr)),sp.zeros(3)))
def Cform(rr):
    return sm(sum((w*r*X*r.H for w,r in zip((1,22,1),rr)),sp.zeros(3)))
coef=q(17,2592)*(3-rt(3))/(7*rt(a*b))
assert coef>0
P0=sm(silent[0].H*silent[0]); delta=sp.simplify(P0.det());assert delta>0
eq(tr(P0*X))
print('shared det(P) =',delta,'contrast radius squared =',sp.simplify(coef**2*delta))
def calc_case(rr,sgn,n):
    A,R,U=rr[:3]
    eq(R*X*R.H,sp.zeros(3));eq(U*X*U.H,sp.zeros(3))
    eq(A.H*A,P0)
    C=Cform(rr); M0,M1=(form(rr,B) for B in priors)
    eq(C,C.H);eq(tr(C));eq(C.det());eq(tr(C*C),2*delta)
    eq(M1-M0,-coef*C)
    eq(C*C*C,delta*C)
    # Spectral idempotents; rank-one by trace and Hermiticity.
    Qplus=sm((C*C/delta+C/rt(delta))/2)
    Qminus=sm((C*C/delta-C/rt(delta))/2)
    Qzero=sm(eye-C*C/delta)
    for Q,lam in ((Qplus,rt(delta)),(Qminus,-rt(delta)),(Qzero,0)):
        eq(Q*Q,Q);eq(Q.H,Q);eq(tr(Q),1);eq(C*Q,lam*Q)
        eq(tr((M1-M0)*Q),-coef*lam)
    eq(Qplus+Qminus+Qzero,eye)
    eq(Qplus*Qminus,sp.zeros(3));eq(Qplus*Qzero,sp.zeros(3));eq(Qminus*Qzero,sp.zeros(3))
    # Explicit zero-contrast normal and rate; common zero contrast is not common silence.
    eq(n.H*n,sp.ones(1));eq(C*n,sp.zeros(3,1));eq(A.H*n,sp.zeros(2,1))
    J0,J1=(J(rr,B,n) for B in priors);eq(J0,J1)
    eq((n.H*M0*n)[0],J0);eq((n.H*M1*n)[0],J1)
    if sgn: 
        expected=q(17,2592)*a*(22*k2+q(81,100))/(1+k2)
        eq(J0,expected);assert J0>0
    else: eq(J0)
    span=sp.Matrix.hstack(A,R,U).rank()
    assert span==(3 if sgn else 2)
    # Simultaneous pointer-basis relabel (complex unitary from inherited verifier).
    V=sp.Matrix([[0,0,I],[1,0,0],[0,1,0]])
    rot=tuple(V*r for r in rr); eq(Cform(rot),V*C*V.H)
    for j,B in enumerate(priors):
        eq(form(rot,B),V*(M0,M1)[j]*V.H)
    # Simultaneous permutation of logical labels/stock/prior.
    swap=X
    for j,B in enumerate(priors):
        eq(sum((q(17,2592)*w*(r*swap)*(swap*Wi*swap)*(swap*B*swap)*(swap*Wi*swap)*(r*swap).H for w,r in zip((1,22,1),rr)),sp.zeros(3)),(M0,M1)[j])
    print('case',sgn,'C spectra = {-sqrt(det P),0,+sqrt(det P)}; span rank',span,'kernel rates',J0,J1,'spectral projector and covariances PASS')
calc_case(silent,0,z)
for ep in (1,-1):
    d=sp.simplify(P0.det()/a);r=rt(P0[0,0]-d);t=(P0[0,1]-ep*d)/r;l=rt(d/(1+k2))
    L=z*sp.Matrix([[r,t]])+(x-ep*k*u)*sp.Matrix([[l,ep*l]])
    calc_case((L,*silent[1:]),ep,(ep*k*x+u)/rt(1+k2))
# Identity (calibrated): all three single-axis logical rows have zero contrast, yet span=3.
eq(Cform(identity),sp.zeros(3));eq(form(identity,priors[0]),form(identity,priors[1]))
assert form(identity,priors[0]).is_positive_definite
print('identity: zero signed contrast at every normal, common positive rate')
# Premise-removal algebraic controls, NOT calibrated configurations.
A=sp.Matrix([[1,1],[0,1],[0,0]])
assert A.rank()==2
C=A*X*A.H
eq(tr(C),2);eq(C.det());eq(C.charpoly().all_coeffs()[1],-2)
A=sp.Matrix([[1,0],[0,1],[0,0]])
R=sp.Matrix([[0,0],[0,0],[1,1]])
C=A*X*A.H+22*R*X*R.H
eq(tr(A.H*A*X)); eq(tr(C),44);assert C.rank()==3
print('premise removals: trace-stock removal shifts trace to 2; spectator contrast can give rank 3')
