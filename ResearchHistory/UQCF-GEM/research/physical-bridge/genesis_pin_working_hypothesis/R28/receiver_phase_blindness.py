"""Exact finite-QM controls for PR365 record phase (no random draws)."""
import sympy as s
from sympy import Matrix, eye, sqrt, I, Rational as R, kronecker_product as k

def simp(A):
    return A.applyfunc(s.simplify) if isinstance(A,s.MatrixBase) else s.simplify(A)
def eq(A,B):
    assert simp(A-B)==(s.zeros(*A.shape) if isinstance(A,s.MatrixBase) else 0)
def p(a): return a*a.H
def tr(A): return simp(s.trace(A))
def old(A): return simp(sum((A[3*j:3*j+3,3*j:3*j+3] for j in range(3)),s.zeros(3)))
def D(A):
    vals=A.eigenvals()
    return simp(sum(abs(s.simplify(v))*m for v,m in vals.items())/2)
def outcome(F,A): return tr(F*A)/3

z,x,u=[eye(3)[:,i] for i in range(3)]
a=(z+x)/sqrt(2); b=(z+x+u)/sqrt(3)
d=(x+u)/sqrt(2); h=(x-u)/sqrt(2)
v=Matrix([sqrt(3),sqrt(2),sqrt(6)])/sqrt(11)
C=Matrix.hstack(k(z,a),k(x,b),k(u,z))
Q=eye(3)-p(v)
L=Matrix.hstack(C[:,1],C[:,2])
M=Matrix([[9,-2*sqrt(3)],[-2*sqrt(3),5]])/14
prec=simp(C*Q*C.H/2)
P=k(p(x)+p(u),eye(3))
eq(tr(P*prec),R(7,11)); eq(simp(P*prec*P/R(7,11)),L*M*L.H)
assert M.det()==R(33,196)
J=Matrix([[0,-I],[I,0]])
# Matched phase inputs; their unprojected logical preimages lie on C(v-perp).
psi=[L*Matrix([1,sgn*I])/sqrt(2) for sgn in [1,-1]]
for si,sgn in enumerate([1,-1]):
    yy=Matrix([0,1,sgn*I])/sqrt(2)
    yy[0]=simp(-(v[1]*yy[1]+v[2]*yy[2])/v[0])
    eq((v.H*yy)[0],0)
    if si==0: prep=simp(1/(yy.H*yy)[0])
    else: eq(simp(1/(yy.H*yy)[0]),prep)
    eq(P*C*yy,psi[si])
eq(prep,R(3,7))
A,B=map(p,psi); delta=simp(A-B)
eq(delta,simp(L*J*L.H)); eq(D(delta),1); eq(old(delta),s.zeros(3))
def unread(A): return simp(R(7,8)*A+k(eye(3),old(A))/24)
WA,WB=map(unread,[A,B]); diff=simp(WA-WB)
eq(diff,R(7,8)*delta); eq(D(diff),R(7,8))
# Forced bright projector from the four PR365 silence tests.
F=k(p(z),p(u))+k(p(x)+p(u),p(h))
eq(F*F,F); eq(tr(F),3); eq(F*C,s.zeros(9,3))
for q in [x,d,(u+z)/sqrt(2)]:
    K=k((eye(3)+p(q))/sqrt(2),eye(3))
    eq(F*K*L,s.zeros(9,2))
eq(outcome(F,WA),R(1,432)); eq(outcome(F,WB),R(1,432))
eq(outcome(F,prec),0); eq(outcome(F,L*M*L.H),0)
# The generalized bound is tight in the positive-effect class, trace not imposed.
root=14/sqrt(33)
eq((J-root*M).det(),0); eq((J+root*M).det(),0)
for sign in [1,-1]:
    r=(J-sign*root*M).nullspace()[0]; r=simp(r/sqrt((r.H*r)[0]))
    effect=simp(L*p(r)*L.H)
    eq(effect*effect,effect); eq(tr(effect),1)
    eq(outcome(effect,diff),sign*R(7,8)*root*outcome(effect,L*M*L.H))
# A unitary passing all four controls and preserving all three transfers.
Uz=z*a.H+x*((z-x)/sqrt(2)).H+u*u.H
Ux=z*b.H+x*((sqrt(2)*z-d)/sqrt(3)).H+u*h.H
Uu=z*z.H+x*d.H+u*h.H
U=simp(s.diag(Uz,Ux,Uu))
bright=k(eye(3),p(u))
eq(U.H*U,eye(9)); eq(U.H*bright*U,F)
eq(U*C,Matrix.hstack(k(z,z),k(x,z),k(u,z)))
eq(old(U*diff*U.H),s.zeros(3))
# Premise removal: retain the exact logical isometry but not each C column.
dv=simp(k(eye(3),z).H*U*delta*C*v) # Delta v in pointer coordinates
r=simp(dv/(I*sqrt(R(8,11))))
eq((v.H*r)[0],0); eq((r.H*r)[0],1)
g=k(v,z); j=k(r,x)
V=simp(eye(9)-p(g)-p(j)+j*g.H+g*j.H)
eq(V.H*V,eye(9)); eq(V.H*bright*V,bright)
eq(V*U*C*Q,U*C*Q)
eq(F,(V*U).H*bright*(V*U))
newold=old(V*U*diff*U.H*V.H)
eq(D(newold),R(7,8)*sqrt(R(8,11)))
# Identity/no-reader calibration removal: actual phase signal possible, nonzero baseline.
E=p(psi[0])
eq(outcome(E,L*M*L.H),R(1,6)); eq(outcome(E,diff),R(7,24))
# Reference covariance for arbitrary shared permutation and diagonal phase.
perm=eye(3)[:,[2,0,1]]
W=k(perm*s.diag(1,I,-1),perm)
eq(outcome(W*F*W.H,W*WA*W.H),R(1,432))
eq(outcome(W*F*W.H,W*WB*W.H),R(1,432))
print("PR365 phase specimen, deterministic exact SymPy")
print("prepared orthogonal phases; equal preselection probability =",prep)
print("original full-rank no-writer matrix =",M.tolist(),"; det =",M.det())
print("unread global-pair trace distance =",D(diff))
print("four-silence K2 probabilities =",outcome(F,WA),outcome(F,WB))
print("sharp no-writer leakage multiplier =",simp(R(7,8)*root))
print("full column retention old-carrier trace distance = 0")
print("logical-plane-only old-carrier trace distance =",D(newold))
print("removed-silence countermodel baseline =",outcome(E,L*M*L.H),"; contrast =",outcome(E,diff))
print("exact projector, calibration, unitary, sharpness and covariance controls PASS")
