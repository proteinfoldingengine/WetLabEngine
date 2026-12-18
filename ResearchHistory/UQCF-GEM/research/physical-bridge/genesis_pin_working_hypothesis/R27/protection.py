"""Exact sector checks. Coordinates S,A,B. No time parameter."""
from sympy import Matrix, eye, diag, sqrt, Rational as R, I, simplify, trace
one=eye(3)
s,a,b=[one[:,j] for j in range(3)]
u,v,w=R(8,9),R(1,24),R(5,72)
p=Matrix([sqrt(u),sqrt(v),sqrt(w)])
def proj(q):return q*q.H
S,A,B,P=map(proj,[s,a,b,p])
M=P+S
sigma=M/2
def zero(X):assert X.applyfunc(simplify)==0*X
def commdim(ops):
    cols=[]
    for i in range(3):
        for j in range(3):
            H=one[:,i]*one[j,:]
            cols.append(Matrix.vstack(*[(H*z-z*H).reshape(9,1) for z in ops]))
    return 9-Matrix.hstack(*cols).rank()
roles=[S,A,B,P]
# Unlabelled Hilbert-Schmidt overlap signatures, including self.
sigs=[frozenset(simplify(trace(x*y)) for y in roles) for x in roles]
assert len(set(sigs))==4
assert commdim(roles)==1 and commdim([P,A])==2
D=diag(1,I,1)
turns=[]
for j,k in [(0,1),(1,2),(2,0)]:
    U=eye(3)
    U[j,j]=U[k,k]=0
    U[k,j]=1
    U[j,k]=-1
    T=D*U*D.H
    turns.append(T)
    zero(T.H*T-one)
    out=T*sigma*T.H
    assert simplify(trace(M*(sigma-out))).is_positive
    zero((T.H*T)*p-p)
assert commdim(turns)==1
# Eigenvectors are real. Diagonal entries below exclude any phase freedom
# except signs. Off-diagonal entries force those signs to agree.
vec=[(s+p)/sqrt(2*(1+sqrt(u))),(s-p)/sqrt(2*(1-sqrt(u))),
     (sqrt(w)*a-sqrt(v)*b)/sqrt(v+w)]
Q=Matrix.hstack(*vec)
zero(Q.H*Q-one)
zero(Q.H*sigma*Q-diag((1+sqrt(u))/2,(1-sqrt(u))/2,0))
G=(Q.T*(one-2*A)*Q).applyfunc(simplify)
assert all(x.is_zero is False for x in G)
print('Diagonal of preserved bilinear form in state basis',G.diagonal())
# Plane fixed by exact preservation of P and A, not by the test group.
N=proj(p.cross(a)/sqrt(1-v))
zero(P*N);zero(A*N)
assert any((T*N*T.H-N).applyfunc(simplify)!=0*N for T in turns)
print('PASS: four distinct roles; fixed-pair commutant 2; fixed-all and rotation commutants 1')
