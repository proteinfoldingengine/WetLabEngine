"""Exact author control suite, finite matrices, no random search.
Independent direct tensor calculations vs rank-two pointer spectral formula.
SymPy 1.14.0.  stdout is canonical JSON.
"""
import json
import sympy as s
I=s.I; R=s.Rational; sq=s.sqrt
z,x,u=[s.eye(3)[:,i] for i in range(3)]
one=s.eye(3); n=(z+x+u)/sq(3); n1=(z+x)/sq(2)
def clean(A):
    return A.applyfunc(s.simplify) if isinstance(A,s.MatrixBase) else s.simplify(A)
def eq(a,b):
    d=clean(a-b)
    assert d==(s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else 0),d
def pr(v): return v*v.H
def k(a,b): return s.kronecker_product(a,b)
P0=one-pr(z); P1=one-pr(n1); P2=one-pr(n)
L=P0*P2*P1*P0; C=L.H*L
eq((n.H*C*n)[0],R(17,108)); eq(C*z,s.zeros(3,1))
eq((n.H*P0*n)[0],R(2,3))
B=s.Matrix([[9,-sq(12)],[-sq(12),5]])/14
def ptr(a):
    return clean(s.Matrix(3,3,lambda i,j:sum(a[3*i+l,3*j+l] for l in range(3))))
def old(a):
    return clean(s.Matrix(3,3,lambda i,j:sum(a[3*l+i,3*l+j] for l in range(3))))
def state(q,b=B):
    eq((q.H*q)[0],1)
    K=(one+pr(q))/sq(2)
    a=K*x; v=K*u
    enc=s.Matrix.hstack(k(a,n),k(v,z))
    un=clean(enc*b*enc.H); D=clean(s.trace(un)); rho=clean(un/D)
    M=ptr(rho); S=s.Matrix.hstack(a,v)
    support=clean(S*(S.H*S).inv()*S.H)
    # Independent reduced-state formula.
    h=(z.H*n)[0]; expected=clean((b[0,0]*pr(a)+b[1,1]*pr(v)+h*(b[0,1]*a*v.H+b[1,0]*v*a.H))/D)
    eq(M,expected)
    eq(s.trace(rho),1); eq(s.trace(M),1); eq(M*support,M)
    return rho,M,support,a,v,D
def prob(r,eff=C):
    return clean(s.trace(k(pr(z),eff)*r))
def rotate(r,M,S,U):
    eq(U.H*U,one);eq(U*M*U.H,M)
    Z=k(U,one); out=clean(Z*r*Z.H)
    eq(ptr(out),ptr(r));eq(old(out),old(r))
    # Exact invertible global preservation (stronger than spectral check).
    eq(Z.H*out*Z,r)
    eq(s.trace(out*out),s.trace(r*r))
    return out
def calc(q,b=B):
    rho,M,S,a,v,D=state(q,b)
    d2=clean(2*s.trace(M*M)-1)
    assert d2>0
    F=clean((2*M-S)/sq(d2))
    eq(F*F,S);eq(F*M,M*F)
    U=clean(F+one-S)
    out=rotate(rho,M,S,U)
    Pp=clean((S+F)/2);Pm=clean((S-F)/2)
    eq(Pp*Pm,s.zeros(3));eq(Pp+Pm,S)
    eq(Pp*Pp,Pp);eq(Pm*Pm,Pm)
    # For the real/complex phases, compare tensor trace to the two spectral amplitudes,
    # including i and -i and a generic rational unit phase.
    A=clean((z.H*Pp*a)[0]);W=clean((z.H*Pm*a)[0])
    scale=clean(b[0,0]*R(17,108)/D)
    for phase in [1,-1,I,-I,R(3,5)+I*R(4,5)]:
        Uq=clean(Pp+phase*Pm+one-S)
        outq=rotate(rho,M,S,Uq)
        exp=clean(scale*(A+phase*W)*s.conjugate(A+phase*W))
        eq(prob(outq),exp)
        eq(prob(outq,P0)*R(17,72),exp)
    return (rho,M,S,D,clean(prob(rho)),clean(prob(out)),d2)
