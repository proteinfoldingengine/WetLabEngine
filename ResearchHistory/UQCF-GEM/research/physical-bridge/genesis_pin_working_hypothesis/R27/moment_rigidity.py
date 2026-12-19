"""R27 second moment. Run with Python, SymPy and assertions."""
import sympy as s
from itertools import combinations
if not __debug__:
    raise RuntimeError("Use assertions")
R=s.Rational
rt=s.sqrt
I=s.I
def norm(z):
    return s.simplify(s.expand(z*s.conjugate(z)))
def moment(M):
    return s.simplify(s.expand(((M*M.H)**2).trace()))
A=s.Matrix([8,rt(3),rt(5)])
B=s.Matrix([8,rt(3),-rt(5)])
X=s.Matrix([8,I*rt(3),rt(5)])
Y=s.Matrix([8,I*rt(3),-rt(5)])
V=s.Matrix.hstack(A,B,X,Y)
G=V.H*V
assert V*s.Matrix([1,-1,-1,1])==s.zeros(3,1)
assert all(G.extract(h,h).det().expand()==7680 for h in combinations(range(4),3))
# Reflection of the remaining component by a unit phase.
v=(A+B)/2
p=v*(64+3*I)/67+s.Matrix([0,0,-rt(5)])
t=R(67,61)
Z=(p+(1+I*t)/(1-I*t)*(Y-p)).applyfunc(s.cancel)
W=s.Matrix.hstack(A,B,X,Z)
for j in range(4):
    assert [norm(e) for e in W[:,j]]==[64,3,5]
for i,j in combinations(range(4),2):
    if (i,j)!=(2,3):assert s.simplify((W.H*W)[i,j]-G[i,j])==0
assert norm((W.H*W)[2,3])==R(2576852,821)
assert moment(V)==69152 and moment(W)==69152+2*(R(2576852,821)-3844)
print("Scaled moments",moment(V),moment(W),"difference",moment(V)-moment(W))
# Four reference rays lie on a nondegenerate quadratic cone.
a=rt(R(3,2))
x=s.Matrix([8,a,0])
y=s.Matrix([0,I*a,0])
z=s.Matrix([0,0,rt(5)])
Q=s.Matrix.hstack(x-y+z,x-y-z,x+y+z,x+y-z)
assert (Q.H*Q-G).applyfunc(s.simplify)==s.zeros(4)
b=24-rt(530)
l=(3*b-5)/64
H=s.Matrix([[l,-a*b/8,0],[-a*b/8,b,0],[0,0,1]])
tau=1-l-b
assert 0<tau<1
u=s.Symbol('u')
assert s.expand(H.charpoly(u).as_expr()-(u-1)**2*(u+tau))==0
assert all(s.expand((q.T*H*q)[0])==0 for q in (Q[:,j] for j in range(4)))
# Algebraic check in a real orthonormal eigenbasis.
d,e,f,alpha,beta=s.symbols('d e f alpha beta',real=True)
M=s.Matrix([[(d+I*e)/rt(2),alpha*f],[beta*f,(d-I*e)/rt(2)]])
assert s.expand(2*M.det()-(d*d+e*e-2*alpha*beta*f*f))==0
coeff=s.Matrix.hstack(*(M.diff(h).reshape(4,1) for h in (d,e,f)))
assert s.simplify(coeff.H*coeff)==s.diag(1,1,abs(alpha)**2+abs(beta)**2)
print("Reference minors 7680. Cone eigenvalues 1,1,-tau. tau =",tau)
# Direct 60-digit cross-check of the exact construction.
def small(t):
    return abs(complex(t.evalf(60)))<1e-48
A0=rt((1+rt(1-tau**2))/2)
B0=tau/(2*A0)
assert s.simplify(A0**2+B0**2-1)==0
axis=s.Matrix([a*b/8,l-1,0])
axis=axis/rt(axis.dot(axis))
O=s.Matrix.hstack(axis,s.eye(3)[:,2],axis.cross(s.eye(3)[:,2])).evalf(65)
assert all(small(c) for c in O.T*H.evalf(65)*O-s.diag(1,1,-tau.evalf(65)))
stack=coeff.subs({alpha:A0,beta:B0}).evalf(65)*O.T*Q.evalf(65)
assert all(small(c) for c in stack.H*stack-G)
mats=[stack[:,j].reshape(2,2) for j in range(4)]
assert all(small(m.det()) for m in mats)
for side in (0,1):
    L=[m*m.H if side==0 else m.T*m.conjugate() for m in mats]
    for i,j in combinations(range(4),2):
        level=(L[i]*L[j]).trace().expand().as_real_imag()[0].evalf(40)
        assert norm(G[i,j])<level<5184
    print("Local scaled moment",side,(sum(L,s.zeros(2))**2).trace().expand().as_real_imag()[0].evalf(15))
