import itertools as it
import sympy as S
from sympy import I, Matrix, eye, sqrt, Rational as Q

def scalar(x): return S.expand(x, complex=True)
def simp(M): return M.applyfunc(scalar)
def eq(A,B): assert simp(A-B)==S.zeros(*A.shape)
def gram(n,g): return (1-g)*eye(n)+g*S.ones(n)
def minors(M):
    return [S.simplify(M.extract(t,t).det()) for k in range(1,M.rows+1) for t in it.combinations(range(M.rows),k)]
def block(U): return S.diag(U,U)
def lift(n):
    x,y,z=n
    if z==-1: return Matrix([[0,1],[-1,0]])
    a=sqrt((1+z)/2); b=(x+I*y)/(2*a)
    # first row is conjugate of desired spinor
    return Matrix([[a,S.conjugate(b)],[-b,a]])
rho=S.diag(Q(3,8),Q(3,8),Q(1,8),Q(1,8))
P=S.diag(1,0,1,0)
X=Matrix([[0,1],[1,0]]); Y=Matrix([[0,-I],[I,0]]); Z=S.diag(1,-1)

def check(vectors,expected):
    U=[block(lift(tuple(v))) for v in vectors]
    for v,V in zip(vectors,U):
        eq(V.H*V,eye(4)); eq(V*rho*V.H,rho)
        R=(eye(2)+sum((a*m for a,m in zip(v,[X,Y,Z])),S.zeros(2)))/2
        eq(V.H*P*V,block(R))
    for i,j in it.product(range(len(U)),repeat=2):
        g=U[j]*U[i].H; target=(1+expected[i,j])/2
        assert scalar(g[0,0]*S.conjugate(g[0,0])-target)==0
        assert scalar(S.trace(rho*U[i].H*P*U[i]*U[j].H*P*U[j])-target/2)==0
    return U
axes=[Matrix(v) for v in [(1,0,0),(0,1,0),(0,0,1)]]
U=check(axes,eye(3))
for g in [Q(0),-Q(2,5)]:
    G=gram(4,g)
    for p in it.permutations(range(4)):
        H=G.extract(p,p); eq(H,G)
        for t in it.combinations(range(4),3): assert min(minors(H.extract(t,t)))>0
    assert G.rank()==4
    assert (min(minors(G))>=0)==(g==0)
    print('four-role obstruction:',g,'det',G.det(),'triple det',G[:3,:3].det())
# explicit tetrahedral realization; six squared overlaps equal 1/3
T=[Matrix(v) for v in [(0,0,1),(2*sqrt(2)/3,0,-Q(1,3)),(-sqrt(2)/3,sqrt(6)/3,-Q(1,3)),(-sqrt(2)/3,-sqrt(6)/3,-Q(1,3))]]
G=gram(4,-Q(1,3)); assert G.rank()==3 and min(minors(G))==0
V=check(T,G)
for p in it.permutations(range(4)): eq(G.extract(p,p),G)
# independent direct covariance, exact stationary identity and silent phases
W=S.diag(Matrix([[3,4],[-4,3]])/5,Matrix([[1,I],[I,1]])/sqrt(2))
eq(W.H*W,eye(4)); eq(W*rho*W.H,rho)
for i,j in it.product(range(4),repeat=2):
    A=V[i].H*P*V[i]; B=V[j].H*P*V[j]
    assert scalar(S.trace(rho*W.H*A*W*W.H*B*W)-S.trace(rho*A*B))==0
H=S.diag(1,I,1,I)
for a,b in it.product(range(4),repeat=2):
    if a%2==b%2:
        E=S.zeros(4); E[a,b]=1; eq(H.H*E*H,E)
        eq(eye(4)*E*eye(4),E)
# unequal spectral magnitudes make nontrivial overlap impossible for stationary maps
rho_u=S.diag(Q(7,16),Q(5,16),Q(1,16),Q(3,16))
assert len(set(rho_u.diagonal()))==4
assert simp(U[0]*rho_u*U[0].H-rho_u)!=S.zeros(4)
# positive definite Gram of arbitrarily many equal pair overlaps can fail rank, not positivity
assert gram(5,0).rank()==5
print('tetrahedron: rank',G.rank(),'pair squared overlap 1/3; 24 relabelings')
print('identity, silent native phases, exact selected density, covariance and unequal-spectrum controls passed')
