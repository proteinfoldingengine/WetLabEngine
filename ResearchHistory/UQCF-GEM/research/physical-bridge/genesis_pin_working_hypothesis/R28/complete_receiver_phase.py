"""Exact PR365 complete-instrument phase obstruction, SymPy 1.14.0; no draws."""
import sympy as s
from sympy import eye, zeros, Matrix, sqrt, I, Rational as R, kronecker_product as k
def sim(A): return A.applyfunc(s.simplify)
def eq(A,B): assert sim(A-B)==zeros(*A.shape), (A,B)
def p(v): return v*v.H
def old(A): return sim(sum((A[3*j:3*j+3,3*j:3*j+3] for j in range(3)),zeros(3)))
def tr(A): return s.simplify(s.trace(A))
def dist(A): return s.simplify(sum(abs(s.simplify(a))*m for a,m in A.eigenvals().items())/2)
z,x,u=[eye(3)[:,i] for i in range(3)]
a=(z+x)/sqrt(2); b=(z+x+u)/sqrt(3); d=(x+u)/sqrt(2); h=(x-u)/sqrt(2)
P0,P1,P2=[eye(3)-p(q) for q in [z,a,b]]
K=[eye(3)-P0,(eye(3)-P1)*P0,(eye(3)-P2)*P1*P0,
   (eye(3)-P0)*P2*P1*P0,P0*P2*P1*P0]
eq(sum((l.H*l for l in K),zeros(3)),eye(3))
eq(K[0],p(z))
for l in K[1:]: eq(l*z,zeros(3,1))
assert K[4][1:,1:].det()==R(1,3)
# Full conditional quantum-output kernel on 9-dimensional real Hermitian space.
basis=[p(q) for q in [z,x,u]]+[q*r.H+r*q.H for q,r in [(z,x),(z,u),(x,u)]]+[I*(q*r.H-r*q.H) for q,r in [(z,x),(z,u),(x,u)]]
def flat(M): return Matrix(list(M))
def branch_vector(A): return Matrix.vstack(*(flat(sim(l*A*l.H)) for l in K))
rank=Matrix.hstack(*(branch_vector(A) for A in basis)).rank()
assert rank==5
for j in [3,4,6,7]: eq(branch_vector(basis[j]),zeros(45,1))
# Stats of every repeated history on old carrier: adjoint-invariant real block space.
E=[l.H*l for l in K]
span=Matrix.hstack(*(flat(A) for A in [p(z),p(x),p(u),basis[5]]))
assert Matrix.hstack(*(flat(A) for A in E)).rank()==4
for M in [p(z),p(x),p(u),basis[5]]:
    for l in K: assert span.row_join(flat(sim(l.H*M*l))).rank()==4
# Premise removal: active imaginary phase survives K4, though no history of real legs sees it.
assert branch_vector(basis[8])!=zeros(45,1)
assert tr(K[1]*p(x)*K[1].H)-tr(K[1]*p(u)*K[1].H)==R(1,2)
# Independently reconstruct matched specimen and transfer from frozen section 5.4.
C=Matrix.hstack(k(z,a),k(x,b),k(u,z))
v=Matrix([sqrt(3),sqrt(2),sqrt(6)])/sqrt(11); Q=eye(3)-p(v)
psi=[(C[:,1]+sgn*I*C[:,2])/sqrt(2) for sgn in [1,-1]]
D=sim(p(psi[0])-p(psi[1])); eq(old(D),zeros(3))
D=R(7,8)*D
W=s.diag(z*a.H+x*((z-x)/sqrt(2)).H+u*u.H,
         z*b.H+x*((sqrt(2)*z-d)/sqrt(3)).H+u*h.H,
         z*z.H+x*d.H+u*h.H)
eq(W.H*W,eye(9))
eq(old(W*D*W.H),zeros(3))
r=sim(k(eye(3),z).H*W*D*C*v/(R(7,8)*I*sqrt(R(8,11))))
eq(v.H*r,zeros(1)); eq(r.H*r,eye(1))
g=k(v,z); j=k(r,x); F=k(eye(3),p(u))
for phase in [1,I]:
    V=eye(9)-p(g)-p(j)+phase*j*g.H+s.conjugate(phase)*g*j.H
    eq(V.H*V,eye(9)); eq(V.H*F*V,F); eq(V*W*C*Q,W*C*Q)
    # No-writer and all selected quiet controls are unchanged because bright effect is unchanged.
    B=old(V*W*D*W.H*V.H)
    assert dist(B)==R(7,8)*sqrt(R(8,11))
    eq(p(z)*B*p(z),zeros(3)); eq(P0*B*P0,zeros(3))
    eq(branch_vector(B),zeros(45,1))
    assert tr(p((z+x)/sqrt(2))*B)!=0 if phase==I else tr(p((z+I*x)/sqrt(2))*B)!=0
# Exact CPTP example: fully randomize relative completion phase with Kraus W and phase flip.
# Retains logical isometry, no old contrast; not a native occurrence.
flip=eye(9)-2*p(g)
eq(flip*W*C*Q,W*C*Q)
eq(old((W*D*W.H+flip*W*D*W.H*flip.H)/2),zeros(3))
# Drop logical preservation: map psi+ and psi- to orthogonal x/u carrier outputs.
# An isometry on their 2-d plane extends to a 9-d unitary; old distances become 7/8.
T=k(z,x)*psi[0].H+k(z,u)*psi[1].H
eq(T.H*T,p(psi[0])+p(psi[1]))
B=old(T*D*T.H); eq(B,R(7,8)*(p(x)-p(u)))
assert tr(K[1]*B*K[1].H)==R(7,16)
# All exact identities are covariant under common coordinate change (including complex phase).
S=eye(3)[:,[2,0,1]]*s.diag(1,I,-1)
for A in [basis[j] for j in [3,4,6,7]]:
    for l in K: eq((S*l*S.H)*(S*A*S.H)*(S*l*S.H).H,zeros(3))
print("PR365 complete stopped-instrument phase obstruction")
print("complete instrument; K0 isolates anchor; K1..4 annihilate anchor")
print("exact quantum-output map rank:",rank,"; cross-block kernel dimension:",9-rank)
print("effect span rank: 4; adjoint invariance for every local history")
print("full transfer old distance: 0; two phase-twisted completions:",R(7,8)*sqrt(R(8,11)))
print("every subnormalized old output identical for both completions")
print("retention removed: K1 gap =",R(7,16))
print("active imaginary negative control, CPTP mixture, reference covariance PASS")
