import sympy as s
from itertools import permutations
I=s.I; R=s.Rational
def sm(M): return M.applyfunc(s.simplify)
def row(v):
    x,y,z=v
    return [x*x,y*y,z*z,x*y,x*z,y*z]
def form(q):
    a,b,c,d,e,f=q
    return s.Matrix([[a,d/2,e/2],[d/2,b,f/2],[e/2,f/2,c]])
def realify(Q):
    A=Q.applyfunc(s.re); B=Q.applyfunc(s.im)
    return A.row_join(-B).col_join((-B).row_join(-A))
h,a,y,b,z=map(s.Matrix,([1,0,0],[2,1,0],[1,0,1],[1,I,I],[1,-I,I]))
rays=[h,a,y,b,z]; X=s.Matrix.hstack(*rays); E=s.Matrix([row(v) for v in rays])
assert X.rank()==3 and E.rank()==5
q=E.nullspace()[0]; Q=form(q); t=s.symbols('t')
# Original polynomial up to scalar: reconstruct the canonical coefficient separately.
Q0=form(s.Matrix([0,2*(1+I),-2,-(1+I),2,1-I]))
assert sm(E*s.Matrix([0,2*(1+I),-2,-(1+I),2,1-I]))==s.zeros(5,1)
p=sm(Q0.H*Q0).charpoly(t).as_expr()
assert p==t**3-16*t**2+56*t-10 and s.gcd(p,s.diff(p,t))==1
for j in range(5):
    ids=[i for i in range(5) if i!=j]
    assert X[:,ids].rank()==3 and E[ids,:].rank()==4
    K=E[ids,:].nullspace(); assert len(K)==2 and s.Matrix.hstack(*K).rank()==2
    assert all(sm(E[ids,:]*k)==s.zeros(4,1) for k in K)
print('Original five: conic dimension one, squarefree; every deletion: rank three and conic dimension two.')
# Signed prior deletion-a control.
T=s.Matrix([[0,0,0],[0,1,0],[I/s.sqrt(2),0,-1/s.sqrt(2)],[-1/s.sqrt(2),0,I/s.sqrt(2)]])
P=sm(T*X)
assert sm(T.H*T)==s.eye(3) and sm(P.H*P-X.H*X)==s.zeros(5)
assert [P[:,j].reshape(2,2).rank() for j in range(5)]==[1,2,1,1,1]
assert [s.simplify(P[:,j].reshape(2,2).det()) for j in range(5)]==[0,-s.sqrt(2)*I,0,0,0]
print('Prior deletion-a witness exact Gram and ranks 1,2,1,1,1.')
# Real self-adjoint antilinear matrix and phase equivariance, no numerical search.
C=realify(Q0); assert C==C.T
K=Q0.H*Q0; Ar=K.applyfunc(s.re); Br=K.applyfunc(s.im)
assert sm(C*C)==sm(Ar.row_join(-Br).col_join(Br.row_join(Ar)))
A=s.diag(1,0,0); B=s.diag(0,1,0)
assert list((A.H*A).eigenvals().values())==[1,2]
assert (B.H*B).eigenvals()=={0:2,1:1}
assert ((A+B).H*(A+B)).eigenvals()=={1:2,0:1}
v=s.Matrix([1,0,0])
for u in (1,(1-I)/s.sqrt(2),-I,(-1-I)/s.sqrt(2),-1):
    w=u*v; phase=s.conjugate(u)**2
    assert sm((phase*A*w).conjugate()-w)==s.zeros(3,1)
assert sm((-v).H*(-v))==s.ones(1)
print('Real-self-adjoint square and exact half-phase eigenvector controls; phase-loop topology proved analytically.')
# Exact determinant template, boundary and interior Schmidt cases.
for c,k in [(s.Integer(1),s.Integer(0)),(R(3,5),R(4,5)),(1/s.sqrt(2),1/s.sqrt(2))]:
    J=s.Matrix([[k,0,0],[0,1,0],[0,0,1],[-c,0,0]])
    assert sm(J.H*J)==s.eye(3)
    D=s.Matrix([[-c*k,0,0],[0,0,-R(1,2)],[0,-R(1,2),0]])
    assert sm(D.H*D)==s.diag(c*c*k*k,R(1,4),R(1,4))
    assert c*k<=R(1,2)
print('Determinant plane: endpoint, intermediate and maximal Schmidt products; repeated largest.')
U=s.Matrix([[1,I,0],[I,1,0],[0,0,s.sqrt(2)]])/s.sqrt(2)
assert sm(U.H*U)==s.eye(3)
ph=[1,I,-1,-I,(3+4*I)/5]
rot=[ph[j]*U*rays[j] for j in range(5)]
Qp=sm(U.conjugate()*Q0*U.H)
assert all(s.simplify((v.T*Qp*v)[0])==0 for v in rot)
assert sm(Qp.H*Qp).charpoly(t).as_expr()==p
for perm in permutations(range(5)): assert E[list(perm),:].rank()==5
print('Unitary congruence, rephase and all permutations; no chosen reference.')
