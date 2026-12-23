"""Deterministic exact checks of the full-rank globally isometric token-statistic family."""
import sympy as S
from itertools import combinations
Q=S.Rational
I=S.eye(3); z,x,u=[I[:,i] for i in range(3)]
n=(z+x+u)/S.sqrt(3)
count=0
def simp(A): return A.applyfunc(S.simplify)
def eq(A,B):
    global count
    r=A-B
    assert simp(r)==S.zeros(*r.shape) if isinstance(r,S.MatrixBase) else S.simplify(r)==0
    count+=1
def chk(p):
    global count
    assert bool(p); count+=1
def pr(v): return v*v.H
def partial(A): return S.Matrix(2,2,lambda i,j:S.trace(A[3*i:3*i+3,3*j:3*j+3]))
def kron(A,B): return S.kronecker_product(A,B)
basis=[I/S.sqrt(3),S.diag(1,-1,0)/S.sqrt(2),S.diag(1,1,-2)/S.sqrt(6)]
for i,j in combinations(range(3),2):
    h=I[:,i]*I[:,j].T
    basis.extend([(h+h.H)/S.sqrt(2),S.I*(h-h.H)/S.sqrt(2)])
ks=[S.sqrt(Q(8,3))*basis[0]]+[v/S.sqrt(24) for v in basis[1:]]
W=S.Matrix.hstack(*[S.Matrix([k[p,i] for k in ks]) for i in (1,2) for p in range(3)])
tags=[n]*3+[z]*3
V=S.Matrix.hstack(*[kron(W[:,i],tags[i]) for i in range(6)])
G=simp(V.H*V)
Gr=S.diag(Q(1,24),Q(22,24),Q(1,24),Q(1,24),Q(1,24),Q(22,24))
Gr[1,5]=Gr[5,1]=Q(7,8)/S.sqrt(3)
eq(G,Gr); eq(partial(G),S.eye(2)); chk(G.det().is_positive)
def H(q):
    t=S.Matrix([S.simplify(S.trace(f.H*(6*pr(q)-I)/(3*S.sqrt(3)))) for f in basis])
    eq((t.H*t)[0],1)
    C=kron(pr(t),I)
    return simp(18*V.H*C*V)
rays=[z,x,u]
F=[H(q) for q in rays]
for i,j in combinations(range(3),2):
    F.append(sum((H((rays[i]+p*rays[j])/S.sqrt(2)) for p in (1,-1,S.I,-S.I)),S.zeros(6))/4)
weights=[-Q(1009,45),Q(2,5),-Q(2,9),Q(28,9),Q(28,5),4]
Hs=simp(sum((f*w for f,w in zip(F,weights)),S.zeros(6)))
D=S.diag(Q(7,9),Q(5,9),1)
eq(Hs,S.diag(D,Q(9,5)*D))
a,b=Q(9,14),Q(5,14)
Bs=[S.Matrix([[a,-S.sqrt(3)/7],[-S.sqrt(3)/7,b]]),
    S.Matrix([[a,-Q(3,7)],[-Q(3,7),b]])]
for B in Bs:
    chk(B.det().is_positive); eq(S.trace(G*kron(B,I)),1)
def rotate(s):
    A=S.eye(6); A[0,0]=A[4,4]=S.sqrt(1-s)
    A[4,0]=S.sqrt(s); A[0,4]=-S.sqrt(s)
    return A
def scale(s):
    return S.diag(1,S.sqrt(1+2*s/193),S.sqrt(1-44*s/193),
                  S.sqrt(1+44*s/261),1,S.sqrt(1-2*s/261))
def T(A,B): return S.simplify(S.trace(Hs*A*kron(B,I)*A.H))
def J(A,B):
    N=A*kron(B,pr(z))*A.H
    return S.simplify(Q(17,108)*S.trace(G[:3,:3]*N[:3,:3]))
eq(partial(Hs),S.diag(Q(7,3),Q(21,5)))
P=S.eye(6)[:,[2,0,1,5,3,4]]
for ss in [Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)]:
    U=rotate(ss); C=scale(ss); M=U*C
    eq(U.H*U,S.eye(6)); eq(U.H*G*U,G)
    eq(partial(M.H*G*M),S.eye(2)); chk(S.simplify(M.det()).is_positive)
    eq(partial(M.H*Hs*M),partial(Hs))
    eq(partial((P*M*P.H).H*(P*G*P.H)*(P*M*P.H)),S.eye(2))
    eq(partial((P*M*P.H).H*(P*Hs*P.H)*(P*M*P.H)),partial(Hs))
    for B in Bs:
        N=simp(M*kron(B,I)*M.H)
        eq(S.trace(G*N),1)
        eq(T(M,B),3); eq(J(M,B),Q(17,4032)*(1-ss))
        eq(S.trace(F[0]*(N-kron(B,I)))/18,(a*2/193-b*2/261)*ss/18)
        if ss==0: eq(N,kron(B,I))
        else: chk(N!=kron(B,I))
    if ss>0:
        chk(partial(U.H*Hs*U)!=partial(Hs))
    print(f"s={ss}: T(all priors) pullback unchanged; J(B0,B1)={J(M,Bs[0])}; normalized full rank.")
# Symbolic scalar coefficients: exact all s (including endpoints).
t=S.symbols('s',real=True)
w1=1+2*t/193;w2=1-44*t/193;w3=1+44*t/261;w5=1-2*t/261
eq(1+22*w1+w2,24);eq(w3+1+22*w5,24)
eq(Q(7,9)*(1-t)+t+Q(5,9)*w1+w2,Q(7,3))
eq(Q(7,5)*w3+(1-t)+Q(7,9)*t+Q(9,5)*w5,Q(21,5))
chk((1-Q(44,193)).is_positive);chk((1-Q(2,261)).is_positive)
print(f"PASS {count} exact assertions; five deterministic parameter values and symbolic scalar identities.")
print("First full equality fails for s>0 (stock z differs); same signed statistic alone for every prior permits complete silence.")
print("No native occurrence, cut derivation, new supplied physical coupling, or empirical claim.")
