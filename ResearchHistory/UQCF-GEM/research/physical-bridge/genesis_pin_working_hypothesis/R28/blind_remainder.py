"""F16 [238]. Exact static checks. Python 3 and SymPy, assertions enabled."""
import sympy as s
r=s.sqrt
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def L(A):return (U*A*U.H).multiply_elementwise(G).applyfunc(s.simplify)

R=s.Rational
I=s.eye(3)
import itertools
F=[U[i,:].H*U[i,:] for i in range(3)]
assert s.Matrix.hstack(*[a.reshape(4,1) for a in F]).rank()==3
Y=s.Matrix([[0,-s.I],[s.I,0]])
states=[s.eye(2)-a/s.trace(a) for a in F]+[(s.eye(2)+t*Y)/2 for t in [1,-1]]
for a in states:
    assert a.is_hermitian and a.rank()==1 and s.simplify(a.trace())==1
for a in states[3:]:
    assert all(s.simplify(s.trace(f*a)-s.trace(f)/2)==0 for f in F)
rho=list(map(L,states))


P=U*U.H
assert U.H*U==s.eye(2) and all(G[:j,:j].det()>0 for j in (1,2,3))
C=G.cholesky().T
assert C.H*C==G
def adj(E):return (U.H*E.multiply_elementwise(G)*U).applyfunc(s.simplify)
def T(E):return (C*E.T.multiply_elementwise(P)*C.H).applyfunc(s.simplify)
center=L(s.eye(2)/2)
assert center==(rho[3]+rho[4])/2
assert sum([s.trace(f)*a/2 for f,a in zip(F,rho)],s.zeros(3))==center
t=s.symbols('t')
p=s.Poly(T(I).charpoly(t).as_expr(),t)
assert p.as_expr()==t**3-2*t**2+R(74,121)*t-R(60,1331)
lo,hi=R(164485,100000),R(164486,100000)
assert p.eval(lo)<0<p.eval(hi) and T(I).trace()==2

pauli=[s.Matrix([[0,1],[1,0]]),Y,s.diag(1,-1)]
D=list(map(L,pauli))
for j in [3,4]:
    assert s.Matrix.hstack(*[(rho[i]-rho[0]).reshape(9,1) for i in [1,2,j]]).rank()==3
print('both four-state spans 3, T(I) top eigenvalue in (1.64485,1.64486)')

def simp(M):return M.applyfunc(lambda x:s.simplify(s.expand(x)))
def gram(E):
    return simp(s.Matrix(3,3,lambda i,j:s.trace(E*D[i]*E*D[j])/2))
def pos(M):
    assert M.is_hermitian and all(s.simplify(M[:i,:i].det())>0 for i in (1,2,3))
def blind(E):
    m=s.simplify(s.trace(E*center))
    assert simp(adj(E)-s.eye(2)*m)==s.zeros(2)
    return m

u=s.Matrix([1,-1,0])
k=s.Matrix([1,1,2])
hs=[u+(1+sign*s.I*r(7))*k/2 for sign in (1,-1)]
H,J=[simp(h*h.H) for h in hs]
for h,B in zip(hs,[H,J]):
    assert s.simplify(h.dot(h.conjugate()))==14 and blind(B)==2
    M=C*s.diag(*h.conjugate())*U
    assert simp(M.H*M)==2*s.eye(2)
    assert simp(M*M.H-T(B))==s.zeros(3)
    assert simp(T(B)**2-2*T(B))==s.zeros(3)

# Non-coordinate split. Check factors directly, including complex transpose.
E=I-H/14
assert simp(E*E-E)==s.zeros(3) and E.rank()==2 and blind(E)==R(6,7)
a=E[:,0]
F1=simp(a*a.H/(a.H*a)[0])
for B in [F1,E-F1]:
    assert B.rank()==1 and simp(B*B-B)==s.zeros(3)
    assert simp(adj(B)-s.eye(2)*s.trace(adj(B))/2)!=s.zeros(2)
    b=B[:,0]
    M=C*s.diag(*b.conjugate())*U
    assert simp(M.H*M-b.dot(b.conjugate())*adj(B))==s.zeros(2)
    assert simp(M*M.H-b.dot(b.conjugate())*T(B))==s.zeros(3)
g=gram(E)
pos(g-(hi-1)**2*I)
print('saturated rank two, mass 6/7, example Gram minimum above 0.64486 squared')
# Start with a full-rank remainder, remove a DIFFERENT blind ray.
Q=I-H/28
pos(Q)
alpha=s.simplify(1/(hs[1].H*Q.inv()*hs[1])[0])
K=simp(Q-alpha*J)
assert K.rank()==2 and blind(K)>hi-1
pos(gram(K)-(hi-1)**2*I)
print('second rank two, coefficient',alpha,'mass',blind(K))
# Rank two by itself is insufficient. Both summands blind.
N=(H+J)/48
pos(I-N)
assert N.rank()==2 and blind(N)==R(1,12) and blind(I-N)==R(11,12)
assert gram(N).rank()<3
print('blind grouped block, mass 1/12, contrast rank',gram(N).rank())
