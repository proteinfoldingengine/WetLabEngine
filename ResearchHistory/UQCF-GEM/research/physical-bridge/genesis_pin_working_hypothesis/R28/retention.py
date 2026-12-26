"""F16 retention controls, Python 3 + SymPy. Run with assertions enabled."""
import sympy as s
R=s.Rational
I=s.eye(3)
z,x,u=[I[:,i] for i in range(3)]
d=(x+u)/s.sqrt(2)
P=lambda v:v*v.H
X=P(x)
C=s.Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]])
K=(z+x+u)*u.H/3
T=P(u)
J=R(3,55)
def eq(A,B):
    assert (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)
def tr(O,M):
    return s.simplify(s.trace(O*M))
def distance(M):
    return s.simplify(sum(abs(v)*k for v,k in (M-X).eigenvals().items())/2)
def check(M,c,t,D):
    assert s.simplify(s.trace(M))==1
    assert (tr(C,M),tr(T,M),distance(M))==(c,t,D)
    assert tr(K.H*K,M)==s.sympify(t)/3
f=R(17,72)
b=1/s.sqrt(2)
eq(K.H*K,T/3)
check(X,R(1,4),0,0)
check(P(d),f,R(1,2),b)
# Reflections fix x and act on the existing u,z plane.
def rotation(a):
    w=s.sqrt(1-a*a)
    A=X+a*(T-P(z))+w*(z*u.H+u*z.H)
    eq(A.H*A,I)
    eq(A*x,x)
    eq(A.H*P(A*d)*A,P(d))
    assert tr(A*C*A.H,P(A*d))==f
    assert tr(A*T*A.H,P(A*d))==R(1,2)
    return A
W=rotation(0)
check(P(W*d),R(1,8),0,b)
print('reversible swap, full recovery, fixed test silent, rotated test active PASS')
# Saturating channel: x maps to x times e0, d maps to psi times eta.
psi=(s.sqrt(17)*x+z)/s.sqrt(18)
e0=s.Matrix([1,0])
eta=s.Matrix([3,s.sqrt(8)])/s.sqrt(17)
k=s.kronecker_product
vx=k(x,e0)
vd=k(psi,eta)
V=s.Matrix.hstack(vx,s.sqrt(2)*vd-vx)
eq(V.H*V,s.eye(2))
eq(V*s.ones(2,1)/s.sqrt(2),vd)
check(P(psi),f,0,1/s.sqrt(18))
check(R(17,18)*X+P(z)/18,f,0,R(1,18))
print('silent closure retests, coherent D=sqrt(1/18), dephased D=1/18 PASS')
# q=sqrt(2t) is nonnegative, RHS growing in the allowed x weight.
q=s.symbols('q', nonnegative=True)
assert s.expand(9+20*q*q+12*q-17-4*(5*q-2)*(q+1))==0
A=rotation(-R(2,5))
check(P(A*d),f,R(2,25),b)
assert tr(P(z),P(A*d))==R(21,50)
assert J*tr(K.H*K,P(A*d))==R(2,1375)
print('distance retained, precursor silent, focus t=2/25, conditional 2/75, weighted 2/1375 PASS')
# Removing precursor silence alone: rotate d to silent psi, x to another ray
# with closure 1/4 and overlap 1/sqrt(2). Existence via continuous path.
w=(x-s.sqrt(17)*z)/s.sqrt(18)
eq(w.H*psi,s.zeros(1))
for v,side in [(w,-1),(-u,1)]:
    ray=(psi+v)/s.sqrt(2)
    assert tr(P(psi),P(ray))==R(1,2)
    assert s.sign(tr(C,P(ray))-R(1,4))==side
print('precursor-release continuous path brackets 1/4 PASS')
