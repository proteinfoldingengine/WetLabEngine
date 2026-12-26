"""No blind basis. Python 3 with SymPy and assertions enabled. Setup from [234]."""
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

X=L(s.Matrix([[0,1],[1,0]]))*5*r(11)
Z=L(s.diag(1,-1))*55
B=L(Y)
k=s.Matrix([1,1,2])
assert B*k==s.zeros(3,1) and B.rank()==2 and B.T==-B
assert X.is_symmetric() and Z.is_symmetric()
for j in (3,4):
    assert s.Matrix.hstack(*[(rho[i]-rho[0]).reshape(9,1) for i in [1,2,j]]).rank()==3
P=k*k.T/6
Q=I-P
t,c=s.symbols('t c',real=True)
A=X+t*Z
f=(P*A*P+Q*A*Q+c*(P*A*Q+Q*A*P)).det().expand()
assert s.Poly(f,t).LC()==(246347-39797*c**2)/18
disc=s.factor(s.discriminant(f,t)*6561/244140625)
assert disc==4139840*c**8+145665712*c**6-805387551*c**4-689319440*c**2-5170329025
print('Y kernel, both affine ranks and leading coefficient verified')
print('scaled discriminant',disc)
print('upper bound on [-1,1]',4139840+145665712-5170329025)
assert 4139840+145665712<5170329025
