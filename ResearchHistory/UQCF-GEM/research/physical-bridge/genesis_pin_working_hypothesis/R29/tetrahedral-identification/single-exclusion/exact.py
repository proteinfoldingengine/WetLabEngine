"""Exact checks of the branch kernel, propagation and lower eigenvalue bound."""
from itertools import permutations, product
import sympy as sp

def kernel_checks():
    x,y,z=sp.symbols('x y z')
    A=sp.Matrix([[x,0,z,y],[y,z,0,x],[z,y,x,0]])
    assert A[:,1:].det()==2*x*y*z
    A0=A.subs(z,0)
    assert sp.factor(A0[:,[0,3,1]].det()-y*(x*x-y*y))==0
    assert sp.factor(A0[:,[0,3,2]].det()-x*(x*x-y*y))==0
    a,t,r,s=sp.symbols('a t r s',real=True)
    for sign in (1,-1):
        for v in set(permutations((1,sign,0))):
            assert A.subs(dict(zip([x,y,z],v))).rank()==2
        U=sp.Matrix([[1,0],[0,1],[0,-sign],[-sign,0]])
        assert A0.subs({x:1,y:sign})*U==sp.zeros(3,2)
        C=U*sp.Matrix([[a,r+sp.I*s],[r-sp.I*s,t]])*U.T
        K=[sp.eye(3)]+[A[:,j].jacobian([x,y,z]) for j in range(1,4)]
        G=sum((C[j,k]*K[j]*K[k] for j,k in product(range(4),repeat=2)),sp.zeros(3))
        assert sp.expand(G.trace()-5*a-4*t)==0
        assert sp.expand(G[0,1]+sign*(2*a+t))==0
        q=sp.Matrix([0,1,-sign,0])
        assert sp.expand(q.dot(C*q)-4*t)==0
    assert sp.expand((a/16+(18-3*a)/8-1)*16-5*(4-a))==0
    assert sp.expand((2*(18-4*t)/5+t)-6-3*(2-t)/5)==0 and 36>27
    V=[sp.Matrix([2,-1,-1,-1]),sp.Matrix([2,-1,1,1]),sp.Matrix([2,1,-1,1]),sp.Matrix([2,1,1,-1])]
    W=sum((v*v.T for v in V),sp.zeros(4))
    assert W==sp.diag(16,4,4,4)
    assert (W-V[0]*V[0].T)*sp.Matrix([1,-2,-2,-2])==sp.zeros(4,1)
    w=sp.Symbol('w')
    a=6-2*w
    assert sp.solve(sp.Eq(3,a+(a/4-3*w)/2),w)==[1]
    print("Complex kernel minors, exceptional lines, trace constraints and residual null vector passed")
kernel_checks()

# The real and imaginary parts of the three remaining branches.
from sympy import (symbols, zeros, sqrt, ones, eye, Matrix, diag, I, Rational, simplify, conjugate, im, re)
px,py,zx,zy,u,v,q=symbols('px py zx zy u v q',real=True)
n=ones(3,1)/sqrt(3)
f=Matrix([2,-1,-1])/sqrt(6)
g=Matrix([0,1,-1])/sqrt(2)
Q=Matrix.hstack(n,f,g)
W=diag(sqrt(3),sqrt(3)/2,sqrt(3)/2)
assert Q.T*Q==eye(3) and Q.det()==1
def M(a):
 x,y,z=a
 return Matrix([[0,z,y],[z,0,x],[y,x,0]])
def J(a):
 x,y,z=a
 return Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
def zero(x):
 assert all(t.expand()==0 for t in x),simplify(x)
