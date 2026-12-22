"""Exact record-local affine relative-scalar certificate; no sampling."""
import sympy as s
Q=s.Rational; I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
K=0
def ck(v):
    global K
    assert bool(v);K+=1
def simp(M):return M.applyfunc(s.simplify)
def eq(A,B):return simp(A-B)==s.zeros(*A.shape)
def kron(*v):return s.kronecker_product(*v)
def pr(v):return v*v.H
n=(z+x+u)/s.sqrt(3)
basis=[I/s.sqrt(3),s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6)]
for i,j in ((0,1),(0,2),(1,2)):
    H=I[:,i]*I[:,j].T
    basis.extend([(H+H.H)/s.sqrt(2),s.I*(H-H.H)/s.sqrt(2)])
ks=[s.sqrt(Q(8,3))*basis[0]]+[v/s.sqrt(24) for v in basis[1:]]
R=s.Matrix.hstack(*[s.Matrix([k[p,i] for k in ks]) for i in (1,2) for p in range(3)])
D=simp(R.H*R)
v=s.eye(6)[:,1]+s.eye(6)[:,5] # x input x pointer, u input u pointer
ck(eq(D,s.eye(6)/24+Q(7,8)*pr(v)))
ck(D.det()>0);ck(D.eigenvals()=={Q(1,24):5,Q(43,24):1})
tags=[n]*3+[z]*3
V=s.Matrix.hstack(*[kron(R[:,i],tags[i]) for i in range(6)])
G=simp(V.H*V)
O=s.Matrix(6,6,lambda i,j:(tags[i].H*tags[j])[0])
ck(eq(G,D.multiply_elementwise(O)))
a,b=Q(9,14),Q(5,14);c0=-s.sqrt(3)/7;c1=-Q(3,7)
B0=s.Matrix([[a,c0],[c0,b]]);B1=s.Matrix([[a,c1],[c1,b]])
k=1/(2*(1-c0/s.sqrt(a*b)))
w=s.Matrix([1/s.sqrt(a),-1/s.sqrt(b)])
A=simp(k*pr(w));A6=kron(A,I)
lam=s.simplify((1-c1/s.sqrt(a*b))/(1-c0/s.sqrt(a*b)))
other=s.simplify((1+c1/s.sqrt(a*b))/(1+c0/s.sqrt(a*b)))
ck(lam>other);ck(s.simplify(s.trace(A*B0))==1);ck(s.simplify(s.trace(A*B1)-lam)==0)
Adec=simp(s.Matrix(6,6,lambda i,j:A6[i,j]/O[i,j]))
ck(eq(Adec.multiply_elementwise(O),A6))
ck(s.simplify(Adec.extract([0,3],[0,3]).det())<0)
ck(s.simplify(A[0,0]-A[1,1])!=0)
# X = R D^-1 Adec D^-1 R†; finite full record Hermitian form.
Di=simp(D.inv());X=simp(R*Di*Adec*Di*R.H)
ck(eq(X,X.H));ck(eq(R.H*X*R,Adec))
ck(eq(V.H*kron(X,I)*V,A6))
# ||Adec|| <= maximum absolute row sum < 4, ||R^+||^2 =24.
for i in range(6):
    ck(s.simplify(4-sum(abs(Adec[i,j]) for j in range(6))).is_positive)
# Hence ||X||<96, F=(I+X/96)/2 strictly between 0 and I by proof.
F=(s.eye(9)+X/96)/2
ck(eq(V.H*kron(F,I)*V,G/2+A6/192))
# Original old marginal: trace over record, cross overlap only p!=q.
def old(B):return simp(sum((B[i//3,j//3]*D[j,i]*tags[i]*tags[j].H for i in range(6) for j in range(6) if i%3==j%3),s.zeros(3)))
ck(eq(old(B0),a*pr(n)+b*pr(z)));ck(eq(old(B1),old(B0)))
ck(s.simplify(s.trace(A6*kron(B1-B0,I))-3*(lam-1))==0)
ck(s.simplify(s.trace((G/2+A6/192)*kron(B1-B0,I))-3*(lam-1)/192)==0)
# Inherited selected record token effects. K_q Hermitian, so opposite
# slots (input x,pointer u) and (input u,pointer x) have equal squared norms.
for q in [z,x,u,(x+u)/s.sqrt(2),(x+s.I*u)/s.sqrt(2),(z+x+u)/s.sqrt(3)]:
    tok=s.Matrix([s.simplify(s.trace(f.H*(6*pr(q)-I)/(3*s.sqrt(3)))) for f in basis])
    r=simp(tok.H*R)
    H=simp((r.H*r).multiply_elementwise(O))
    ck(s.simplify(H[2,2]-H[4,4])==0)
    ck(eq(simp(3*sum((s.conjugate(tok[i])*ks[i] for i in range(9)),s.zeros(3))),(I+pr(q))/s.sqrt(2)))
ck(G[2,2]==G[4,4]);ck(s.simplify(A6[2,2]-A6[4,4])!=0)
# Co-permute pointer coordinates and effect compression.
S=kron(s.eye(2),s.eye(3)[:,[2,0,1]])
ck(eq((V*S).H*kron(F,I)*(V*S),S.H*(G/2+A6/192)*S))
# Orthogonal tags reject off-diagonal record-only representation;
# repeated prior makes delta zero and scalar definition degenerates.
ck(s.simplify(A6[0,3])!=0);ck(s.simplify((1-c0/s.sqrt(a*b))/(1-c0/s.sqrt(a*b))-(1+c0/s.sqrt(a*b))/(1+c0/s.sqrt(a*b)))==0)
print('PASS',K,'exact assertions; record Gram min 1/24; old marginal blind; token span obstruction; affine record effect scale 1/192.')
print('No native occurrence; existing token family does not implement the scalar as a linear expectation on this support.')
