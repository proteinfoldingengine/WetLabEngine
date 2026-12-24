"""Deterministic exact PR365 old-envelope comparison. No new physical operation; positive-effect extremizer is a mathematical control."""
import sympy as S
R=S.Rational
I=S.I
rt=S.sqrt
def simp(a): return a.applyfunc(S.simplify) if isinstance(a,S.MatrixBase) else S.simplify(a)
def eq(a,b):
    if isinstance(a,S.MatrixBase): assert simp(a-b)==S.zeros(*a.shape),(a,b)
    else: assert simp(a-b)==0,(a,b)
z,x,u=[S.eye(3)[:,i] for i in range(3)]
d=(x+u)/rt(2); n=(z+x+u)/rt(3)
N=n.row_join(z); T=d.row_join(z); g=1/rt(3)
B=S.Matrix([[9,-rt(12)],[-rt(12),5]])/14
k=2/rt(15)
assert k<g
eq(B[0,1]**2/(B[0,0]*B[1,1]),k*k)
plus=(n+z)/rt(2+2*g)
minus=(n-z)/rt(2-2*g)
P=plus*plus.H
radius=simp((g-k)/(1-g*k))
floor=simp(radius/2)
assert floor>0
def old(E,B=B):
    A=S.Matrix(2,2,lambda i,j:B[i,j]*E[j,i])
    Z=simp(S.trace(N*A*N.H))
    assert Z>0
    return simp(N*A*N.H/Z)
def D(rho):
    q=simp(T.H*rho*T-S.eye(2)/2)
    return simp(rt(S.trace(q*q)/2))
def bias(rho): return simp(S.trace(P*rho)-R(1,2))
v=S.Matrix([rt(5),3])/rt(14)
ext=old(v*v.H)
eq(D(ext),floor);eq(bias(ext),floor)
eq(plus.H*ext*minus,S.zeros(1))
print("source gap g=",g,"k=",k,"sharp trace-distance floor=",floor)
print("rank-one effect extremizer: eigenvalues",simp(plus.H*ext*plus)[0],simp(minus.H*ext*minus)[0])
# Same source actual weak diagnostic and direct joint closure.
L=S.kronecker_product(x,n).row_join(S.kronecker_product(u,z))
raw=L*B*L.H
Q=S.eye(3)-z*z.H
P1=S.eye(3)-(z+x)*(z+x).H/2
P2=S.eye(3)-n*n.H
C=Q*P2*P1*Q
def weak(q):
    K=(S.eye(3)+q*q.H)/rt(2)
    V=S.kronecker_product(K,S.eye(3))
    un=simp(V*raw*V.H)
    den=simp(S.trace(un))
    rho=simp(sum((un[i*3:i*3+3,i*3:i*3+3] for i in range(3)),S.zeros(3))/den)
    E=simp(K.H*K)[1:,1:]
    eq(rho,old(E))
    H=S.kronecker_product(z*z.H,C)
    joint=simp(S.trace(H*un*H.H)/den)
    assert bias(rho)>=floor and D(rho)>=floor
    return rho,joint
prior=old(S.eye(2))
for name,q,j in [('quiet_anchor',z,0),('archived_focus',(x+z)/rt(2),R(17,1320)),
                 ('quiet_plane',(x+I*u)/rt(2),0),('matched_open',z/rt(2)+(x+I*u)/2,R(17,2352))]:
    rho,joint=weak(q)
    eq(joint,j)
    if name=='quiet_anchor':eq(rho,prior)
    if name=='quiet_plane': assert rho!=prior
    print(name,'old distance from center=',D(rho),'joint closure=',joint)
# The trace-preserving unread local instrument never changes old marginal.
# Completion of the given selected effect requires scaling K to contraction.
K=(S.eye(3)+(x+z)*(x+z).H/2)/2
E=simp(K.H*K); F=simp(S.eye(3)-E)
assert F.is_positive_semidefinite
eq(old(E[1:,1:])*S.trace(N*S.matrix_multiply_elementwise(B,E[1:,1:].T)*N.H)+old(F[1:,1:])*S.trace(N*S.matrix_multiply_elementwise(B,F[1:,1:].T)*N.H),prior)
# Removing just the source-correlation obstruction, with same old columns:
Bboundary=S.Matrix([[9,-rt(15)],[-rt(15),5]])/14
assert Bboundary.is_positive_definite
eq(old(v*v.H,Bboundary),T*T.H/2)
# Common unitary and simultaneous column relabel preserve result.
swap=S.Matrix([[0,1],[1,0]])
eq(N*B*N.H,(N*swap)*(swap*B*swap)*(N*swap).H)
print("source-coherence boundary yields exact identity; TP unread prior and relabel controls PASS")
