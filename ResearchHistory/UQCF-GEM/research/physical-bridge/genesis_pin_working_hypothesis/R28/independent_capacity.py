"""Independent inputs vs occupied support, SymPy. Setup adapted from [227]."""
import sympy as s
r=s.sqrt
R=s.Rational
def clean(A): return A.applyfunc(s.simplify)
def eq(A,B):
    if isinstance(A,s.MatrixBase):assert clean(A-B)==s.zeros(*A.shape)
    else: assert s.simplify(A-B)==0
P=lambda x:x*x.H
unit=lambda x:x/r((x.H*x)[0])
k=s.kronecker_product
I=s.eye(3)
z,x,u=I.columnspace()
a,b=unit(z+x),unit(z+x+u)
tags=[a,b,z]
G=s.Matrix.hstack(*tags).H*s.Matrix.hstack(*tags)
eq(G.det(),R(1,6))
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=unit(s.Matrix([r(2),-r(3),0]))
U=s.Matrix.hstack(v,n.cross(v))
eq(U.H*U,s.eye(2));eq(U*U.H,I-P(n))
assert all(U.extract(ij,[0,1]).det()!=0 for ij in [[0,1],[1,2],[0,2]])
# U is the archived encoding up to a logical change of basis.
Q=I-P(z)
W=s.Matrix.vstack(a.H*Q,b.H*(I-P(a))*Q,z.H*(I-P(b))*(I-P(a))*Q)*s.Matrix.hstack(x,u)
eq(W*(W.H*W).inv()*W.H,U*U.H)
pauli=[s.diag(1,-1),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]])]
V=[sum((c*M for c,M in zip(t,pauli)),s.zeros(2)) for t in tags]

T=s.Matrix.hstack(*tags)
def check(A):assert all(s.expand(v)==0 for v in A)
assert all(g!=0 for g in G)
F=[P(U.H[:,i]) for i in range(3)]
assert s.Matrix.hstack(*[m.reshape(4,1) for m in F]).rank()==3
for j in range(2):
    for l in range(2):
        A=s.eye(2)[:,j]*s.eye(2)[:,l].H
        B=U*A*U.H
        D=B.multiply_elementwise(G)
        eq(U.H*D.multiply_elementwise(G.applyfunc(lambda g:1/g))*U,A)
print('pointer injective on 4 units; label effect rank 3')
q=s.Matrix([1,-1-r(2),r(2)+r(3)])
N=s.expand(q.dot(q))
eq(T.H*q,s.Matrix([-1,1,1]))
assert N>2
i,j,h=q
K=s.Matrix([[0,-h,j],[h,0,-i],[-j,i,0]])
L=q*q.T-I+r(N-2)*K
check(L.T*L-(N-1)**2*I)
check((L*T).T*(L*T)-(N-1)**2*G)
cross=T.T*L*T
check(cross.diagonal())
assert T.rank()==3 # L invertible by checked scaled orthogonality
A=s.Matrix.vstack(*[T[:,i]*U[i,:] for i in range(3)])
D=s.Matrix.vstack(*[(L*T)[:,i]*U[i,:] for i in range(3)])
eq(A.H*A,s.eye(2))
eq(A.H*D,s.zeros(2))
eq(D.H*D,(N-1)**2*s.eye(2))
print('classical bit d=3: equal tag Gram, orthogonal codes; cross Gram invertible')
for k0 in [1,2,3,4]:
    blocks=[k(s.eye(k0),v) for v in V]
    for i in range(3):
        for j in range(3):
            m=blocks[j].H*blocks[i]
            if i==j:eq(m,s.eye(2*k0))
            eq(s.Matrix(k0,k0,lambda a,b:s.trace(m[2*a:2*a+2,2*b:2*b+2])/2),G[j,i]*s.eye(k0))
    assert k(G,s.eye(k0)).rank()==3*k0
    print('k',k0,'mixed dimension',2*k0,'pure Gram rank',3*k0,'PASS')
