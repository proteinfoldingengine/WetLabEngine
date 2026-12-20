"""Exact algebraic replay of PR365's complementary record; no sampling."""
import sympy as s
from sympy import Matrix, eye, zeros, I, Rational as Q, sqrt, kronecker_product as kron

def eq(A,B):
    assert (A-B).applyfunc(s.simplify)==zeros(*A.shape), (A,B)
def p(a): return a*a.H
def complement(K,B):
    return Matrix(len(K),len(K),lambda i,j:s.simplify(s.trace(K[i]*B*K[j].H)))
def trace_out_carrier(A,n):
    return Matrix(n,n,lambda i,j:s.simplify(s.trace(A[3*i:3*i+3,3*j:3*j+3])))
def block(K,B): return sum((k*B*k.H for k in K),zeros(3))
z,x,u=[eye(3)[:,j] for j in range(3)]
# Source-derived projectors and stopped branch products, at PR365 pin.
P0,P1,P2=[eye(3)-p(q)/(q.H*q)[0] for q in (z,z+x,z+x+u)]
K=[eye(3)-P0,(eye(3)-P1)*P0,(eye(3)-P2)*P1*P0,(eye(3)-P0)*P2*P1*P0,P0*P2*P1*P0]
eq(sum((k.H*k for k in K),zeros(3)),eye(3))
F=Matrix.hstack(*(Matrix(list(k)) for k in K)); assert F.rank()==5
R=Matrix.vstack(*(k[0,1:] for k in K[1:]))
eq(R,Matrix([[Q(1,2),0],[0,Q(1,3)],[-Q(1,2),-Q(1,3)],[0,0]]))
G=R.H*R
assert set(G.eigenvals())=={(13-sqrt(61))/36,(13+sqrt(61))/36}
# Independent block construction directly from the isometry, not the trace formula.
V=Matrix.vstack(*K); eq(V.H*V,eye(3))
# All four independent Hermitian cross-block generators and a generic complex vector.
for v in (x,I*x,u,I*u,(2+I)*x+(3-2*I)*u):
    B=z*v.H+v*z.H
    for k in K: eq(k*B*k.H,zeros(3))
    e=complement(K,B); eq(e,trace_out_carrier(V*B*V.H,5))
    w=Matrix.vstack(zeros(1,1),R*v[1:,:]); f=eye(5)[:,0]
    eq(e,f*w.H+w*f.H)
    assert w!=zeros(5,1)
    assert s.simplify(s.trace(e*e)-2*(w.H*w)[0])==0
    # Copy outcome flag into a second record: separate marginals blind, joint flag contrast survives.
    J=Matrix.hstack(*(kron(eye(5)[:,j],eye(5)[:,j]) for j in range(5)))
    eq(J.H*J,eye(5)); joint=J*e*J.H
    a=Matrix(5,5,lambda i,j:sum(joint[5*i+t,5*j+t] for t in range(5)))
    b=Matrix(5,5,lambda i,j:sum(joint[5*t+i,5*t+j] for t in range(5)))
    eq(a,zeros(5)); eq(b,zeros(5)); eq(J.H*joint*J,e)
    # Independent complex relabeling/rotation of the flag; isometry changes Kraus coordinates only.
    U=eye(5)[:,[4,0,2,1,3]]*s.diag(I,1,-1,-I,1)
    L=[sum((U[i,j]*K[j] for j in range(5)),zeros(3)) for i in range(5)]
    eq(block(L,B),block(K,B)); eq(complement(L,B),U*e*U.H)
    # Direct inherited projector expectations respond to real parts only, before P0.
    a0,b0=v[1],v[2]
    assert s.simplify(s.trace(P1*B)+s.re(a0))==0
    assert s.simplify(s.trace(P2*B)+Q(2,3)*s.re(a0+b0))==0
# Norm extremes attained by Gram eigenvectors (normalize unnecessary for ratio).
for lam,m,vs in G.eigenvects():
    t=vs[0]; assert s.simplify((t.H*G*t)[0]-lam*(t.H*t)[0])==0
# Independent control: stationary identity and an anchor-vs-active pinching both have silent environment.
B=z*x.H+x*z.H
eq(complement([eye(3)],B),zeros(1)); eq(complement([p(z),P0],B),zeros(2))
# Nonminimal Kraus refinement with identical unread channel: duplicate first row with weight 1/2.
L=[K[0]/sqrt(2),K[0]/sqrt(2)]+K[1:]
T=Matrix.vstack(Matrix([[1/sqrt(2),0,0,0,0],[1/sqrt(2),0,0,0,0]]),eye(5)[1:,:]); eq(T.H*T,eye(5))
eq(block(L,B),block(K,B)); eq(complement(L,B),T*complement(K,B)*T.H)
print('PR365 complementary record: exact finite-QM scope; no samples')
print('Kraus rank:',F.rank(),'; anchor/active complement real rank: 4')
print('R =',R.tolist(),'; R^H R =',G.tolist())
print('sharp squared trace-distance ratios:',(13-sqrt(61))/36,(13+sqrt(61))/36)
print('all old outputs silent; every nonzero anchor/active contrast visible in full unread-channel complement')
print('copied flag: both separate marginals silent, joint contrast retained')
print('identity, pinching, flag relabeling, nonminimal Kraus and direct-projector quadrature controls PASS')
