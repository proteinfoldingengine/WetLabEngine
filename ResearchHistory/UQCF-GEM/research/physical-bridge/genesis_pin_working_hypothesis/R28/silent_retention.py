"""Silent retention. Exact SymPy, Python 3, assertions enabled."""
import sympy as s
r=s.sqrt
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def L(A):return (U*A*U.H).multiply_elementwise(G).applyfunc(s.simplify)
X,Y,Z=s.symbols('X Y Z',real=True)
B=s.Matrix([[Z,X-s.I*Y],[X+s.I*Y,-Z]])
D=L(B)
q=s.expand(s.trace(D*D)/2)
M=s.hessian(q,[X,Y,Z])/2

def eq(A,B):
    if isinstance(A,s.MatrixBase):assert (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)
    else: assert s.simplify(A-B)==0
eq(U.H*U,s.eye(2))
eq(G.det(),s.Rational(1,6))
eq(s.trace(D),0)
assert M.eigenvals()=={(84-r(71))/121:1,(84+r(71))/121:1,s.Rational(6,11):1}
eq(s.trace(L(s.eye(2))**2),s.Rational(204,121))
eq((s.trace(L(s.eye(2))**2)-2*(84+r(71))/121)/4,(18-r(71))/242)
Y0=B.subs({X:0,Y:1,Z:0})
JY=L(Y0)
assert JY.eigenvals()=={0:1,-r(66)/11:1,r(66)/11:1}
print('quadratic spectrum, complement overlap, imaginary axis PASS')
k=s.kronecker_product
I=s.eye(3)
z,x,u=I.columnspace()
P=lambda a:a*a.H
Q=I-P(z)
pauli=[s.diag(1,-1),s.Matrix([[0,1],[1,0]]),Y0]
tags=[(z+x)/r(2),(z+x+u)/r(3),z]
V=[sum((a*m for a,m in zip(t,pauli)),s.zeros(2)) for t in tags]
W=s.diag(*[s.Matrix.hstack(x,u)*v for v in V])*k(U,s.eye(2))
eq(W.H*W,s.eye(4))
def ptr(A):return s.Matrix(3,3,lambda i,j:s.trace(A[3*i:3*i+3,3*j:3*j+3]))
for i in range(2):
    for j in range(2):
        unit=s.eye(2)[:,i]*s.eye(2)[:,j].H
        active=W*k(unit,s.eye(2)/2)*W.H
        silent=k(L(unit),P(z))
        eq(ptr(active),L(unit));eq(ptr(silent),L(unit))
        eq(k(I,Q)*active,active);eq(k(I,Q)*silent,s.zeros(9))
print('4 logical units, pointer, silence, isometry and active support PASS')
eq(s.trace(JY),0)
eq(s.trace(JY**2)/2,s.Rational(6,11))
for m in [2,3,4]:
    vals=[s.Integer(1)]
    for _ in range(m):vals=[a*b/2 for a in vals for b in JY.eigenvals()]
    eq(sum(abs(a) for a in vals),(r(66)/11)**m)
    print('parity',m,'distance',s.simplify(sum(abs(a) for a in vals)))
