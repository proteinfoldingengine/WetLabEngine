"""Exact source-specific alternative completion. Python 3 + SymPy; no sampling."""
import sympy as s
from itertools import permutations
I=s.I
R=s.Rational
eye=s.eye(3)
z,x,u=eye[:,0],eye[:,1],eye[:,2]
J=eye[:,1:]
P=z*z.T
Q=eye-P
P1=eye-(z+x)*(z+x).T/2
P2=eye-(z+x+u)*(z+x+u).T/3
K=[P,(eye-P1)*Q,(eye-P2)*P1*Q,P*P2*P1*Q,Q*P2*P1*Q]
L=[k*J for k in K[1:]]
M=J.T*L[3]
def total(xs, rows, cols):
    return sum(xs,s.zeros(rows,cols))
def eq(a,b):
    assert (a-b).applyfunc(s.simplify)==s.zeros(*a.shape),(a,b)
def channel(G,A):
    return total((G[i,j]*K[j]*A*K[i].H for i in range(5) for j in range(5)),3,3)
def gram(es):
    return s.Matrix(5,5,lambda i,j:(es[i].H*es[j])[0])
def completion(c,d):
    # <e0|ej>=c,c,c,d; exact normalized e0
    e=s.eye(5)
    e0=s.conjugate(c)*(e[:,1]+e[:,2]+e[:,3])+s.conjugate(d)*e[:,4]+s.sqrt(1-3*abs(c)**2-abs(d)**2)*e[:,0]
    return [e0,*[e[:,i] for i in range(1,5)]]
def direct(es,A):
    W=total((s.kronecker_product(K[j],es[j]) for j in range(5)),15,3)
    eq(W.H*W,eye)
    joint=W*A*W.H
    return s.Matrix(3,3,lambda i,j:s.simplify(sum(joint[5*i+k,5*j+k] for k in range(5))))
def B(b):
    v=J*b
    return v*z.T+z*v.H
def reads(A):
    return s.Matrix([s.trace(p*A).expand(complex=True).simplify() for p in [Q,P1,P2]])
def T(c,d):
    return c*(s.eye(2)-M)+d*M
eq(total((k.H*k for k in K),3,3),eye)
eq(total(K,3,3),eye)
eq(M,s.Matrix([[R(1,2),-R(1,3)],[0,R(2,3)]]))
rows=s.Matrix.vstack(*[z.T*l for l in L])
eq(rows,s.Matrix([[R(1,2),0],[0,R(1,3)],[-R(1,2),-R(1,3)],[0,0]]))
V=s.Matrix.hstack(*[s.Matrix(list(l)) for l in L])
assert V.rank()==4
# Choi coefficient injectivity, all four active matrix units, all 16 Gram directions.
F=s.Matrix.hstack(*[s.Matrix(list(V[:,j]*V[:,i].H)) for j in range(4) for i in range(4)])
assert F.rank()==16
c,d=s.symbols('c d',complex=True)
eq(z.T*total((v*l for v,l in zip([c,c,c,d],L)),3,2),s.zeros(1,2))
a,b,h,k=s.symbols('a b h k',complex=True)
assert s.linsolve([(a-h)/2,(b-h)/3],a,b,h,k)==s.FiniteSet((h,h,h,k))
assert s.factor(T(c,d).det())==(c+d)*(c+2*d)/6
print('active Choi rank 4; coefficient rank 16; TP overlap c1=c2=c3; determinant',s.factor(T(c,d).det()))
# Exact tests over specified algebraic points, not a numerical campaign.
cases=[(0,0),(0,1),(R(1,2),R(1,2)),(-R(1,2),R(1,2)),(-R(1,2),R(1,4)),(I/2,-I/2),(I/3,R(1,2))]
active_units=[J[:,i]*J[:,j].T for i in range(2) for j in range(2)]
bs=[s.Matrix([R(1,4),0]),s.Matrix([0,R(1,4)]),s.Matrix([I/4,0]),s.Matrix([R(1,8),I/8])]
for cc,dd in cases:
    es=completion(s.sympify(cc),s.sympify(dd))
    G=gram(es)
    eq(G[1:,1:],s.eye(4))
    assert G[0,0]==1
    eq(direct(es,P),P)
    for A in active_units:
        eq(direct(es,A),channel(s.eye(5),A))
    for beta in bs:
        delta=B(beta)
        # valid density matrices I/3 +/- B/2 (eigenvalues 1/3,+/- ||beta||/2)
        assert (beta.H*beta)[0]<=R(4,9)
        eq(direct(es,delta),B(T(cc,dd)*beta))
        eq(channel(G,delta),B(T(cc,dd)*beta))
        v=T(cc,dd)*beta
        eq(reads(B(v)),s.Matrix([0,-s.re(v[0]),-R(2,3)*s.re(v[0]+v[1])]))
print('seven exact completions: anchor, four active matrix units, four valid contrasts/direct dilation agree')
beta=bs[0]
eq(reads(direct(completion(s.S(0),s.S(1)),B(beta))),s.Matrix([0,-R(1,8),-R(1,12)]))
eq(reads(direct(completion(R(1,2),R(1,2)),B(beta))),reads(B(beta/2)))
eq(reads(direct(completion(s.S(0),s.S(1)),B(bs[2]))),s.zeros(3,1))
# Nonzero single overlap with first failure violates isometry.
e=s.eye(5)
bad=[e[:,1],e[:,1],e[:,2],e[:,3],e[:,4]]
Wbad=total((s.kronecker_product(K[j],bad[j]) for j in range(5)),15,3)
assert Wbad.H*Wbad!=eye
# If active-map condition is removed, all records equal yields identity.
all_equal=[e[:,0]]*5
eq(direct(all_equal,B(beta)),B(beta))
assert channel(gram(all_equal),active_units[0])!=channel(s.eye(5),active_units[0])
# Permuting named active legs and record vectors together does not change W.
es=completion(R(1,2),R(1,2))
W=total((s.kronecker_product(K[j],es[j]) for j in range(5)),15,3)
for perm in permutations(range(1,5)):
    eq(total((s.kronecker_product(K[j],es[j]) for j in (0,*perm)),15,3),W)
# Coordinate covariance for a nontrivial complex unitary.
U=s.Matrix([[0,0,I],[1,0,0],[0,1,0]])
eq(U.H*U,eye)
A=B(beta); G=gram(es)
eq(total((G[i,j]*(U*K[j]*U.H)*(U*A*U.H)*(U*K[i]*U.H).H for i in range(5) for j in range(5)),3,3),U*channel(G,A)*U.H)
print('old three projector gaps (0,-1/8,-1/12); imaginary silent; single failure rejected; identity premise-removal; 24 permutations; coordinate covariance')
print('PASS -- conditional completion, not an inherited execution')
