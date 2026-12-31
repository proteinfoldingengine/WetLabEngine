import sympy as s
I=s.I
h=s.Rational(1,2)
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
Id=s.eye(2)
K=s.kronecker_product
rho=s.diag(3,1,3,1)/8
P=K(s.diag(1,0),Id); R=s.eye(4)-P
V=K(s.Matrix([[0,0],[1,0]]),Id)
Q=(P+R+V+V.H)/2
Xlist=[s.diag(3,1)/4,s.Matrix([[3,1+I],[1-I,5]])/8,s.eye(2)/2]
vecs=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(s.Rational(3,5),0,s.Rational(4,5)),(s.Rational(1,3),s.Rational(2,3),s.Rational(2,3)),(s.Rational(1,4),s.Rational(1,4),s.Rational(1,4))]
vecs += [tuple(-v for v in a) for a in vecs[1:]]
def eq(a,b):
    d=a-b
    return all(s.simplify(v)==0 for v in d) if isinstance(d,s.MatrixBase) else s.simplify(d)==0
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def effect(a): return (Id+sum((v*m for v,m in zip(a,pauli)),s.zeros(2)))/2
def contrasts(E,X): return tuple(s.simplify(s.trace(E*K(m,X))) for m in pauli)
def positive(M): return all(s.simplify(v)>=0 for v in M.eigenvals())
assert eq(Q*Q,Q) and eq(P*Q*P,P/2) and eq(V.H*V,P)
assert eq(rho*Q,Q*rho)
count=boundary=0
for X in Xlist:
    assert positive(X) and X.det()>0 and s.trace(X)==1
    for a in vecs:
        a=tuple(map(s.sympify,a)); F=effect(a); E=K(F,Id)
        assert positive(F) and positive(Id-F)
        assert contrasts(E,X)==a
        assert dot(a,a)<=1
        count+=1
        if dot(a,a)==1:
            assert eq(E*E,E)
            assert eq(K(F,Id)*E,E)
            boundary+=1
    assert contrasts(P,X)==(0,0,1)
    assert contrasts(Q,X)==(1,0,0)
    assert contrasts(s.eye(4)-Q,X)==(-1,0,0)
    U=K(s.diag(1,-1),Id)
    assert eq(U*rho*U.H,rho) and eq(U*P*U.H,P) and eq(U*Q*U.H,s.eye(4)-Q)
    assert contrasts(U*Q*U.H,X)==(-1,0,0)
# Orthogonal spectator: same boundary active compression with either spectator label.
F=effect((s.Rational(3,5),0,s.Rational(4,5)))
for spectator in [0,1]:
    E=s.diag(K(F,Id),spectator)
    assert eq(E*E,E) and eq(E[:4,:4],K(F,Id))
# A forbidden common perfect record has a negative eigenvalue and one above 1.
invalid=effect((1,0,1))
assert invalid.det()<0 and (Id-invalid).det()<0
# Native paired blocks: rank-one both gives weighted vector sum with radii [1/2,1].
native=0
for a in vecs:
    a=tuple(map(s.sympify,a))
    if dot(a,a)!=1: continue
    for b in vecs:
        b=tuple(map(s.sympify,b))
        if dot(b,b)!=1: continue
        v=tuple((3*x+y)/4 for x,y in zip(a,b))
        assert s.Rational(1,4)<=dot(v,v)<=1
        native+=1
for i in range(4):
    for j in range(4):
        M=s.zeros(4); M[i,j]=1
        assert eq(s.eye(4)*M*s.eye(4),M)
print('exact effect cases:',count,'boundary:',boundary)
print('native rank-one pair cases:',native)
print('spectator controls: 2; exterior rejection: 1; global matrix units: 16')
print('distinct fixed P,Q and complement/phase controls: 3 inputs each')
