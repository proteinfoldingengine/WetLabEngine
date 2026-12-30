"""Exact deterministic controls for the mixed rank (2,1) orientation theorem.

The polynomial checker covers rational-coefficient instances; the proof
covers arbitrary exact complex data with real signs and algebraic decision
when coefficients are real algebraic. No experimental or stochastic data.
"""
import sympy as s

I = s.I
R = s.Rational
eta = 1/s.sqrt(3)
d0 = s.diag(R(9,14), R(5,14))
sx = s.Matrix([[0,1],[1,0]])
priors = [s.Matrix([[R(9,14),-s.sqrt(3)/7],[-s.sqrt(3)/7,R(5,14)]]),
          s.Matrix([[R(9,14),-R(3,7)],[-R(3,7),R(5,14)]])]
Q = [s.eye(2), I*sx, s.Matrix([[0,1],[-1,0]]), I*s.diag(1,-1)]
t = s.Symbol("t", real=True)
count = 0

def check(condition, msg):
    global count
    assert condition, msg
    count += 1

def eq(A,B):
    if isinstance(A,s.MatrixBase):
        return all(s.simplify(v)==0 for v in A-B)
    return s.simplify(A-B)==0

def simp(A):
    return A.applyfunc(s.simplify)

def means(X,Y, Bs):
    return s.Matrix([s.re(s.trace(B*X.H*Y)).simplify() for B in Bs])

def coeff(X,Y0,V,F,Bs):
    Z = s.Matrix([[s.trace(B*X.H*V*q*F).simplify() for q in Q] for B in Bs])
    return Z.applyfunc(lambda z:s.re(z).simplify()),Z.applyfunc(lambda z:s.im(z).simplify()),-means(X,Y0,Bs)

def gram(A,B,d,h):
    N=A-h*B
    return simp(N*N.T-(1+h*h)*d*d.T)

def minors(G):
    return [s.expand(G[0,0]),s.expand(G[1,1]),s.expand(G.det())]

def nonnegative(v):
    v=s.simplify(v)
    if v.is_nonnegative is not None:
        return bool(v.is_nonnegative)
    n=s.polys.numberfields.to_number_field(v)
    if n.is_nonnegative is None:
        raise ValueError("undecided algebraic sign")
    return bool(n.is_nonnegative)

def feasible_rational(A,B,d):
    """All real projective phases, exact on tested rational polynomial domain."""
    inf=simp(B*B.T-d*d.T)
    if all(nonnegative(v) for v in minors(inf)):
        return True
    ps=[s.Poly(p,t,domain=s.QQ) for p in minors(gram(A,B,d,t))]
    product=s.Poly(1,t,domain=s.QQ)
    for p in ps:
        if p.degree()>0:
            product*=p
    roots=product.sqf_part().real_roots()
    # Each sign is constant on an open interval between distinct roots.
    samples=[s.Integer(0)] if not roots else ([roots[0]-1]+roots+
        [(a+b)/2 for a,b in zip(roots,roots[1:])]+[roots[-1]+1])
    return any(all(nonnegative(p.eval(z)) for p in ps) for z in samples)

def lift(A,B,d,cost,sint):
    M=simp(cost*A-sint*B)
    G=simp(M*M.T-d*d.T)
    if not all(nonnegative(v) for v in minors(G)): return None
    q0=simp(M.pinv()*d)
    check(eq(M*q0,d),"support after PSD test")
    ns=M.nullspace()
    h=ns[0]/s.sqrt((ns[0].T*ns[0])[0])
    q=simp(q0+s.sqrt(1-(q0.T*q0)[0])*h)
    check(eq((q.T*q)[0],1),"unit sphere lift")
    check(eq(M*q,d),"lift exact means")
    return simp((cost+I*sint)*sum((q[j]*Q[j] for j in range(4)),s.zeros(2)))

def verify_direct(C,E,K,H,T,X,Y,F,V,W,Bs):
    check(eq(C.H*X,T),"split")
    check(eq(C.H*X+Y.H*E,K),"signed target")
    check(eq(X.H*X+Y.H*Y,H),"Gram")
    check(eq(W.H*W,s.eye(2)),"unitary")
    check(eq((V*W*F).H*(V*W*F),F.H*F),"residual Gram")
    check(eq(means(X,Y,Bs),s.zeros(2,1)),"actual cross means")
    check(eq(means(X,Y,priors),s.zeros(2,1)),"actual faithful prior means")

