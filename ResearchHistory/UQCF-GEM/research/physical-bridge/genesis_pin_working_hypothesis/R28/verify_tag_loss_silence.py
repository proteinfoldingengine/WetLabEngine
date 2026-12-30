"""Exact deterministic controls for F16/Q02-R28-TAG-LOSS-SILENCE.
No data generation, sampling, or external code. Python 3 + SymPy.
Analytic proof establishes continuum; finite checks are illustrative controls.
"""
from sympy import MatrixBase, Matrix, Rational as R, eye, zeros, sqrt, I, simplify, kronecker_product as kron, trace

checks = 0
def eq(a, b):
    global checks
    d = a-b
    if isinstance(d, MatrixBase):
        assert all(simplify(x)==0 for x in d), (a,b)
    else:
        assert simplify(d)==0, (a,b)
    checks += 1
def yes(a):
    global checks
    assert bool(a), a
    checks += 1
def norm2(v):
    return simplify((v.H*v)[0])
def proj(v):
    return v*v.H
def ex(v, A):
    return simplify((v.H*A*v)[0])
def out(V, B):
    return V*B*V.H
def weight(V,B,E):
    return simplify(trace(V.H*E*V*B))
def partial_old(rho, env=1):
    return Matrix(3,3,lambda i,j: simplify(sum(rho[(p*3+i)*env+e,(p*3+j)*env+e] for p in range(3) for e in range(env))))
def root(r):
    return (1-sqrt(1-4*r*r))/2
z,x,u=eye(3).columnspace()
n=(z+x+u)/sqrt(3)
nz=(z+x)/sqrt(2)
p0,p1,p2=[eye(3)-proj(k) for k in (z,nz,n)]
L=p0*p2*p1*p0
O=L.H*L
eq(O*z,zeros(3,1))
yes(O.rank()==2)
Q=eye(3)-proj(z)
kappa=ex(n,Q)
eq(kappa,R(2,3))
a,b=R(9,14),R(5,14)
c0,c1=-sqrt(12)/14,-R(6,14)
Bs=[Matrix([[a,c],[c,b]]) for c in (c0,c1)]
for B in Bs:
    eq(trace(B),1)
    yes(B.det()>0)
C0=a*ex(n,O)
eq(C0,R(17,168))
F=a*proj(n)+b*proj(z)
eq(trace(O*F),C0)
A=Matrix.hstack(kron(x,n),kron(u,z))
eq(A.H*A,eye(2))
P=kron(proj(z),eye(3))
J=kron(proj(z),O)
T=kron(eye(3),proj(n))
for B in Bs:
    eq(partial_old(out(A,B)),F)
    eq(weight(A,B,P),0)
    eq(weight(A,B,J),0)
eq(ex(A[:,0],T),1)
print("Source: O =",O.tolist(),"; kappa =",kappa,"; C0 =",C0)
print("Raw determinant pair:",[simplify(B.det()) for B in Bs])
# Minimal tag-loss silent outputs, exactly both signs and both endpoints.
for r in (R(0),R(3,10),R(2,5),R(1,2)):
    alpha=root(r)
    for sigma in (-1,1):
        v0=sqrt(alpha)*kron(z,z)+sqrt(1-alpha)*kron(x,n)
        v1=sigma*(sqrt(1-alpha)*kron(z,z)-sqrt(alpha)*kron(x,n))
        V=Matrix.hstack(v0,v1)
        eq(V.H*V,eye(2))
        eq(V.H*P*V,Matrix([[alpha,sigma*r],[sigma*r,1-alpha]]))
        eq(simplify(1-ex(v0,T)),kappa*alpha)
        for B in Bs:
            eq(weight(V,B,J),0)
            eq(trace(out(V,B)),1)
            eq(V.H*out(V,B)*V,B)
        eq(weight(V,Bs[1],P)-weight(V,Bs[0],P),2*(c1-c0)*sigma*r)
        if r:
            false_budget=kappa*alpha/2
            yes(1-ex(v0,T)>false_budget)
        # Same-space orthonormal completion (not a new physical action).
        complements=Matrix.orthogonalize(*V.H.nullspace(),normalize=True)
        U=Matrix.hstack(V,*complements)
        eq(U.H*U,eye(9))
        eq(U*U.H,eye(9))
    print("Silent boundary: r =",r,"alpha =",alpha,"epsilon =",simplify(kappa*alpha))
