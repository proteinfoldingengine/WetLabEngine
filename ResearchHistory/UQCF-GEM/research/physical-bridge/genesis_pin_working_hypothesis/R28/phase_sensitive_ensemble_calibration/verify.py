"""Exact analytic controls for trace-norm mismatch of two rank-two preparations."""
from sympy import Matrix, I, Rational as Q, eye, sqrt, trace, simplify, symbols, factor, zeros

def det2(C):
    return simplify(C.det()*C.det().conjugate())

def data(C):
    G=eye(4)
    G[:2,2:]=C
    G[2:,:2]=C.H
    S=simplify(trace(C.H*C))
    K=det2(C)
    return G,S,K

def check(C,values):
    G,S,K=data(C)
    assert G.is_positive_semidefinite
    x=symbols('x')
    assert factor((Matrix.diag(1,1,-1,-1)*G).charpoly(x).as_expr() -
                  (x**4-(2-S)*x**2+1-S+K))==0
    assert simplify(trace((C*C.H)**2)-S*S+2*K)==0
    T=simplify(sqrt(2-S+2*sqrt(1-S+K)))
    assert simplify(T-values[0])==0 and G.rank()==values[1]
    return T

for r in (Q(1,5),Q(1,3),Q(1,2)):
    low=Matrix([[r,r],[r,r]])
    high=Matrix([[r,r],[r,-r]])
    assert low.multiply_elementwise(low.conjugate())==high.multiply_elementwise(high.conjugate())
    assert check(low,(1+sqrt(1-4*r*r),3 if r==Q(1,2) else 4))
    assert check(high,(2*sqrt(1-2*r*r),4))
    phase=Matrix([[r,r],[r,I*r]])
    G,S,K=data(phase)
    assert check(phase,(sqrt(2-S+2*sqrt(1-S+2*r**4)),4))
    U=Matrix([[0,I],[1,0]])
    for C in (U*phase,phase*U,phase.H,phase.conjugate()):
        assert check(C,(sqrt(2-S+2*sqrt(1-S+2*r**4)),4))
print('three magnitudes, three exact phases and common frame / relabeling checks')

r=Q(3,5)
S=4*r*r
assert not data(Matrix([[r,r],[r,r]]))[0].is_positive_semidefinite
# Choose phase at K=S-1 to attain the lower endpoint at this fidelity.
cos=1-(S-1)/(2*r**4)
v=cos+I*sqrt(1-cos*cos)
edge=Matrix([[r,r],[r,r*v]])
assert check(edge,(sqrt(2-S),3))
assert check(Matrix([[r,r],[r,-r]]),(2*sqrt(1-2*r*r),4))
assert not data(Matrix([[Q(3,4),Q(3,4)],[Q(3,4),-Q(3,4)]]))[0].is_positive_semidefinite
print('positivity-clipped lower endpoint at r=3/5; infeasible r=3/4')

C=Matrix([[0,Q(1,3)],[Q(1,3),Q(1,4)]])
T=check(C,(sqrt(2-Q(2,9)-Q(1,16)+2*sqrt(1-Q(2,9)-Q(1,16)+Q(1,81))),4))
assert check(Matrix([[0,I*Q(1,3)],[Q(1,3),-Q(1,4)]]),(T,4))
assert check(zeros(2),(2,4))==2
assert check(eye(2),(0,2))==0
print('zero cycle edge fixes the norm; orthogonal and identical subspace controls')
