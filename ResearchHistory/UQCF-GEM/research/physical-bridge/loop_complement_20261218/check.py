"""Symbolic audit for Q02-LOOP-E. Run with assertions enabled."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")
M, Q, I, diag, sqrt = s.Matrix, s.Rational, s.I, s.diag, s.sqrt

def simple(x):
    return s.simplify(s.expand_complex(x))

def mod2(x):
    return simple(x * x.conjugate())

def zero(X):
    assert all(simple(z)==0 for z in X)

def diag_frame(col):
    return diag(*col).row_join(s.zeros(3,1))

p = [Q(8,9),Q(1,24),Q(5,72)]
P = diag(*p)
A,B,C = p
T = diag(*map(sqrt,p))
X = T*M([[1]*4,[1,1,I,I],[I,-I,I,-I]])
G = (X.H*X).applyfunc(simple)
H = G.copy()
H[1,3] = simple(G[1,3].conjugate()*G[0,3]/G[0,3].conjugate())
H[3,1] = H[1,3].conjugate()
c = (X[:,:3].H.inv()*H[:3,3]).applyfunc(simple)
eta = Q(59,89344)
assert [mod2(v) for v in c] == [A-eta,B,C]
assert s.simplify(H.det()/G[:3,:3].det()) == eta
Z = X.row_join(c)
K = (Z.H*Z).applyfunc(simple)
K[4,4] += eta
zero(K.extract([0,1,2,4],[0,1,2,4])-H)
assert K.rank() == 4 and Z.rank()==3
print("Pinned five-state Gram: rank 4, residual",eta)

# Original specimen, E can tilt instead of R if a fourth E axis is available.
reference = diag_frame(c)
reference[0,3]=sqrt(eta)
zero(reference*reference.H-P)
assert mod2(reference[0,0]) == A-eta
assert mod2(reference[0,3]) == eta
spare = reference.T
zero(spare.H*spare-P)
assert sqrt(A*eta)>Q(24,1000)
print("Literal diagonals, either spare-axis tilt distance",sqrt(A*eta).evalf(14))

# No extra directions: fixed singular values with both marginals changing.
prod=B*(sqrt(A)-sqrt(A-eta))**2
assert 0 < 4*prod < eta**2
# On x(eta-x)=prod, the two-dimensional block determinant is unchanged.
assert s.simplify(sqrt(B*(A-eta))+sqrt(B)*(sqrt(A)-sqrt(A-eta))-sqrt(A*B))==0

# Exact bracket of the sharp minimum when E is confined to the anchor support.
D=A-eta
assert sqrt(B)>sqrt(eta) and 4*eta < sqrt(B*D) and B+C==4*(C-B)
def sign(t):
    return (2*t+D-B)**2*t*(eta-t)-B*D*(eta-2*t)**2
def base(t):
    return t*t+B*eta+(D-B)*t
L=Q(29586158852905352,10**21)
U=L+Q(1,10**21)
lo,hi=Q(29587957115,10**15),Q(29587957116,10**15)
assert 0<L<U<eta*B/(B+D)<eta/2
assert sign(L)<0<sign(U)
assert base(L)>hi**2
assert (base(L)-lo**2)**2 > 4*B*D*U*(eta-U)
assert (base(U)-hi**2)**2 < 4*B*D*L*(eta-L)
print("Literal diagonals, restricted E: sharp minimum D_R between",lo.evalf(11),hi.evalf(11))

# Anchor basis rigidity: identity and reflection. Both preserve the Gram.
h=8*sqrt(6)
V=M([[61,h,0],[h,-61,0],[0,0,sqrt(4105)]])/sqrt(4105)
U=V*diag(1,(1-I)/sqrt(2),1)
zero(U.H*U-s.eye(3))
Y=U*X
zero(Y.H*Y-G)
assert all(mod2(Y[j,k])==p[j] for j in range(3) for k in range(4))
assert mod2(Y[1,0].as_real_imag()[0])==B*67**2/(2*4105)
assert mod2(Y[1,0].as_real_imag()[1])==B*61**2/(2*4105)
assert sqrt(A*C)+sqrt((1-A)*(1-C)) < Q(58,100)
assert min(mod2(G[j,3]) for j in range(3)) > Q(58,100)**2
delta=[simple(w-mod2(z)) for w,z in zip(p,U*c)]
assert delta==[Q(183,73351424),Q(377,573058),0]
assert sum(delta)==eta and 0<delta[0]/A<delta[1]/B<1
# Orthonormal R frame with these diagonal cosines, up to independent row phases.
ca=sqrt(1-delta[0]/A)
cb=sqrt(1-delta[1]/B)/ca
sa,sb=sqrt(1-ca**2),sqrt(1-cb**2)
frame=M([[ca,sa,0,0],[-cb*sa,cb*ca,0,sb],[0,0,1,0]])
zero(frame*frame.H-s.eye(3))
assert [simple(p[j]*frame[j,j]**2) for j in range(3)] == [mod2(z) for z in U*c]
upper=sqrt(A*delta[0])+sqrt(B*delta[1])
assert upper < Q(673,100000) < sqrt(A*eta)
print("Reflected common-E receiver distance at most",upper.evalf(14))

# Fully blind same-size realization. Check the algebra before constructing matrices.
Lrot=M([[1,0,1],[0,sqrt(2),0],[1,0,-1]])/sqrt(2)
rho=Lrot*P*Lrot.H
u,v=(A+C)/2,(A-C)/2
zero(rho-M([[u,0,v],[0,B,0],[v,0,u]]))
Y=Lrot*Z
for j in range(3):
    for k in range(4):
        assert mod2(Y[j,k])==rho[j,j]
w=[sqrt(rho[j,j])*Y[j,4] for j in range(3)]
q=eta*u/(2*A*C)
a=sqrt(1-q)
br=simple(s.re(c[0]*c[2].conjugate())/(2*a*v))
assert 0 < br**2 < q < 1
b=br+I*sqrt(q-br**2)
W=M([[a,0,b],[0,1,0],[-b.conjugate(),0,a]])
zero(W*W.H-s.eye(3))
f=(W*rho).diagonal()
assert all(mod2(f[j])==mod2(w[j])>0 for j in range(3))
# D_i and adjusted W are unitary. The weighted diagonal gives every complex
# overlap, even the fourth-to-fourth overlap outside the two original tests.
d=diag(*[w[j]/f[j] for j in range(3)])
zero(d*d.H-s.eye(3))
zero((d*W*rho).diagonal()-M([w]))
Ds=[diag(*[Y[j,k]/sqrt(rho[j,j]) for j in range(3)]) for k in range(4)]
for k,Zk in enumerate(Ds):
    zero(Zk.H*Zk-s.eye(3))
    assert simple(sum(Zk[j,j].conjugate()*w[j] for j in range(3))-K[k,4])==0
    for l,Zl in enumerate(Ds):
        assert simple(s.trace(Zk.H*Zl*rho)-K[k,l])==0
E=[(Zk*rho*Zk.H).applyfunc(simple) for Zk in Ds]
zero(E[0]-E[2])
zero(E[1]-E[3])
assert simple(E[0][0,2]-E[1][0,2])!=0
O=diag(1,1,I)*Lrot.H*Ds[0].H
zero(O*Ds[0]*Lrot*T-diag(*X[:,0]))
zero(O*Ds[2]*Lrot*T-diag(*X[:,2]))
print("Blind construction: all 25 complex Gram entries, fixed R, equal spectra, original anchors 0 and 2")
print("PASS")
