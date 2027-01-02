"""Symbolic verification of the minimum-strength prediction argument (assertions on)."""
from itertools import combinations, product
import sympy as sp
Q=sp.Rational
I=sp.eye(3)
Z=sp.zeros(3)
L=range(4)
S=[sp.Matrix(v) for v in product([1,-1],repeat=3) if sp.prod(v)==1]
P=[I-s*s.T/3 for s in S]
def M(v):
    x,y,z=v
    return sp.Matrix([[0,z,y],[z,0,x],[y,x,0]])
basis=[I]+[M(I[:,j]) for j in range(3)]
def block(a,v,C):
    return sp.Matrix([[a]]).row_join(v.T).col_join(v.row_join(C))
def act(B,X):
    return sum((B[i,j]*basis[i]*X*basis[j] for i,j in product(L,repeat=2)),Z)/24
def zero(X):
    assert all(sp.expand(x)==0 for x in X)
def family(G):
    out=[]
    for i in L:
        j,k,m=[j for j in L if j!=i]
        A=G[j]-G[k]
        B=G[j]-G[m]
        out.append(-((A*B-B*A)**2))
    return sum(out,Z).applyfunc(sp.expand)

whole=sp.diag(16,4,4,4)
plane=[sp.Matrix([2,*(-s)]) for s in S]
assert sum((v*v.T for v in plane),sp.zeros(4))==whole
for i in L:
    assert act(plane[i]*plane[i].T,I)==3*P[i]/8
    assert (whole-plane[i]*plane[i].T)*sp.Matrix([1,*(-2*S[i])])==sp.zeros(4,1)
    assert (whole-plane[i]*plane[i].T).rank()==3
w=sp.Symbol('w',real=True)
a=6-2*w
assert sp.solve(sp.Eq(3,4*a/4+(a/4-3*w)/2),w)==[1]
for sig in product([1,-1],repeat=3):
    assert (I+M(sig)).det()==2*(sp.prod(sig)-1)

# Imaginary antisymmetric coefficient terms vanish in the real branch contraction.
y=sp.Matrix(sp.symbols('y:3',real=True))
h=sp.Matrix(sp.symbols('h:3',real=True))
C=w*I+M(h)
G=I/4-M(y)/8
B=block(a,(-3*y-h)/2,C)
zero(act(B,I)-G)
for i,j in combinations(L,2):
    assert sp.expand(sp.trace(G*basis[i]*G*basis[j]-G*basis[j]*G*basis[i]))==0
def sphere(e):
    assert sp.rem(sp.expand(e), y.dot(y)-3,y[0])==0
Y=sp.prod(y)
sphere(G.det()-(1-Y)/256)
sphere(1536*(sp.trace(G*act(B,G))-Q(27,256))-(18*(1-Y)-9*w+y.dot(C*y)))
sphere(sp.trace(G**3)-(60-6*Y)/512)
print("Branch identities: channel coefficients, one-plane restriction, determinants and exact repeat-probability expansion passed")

R,l0,l1,m0,m1=sp.symbols('R l0 l1 m0 m1',real=True)
ell=sp.Matrix([l0,l1,-l0-l1])
er=sp.Matrix([m0,m1,-m0-m1])
one=sp.ones(3,1)
r2=ell+R*one/3
mm=w-R/3
mr=-ell/2
for j in range(3):
    k,l=(j+1)%3,(j+2)%3
    hj=mm-mr[j]+(r2[j]-r2[k]-r2[l])/2
    assert sp.expand(hj-w+R/2-3*ell[j]/2)==0
    assert sp.expand(2*(er[j]-2*mr[j])+hj-w+R/2-2*er[j]-7*ell[j]/2)==0
x,z=sp.symbols('x z',real=True)
t=[x,z,-x-z]
assert sp.expand(sum(v**4 for v in t)-sum(v**2 for v in t)**2/2)==0
assert sp.simplify(2*sp.sqrt(6)*(x*x+z*z/3)-2*x*z-7*z*z/(2*sp.sqrt(6))-(2*sp.sqrt(6)*x-z)**2/(2*sp.sqrt(6)))==0
d=sp.Symbol('delta')
assert sp.factor(9*(2*d-d*d/3)-96*d*d)==-9*d*(11*d-2)
assert max(sum(t*t for t in b)-sum(b)**2/3 for b in product([sp.Integer(0),sp.Integer(4)],repeat=3))==Q(32,3)
print("Angular exclusion: centered vector expansion, scalar fourth moments, completed square, 2/11 cutoff and cube bound passed")

