"""Internal silence. Python 3 with SymPy and assertions enabled. Setup from [234]."""
import sympy as s
r=s.sqrt
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def L(A):return (U*A*U.H).multiply_elementwise(G).applyfunc(s.simplify)

R=s.Rational
I=s.eye(3)
import itertools
F=[U[i,:].H*U[i,:] for i in range(3)]
assert s.Matrix.hstack(*[a.reshape(4,1) for a in F]).rank()==3
Y=s.Matrix([[0,-s.I],[s.I,0]])
states=[s.eye(2)-a/s.trace(a) for a in F]+[(s.eye(2)+t*Y)/2 for t in [1,-1]]
for a in states:
    assert a.is_hermitian and a.rank()==1 and s.simplify(a.trace())==1
for a in states[3:]:
    assert all(s.simplify(s.trace(f*a)-s.trace(f)/2)==0 for f in F)
rho=list(map(L,states))

def pd(A):
    assert A.is_hermitian
    assert all(A[:i,:i].det()>0 for i in range(1,A.rows+1))
center=L(s.eye(2)/2)
assert (rho[3]+rho[4])/2==center
for A in [rho[3],rho[4]]:
    pd(A-I*R(5666,100000))
    assert (A-I*R(5667,100000)).det()<0
pd(center-I*R(9306,100000))
assert (center-I*R(9307,100000)).det()<0
print('individual minimum (0.05666,0.05667), pair minimax (0.09306,0.09307)')
ds=[rho[i]-rho[(i-1)%3] for i in range(3)]
def lap(A):return s.kronecker_product(I,A)-s.kronecker_product(A.T,I)
K=sum([lap(D)**2 for D in ds],s.zeros(9))
vec=I.reshape(9,1)
assert K*vec==s.zeros(9,1)
T=K+vec*vec.T/3
pd(T-s.eye(9)*R(6422,100000))
assert (T-s.eye(9)*R(6423,100000)).det()<0
assert R(6422,900000)>R(844,10000)**2
print('commutator gap (0.06422,0.06423), off-block norm >0.0844')
a,b=s.symbols('a b',real=True)
X=s.Matrix([[0,1],[1,0]])
Z=s.diag(1,-1)
def equations(h):
    assert s.expand((h.T*L(Y)*h)[0])==0
    return [s.expand((h.T*L(M)*h)[0]*factor) for M,factor in [(X,55/r(11)),(Z,55)]]
f,g=equations(s.Matrix([a,b,1]))
p=28*a**4-60*a**3+51*a**2-18*a+1
w=14*a**3-23*a**2+13*a+3*b-3
assert list(s.groebner([f,g],b,a,domain=s.QQ))==[w/3,p/28]
assert s.Poly(p,a).count_roots(-s.oo,s.oo)==2
for lo,hi in [(67,68),(801,802)]:
    assert p.subs(a,R(lo,1000))*p.subs(a,R(hi,1000))<0
assert s.resultant(*equations(s.Matrix([1,b,0])),b)!=0
assert equations(s.Matrix([0,1,0]))[0]!=0
print('exactly two real flat rays; no ray at infinity')
