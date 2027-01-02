"""Audit local identities for the reflection theorem over exact polynomials."""
import sympy as s
from itertools import product

assert __debug__
I = s.eye(3)
one = s.ones(3,1)
Pi = I-one*one.T/3

def vec(prefix):
    return s.Matrix(s.symbols(prefix+'0:3',real=True))

def M(v):
    a,b,c = v
    return s.Matrix([[0,c,b],[c,0,a],[b,a,0]])

def skew(v):
    a,b,c = v
    return s.Matrix([[0,c,-b],[-c,0,a],[b,-a,0]])

def check(v):
    assert all(s.expand(x)==0 for x in v), v

x,y = vec('x'),vec('y')
b = x+s.I*y
K = 2*I+M(b)
d = one-s.Matrix([s.expand(v*s.conjugate(v)) for v in b])
h = s.Matrix([s.re(b[j]*s.conjugate(b[k])).expand() for j,k in [(1,2),(2,0),(0,1)]])
w = x.cross(y)
c = h-2*x
check(K*K.H-((3+x.dot(x)+y.dot(y))*I+s.diag(*d)+M(4*x+h)+s.I*skew(w)))
check(b*b.H-I-(-s.diag(*d)+M(h)-s.I*skew(w)))
lam = vec('l')
L = s.diag(*lam)*skew(one)/2
check(L*one)
W = skew(lam)/2
Y = M(lam)/4
v = vec('v')
check(W*v-v.cross(lam)/2)
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
    A = (K*M(I[:,i])*K.H).applyfunc(s.expand)
    r = s.Matrix([s.im(A[a,b]) for a,b in [(1,2),(2,0),(0,1)]])
    check(Pi*A.diagonal().T-2*c[i]*Pi[:,i])
    check(r-I[:,j]*(-w[k]-2*y[k])-I[:,k]*(-w[j]+2*y[j]))
    check(2*v[i]*L[:,i]-I[:,j]*(-(W*v)[k]-2*(Y*v)[k])-I[:,k]*(-(W*v)[j]+2*(Y*v)[j]))
    assert (L.T*L)[j,k]==-lam[i]**2/4
print("all cyclic response and sign identities and conjugation by K passed")
# Eliminate O^T C + C^T O from the two norm identities.
O,C = (s.Matrix(3,3,s.symbols(tag+'0:9')) for tag in ('o','c'))
X = O/2-C/6
H = O+2*C/3
check(X.T*X-(O.T*O/4+(O.T*O-H.T*H)/8+C.T*C/12))
A = I/12+W.T*W/4+Y.T*Y
check(A-s.diag(*[s.Rational(1,12)+(lam.dot(lam)-x**2)/8 for x in lam]))
for signs in product([1,-1],repeat=3):
    sub = dict(zip(lam,s.Matrix(signs)*s.sqrt(s.Rational(2,3))))
    check(A.subs(sub)-I/4)
    assert (6*W.T*W).subs(sub).eigenvals()=={0:1,3:2}
    b = s.Matrix(signs)
    assert ((4*b+s.prod(signs)*b).dot(4*b+s.prod(signs)*b)==27)==(s.prod(signs)==-1)
print("elimination, all eight sign choices, residual eigenvalues 0,3,3 and native recovery passed")