s,u,beta=sp.symbols('s u beta',real=True)
H=(s*s-3)/2
# The two weighted directions perpendicular to the all-ones vector.
J=I-sp.ones(3)/3
p=[y[1]*y[2],y[2]*y[0],y[0]*y[1]]
lam=sp.Symbol('lam')
K=J*sp.diag(*p)*J
assert sp.expand(K.charpoly(lam).as_expr()-lam*(lam**2-2*sum(p)*lam/3+sum(y)*Y/3))==0
assert sp.expand(2*a+(9*w-2*beta)/2-(3*s+3*w-beta)-(12-Q(5,2)*w-3*s))==0
delta=3-s
Y0=(H**2-u**2)/(3*s)
assert sp.cancel(18*(1-Y0)-6*delta*(H+u)-9*delta*(3*s-1)/(2*s)-3*(s*s-3*s+2*u)**2/(2*s))==0
lo,hi=Q(209,100),Q(31,11)
assert H.subs(s,lo)**3<Q(1,3) and 8-hi**2>0
f=9*delta*(3*s-1)/(2*s)-1-(8-s*s)*Q(6,5)*(4-s)
assert sp.expand(sp.diff(f,s,2)+27/s**3-(48-36*s)/5)==0
assert 48-36*lo<0 and min(f.subs(s,lo),f.subs(s,hi))>1
print("Compression spectrum, coefficient cap, positive square and strict concavity passed. Endpoints",f.subs(s,lo),f.subs(s,hi))
q0=Q(131,192)
pairtotal=Q(3,4)+Q(17,48)
assert pairtotal-4*Q(27,256)==q0
assert q0-Q(4,1536)==Q(87,128)<Q(68,100)
print("Plane",q0,"nonplane upper bound",q0-Q(4,1536),"guaranteed gap",Q(4,1536))

# Physical models. Coefficients multiply the basis I,M_j with a common 1/24.
def phi(X):
    return Q(3,8)*sum((p*X*p for p in P),Z)
for j in range(9):
    X=sp.zeros(3)
    X[j]=1
    assert act(whole,X)==phi(X)
U=sp.Matrix([[12,-5,0],[5,12,0],[0,0,13]])/13
assert U.T*U==I
def rotated(sig):
    t=U*sig
    C=(I+sig*sig.T)/8
    v=(6*t-sig)/32
    assert Q(1,4)-(v.T*C.inv()*v)[0]==Q(3173,86528)
    return block(4,8*v,4*C)
def verify(Bs,expected):
    assert sum(Bs,sp.zeros(4))==whole
    G=[act(B,I).applyfunc(sp.expand) for B in Bs]
    for B,g in zip(Bs,G):
        assert B.is_hermitian
        for n in range(1,5):
            for idx in combinations(L,n):
                assert sp.expand(B.extract(idx,idx).det())>=0
    for i,j in product(L,repeat=2):
        X=G[i]
        for lag in range(1,4):
            assert sp.expand(sp.trace(act(Bs[j],X))/3)==Q(1,16)+(Q(1,32) if i==j else -Q(1,96))*Q(5,6)**(lag-1)
            X=phi(X)
    q=pairtotal-sum(sp.trace(g.T*act(b,g)) for g,b in zip(G,Bs))
    assert sp.expand(q-expected)==0
    assert family(G)==I/32
    return G
GE=verify([v*v.T for v in plane],q0)
GF=verify([block(4,s,s*s.T) for s in S],Q(113,192))
GR=verify(list(map(rotated,S)),Q(39677,64896))
assert GF==[I/2-g for g in GE] and GR==[I/4+M(U*s)/8 for s in S]
assert Q(39677,64896)>(91+4*sp.sqrt(37))/192
print("Minimum-strength physical models: exact channel, positivity, pairs, normalization, q = 131/192, 113/192, 39677/64896 passed")

# Continuous nonminimal family. Endpoint positivity suffices by convexity.
t=sp.Symbol('t',real=True)
R0=sp.Matrix([[16,5,5,5],[5,4,2,2],[5,2,4,2],[5,2,2,4]])
Delta=sp.zeros(4)
Delta[1:3,1:3]=sp.Matrix([[1,sp.I],[-sp.I,-1]])
Bs=[]
for sig in S:
    D=sp.diag(1,*sig)
    B=(D*R0*D+t*sig[2]*Delta)/4
    assert B.is_hermitian
    for endpoint in [-1,1]:
        assert all(sp.expand(B[:j,:j].det().subs(t,endpoint))>0 for j in range(1,5))
    Bs.append(B)
assert sum(Bs,sp.zeros(4))==whole
G=[act(B,I).applyfunc(sp.expand) for B in Bs]
T=sp.Matrix([[-1,-sp.I,0],[sp.I,1,0],[0,0,0]])
assert G==[f+t*v[2]*T/96 for f,v in zip(GF,S)]
assert phi(T)==T/2 and sp.trace(T.T*T)==0
assert all(sp.trace(f.T*T)==0 for f in GF)
assert sp.expand(family(G).trace()-Q(3,32)-t**2/1152)==0
q=sp.expand(pairtotal-sum(sp.trace(g.T*act(b,g)) for g,b in zip(G,Bs)))
print("Continuous calibrated family: T = 3/32 + t^2/1152, q =",q)
assert q==Q(229,384)
assert sp.expand(sp.trace(G[1].T*act(Bs[0],G[0]))/3)==Q(79,4608)+5*t/18432

# Independent test of the strongest individual equality pattern by evaluation
# of the degree-at-most-five polynomial at six distinct real points.
for val in [0,1,-1,Q(1,2),-Q(1,2),Q(1,3)]:
    Tbs=[b.subs(t,val) for b in Bs]
    gs=[g.subs(t,val) for g in G]
    def step(i,X):
        return act(Tbs[i],X).applyfunc(sp.expand)
    rate=0
    for i,j in product(L,repeat=2):
        if i==j:
            continue
        second=step(j,gs[i])
        summed=phi(second)-step(i,second)-step(j,second)
        rate+=sp.trace(gs[i].T*step(j,summed))/3
    assert sp.expand(rate)==Q(2897,221184)+Q(95,21233664)*val**2
print("Direct five-position ABCBA contraction at six interpolation points passed")