tau=sqrt(Rational(8,3))
y=-ones(3,1)/3+tau*(px*f+py*g)
z=tau*(zx*f+zy*g)
xi=u*f+v*g+4*q*n/3
C=eye(3)+diag(*z)+M(y+4*z/3)+I*J(xi)
basis=[2*eye(3)+M(e) for e in eye(3).columnspace()]
G=sum([C[r,s]*basis[r]*basis[s] for r in range(3) for s in range(3)],zeros(3))
zero(G-(6*eye(3)-3*M(y)-diag(*z)-I*J(xi)))
K=W*Q.T*C*Q*W
h=px+Rational(11,6)*zx
k=-py-Rational(11,6)*zy
H=Matrix([[1+h,k-I*q],[k+I*q,1-h]])
V=-sqrt(2)*Matrix([px+zx/3,py+zy/3])+I*Rational(3,2)*Matrix([v,-u])
zero(K[:1,:1]-eye(1))
zero(K[1:,0]-V)
zero(K[1:,1:]-H)
R=zx**2+zy**2
U=-px*zx-py*zy
def norm(a):return (a.H*a)[0]
T=Rational(4,3)*U-Rational(29,9)*R+4*q*q
D=Rational(11,3)*U-Rational(121,36)*R-q*q
assert (2-norm(V)-T+2*(px**2+py**2-1)+Rational(9,4)*(norm(xi)-norm(z)/2)).expand()==0
assert (H.det()-D+px**2+py**2-1).expand()==0
assert (2*T-D-9*q*q+U+Rational(37,12)*R).expand()==0
assert (D+Rational(11,3)*(2*T-D)-32*(q*q-Rational(11,24)*R)).expand()==0
print('whitening, coefficient, imaginary skew, determinant and vertical identities passed')
a,b,c,d,x,y=symbols('a b c d x y',real=True)
A=a+I*b;B=c+I*d
omega=(-1+I*sqrt(3))/2
p=x+I*y
r=p*conjugate(p)
L=lambda p:(A*p+B*conjugate(p)).expand()
rot=lambda p: (p+L(p)/3).expand()
sq=lambda p:(p*conjugate(p)).expand()
def av(F):return (sum(F(p*omega**i) for i in range(3))/3).expand()
H=lambda p:conjugate(p)+Rational(11,6)*conjugate(L(p))
assert (av(lambda p:conjugate(p)*(H(p)-rot(p)**2))-Rational(11,6)*B.conjugate()*r+B**2*conjugate(p)**3/9).expand()==0
assert (av(lambda p:sq(rot(p)))-r*(sq(1+A/3)+sq(B/3))).expand()==0
W=(L(p).conjugate()*L(omega*p)).expand()
assert (im(W)-sqrt(3)/2*(sq(A)-sq(B))*r).expand()==0
assert (re(W)+(sq(A)+sq(B))*r/2-2*re(A*conjugate(B)*omega*p*p)).expand()==0
t=symbols('t',real=True)
cot=(-1-t*t+4*t)/(sqrt(3)*(1-t*t))
assert simplify(cot.diff(t)-4*(t*t-t+1)/(sqrt(3)*(1-t*t)**2))==0
m=cot.subs(t,Rational(4,11))
assert simplify(m/sqrt(1+m*m))==Rational(13,62)<Rational(2,9)
print('complex coefficient, residual phase and cone angle identities passed')