q=s.symbols("q0:4",real=True)
W0=sum((qj*Qj for qj,Qj in zip(q,Q)),s.zeros(2))
norm=sum(qj*qj for qj in q)
check(eq(W0.H*W0,norm*s.eye(2)),"quaternion Gram identity")
check(eq(W0.det(),norm),"quaternion determinant")
for i in range(4):
    for j in range(4):
        check(eq(s.re(s.trace(Q[i].H*Q[j])),2 if i==j else 0),"real basis orthogonality")

# The actual target and faithful priors, but synthetic C,E, not calibrated anchors.
C=s.Matrix([[1,0],[0,1],[0,0]])
E=s.Matrix([[1,1],[0,0],[0,0]])
V=s.Matrix([[0,0],[1,0],[0,1]])
K=s.Matrix([[0,0],[2*eta,0]])
Z=s.Matrix([[1,1],[0,0]])
T=K-Z
X=C*T; Y0=E*(E.H*E).pinv()*Z.H
check(C.rank()==2 and E.rank()==1,"mixed ranks")
check(eq(Y0,s.Matrix([[1,0],[0,0],[0,0]])),"least Gram solution")
check(eq(Y0.H*E,Z),"support")
check(eq(V.H*E,s.zeros(2)) and eq(V.H*V,s.eye(2)),"residual frame")
check(eq(C.H*X+Y0.H*E,K),"fixed split")
check(eq(means(X,Y0,[d0,sx]),s.Matrix([-R(9,14),-1])),"nonzero baseline target")

# Full-rank positive: direct residual construction independently solves the original equations.
F=s.sqrt(R(3,2))*s.eye(2)
W=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
Y=Y0+V*W*F; H=simp(X.H*X+Y0.H*Y0+F.H*F)
verify_direct(C,E,K,H,T,X,Y,F,V,W,[d0,sx])
A,B,d=coeff(X,Y0,V,F,[d0,sx])
check(feasible_rational(A,B,d),"projective polynomial accepts explicit nonzero target")
W2=lift(A,B,d,0,1)
check(W2 is not None,"infinity phase lift")
verify_direct(C,E,K,H,T,X,Y0+V*W2*F,F,V,W2,[d0,sx])
# At a specific complex quaternion, verify coefficient formula directly (not via output solve).
for c0,s0 in [(1,0),(0,1),(R(3,5),R(4,5)),(R(5,13),-R(12,13))]:
    qvec=s.Matrix([R(1,2),-R(1,2),R(1,2),R(1,2)])
    W3=(c0+I*s0)*sum((qj*Qj for qj,Qj in zip(qvec,Q)),s.zeros(2))
    check(eq(means(X,Y0+V*W3*F,[d0,sx]),(c0*A-s0*B)*qvec-d),"direct complex row means")
# Change residual frame, and common pointer permutation; check original solution and criterion.
J=s.Matrix([[0,I],[1,0]])
Vj=V*J
Wj=J.H*W
check(eq(Vj*Wj*F,V*W*F),"frame rotation")
Aj,Bj,dj=coeff(X,Y0,Vj,F,[d0,sx])
check(feasible_rational(Aj,Bj,dj),"frame invariance")
P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
Ap,Bp,dp=coeff(P*X,P*Y0,P*V,F,[d0,sx])
check(eq(Ap,A) and eq(Bp,B) and eq(dp,d),"pointer permutation")
L=s.Matrix([[0,1],[1,0]])
Al,Bl,dl=coeff(X*L,Y0*L,V,L.H*F*L,[L.H*d0*L,L.H*sx*L])
check(feasible_rational(Al,Bl,dl),"consistent logical relabel")

# Rank-one residual: direct factor and Gram square-root, actual target.
F1=s.sqrt(6)/4*s.ones(2)
W1=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
Y1=Y0+V*W1*F1; H1=simp(X.H*X+Y0.H*Y0+F1.H*F1)
check(F1.rank()==1,"rank one")
verify_direct(C,E,K,H1,T,X,Y1,F1,V,W1,[d0,sx])
A1,B1,d1=coeff(X,Y0,V,F1,[d0,sx])
check(feasible_rational(A1,B1,d1),"rank-one criterion")
W1lift=lift(A1,B1,d1,0,1)
check(W1lift is not None,"rank-one lift")
verify_direct(C,E,K,H1,T,X,Y0+V*W1lift*F1,F1,V,W1lift,[d0,sx])

