"""Exact checks for the six-distance plane argument. Run with assertions enabled."""
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
R=s.Rational
N=72**2
a,b,c=3844,4770,3490
def patterned(d,x,y,z):
    return s.Matrix([[d,x,y,z],[x,d,z,y],[y,z,d,x],[z,y,x,d]])
M=patterned(N,a,b,c)
B=2*M-N*s.ones(4)
assert B.eigenvals()=={120:1,1536:1,5240:1,13840:1}
print("Scaled Bloch test eigenvalues",sorted(B.eigenvals()))
floor=R(120,24*N)
print("Universal squared escape lower bound",floor)
# A real positive definite realization with the same six distances.
G=patterned(72,62,s.sqrt(b),s.sqrt(c))
assert G.multiply_elementwise(G)==M
assert 69065**2<b*10**6<69066**2 and 59076**2<c*10**6<59077**2
for i in (-1,1):
    for j in (-1,1):
        assert 72000+i*62000+j*69065+i*j*59076-2>0
print("All positive real Gram eigenvalues certified, rank 4.")
# Archived rank-three realization.
X=s.Matrix([[8]*4,[s.sqrt(3)]*2+[s.I*s.sqrt(3)]*2,[s.sqrt(5),-s.sqrt(5)]*2])
A=X.H*X
assert X.rank()==3 and (A.multiply_elementwise(A.conjugate())-M).applyfunc(s.expand)==s.zeros(4)
def plane(m):
    return (m*(m.H*m).inv()*m.H).applyfunc(s.simplify)
for i in (1,2,3):
    j,k=[n for n in (1,2,3) if n!=i]
    F=X[:,[0,i]]
    L=X[:,[j,k]]
    P,Q=plane(F),plane(L)
    delta=R(abs(M[0,j]-M[0,k]),N-M[0,i])
    t=s.simplify((P*Q).trace()-1)
    D=(P*Q-Q*P).applyfunc(s.simplify)
    assert D.rank()==2 and delta**2<=t<1
    assert (D.H*D).trace().simplify()==2*t*(1-t)
    print((0,i),(j,k),'determinant floor',delta,'archived nontrivial squared cosine',t,
          'squared commutator norm floor',delta**2*floor)
    cross=G.extract([0,i],[j,k])
    Fg=G.extract([0,i],[0,i])
    Z=Fg.inv()*cross*Fg.inv()*cross.T
    assert s.simplify(Z.det()-delta**2)==0
    assert s.simplify((s.eye(2)-Z).det())!=0
# Entire intrinsic plane algebra fits in coefficient space with one token per stack.
for d in [1,2,3,5]:
    I=s.eye(d)
    W=[s.kronecker_product(X[:,i]/s.sqrt(72),I) for i in range(4)]
    for i in range(4):
        for j in range(4):
            assert (W[i].H*W[j]-A[i,j]*I/72).applyfunc(s.expand)==s.zeros(d)
    assert s.kronecker_product(D,I).rank()==2*d
print("Rank-one token stacks realize all overlaps at logical sizes 1,2,3,5.")
# Delete any one edge. Complete the two Bloch triangles in real dimension three.
for i in range(4):
    for j in range(i+1,4):
        rest=[k for k in range(4) if k not in (i,j)]
        C=B.extract(rest,rest)
        assert C.det()>0
        u,v=[B.extract(rest,[k]) for k in (i,j)]
        a1=N-(u.T*C.inv()*u)[0]
        a2=N-(v.T*C.inv()*v)[0]
        assert a1>0 and a2>0
        center=(u.T*C.inv()*v)[0]
        for sign in (-1,1):
            z=center+sign*s.sqrt(a1*a2)
            D=B.copy()
            D[i,j]=D[j,i]=z
            assert s.simplify(D.det())==0 and s.simplify(z-B[i,j])!=0
            assert D.extract(rest+[i],rest+[i]).det()>0
print("All six single-edge deletions admit Bloch completions, both signs checked.")
print("PASS")
