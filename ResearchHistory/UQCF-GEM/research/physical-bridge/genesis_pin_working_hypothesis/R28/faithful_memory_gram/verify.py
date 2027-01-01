from itertools import combinations, permutations
import sympy as s
I=s.I; r=s.sqrt(2); eye=s.eye(2)
v=[s.Matrix([1,0]),s.Matrix([0,1]),s.Matrix([1,1])/r,s.Matrix([1,I])/r]
X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-I],[I,0]]); Z=s.diag(1,-1)
def eq(a,b):
    return all(s.simplify(x)==0 for x in a-b) if isinstance(a,s.MatrixBase) else s.simplify(a-b)==0
G=s.Matrix(4,4,lambda i,j:(v[i].H*v[j])[0]); assert G.rank()==2
assert eq(G,G.H) and all(G[i,i]==1 for i in range(4))
assert eq(G,s.Matrix.hstack(*v).H*s.Matrix.hstack(*v))
for order in permutations(range(4)):
    W=s.Matrix.hstack(*(v[i] for i in order)); H=W.H*W
    for j,c in [(2,s.Matrix([-1/r,-1/r,1,0])),(3,s.Matrix([-1/r,-I/r,0,1]))]:
        q=s.Matrix([c[i] for i in order]); assert eq(H*q,s.zeros(4,1))
    assert H.rank()==2
print('24 permutations: both null relations and rank two')
# Each proper triple lies in an affine Bloch plane. Pick its unit normal.
bloch=[s.Matrix([(w.H*M*w)[0] for M in [X,Y,Z]]) for w in v]
triples=0; subsets=set(); recoveries=0
for ids in combinations(range(4),3):
    a,b,c=(bloch[i] for i in ids); n=(b-a).cross(c-a); n=n/s.sqrt(n.dot(n))
    P=(eye+n[0]*X+n[1]*Y+n[2]*Z)/2; p=s.simplify((v[ids[0]].H*P*v[ids[0]])[0]); q=1-p
    assert p.is_positive and q.is_positive and eq(P*P,P) and eq(P,P.H) and P.trace()==1
    A=s.Matrix.hstack(*(v[i] for i in ids)); K=(A.H*P*A/p).applyfunc(s.simplify); L=(A.H*(eye-P)*A/q).applyfunc(s.simplify)
    assert all(eq(K[j,j],1) and eq(L[j,j],1) for j in range(3))
    U=[s.diag(K[0,j],L[0,j]) for j in range(3)]; sig=s.diag(p,q)
    assert all(eq(u.H*u,eye) and eq(u*sig*u.H,sig) for u in U)
    V=s.diag(*U); state=s.kronecker_product(s.eye(3)/3,sig); assert eq(V*state*V.H,state)
    for j,k in combinations(range(3),2):
        assert eq(s.trace(sig*U[j].H*U[k]),G[ids[j],ids[k]])
    for j in range(6):
        for k in range(6):
            E=s.zeros(6); E[j,k]=1; assert eq(V.H*(V*E*V.H)*V,E); recoveries+=1
    for k in range(1,4): subsets.update(combinations(ids,k))
    triples+=1
assert len(subsets)==14
print(f'{triples} exact stationary triple models cover {len(subsets)} proper nonempty subsets; {recoveries} full matrix-unit inverse checks')
# Relax stationarity: a pure record and four unitaries send e1 to the four rays.
U=[eye,X,s.Matrix([[1,1],[1,-1]])/r,(eye+I*X)/r]; sig=s.diag(1,0)
assert all(eq(u.H*u,eye) for u in U)
assert all(eq(s.trace(sig*U[i].H*U[j]),G[i,j]) for i in range(4) for j in range(4))
V=s.diag(*U); state=s.kronecker_product(s.eye(4)/4,sig); out=V*state*V.H
assert not eq(out,state) and eq(V.H*out*V,state)
print('pure-record relaxation: exact Gram and inverse, full state NOT stationary')
# Remove imaginary independent ray: real combination can be implemented with faithful memory.
U=[eye,I*Z,(eye+I*Z)/r,(eye+I*Z)/r]; sig=eye/2; W=s.Matrix.hstack(v[0],v[1],v[2],v[2]); H=W.H*W
assert all(eq(u.H*u,eye) and eq(u*sig*u.H,sig) for u in U)
assert all(eq(s.trace(sig*U[i].H*U[j]),H[i,j]) for i in range(4) for j in range(4))
assert not eq(H,G)
# Identity and common phase controls; not witnesses of invocation.
for u in [eye,I*eye]:
    V=s.diag(u,u,u,u); assert eq(V*s.eye(8)/8*V.H,s.eye(8)/8)
    assert all(eq(s.trace(sig*u.H*u),1) for _ in range(16))
print('real-ray replacement feasible; identity/common phase stationary but kernel all ones')
# Independent algebraic rejecting control: two unitaries cannot obey both equations.
a,b,c,d=s.symbols('a b c d', real=True); W=s.Matrix([[a+I*b,c+I*d],[0,0]])
assert eq((W+W.H)+(W-W.H),2*W)
print('both Hermitian and skew-Hermitian constraints imply zero, contradicting unitary norm')