# Adverse: support, PSD residual and dimension all pass, both means cannot.
Fsmall=s.eye(2)/10
Hs=simp(X.H*X+Y0.H*Y0+Fsmall.H*Fsmall)
check(eq(Hs-X.H*X-Y0.H*Y0,s.eye(2)/100),"positive Gram relaxation")
As,Bs,ds=coeff(X,Y0,V,Fsmall,[d0,sx])
Gs=gram(As,Bs,ds,t)
check(s.Poly(Gs[0,0],t).degree()==2,"quadratic diagonal")
check(all(v<0 for v in s.Poly(Gs[0,0],t).all_coeffs() if v!=0),"all-phase negative diagonal")
check(not feasible_rational(As,Bs,ds),"reject reduced-feasible split")
check(2*eta*R(9,14)/10<R(9,14),"independent Cauchy adverse bound")
check(not eq(means(X,Y0+V*Fsmall,[d0,sx]),s.zeros(2,1)),"explicit silent-stock failure")

# Zero residual and zero target: both degeneracies, no inverse assumption.
Fz=s.zeros(2)
Az,Bz,dz=coeff(X,Y0,V,Fz,[d0,sx])
check(not feasible_rational(Az,Bz,dz),"zero residual nonzero target")
Xz=C*K;Yz=s.zeros(3,2)
Az,Bz,dz=coeff(Xz,Yz,V,Fz,[d0,sx])
check(feasible_rational(Az,Bz,dz),"zero residual zero target")
verify_direct(C,E,K,Xz.H*Xz,K,Xz,Yz,Fz,V,s.eye(2),[d0,sx])

# Abstract coefficient tests: singular map, truth at isolated finite phase,
# exact root boundary (t=0), wrong target and norm, nontrivial open interval.
AA=s.Matrix([[1,0,0,0],[0,0,0,0]]); BB=s.zeros(2,4)
check(feasible_rational(AA,BB,s.Matrix([1,0])),"isolated phase at t=0")
check(not feasible_rational(AA,BB,s.Matrix([0,1])),"wrong range")
check(not feasible_rational(AA,BB,s.Matrix([2,0])),"wrong norm")
check(feasible_rational(AA,BB,s.Matrix([R(1,2),0])),"open interval")
UU=lift(AA,BB,s.Matrix([1,0]),1,0)
check(UU is not None and eq(UU.H*UU,s.eye(2)),"least-norm boundary")
check(lift(AA,BB,s.Matrix([2,0]),1,0) is None,"lift rejects wrong norm")
# Full-rank affine target requiring non-cardinal t; then exact isolated phases.
AA=s.Matrix([[1,0,0,0],[0,0,0,0]])
BB=s.Matrix([[0,0,0,0],[0,1,0,0]])
d=s.Matrix([s.Rational(1,2),s.Rational(1,2)])
check(feasible_rational(AA,BB,d),"noncardinal finite phase")
check(not all(nonnegative(v) for v in minors(AA*AA.T-d*d.T)),"zero phase fails")
check(not all(nonnegative(v) for v in minors(BB*BB.T-d*d.T)),"infinity phase fails")
check(lift(AA,BB,d,1/s.sqrt(2),1/s.sqrt(2)) is not None,"noncardinal constructive phase")
check(eq(gram(AA,BB,d,t).det(),-(t*t-1)**2/4),"isolated phases determinant")
check(feasible_rational(AA,BB,d),"isolated noncardinal algebraic roots")
check(lift(AA,BB,d,1/s.sqrt(2),1/s.sqrt(2)) is not None,"isolated phase constructive lift")
dbig=s.Matrix([1/s.sqrt(2),1/s.sqrt(2)])
check(eq(gram(AA,BB,dbig,t).det(),-(1+t**4)/2),"larger target determinant always negative")
check(not feasible_rational(AA,BB,dbig),"larger target impossible")
print("rank-(2,1) fixed-split orientation: exact deterministic assertions",count)
print("Positive full/rank-one residuals and both faithful cross stocks: PASS")
print("Reduced-feasible small residual and zero residual nonzero target: REJECT")
print("Frame/permutation/relabel, singular map, isolated phase, noncardinal phase: PASS")
print("Abstract kernels only; no full calibrated silent completion or exclusion.")

