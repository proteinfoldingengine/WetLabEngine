"""Coordinator corroboration of separate [252] review claims; exact finite matrices."""
import sympy as s
Q=s.Rational; I=s.eye(3); e0,e1,e2=[I[:,i] for i in range(3)]
N=0
def ck(v):
    global N
    assert bool(v)
    N+=1
def eq(A,B):
    return (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)
# Independent 3-Kraus rank-two factor; row spaces differ although Gram agrees.
K=s.Matrix([[1,0,0],[0,1,0],[0,0,0]]) # factor; not a normalized channel by itself
V=s.Matrix([[Q(3,5),0,Q(4,5)],[0,1,0],[-Q(4,5),0,Q(3,5)]])
L=K*V
ck(K.rank()==L.rank()==2);ck(eq(K*K.H,L*L.H));ck(eq(V*V.H,I))
# Explicit two-logical-input isometry with gauge in unused third pointer.
A=s.Matrix([[1,0],[0,0],[0,0],[0,0],[0,1],[0,0]])
U=s.kronecker_product(V,s.eye(2)); B=U*A
ck(eq(A.H*A,s.eye(2)));ck(eq(B.H*B,s.eye(2)))
def choi(W):
    C=s.Matrix.hstack(*[s.Matrix([W[2*p+o,j] for o in range(2) for j in range(2)]) for p in range(3)])
    return C*C.H
ck(eq(choi(A),choi(B)))
# Same mixed input alone fails Choi equality.
Z=s.diag(1,-1); W=s.kronecker_product(e0,s.eye(2)); X=W*Z
ck(eq(W*W.H/2,X*X.H/2)); ck(not eq(choi(W),choi(X)))
# A genuine positive simple maximum, angular error sharp and bounded.
rho=s.diag(Q(7,10),Q(2,10),Q(1,10)); q=V.H*e0; t=1-abs(q[0])**2
err=s.simplify(rho[0,0]-(q.H*rho*q)[0]);ck(err==Q(3,5)*t);ck(err>=Q(1,2)*t)
P=e0*e0.H;D=q*q.H-P
ck(set(D.eigenvals())=={0,s.Rational(4,5),-s.Rational(4,5)})
# Exact source gaps from independent 2x2 characteristic polynomial.
for c,gap in [(-Q(1,7),Q(1,2)-s.sqrt(2)/7),(-s.sqrt(3)/7,Q(3,14))]:
    R=s.Matrix([[Q(9,14),c],[c,Q(5,14)]])
    ck(s.simplify((R-gap*s.eye(2)).det())==0);ck(gap>0);ck(s.trace(R)==1)
print('rank-two nonminimal Choi, mixed-input counterexample, maximum gap, projection spectrum, source gaps: PASS',N,'assertions')