def control_models():
    from itertools import product
    Q=sp.Rational
    Id=sp.eye(3)
    O=sp.zeros(3)
    k=Q(3,8)
    signs=[sp.Matrix(v) for v in product([1,-1],repeat=3) if sp.prod(v)==1]
    N=[v*v.T/3 for v in signs]
    P=[Id-v for v in N]
    L=range(4)
    def dephase(X):
        return sum((v*X*v for v in N),O)
    def plane(j,X):
        return k*P[j]*X*P[j]
    def reverse(j,X):
        return X/8+k*N[j]*X*N[j]
    def robust(j,X):
        K=N[j]+Id/2
        return k*(X/24+K*X*K/2+dephase(X)/8)
    def phi(X):
        return sum((plane(j,X) for j in L),O)
    assert sum(N,O)==4*Id/3
    for r in range(9):
        X=sp.zeros(3)
        X[r]=1
        assert dephase(dephase(X))==8*dephase(X)/9+16*sp.trace(X)*Id/81
        assert sum((reverse(j,X) for j in L),O)==sum((robust(j,X) for j in L),O)==phi(X)
        if r%4==0:
            assert phi(X-Id/3)==(X-Id/3)/2
        else:
            assert phi(X+X.T)==5*(X+X.T)/6
            assert phi(X-X.T)==(X-X.T)/2
    assert (k/8)**2*Q(16,81)*4==Q(1,576)
    print("All nine matrix units: channel, spectral pairing and two-step uniform bound 1/576 passed")
    for name,op,target in [('L',plane,Q(131,192)),('F',reverse,Q(113,192)),('R',robust,Q(229,384))]:
        G=[op(j,Id) for j in L]
        strength=0
        for a in L:
            if name=='L':
                assert G[a]==k*P[a] and G[a].rank()==2
            else:
                assert G[a]==Id/8+k*N[a] and G[a].rank()==3
            b,c,d=[j for j in L if j!=a]
            U,V=G[b]-G[c],G[b]-G[d]
            F=U*V-V*U
            strength+=sp.trace(F.H*F)
            X=G[a]/3
            for lag in range(1,5):
                for b in L:
                    assert sp.trace(op(b,X))==Q(1,16)+(Q(1,32) if a==b else -Q(1,96))*Q(5,6)**(lag-1)
                X=phi(X)
        assert strength==Q(3,32)
        qprob=sum(sp.trace(op(c,op(b,G[a]/3))) for a,b,c in product(L,repeat=3) if len({a,b,c})==2)
        assert qprob==target
        print(name,"T",strength,"q",qprob)
    for j in L:
        X=Id/3
        for steps in range(1,13):
            X=reverse(j,X)
            assert X/sp.trace(X)==(4**steps*N[j]+P[j])/(4**steps+2)
    print("Reversed repeated-label normalized spectrum through twelve positions passed")
control_models()

# A physical branch passing its own pair tests can still fail to extend
# to a fully calibrated instrument. Complete its Choi remainder equally.
def local_control():
    one=sp.ones(3,1)
    Id=sp.eye(3)
    y=sp.Matrix([-5,1,1])/3
    z=sp.Matrix([2,-1,-1])/2
    xi=sp.Matrix([5,13,13])/22
    C=Id+sp.diag(*z)+M(y+4*z/3)+sp.I*J(xi)
    E=4*Id-sp.ones(3)-C
    for B in (C,E):
        assert B.is_hermitian
        assert all(sp.expand(B[:j,:j].det())>0 for j in range(1,4))
    assert z.dot(z)==2*xi.dot(xi) and z.dot(z)>0
    basis=[2*Id+M(v) for v in Id.columnspace()]
    def act(B,X):
        return sum((B[j,k]*basis[j]*X*basis[k] for j,k in product(range(3),repeat=2)),sp.zeros(3))/24
    P=Id-sp.ones(3)/3
    def plane(X): return 3*P*X*P/8
    def op(j,X): return plane(X) if j==0 else act(C if j==1 else E/2,X)
    def phi(X): return sum((op(j,X) for j in range(4)),sp.zeros(3)).applyfunc(sp.expand)
    for a in range(9):
        X=sp.zeros(3)
        X[a]=1
        assert phi(X)==(4*X+sum((M(v)*X*M(v) for v in Id.columnspace()),sp.zeros(3)))/6
    for j in range(4):
        assert sp.trace(op(j,Id))==sp.Rational(3,4)
    G=op(1,Id)
    zero(24*G-(6*Id-3*M(y)-sp.diag(*z)-sp.I*J(xi)))
    assert sp.expand(G.det())>0
    for source in [0,1]:
        X=op(source,Id)/3
        for lag in (1,2):
            for target in range(4) if source==0 else [0,1]:
                expected=sp.Rational(1,16)+sp.Rational(4*(target==source)-1,96)*sp.Rational(5,6)**(lag-1)
                assert sp.expand(sp.trace(op(target,X)))==expected
            X=phi(X)
    assert sp.expand(sp.trace(op(2,op(2,Id)))/3)!=sp.Rational(3,32)
    print("Local control: native branch and complex branch pass partial tests, full calibration fails as expected")
local_control()