results={}
quiet=(u+z)/sq(2); focus=(x+z)/sq(2)
q=calc(quiet);f=calc(focus)
eq(q[3],R(43,56));eq(q[4],0);eq(q[5],R(136,26961));eq(q[6],R(209,1849))
eq(f[3],R(55,56));eq(f[4],R(17,1320));eq(f[5],R(17,1320)*R(245,277));eq(f[6],R(1385,3025))
# Verify intrinsic block coordinates directly.
v=(3*u+z)/sq(10)
V=s.Matrix.hstack(x,v)
eq(V.H*q[1]*V,s.Matrix([[18,-2*sq(10)],[-2*sq(10),25]])/43)
# Mixed block formula and sharp range for a quiet family with qx=0, qz*qu!=0.
# For any 2-by-2 Hermitian, (2M-I)^2=( (a-b)^2+4|c|^2 ) I.
a,b,c,d=s.symbols('a b c d',real=True); A=s.Matrix([[a,c+I*d],[c-I*d,b]])
eq((2*A-(a+b)*s.eye(2))**2,((a-b)**2+4*(c*c+d*d))*s.eye(2))
for label,ray in [('quiet_z',z),('quiet_xu',(x+u)/sq(2)),('quiet_zu_complex',(u+I*z)/sq(2)),('open_complex',(x+I*z)/sq(2)),('open_generic',(x+u+I*z)/sq(3))]:
    rr=calc(ray)
    if label in ('quiet_z','quiet_xu'):eq(rr[4],0);eq(rr[5],0)
    if label=='quiet_zu_complex':eq(rr[4],0);eq(rr[5],q[5])
    results[label]=[str(t) for t in rr[3:]]
# Remove original off-diagonal source association.
diag=s.diag(R(9,14),R(5,14))
rr=calc(quiet,diag);eq(rr[4],0);eq(rr[5],0)
# Degenerate pointer: all unitaries on support permitted even with incoherent source.
rd,Md,Sd,_,_,Dd=state(quiet,s.diag(R(5,7),R(2,7)))
eq(Md,Sd/2)
swap=clean(x*v.H+v*x.H+one-Sd)
od=rotate(rd,Md,Sd,swap)
eq(prob(rd),0);eq(prob(od),R(17,2160))
# A fixed pointer unitary preserving the full family cannot use this state-relative freedom.
# Coordinate quiet x,u on the same support have noncommuting reduced densities.
Mx=state(x)[1];Mu=state(u)[1]
assert clean(Mx*Mu-Mu*Mx)!=s.zeros(3)
eq(Mx*z,s.zeros(3,1));eq(Mu*z,s.zeros(3,1))
# The mixed z/u support then links the scalar phase on the x,u plane to z.
eq((one-pr(x)-pr(u))*q[2]*u,3*z/10)
# Unread alternative: averaging +/- reflection leaves identical marginals, halves the change.
U=clean((2*q[1]-q[2])/sq(q[6])+one-q[2])
rot=rotate(q[0],q[1],q[2],U)
mix=clean((q[0]+rot)/2)
eq(ptr(mix),ptr(q[0]));eq(old(mix),old(q[0]));eq(prob(mix),R(68,26961))
# Global flag dilation of this mixture is an isometry (two orthogonal flags).
W=s.Matrix.vstack(s.eye(9),k(U,one))/sq(2)
eq(W.H*W,s.eye(9))
# Common coordinate relabeling transports all state, reader and unitary together.
perm=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
P=k(perm,perm); r2=clean(P*rot*P.H)
eq(s.trace(k(perm*pr(z)*perm.H,perm*C*perm.H)*r2),prob(rot))
# Inconsistent unmatched association is rejected by an exact comparison even with all marginals equal.
assert prob(rot)!=prob(q[0])
# Product replacement, distinct baseline (not required for the unitary counterexample).
prod=k(ptr(q[0]),old(q[0]))
assert prob(prod)>0
results.update(quiet=[str(t) for t in q[3:]],focus=[str(t) for t in f[3:]],
    removed_coherence=[str(rr[4]),str(rr[5])],
    degenerate_quiet=str(prob(od)),unread_flagged_mixture=str(prob(mix)),
    product_quiet=str(prob(prod)),common_unitary_commutator=str(clean(Mx*Mu-Mu*Mx)),
    scope='conditional, fixed source/readers; no new native operation, no RNG')
print(json.dumps(results,sort_keys=True,indent=2))
