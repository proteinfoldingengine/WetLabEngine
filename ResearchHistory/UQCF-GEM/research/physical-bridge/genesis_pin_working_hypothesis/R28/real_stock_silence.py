"""Exact finite-algebra counterexample to real-prior stock calibration."""
import sympy as S
from itertools import combinations
Q=S.Rational
I=S.eye(3); E=S.eye(6); z,x,u=[I[:,i] for i in range(3)]
eta=1/S.sqrt(3); n=(z+x+u)/S.sqrt(3)
cnt=0
def simp(A): return A.applyfunc(S.simplify)
def eq(A,B):
    global cnt
    d=A-B
    assert (simp(d)==S.zeros(*d.shape) if isinstance(d,S.MatrixBase) else S.simplify(d)==0), (A,B)
    cnt+=1
def chk(p):
    global cnt
    assert bool(p)
    cnt+=1
def pr(v):return v*v.H
def pt(F):return S.Matrix(2,2,lambda i,j:S.trace(F[3*i:3*i+3,3*j:3*j+3]))
def kron(A,B):return S.kronecker_product(A,B)
# Direct reconstruction: orthonormal Hermitian basis, full coefficient
# map and physical stock projector contraction, independently of H formula.
basis=[I/S.sqrt(3),S.diag(1,-1,0)/S.sqrt(2),S.diag(1,1,-2)/S.sqrt(6)]
for i,j in combinations(range(3),2):
    h=I[:,i]*I[:,j].T
    basis.extend([(h+h.H)/S.sqrt(2),S.I*(h-h.H)/S.sqrt(2)])
ks=[S.sqrt(Q(8,3))*basis[0]]+[v/S.sqrt(24) for v in basis[1:]]
W=S.Matrix.hstack(*[S.Matrix([k[p,i] for k in ks]) for i in (1,2) for p in range(3)])
ts=[n]*3+[z]*3
V=S.Matrix.hstack(*[kron(W[:,i],ts[i]) for i in range(6)])
G=simp(V.H*V)
gExpected=S.diag(1,22,1,1,1,22)/24
gExpected[1,5]=gExpected[5,1]=7/(8*S.sqrt(3))
eq(G,gExpected);eq(pt(G),S.eye(2));chk(G.det().is_positive)
def direct(q):
    t=S.Matrix([S.simplify(S.trace(f.H*(6*pr(q)-I)/(3*S.sqrt(3)))) for f in basis])
    eq((t.H*t)[0],1)
    return simp(18*V.H*kron(pr(t),I)*V)
def formula(q):
    F=I+pr(q); phi=[F[p,i] for i in (1,2) for p in range(3)]
    return simp(S.Matrix(6,6,lambda i,j:S.conjugate(phi[i])*phi[j]*(1 if i//3==j//3 else eta)))
rays=[z,x,u]+[(a+b*c)/S.sqrt(2) for a,c in combinations((z,x,u),2) for b in (1,-1,S.I,-S.I)]
H=[direct(q) for q in rays]
for q,h in zip(rays,H):eq(h,formula(q))
gp=(1+S.I*S.sqrt(2))/S.sqrt(3); gm=S.conjugate(gp)
eq(gp*gm,1);eq(gp+gm,2*eta)
def candidate(p,q):
    return E[:,[4,1,0,5,2,3]]*S.diag(1,1,1,p,q,1)
M=candidate(gp,gm)
eq(M.H*M,E);eq(pt(M.H*G*M),S.eye(2));chk(S.simplify(abs(M.det())**2)==1)
# Two selected z columns both strictly in tag1, independently of B.
eq(M[:3,[0,3]],S.zeros(3,2))
X=S.Matrix([[0,1],[1,0]]); Y=S.Matrix([[0,S.I],[-S.I,0]])
R=[S.diag(1,0),S.diag(0,1),X,Y]
def pull(m,h):return simp(pt(m.H*h*m))
def scalar(m,h,B):return S.simplify(S.trace(h*m*kron(B,I)*m.H))
def J(m,B):
    N=m*kron(B,pr(z))*m.H
    return S.simplify(Q(17,108)*S.trace(G[:3,:3]*N[:3,:3]))
# Exact algebraic identity on all Hermitian inputs: conjugation of logical pullback.
for h in H:
    eq(pull(M,h),simp(S.conjugate(pt(h))))
    for B in R[:3]:eq(scalar(M,h,B),scalar(E,h,B))
for B in R:eq(J(M,B),0)
a,b=Q(9,14),Q(5,14)
B0=S.Matrix([[a,-S.sqrt(3)/7],[-S.sqrt(3)/7,b]])
B1=S.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])
for B in (B0,B1):
    chk(B.det().is_positive);eq(S.trace(B),1)
    for h in H:eq(scalar(M,h,B),scalar(E,h,B))
    eq(J(M,B),0);eq(J(E,B),Q(17,4032))
    chk(simp(M*kron(B,I)*M.H)!=kron(B,I))
# Faithful imaginary probe distinguishes the conjugated x/u contrast.
Bi=S.eye(2)/2+Y/4
chk(Bi.det().is_positive)
d=H[13]-H[14]
old=scalar(E,d,Bi); new=scalar(M,d,Bi)
eq(new,-old);chk(old!=0)
print("Imaginary probe distinguished: scaled x/u imaginary contrast original =",old,"alternate =",new)
# Direct phase controls: wrong compensation, no compensation; both still global Gram.
for bad in (candidate(1,1),candidate(gp,gp)):
    eq(bad.H*bad,E);eq(pt(bad.H*G*bad),S.eye(2));eq(J(bad,B0),0)
    chk(scalar(bad,H[11],B0)!=scalar(E,H[11],B0) or scalar(bad,H[13],B0)!=scalar(E,H[13],B0))
# Co-permute all supplied pointer indices (including z), effect and Gram tensors.
P=I[:,[1,2,0]]; T=S.diag(P,P); mp=T*M*T.H
eq(pt(mp.H*(T*G*T.H)*mp),S.eye(2))
for h in H:
    for B in (B0,B1):eq(scalar(mp,T*h*T.H,B),scalar(M,h,B))
Ns=mp*kron(B0,pr(P*z))*mp.H; Gs=T*G*T.H
eq(Q(17,108)*S.trace(Gs[:3,:3]*Ns[:3,:3]),0)
print("All 15 stock effects: exact conjugated pullback, identical on all real logical densities; both faithful inherited priors silent.")
print("Global isometry on ALL complex logical inputs, unitary monomial M; selected columns both tag1. Identity J=17/4032. Full visible equality fails.")
print("Wrong phase and no-phase controls rejected; co-permutation invariant; no stock equivalence on all complex priors.")
print(f"PASS {cnt} exact assertions; no physical occurrence or native reader derived.")

