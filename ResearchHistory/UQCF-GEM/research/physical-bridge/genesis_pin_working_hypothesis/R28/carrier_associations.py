"""F16 carrier comparison. Python 3 with SymPy, assertions enabled."""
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
raw=s.Matrix.vstack(*[tags[i]*U[i,:] for i in range(3)])
eq(raw.H*raw,s.eye(2))
tau=(P(z)+P(x))/2
def block(A,i,j): return A[3*i:3*i+3,3*j:3*j+3]
def ptr(A):return clean(s.Matrix(3,3,lambda i,j:s.trace(block(A,i,j))))
def old(A):return clean(sum([block(A,i,i) for i in range(3)],s.zeros(3)))
pauli=[s.diag(1,-1),s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]])]
def V(t):return s.diag(sum((c*M for c,M in zip(t,pauli)),s.zeros(2)),1)
ops=list(map(V,tags))
C=s.diag(*ops)
eq(C.H*C,s.eye(9))
for i in range(3):
    for j in range(3):
        eq(s.trace(ops[i]*tau*ops[j].H),G[j,i])
# Left inverse with a trace-preserving completion off the code plane.
def encode(A):return clean(C*k(U*A*U.H,tau)*C.H)
def recover(Y):
    T=ptr(C.H*Y*C)
    return clean(U.H*T*U+(n.H*T*n)[0]*s.eye(2)/2)
for i in range(2):
    for j in range(2):
        A=s.eye(2)[:,i]*s.eye(2)[:,j].H
        B=U*A*U.H
        Y=encode(A)
        eq(ptr(Y),ptr(raw*A*raw.H))
        eq(ptr(Y),B.multiply_elementwise(G))
        eq(old(Y),s.trace(A)*tau)
        eq(recover(Y),A)
        for m in range(3):eq(block(Y,m,m),B[m,m]*tau)
print('all four logical matrix units: pointer, conditional tags, marginal, recovery PASS')
G2=P(u)/3
eq(s.trace(G2*tau),0);eq(s.trace(Q*tau),R(1,2))
Z=encode(s.eye(2)/2)
eq(s.trace(Z*Z),R(1,4))
eq(s.trace(P(n)*ptr(Z)),s.trace(P(n)*ptr(raw*raw.H/2)))
assert block(Z,0,1)!=ptr(Z)[0,1]*tau
print('common rank-two tag, nonproduct output, second loss zero, active 1/2 PASS')
A1=P(s.eye(2)[:,0]); A2=P(s.eye(2)[:,1])
D1=ptr(encode(A1));D2=ptr(encode(A2))
assert s.trace(D1*D2)>0
eq(encode(A1)*encode(A2),s.zeros(9))
print('orthogonal joint outputs, pointer overlap',s.simplify(s.trace(D1*D2)))
# General channel with a shared tag on the original carrier and a product pointer
# can reproduce all pointer data but cannot preserve this orthogonality.
eq(s.trace(k(D1,P(z))*k(D2,P(z))),s.trace(D1*D2))
for i in range(3):
    for j in range(i):
        assert G[i,j]**2<1
assert D2.det()>0
print('pure-output conditional distances and support tests PASS')