# Full retention, active paired output, same signed contrast.
r=R(2,5); alpha=root(r)
v0=sqrt(alpha)*kron(z,n)+sqrt(1-alpha)*kron(x,n)
v1=sqrt(1-alpha)*kron(z,n)-sqrt(alpha)*kron(x,n)
V=Matrix.hstack(v0,v1)
eq(V.H*V,eye(2))
eq(1-ex(v0,T),0)
eq(weight(V,Bs[1],P)-weight(V,Bs[0],P),2*(c1-c0)*r)
lam=min(O[1:,1:].eigenvals().keys())
for B in Bs:
    j=weight(V,B,J)
    coeff=a-B[0,1]**2/b
    yes(j >= coeff*lam*kappa*alpha)
    yes(j>0)
print("Active full-tag-retaining J:",[weight(V,B,J) for B in Bs])
# Partial tag loss below exact threshold, direct bound check.
# Use a rational old tag h=(4z+3x)/5, v0 tag in pointer-z branch;
# the other branch remains n. Need some epsilon < kappa*alpha.
h=(4*z+3*x)/5
v0=sqrt(alpha)*kron(z,h)+sqrt(1-alpha)*kron(x,n)
v1=sqrt(1-alpha)*kron(z,h)-sqrt(alpha)*kron(x,n)
V=Matrix.hstack(v0,v1)
eq(V.H*V,eye(2))
epsilon=simplify(1-ex(v0,T))
yes(epsilon<kappa*alpha)
s=ex(v0,kron(proj(z),Q))
g=(sqrt(kappa*(alpha-epsilon))-sqrt((1-kappa)*epsilon))**2
yes(s>=g)
for B in Bs:
    coeff=a-B[0,1]**2/b
    yes(weight(V,B,J)>=coeff*lam*g)
    yes(weight(V,B,J)>0)
print("Below threshold: epsilon =",epsilon,"s =",s,"g =",simplify(g))
# Covariance under both tensor factor unitaries, including phase and permutation.
Up=Matrix.hstack(u,I*z,x)
Uo=Matrix.hstack(x,z,I*u)
W=kron(Up,Uo)
eq(W.H*W,eye(9))
Vr=W*V
for B in Bs:
    for E in (P,J,T):
        eq(weight(Vr,B,W*E*W.H),weight(V,B,E))
eq(1-ex(Vr[:,0],W*T*W.H),epsilon)
# Keep exact old raw marginal for both actual priors, but abandon column-tag retention.
# Orthogonal environmental flags make the logical +/- outputs locally incoherent.
e0,e1=eye(2).columnspace()
w0=kron(sqrt(a)*kron(x,n)+sqrt(b)*kron(z,z),e0)
w1=kron(sqrt(a)*kron(x,n)+sqrt(b)*kron(u,z),e1)
V=Matrix.hstack((w0+w1)/sqrt(2),(w0-w1)/sqrt(2))
eq(V.H*V,eye(2))
for B in Bs:
    eq(partial_old(out(V,B),2),F)
    eq(weight(V,B,kron(J,eye(2))),0)
    eq(V.H*out(V,B)*V,B)
delta=weight(V,Bs[1],kron(P,eye(2)))-weight(V,Bs[0],kron(P,eye(2)))
eq(delta,b*(c1-c0))
yes(delta!=0)
eq(1-ex(V[:,0],kron(T,eye(2))),b*kappa)
print("Old marginal stationary but silent: normalized contrast =",b/2,"tag loss =",b*kappa)
# Strict positivity premise control: a rank-one prior can be silent while full-rank is not.
p=kron(z,n); q=kron(x,z)
V=Matrix.hstack(sqrt(b)*p+sqrt(a)*q,sqrt(a)*p-sqrt(b)*q)
eq(V.H*V,eye(2))
v=Matrix([sqrt(a),-sqrt(b)])
Bpure=proj(v)
eq(Bpure.det(),0)
eq(weight(V,Bpure,J),0)
yes(weight(V,Bs[1],J)>0)
print("Rank-deficient control: one prior silent, other positive")
print("PASS:",checks,"exact counted checks; no RNG or numerical sweep")
