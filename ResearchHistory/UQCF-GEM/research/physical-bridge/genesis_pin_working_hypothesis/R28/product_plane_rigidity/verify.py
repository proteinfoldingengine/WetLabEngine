import sympy as s
from itertools import permutations
I=s.I
def sv(x):
    v=s.Matrix(x); return v/s.sqrt((v.H*v)[0])
def simp(M): return M.applyfunc(s.simplify)
def gram(xs):
    X=s.Matrix.hstack(*xs); return simp(X.H*X)
def conic_row(v):
    x,y,z=v; return [x*x,y*y,z*z,x*y,x*z,y*z]
def mat(v):
    A,B,C,D,E,F=v; return s.Matrix([[A,D/2,E/2],[D/2,B,F/2],[E/2,F/2,C]])
h,a,y,b,z=map(s.Matrix,([1,0,0],[2,1,0],[1,0,1],[1,I,I],[1,-I,I]))
rays=[h,a,y,b,z]
X=s.Matrix.hstack(h,a,y)
assert X.det()!=0 and all(t!=0 for t in X.inv()*b)
R=s.Matrix([conic_row(v) for v in rays])
assert R.rank()==5
q=s.Matrix([0,2*(1+I),-2,-(1+I),2,1-I])
assert simp(R*q)==s.zeros(5,1)
Q=mat(q); T=simp(Q.H*Q); t=s.symbols('t')
P=T.charpoly(t).as_expr()
assert s.gcd(P,s.diff(P,t))==1
print('Full-support b; rank-five conic constraints; Takagi-square characteristic polynomial:',P)
print('Squarefree characteristic polynomial; repeated-largest Takagi spectrum impossible.')
# Phase, permutation, unitary covariance: projective zero set and Takagi spectrum.
U=s.Matrix([[1,I,0],[I,1,0],[0,0,s.sqrt(2)]])/s.sqrt(2)
assert simp(U.H*U)==s.eye(3)
ph=[1,I,-1,-I,(3+4*I)/5]
rr=[ph[i]*U*rays[i] for i in range(5)]
Qp=simp(U.conjugate()*Q*U.H)
assert all(s.simplify((v.T*Qp*v)[0])==0 for v in rr)
assert simp(Qp.H*Qp).charpoly(t).as_expr()==P
for perm in permutations(range(5)):
    assert R[list(perm),:].rank()==5
print('All 120 label permutations; exact unitary and ray rephase controls.')
# General determinant on missing Schmidt ray's orthogonal plane, c²+s²=1.
c,k=s.symbols('c k',real=True)
x,y,z=s.symbols('x y z')
M=s.Matrix([[k*x,y],[z,-c*x]])
D=s.expand(M.det())
assert D==-c*k*x*x-y*z
QD=s.Matrix([[-c*k,0,0],[0,0,-s.Rational(1,2)],[0,-s.Rational(1,2),0]])
assert s.factor((QD.H*QD).charpoly(t).as_expr())==s.factor((t-c*c*k*k)*(t-s.Rational(1,4))**2)
print('Every 2x2 three-plane determinant has squared singulars 1/4,1/4,c²k² (c²+k²=1).')
# Rejecting control: symmetric plane conic, five distinct product rays.
N=lambda v:sv(s.Matrix(v))
params=[s.Matrix([1,0]),s.Matrix([0,1]),s.Matrix([1,1]),s.Matrix([1,I]),s.Matrix([2,1])]
Tmap=s.Matrix([[1,0,0],[0,1/s.sqrt(2),0],[0,1/s.sqrt(2),0],[0,0,1]])
assert simp(Tmap.H*Tmap)==s.eye(3)
vs=[N([p[0]**2,s.sqrt(2)*p[0]*p[1],p[1]**2]) for p in params]
ps=[s.kronecker_product(N(p),N(p)) for p in params]
assert all(simp(Tmap*v-w)==s.zeros(4,1) for v,w in zip(vs,ps))
assert s.Matrix([conic_row(v) for v in vs]).rank()==5
assert simp(gram(vs)-gram(ps))==s.zeros(5)
assert abs((N(params[0]).H*N(params[2]))[0])**2==s.Rational(1,2)
assert abs((vs[0].H*vs[2])[0])**2==s.Rational(1,4)
print('Changed-data control: symmetric plane with five distinct product rays, both factors informative; W=1/4 -> 1/2.')
# One or the other factor constant; identity, swap and side selection.
vs=list(map(sv,rays)); e=sv([1,I]); loc=[s.kronecker_product(v,e) for v in vs]; swap=[s.kronecker_product(e,v) for v in vs]
assert gram(loc)==gram(vs)==gram(swap)
assert abs((vs[0].H*vs[1])[0])**2==s.Rational(4,5)
assert gram([e]*5)==s.ones(5)
print('Identity and swapped routing both preserve global Gram; one local nonunit retained overlap selects side.')
# Purity removed: common isometry V(v)=v⊗Bell, cut A = occupied⊗qubit, B = qubit.
bell=sv([1,0,0,1]); mixed=[s.kronecker_product(v,bell) for v in vs]
assert gram(mixed)==gram(vs)
assert all((s.kronecker_product(v*v.H,s.eye(2)/2)).rank()==2 for v in vs)
print('Mixed Bell spectator rejects extension without purity; no physical onset or receiver inferred.')
