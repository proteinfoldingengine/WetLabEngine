"""Exact exploratory PR365 test. Python 3, SymPy 1.14. No sampling."""
from sympy import Matrix, eye, zeros, sqrt, I, kronecker_product as k, simplify
z,x,u = eye(3).columnspace()
e = eye(5).columnspace()
def P(v): return v*v.H/(v.H*v)[0]
A,B,C = map(P,[z,z+x,z+x+u])
J = eye(3)
T = (J-C)*(J-B)*(J-A)
K = [A,B*(J-A),C*(J-B)*(J-A),A*T,(J-A)*T]
W = Matrix.vstack(*K)
assert W.H*W == J
L = Matrix.hstack(k(e[1],(2*z-2*x-u)/3),k(e[2],(z-u)/sqrt(2)),k(e[4],z))
assert L.H*L == J
def pt(R):
    return Matrix(15,15,lambda i,j:R[3*(j//3)+i%3,3*(i//3)+j%3])
def compress(R): return (L.H*pt(R)*L).applyfunc(simplify)
def signal(R):
    a,b = R[1,1]/6,sqrt(2)*R[2,2]/9
    c = -sqrt(2)/36
    return Matrix([[0,c*R[2,1],-a],[c*R[1,2],0,-b],[-a,-b,0]])
F = k(P(e[0]),J)
H = eye(15)-F
D = F+I*H
den = 6+9/sqrt(2)
G = (6*P(z+u)+9/sqrt(2)*P(x+u))/den
assert simplify(G.trace()) == 1
for i in range(3):
    for j in range(3):
        R = J[:,i]*J[:,j].H
        Y = W*R*W.H
        S = signal(R)
        assert compress(Y) == S
        assert compress(D*Y*D.H) == S
        assert compress(F*Y*F+H*Y*H) == S
        assert simplify((G*S).trace()+1/den*(R[1,1]+R[2,2])) == 0
        Z = sum((k(P(e[t]),K[t]*R*K[t].H) for t in range(5)),zeros(15))
        assert compress(Z) == zeros(3)
        assert sum((Z[t:t+3,t:t+3] for t in range(0,15,3)),zeros(3)) == sum(
            (Y[t:t+3,t:t+3] for t in range(0,15,3)),zeros(3))
        assert compress(k(P(e[0]),R)) == zeros(3)
assert W*z == k(e[0],z)
for s in [1,-1]:
    R = P(z+s*I*x)
    assert compress(W*R*W.H) == signal(P(x))/2
print("9 matrix units: compression, fixed witness, quarter turn, sector average OK")
print("Anchor product, idle embedding, same unread marginal after leg dephasing OK")
print("Opposite phases: identical witness. Active weight coefficient 1/(6+9/sqrt(2)).")
