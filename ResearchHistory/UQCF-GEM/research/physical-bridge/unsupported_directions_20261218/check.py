"""Symbolic and rational checks for Q04-UNSUPPORTED. No random trials."""
from itertools import combinations, product
from math import isqrt
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")

I, Q, M, D = s.I, s.Rational, s.Matrix, s.diag
def clean(m):
    return m.applyfunc(lambda x: s.cancel(s.expand_complex(x)))
def ab2(z):
    return s.simplify(s.expand_complex(z*z.conjugate()))

# Grams reconstructed without choosing a receiver. H uses the competing flag.
X=M([[1,1,1,1],[1,1,I,I],[I,-I,I,-I]])
G=clean(X.H*D(Q(8,9),Q(1,24),Q(5,72))*X)
H=G.copy()
H[1,3]=s.cancel(G[1,3].conjugate()*G[0,3]/G[0,3].conjugate())
H[3,1]=H[1,3].conjugate()
assert G.rank()==3 and H.rank()==4 and H.H==H
assert s.cancel(H.det())==Q(295,21710592)
cyclic=s.expand_complex(H[0,1]*H[1,2]*H[2,0])
assert s.im(cyclic)==Q(155,31104)
print("Original rank 3, extended span rank 4, Im B012 =",s.im(cyclic))
# H uses labels 0,1,2,4. The last index in the matrix is 3.
edges=[(0,1),(0,2),(1,2),(0,3)]
# W is the matrix of state columns, W* W=H. For each comparison
# W* P_pm W=(W* P_plane W +- W* Delta W/d)/2.
def compressed(ij):
    i,j=ij
    U=H[:,[i,j]]
    proj=clean(U*H.extract(ij,ij).inv()*U.H)
    delta=clean(U*D(1,-1)*U.H)
    d2=1-ab2(H[i,j])
    assert 0<d2<1
    N=10**9
    y=isqrt(N*N*int(d2.q)//int(d2.p))
    t=Q(y,N)
    assert t*t*d2<=1<(t+Q(1,N))**2*d2
    return proj,delta,t

terms=list(map(compressed,edges))
def certify():
    count=0
    for signs in product((-1,1),repeat=4):
        approx=clean(sum(((P+sign*t*delta)/2 for sign,(P,delta,t)
                          in zip(signs,terms)),s.zeros(4)))
        F=clean(approx-Q(91,10**7)*H)
        assert F==F.H
        for i in range(1,5):
            assert s.cancel(F[:i,:i].det(method="berkowitz"))>0
        count+=1
    assert count==16
    assert Q(91,10**7)-Q(2,10**9)>Q(9,10**6)
    print("Signed choices:",count,"of 16, all lower bounds > 9/1000000")
certify()

# Any three selected eigenvectors span at most three dimensions.
# Show failure as well when a compatible real triangle replaces the barrier.
w=[Q(j,21) for j in [1,4,16]]
K=M(3,3,lambda i,j:2*s.sqrt(w[i]*w[j])/(w[i]+w[j]))
assert K==M([[1,Q(4,5),Q(8,17)],[Q(4,5),1,Q(4,5)],[Q(8,17),Q(4,5),1]])
L=K.cholesky().T
assert clean(L.H*L)==K
beta=M([s.sqrt(j) for j in w])
b=clean(L.H.inv()*beta)
B=clean(b*b.H)
assert clean(B*B)==B and B.trace()==1
U=s.eye(3)-B
assert clean(U.H*U+B)==s.eye(3)
pops=[s.simplify((L[:,i].H*B*L[:,i])[0]) for i in range(3)]
assert pops==w
for i,j in combinations(range(3),2):
    v,z=L[:,i],L[:,j]
    delta=clean(v*v.H-z*z.H)
    d=s.sqrt(1-K[i,j]**2)
    # Test the signed states directly, including orthogonality after coarse graining.
    plane=clean(delta**2/d**2)
    out=[]
    for t in [-1,1]:
        P=clean((plane+t*delta/d)/2)
        assert clean(P*P)==P and P.trace()==1
        rho=clean(D(U*P*U.H,(B*P).trace()))
        assert rho.trace()==1
        out.append(rho)
    assert clean(out[0]*out[1])==s.zeros(4)
print("Exception: independent real triple, outside weights",pops,"all 3 distances preserved")

# Matched controls without each key premise.
# Equal outside probability everywhere scales every nonzero distance.
for i,j in combinations(range(3),2):
    d2=1-K[i,j]**2
    assert 0< Q(3,4)**2*d2 < d2
# Swapping a supported axis with an outside axis is isometric but preserves
# orientation relative to the original span through a cross block.
V=M([[0,0],[0,1],[1,0]])
x=M([1,1])/s.sqrt(2)
y=M([1,-1])/s.sqrt(2)
diff=V*(x*x.H-y*y.H)*V.H
assert V.H*V==s.eye(2) and diff[1,2]==1
assert D(diff[:2,:2],diff[2,2])==s.zeros(3)
# All F18 distances can be matched without one positive linear assignment.
coeff=clean(G[:3,:3].inv()*H[:3,3])
g34=s.cancel((G[3,:3]*coeff)[0])
K=G.row_join(H[:3,3].col_join(M([[g34]])))
K=K.col_join(K[:,4].H.row_join(M([[1]])))
assert K.rank()==4 and g34==Q(1395,1396)+I*Q(59,4188)
dist2=K.applyfunc(lambda z:1-ab2(z))
# Center sqrt(2) times the projectors on the average of the first four.
C=s.eye(5)-s.ones(5,1)*M([[1,1,1,1,0]])/4
J=2*C*K.applyfunc(ab2)*C.T
assert J.rank()==4
assert J[4,4]==Q(431,1296)+Q(31,25128)
assert all(J[i,i]==Q(431,1296) for i in range(4))
assert max(J.diagonal()) < Q(3,5)**2
for i,j in combinations(range(5),2):
    assert J[i,i]+J[j,j]-2*J[i,j] == 4*dist2[i,j]
X=M([[0,1],[1,0]])
Y=M([[0,-I],[I,0]])
Z=s.diag(1,-1)
gammas=[s.kronecker_product(P,s.eye(2)) for P in [X,Y]]
gammas.extend(s.kronecker_product(Z,P) for P in [X,Y])
for i,P in enumerate(gammas):
    assert P==P.H and P.trace()==0 and P*P==s.eye(4)
    for R in gammas[:i]:
        assert P*R+R*P==s.zeros(4)
print("No common positive map: all 10 F18 distances compatible with outside mass 2/5")
print("PASS")
